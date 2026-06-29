# academic-tasks-api Specification

## Purpose

Este documento define os requisitos para a API RESTful de gerenciamento de tarefas acadêmicas (`academic_tasks`), garantindo que os usuários possam realizar operações CRUD (Criar, Ler, Atualizar, Excluir) em suas próprias tarefas de forma segura e associada às suas disciplinas.

## ADDED Requirements

### Requirement: Criar uma nova tarefa
O sistema MUST fornecer um endpoint `POST /academic_tasks` que permite a um usuário autenticado criar uma nova tarefa.

#### Scenario: Usuário cria uma tarefa com dados válidos
- **GIVEN** que o usuário está autenticado
- **WHEN** ele envia uma requisição `POST /academic_tasks` com os dados da nova tarefa (incluindo `subject_id`)
- **THEN** o sistema MUST criar um novo registro na tabela `academic_tasks` associado ao `user_id` do usuário e retornar um status `201 Created`.

### Requirement: Listar todas as tarefas do usuário
O sistema MUST fornecer um endpoint `GET /academic_tasks` que retorna uma lista de todas as tarefas pertencentes ao usuário autenticado.

#### Scenario: Usuário solicita sua lista de tarefas
- **GIVEN** que o usuário está autenticado e possui tarefas cadastradas
- **WHEN** ele envia uma requisição `GET /academic_tasks`
- **THEN** o sistema MUST retornar uma lista contendo apenas as tarefas associadas ao seu `user_id`.

### Requirement: Obter uma tarefa específica
O sistema MUST fornecer um endpoint `GET /academic_tasks/{id}` que retorna os detalhes de uma tarefa específica, desde que ela pertença ao usuário autenticado.

#### Scenario: Usuário solicita uma tarefa que lhe pertence
- **GIVEN** que o usuário está autenticado e é proprietário da tarefa com o ID fornecido
- **WHEN** ele envia uma requisição `GET /academic_tasks/{id}`
- **THEN** o sistema MUST retornar os detalhes completos da tarefa solicitada.

### Requirement: Atualizar uma tarefa existente
O sistema MUST fornecer um endpoint `PATCH /academic_tasks/{id}` que permite a um usuário autenticado atualizar os dados de uma de suas tarefas.

#### Scenario: Usuário atualiza sua própria tarefa
- **GIVEN** que o usuário está autenticado e é proprietário da tarefa com o ID fornecido
- **WHEN** ele envia uma requisição `PATCH /academic_tasks/{id}` com os campos a serem atualizados
- **THEN** o sistema MUST atualizar a tarefa no banco de dados e retornar os dados atualizados.

### Requirement: Excluir uma tarefa
O sistema MUST fornecer um endpoint `DELETE /academic_tasks/{id}` que permite a um usuário autenticado excluir uma de suas tarefas.

#### Scenario: Usuário exclui sua própria tarefa
- **GIVEN** que o usuário está autenticado e é proprietário da tarefa com o ID fornecido
- **WHEN** ele envia uma requisição `DELETE /academic_tasks/{id}`
- **THEN** o sistema MUST remover o registro da tarefa do banco de dados e retornar um status `204 No Content`.