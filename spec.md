# subjects-search Specification

## Purpose

Este documento define os requisitos para o endpoint de busca de disciplinas, que permite a filtragem por nome e pela existência de tarefas atrasadas.

## ADDED Requirements

### Requirement: Buscar disciplinas por nome e/ou tarefas atrasadas
O sistema MUST fornecer um endpoint `GET /subjects/search` que retorna uma lista de disciplinas do usuário autenticado com base nos critérios de filtro fornecidos.

#### Scenario: Usuário busca disciplinas por nome
- **GIVEN** que o usuário está autenticado
- **WHEN** ele envia uma requisição `GET /subjects/search?name=Cálculo`
- **THEN** o sistema MUST retornar uma lista de disciplinas do usuário cujo nome contenha "Cálculo" (case-insensitive).

#### Scenario: Usuário filtra disciplinas com tarefas atrasadas
- **GIVEN** que o usuário está autenticado
- **AND** ele possui disciplinas com tarefas cujo `due_date` é anterior à data atual e o `status` não é "Concluído"
- **WHEN** ele envia uma requisição `GET /subjects/search?has_overdue_tasks=true`
- **THEN** o sistema MUST executar um processo que:
  1. Consulta todas as disciplinas e suas respectivas tarefas para o usuário.
  2. Utiliza um script Python para identificar quais disciplinas contêm pelo menos uma tarefa atrasada.
  3. Retorna uma lista contendo apenas as disciplinas que atendem a esse critério.

#### Scenario: Usuário combina filtros de busca
- **GIVEN** que o usuário está autenticado
- **WHEN** ele envia uma requisição `GET /subjects/search?name=Física&has_overdue_tasks=true`
- **THEN** o sistema MUST retornar uma lista de disciplinas do usuário cujo nome contenha "Física" E que possuam pelo menos uma tarefa atrasada.

#### Scenario: Usuário faz uma busca sem filtros
- **GIVEN** que o usuário está autenticado
- **WHEN** ele envia uma requisição `GET /subjects/search` sem parâmetros de filtro
- **THEN** o sistema MUST retornar todas as disciplinas do usuário, similarmente ao endpoint `GET /subjects`.

#### Scenario: Usuário busca por tarefas não atrasadas
- **GIVEN** que o usuário está autenticado
- **WHEN** ele envia uma requisição `GET /subjects/search?has_overdue_tasks=false`
- **THEN** o sistema MUST retornar apenas as disciplinas que NÃO possuem tarefas atrasadas.