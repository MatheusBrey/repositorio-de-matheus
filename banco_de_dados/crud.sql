-- =====================================================
-- CRUD do EuComida (PostgreSQL)
-- Use junto com eucomida.sql (as tabelas já têm PK).
-- $1, $2... são parâmetros: no back-end, passe os valores
-- separados da query (evita SQL Injection).
-- Cada tabela tem: CADASTRO (INSERT), LEITURA (SELECT),
-- EDIÇÃO (UPDATE) e EXCLUSÃO (DELETE), sempre pela PK (id).
-- =====================================================


-- =====================================================
-- 1) USUARIOS  (PK: id)
-- =====================================================

-- Cadastro
INSERT INTO usuarios (nome, email, senha_hash)
VALUES ($1, lower($2), $3)
RETURNING id, nome, email, criado_em;

-- Listar todos
SELECT id, nome, email, criado_em FROM usuarios ORDER BY nome;

-- Buscar um pela PK
SELECT id, nome, email, criado_em FROM usuarios WHERE id = $1;

-- Login (compare o hash no back-end)
SELECT id, nome, senha_hash FROM usuarios WHERE lower(email) = lower($1);

-- Edição (nome e e-mail)
UPDATE usuarios
   SET nome = $2, email = lower($3)
 WHERE id = $1
RETURNING id, nome, email;

-- Edição (trocar senha)
UPDATE usuarios SET senha_hash = $2 WHERE id = $1;

-- Exclusão
-- Só funciona se o usuário NÃO tiver pedidos (FK protege o histórico).
DELETE FROM usuarios WHERE id = $1;

-- Exclusão de quem já tem pedidos: anonimiza em vez de apagar
-- (mantém o histórico de vendas). Exige trocar a coluna email para aceitar isso,
-- ou use o e-mail fictício abaixo, que continua único.
UPDATE usuarios
   SET nome = 'Usuário removido',
       email = 'removido_' || id || '@invalido.local',
       senha_hash = ''
 WHERE id = $1;


-- =====================================================
-- 2) EMPRESAS  (PK: id)
-- =====================================================

-- Cadastro (CNPJ só com 14 números)
INSERT INTO empresas (nome, cnpj, email, telefone, endereco)
VALUES ($1, regexp_replace($2, '\D', '', 'g'), lower($3), $4, $5)
RETURNING *;

-- Listar
SELECT * FROM empresas ORDER BY nome;

-- Buscar pela PK
SELECT * FROM empresas WHERE id = $1;

-- Edição
UPDATE empresas
   SET nome = $2,
       cnpj = regexp_replace($3, '\D', '', 'g'),
       email = lower($4),
       telefone = $5,
       endereco = $6
 WHERE id = $1
RETURNING *;

-- Exclusão (os pratos dela ficam sem empresa: ON DELETE SET NULL)
DELETE FROM empresas WHERE id = $1;


-- =====================================================
-- 3) CATEGORIAS  (PK: id)
-- =====================================================

-- Cadastro
INSERT INTO categorias (nome, ordem) VALUES ($1, $2) RETURNING *;

-- Listar
SELECT * FROM categorias ORDER BY ordem, nome;

-- Edição
UPDATE categorias SET nome = $2, ordem = $3 WHERE id = $1 RETURNING *;

-- Exclusão (só se nenhum prato usar a categoria)
DELETE FROM categorias WHERE id = $1;


-- =====================================================
-- 4) PRATOS  (PK: id)
-- =====================================================

-- Cadastro
INSERT INTO pratos (empresa_id, categoria_id, nome, descricao, preco)
VALUES ($1, $2, $3, $4, $5)
RETURNING *;

-- Listar cardápio (só ativos), agrupado por categoria
SELECT p.id, c.nome AS categoria, p.nome, p.descricao, p.preco
  FROM pratos p
  JOIN categorias c ON c.id = p.categoria_id
 WHERE p.ativo
 ORDER BY c.ordem, p.nome;

-- Buscar pela PK
SELECT * FROM pratos WHERE id = $1;

-- Edição
UPDATE pratos
   SET empresa_id = $2,
       categoria_id = $3,
       nome = $4,
       descricao = $5,
       preco = $6,
       ativo = $7
 WHERE id = $1
RETURNING *;

-- Exclusão definitiva (só funciona se o prato nunca foi pedido)
DELETE FROM pratos WHERE id = $1;

-- Exclusão recomendada: desativar (some do cardápio, mas o histórico fica)
UPDATE pratos SET ativo = FALSE WHERE id = $1;


-- =====================================================
-- 5) PEDIDOS + ITENS + PAGAMENTO  (PK: id em cada tabela)
-- O pedido inteiro deve ser gravado numa TRANSAÇÃO.
-- =====================================================

-- Cadastro do pedido completo (exemplo: pedido de entrega, pagamento em dinheiro)
BEGIN;

  INSERT INTO pedidos (usuario_id, tipo_entrega, endereco_entrega, subtotal, taxa_entrega, total)
  VALUES ($1, 'entrega', $2, $3, 6.00, $3 + 6.00)
  RETURNING id;                      -- use este id nas próximas linhas (:pedido_id)

  -- um INSERT por item; o preço vem do cardápio, não do navegador
  INSERT INTO itens_pedido (pedido_id, prato_id, nome_prato, preco_unitario, quantidade)
  SELECT :pedido_id, p.id, p.nome, p.preco, $4
    FROM pratos p
   WHERE p.id = $5 AND p.ativo;

  INSERT INTO pagamentos (pedido_id, forma, valor, valor_pago, troco)
  VALUES (:pedido_id, 'dinheiro', $3 + 6.00, $6, $6 - ($3 + 6.00));

COMMIT;

-- Listar pedidos de um usuário
SELECT p.id, p.criado_em, p.tipo_entrega, p.total, p.status, pg.forma
  FROM pedidos p
  JOIN pagamentos pg ON pg.pedido_id = p.id
 WHERE p.usuario_id = $1
 ORDER BY p.criado_em DESC;

-- Detalhe de um pedido (itens)
SELECT nome_prato, quantidade, preco_unitario, quantidade * preco_unitario AS total_item
  FROM itens_pedido
 WHERE pedido_id = $1;

-- Edição: mudar o status do pedido
UPDATE pedidos SET status = $2 WHERE id = $1 RETURNING id, status;

-- Edição: confirmar pagamento (Pix/cartão)
UPDATE pagamentos SET status = 'aprovado' WHERE pedido_id = $1;

-- Edição de itens: troque a quantidade de um item
UPDATE itens_pedido SET quantidade = $3 WHERE pedido_id = $1 AND prato_id = $2;
-- (depois recalcule subtotal/total do pedido, senão a regra total = subtotal + taxa quebra)
UPDATE pedidos p
   SET subtotal = s.soma,
       total    = s.soma + p.taxa_entrega
  FROM (SELECT SUM(quantidade * preco_unitario) AS soma FROM itens_pedido WHERE pedido_id = $1) s
 WHERE p.id = $1;

-- Exclusão: o ideal é CANCELAR (mantém o registro financeiro)
UPDATE pedidos SET status = 'cancelado' WHERE id = $1;

-- Exclusão definitiva (itens e pagamento saem juntos: ON DELETE CASCADE)
DELETE FROM pedidos WHERE id = $1;