# subjects-crud-api Specification

## Purpose

Este documento define os requisitos para a API RESTful de gerenciamento de disciplinas (`subjects`), garantindo que os usuários possam realizar operações CRUD (Criar, Ler, Atualizar, Excluir) em seus próprios dados de forma segura.

## ADDED Requirements

### Requirement: Criar uma nova disciplina
O sistema MUST fornecer um endpoint `POST /subjects` que permite a um usuário autenticado criar uma nova disciplina.

#### Scenario: Usuário cria uma disciplina com dados válidos
- **GIVEN** que o usuário está autenticado
- **WHEN** ele envia uma requisição `POST /subjects` com os dados da nova disciplina
- **THEN** o sistema MUST criar um novo registro na tabela `subjects` associado ao `user_id` do usuário e retornar um status `201 Created`.

### Requirement: Listar todas as disciplinas do usuário
O sistema MUST fornecer um endpoint `GET /subjects` que retorna uma lista de todas as disciplinas pertencentes ao usuário autenticado.

#### Scenario: Usuário solicita sua lista de disciplinas
- **GIVEN** que o usuário está autenticado e possui disciplinas cadastradas
- **WHEN** ele envia uma requisição `GET /subjects`
- **THEN** o sistema MUST retornar uma lista contendo apenas as disciplinas associadas ao seu `user_id`.

### Requirement: Obter uma disciplina específica
O sistema MUST fornecer um endpoint `GET /subjects/{id}` que retorna os detalhes de uma disciplina específica, desde que ela pertença ao usuário autenticado.

#### Scenario: Usuário solicita uma disciplina que lhe pertence
- **GIVEN** que o usuário está autenticado e é proprietário da disciplina com o ID fornecido
- **WHEN** ele envia uma requisição `GET /subjects/{id}`
- **THEN** o sistema MUST retornar os detalhes completos da disciplina solicitada.

#### Scenario: Usuário solicita uma disciplina que não lhe pertence
- **GIVEN** que o usuário está autenticado, mas não é o proprietário da disciplina com o ID fornecido
- **WHEN** ele envia uma requisição `GET /subjects/{id}`
- **THEN** o sistema MUST retornar um erro `404 Not Found` ou `403 Forbidden`.

### Requirement: Atualizar uma disciplina existente
O sistema MUST fornecer um endpoint `PATCH /subjects/{id}` que permite a um usuário autenticado atualizar os dados de uma de suas disciplinas.

#### Scenario: Usuário atualiza sua própria disciplina
- **GIVEN** que o usuário está autenticado e é proprietário da disciplina com o ID fornecido
- **WHEN** ele envia uma requisição `PATCH /subjects/{id}` com os campos a serem atualizados
- **THEN** o sistema MUST atualizar a disciplina no banco de dados e retornar os dados atualizados.

### Requirement: Excluir uma disciplina
O sistema MUST fornecer um endpoint `DELETE /subjects/{id}` que permite a um usuário autenticado excluir uma de suas disciplinas.

#### Scenario: Usuário exclui sua própria disciplina
- **GIVEN** que o usuário está autenticado e é proprietário da disciplina com o ID fornecido
- **WHEN** ele envia uma requisição `DELETE /subjects/{id}`
- **THEN** o sistema MUST remover o registro da disciplina do banco de dados e retornar um status `204 No Content`.