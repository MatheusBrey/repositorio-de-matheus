
# Devolutiva – Atividade 04 | Produto Final

**Aluno:** Matheus Henrique Brey  
**Projeto:** EuComida – Delivery  
**Colega responsável pela avaliação em dupla:** Ariely

## Evolução do projeto

Matheus, comparando a entrega atual com as versões anteriores do EuComida, percebe-se uma evolução importante na organização do código e na implementação das funcionalidades.

A avaliação realizada pela sua colega trouxe sugestões relevantes, principalmente relacionadas ao armazenamento das informações, à segurança das senhas, ao gerenciamento dos pedidos e à organização do sistema.

A criação dos módulos usuarios.py, pedidos.py, pagamento.py, cardapio.py e carrinho.py foi uma decisão acertada, pois tornou o código mais organizado e facilitou sua manutenção.

## Pontos positivos

- Implementação de um banco de dados relacional utilizando SQLite.
- Utilização de chaves primárias e estrangeiras.
- Utilização de transações para registrar pedidos e seus respectivos itens.
- Implementação de hash de senha com PBKDF2 e salt aleatório na versão Python.
- Validação de e-mail, telefone, endereço e informações de pagamento.
- Controle das quantidades dos produtos no carrinho.
- Implementação do cancelamento de pedidos antes da entrega.
- Utilização de identificadores únicos para os pedidos.
- Separação das funcionalidades em módulos.
- Aproveitamento das sugestões apresentadas durante a avaliação em dupla.

## Pontos que precisam ser aprimorados

### Integração do sistema

O principal problema encontrado nesta entrega está na existência de diferentes versões do aplicativo que não se comunicam entre si.

O arquivo app.py mantém a implementação anterior, utilizando dicionários para armazenar informações.

A versão executada pelo main.py utiliza corretamente o banco SQLite e os módulos desenvolvidos.

Entretanto, a interface HTML utiliza localStorage para armazenar os dados diretamente no navegador, sem comunicação com o Python.

Na prática, o sistema possui uma interface gráfica e um banco de dados, mas a interface não utiliza esse banco.

O próximo passo deve ser integrar essas partes, utilizando uma API ou um framework web como Flask.

### Testes unitários

Não foram identificados testes unitários no repositório.

Considerando as funcionalidades desenvolvidas, seria possível implementar testes para:

- Validação de e-mails e telefones.
- Criação e verificação de senhas.
- Cálculo do subtotal e da taxa de entrega.
- Limites de quantidade dos produtos.
- Cadastro de usuários.
- Registro de pedidos.
- Cancelamento de pedidos.
- Persistência das informações no banco.

Esses testes devem ser executados e seus resultados registrados, permitindo demonstrar que as funcionalidades atendem aos requisitos estabelecidos.

### Segurança

A versão Python apresenta uma evolução importante na proteção das senhas.

Entretanto, a interface HTML continua armazenando senhas em texto puro no localStorage.

Essa inconsistência deve ser corrigida com a integração da interface ao backend, centralizando os procedimentos de autenticação.

Os pagamentos também devem permanecer identificados como simulações acadêmicas.

### Banco de dados e documentação

O arquivo crud.sql apresenta comandos destinados ao PostgreSQL, enquanto o sistema utiliza SQLite.

Além disso, o arquivo estrutura.sql encontra-se vazio.

É necessário padronizar os arquivos SQL de acordo com o banco efetivamente utilizado.

O README também precisa ser reorganizado, apresentando instruções claras de execução, tecnologias utilizadas, estrutura dos módulos e procedimentos para realização dos testes, em vez de apenas reproduzir o código-fonte.

## Avaliação em dupla

As sugestões apresentadas pela sua colega foram relevantes e contribuíram para a evolução do EuComida.

A implementação dos módulos, a persistência das informações e a melhoria das validações demonstram que houve aproveitamento da revisão realizada.

Entretanto, é necessário garantir que as melhorias sejam aplicadas de maneira consistente em todas as partes do projeto.

## Considerações finais

O EuComida possui funcionalidades interessantes e uma estrutura Python que demonstra evolução nas capacidades de programação, organização e integração com banco de dados.

O principal desafio agora é transformar as diferentes implementações em um único aplicativo integrado e devidamente testado.

Nesta etapa final, não basta que cada parte funcione isoladamente. É necessário demonstrar que a interface, as regras de negócio e o banco de dados trabalham em conjunto, garantindo a qualidade e a confiabilidade do produto entregue.
