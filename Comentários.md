# Devolutiva formativa — B4 da SA

**Estudante:** Matheus Henrique Brey  
**Turma:** Rio Negrinho — Manhã  
**Unidade Curricular:** Programação de Aplicativos  
**Projeto:** EuComida — Delivery  
**Atividade:** Implementação de banco de dados e operações CRUD  
**Referência da revisão:** 02/12/2026  
**Arquivos analisados:** `banco_de_dados/crud.sql`, `banco_de_dados/estrutura.sql` e `codigo/app.py`

## O que você já conseguiu desenvolver

Matheus, o arquivo `crud.sql` representa um avanço no planejamento do EuComida.

Você foi além da criação de uma tabela isolada e escreveu operações para usuários, empresas, categorias, pratos, pedidos e pagamentos.

Entretanto, a etapa ainda não está concluída como uma aplicação integrada.

Pontos positivos identificados:

- O script apresenta `INSERT`, `SELECT`, `UPDATE` e `DELETE` para diferentes entidades.
- Existem consultas com `JOIN`, relacionando pratos, empresas e categorias.
- O pedido foi dividido em registros de pedido, itens e pagamento.
- A utilização de `RETURNING` é coerente com PostgreSQL e permite recuperar identificadores recém-criados.
- O modelo proposto representa diferentes etapas de funcionamento de um delivery.

## Comparação com a devolutiva anterior

### 1. Planejamento relacional — ATENDIDO NO SCRIPT

O arquivo CRUD contém operações concretas para o sistema.

### 2. Integração com Python — PENDENTE

Não foram identificadas chamadas ao PostgreSQL em `codigo/app.py`.

As operações SQL ainda precisam ser utilizadas efetivamente pela aplicação.

### 3. Inicialização do banco — PENDENTE

O arquivo `estrutura.sql` está vazio.

O CRUD menciona um arquivo denominado `eucomida.sql`, que não foi encontrado na estrutura analisada do repositório.

## O que precisa ser corrigido

### 4. Disponibilizar o esquema antes dos comandos CRUD

Sem as tabelas e restrições, o script não pode ser reproduzido em um banco vazio.

**Como melhorar:** criar as tabelas em ordem de dependência.

Comece pelas entidades independentes:

- Usuários.
- Empresas.
- Categorias.

Em seguida, implemente:

- Pratos.
- Pedidos.
- Itens dos pedidos.
- Pagamentos.

Defina as chaves primárias e estrangeiras necessárias.

### 5. Padronizar os parâmetros SQL

O script utiliza referências como `$1` e `:pedido_id`.

Essas convenções dependem do cliente ou da biblioteca utilizada para acessar o banco.

**Como melhorar:** escolher a biblioteca Python responsável pela conexão e utilizar o padrão de parâmetros correspondente.

Não execute o arquivo inteiro esperando que os valores simbólicos sejam substituídos automaticamente.

### 6. Conectar uma funcionalidade real antes de ampliar o escopo

Na entrega anterior, o cardápio era controlado principalmente pelo navegador.

**Como melhorar:** começar pelo CRUD de pratos:

1. Cadastrar um prato.
2. Listar os pratos disponíveis.
3. Alterar o preço.
4. Excluir ou inativar o produto.

Depois de concluir esse fluxo, integrar a finalização dos pedidos.

### 7. Manter os pagamentos como simulações

A existência de uma tabela de pagamentos não exige a coleta de dados reais de cartão.

Registre apenas a forma de pagamento simulada, o valor e a situação da operação.

## Testes recomendados

| Teste | Resultado esperado |
|---|---|
| Executar o esquema em PostgreSQL vazio | Todas as tabelas são criadas corretamente |
| Cadastrar uma empresa e um prato | Os registros ficam disponíveis para consulta |
| Alterar o preço de um prato | O novo preço aparece na aplicação |
| Inativar um prato já vendido | O prato desaparece do cardápio sem comprometer o histórico |
| Reiniciar a aplicação | Os dados cadastrados continuam disponíveis |

## Prioridades para a próxima versão

- [ ] Preencher `estrutura.sql`.
- [ ] Corrigir a utilização dos parâmetros SQL.
- [ ] Conectar o Python ao PostgreSQL.
- [ ] Demonstrar um CRUD completo pela aplicação.
- [ ] Documentar a configuração do banco.

## Mensagem final

Matheus, o desenho do banco mostra que você compreendeu a estrutura necessária para um sistema de delivery.

Entretanto, é importante distinguir o planejamento de um banco de dados de sua utilização em uma aplicação funcional.

Na próxima entrega, prefira demonstrar uma entidade realmente integrada a apresentar muitas consultas que existem apenas no arquivo SQL.

O trabalho desenvolvido até aqui pode ser reaproveitado. Não é necessário recomeçar o projeto.
