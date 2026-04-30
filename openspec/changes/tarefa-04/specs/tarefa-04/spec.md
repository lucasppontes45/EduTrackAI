## ADDED Requirements

### Requirement: Base de dados para Tarefas Acadêmicas

O sistema MUST criar a base de dados para `academic_tasks`, permitindo que cada usuário registre e gerencie suas obrigações acadêmicas (lições, provas, trabalhos) vinculadas a uma disciplina.

#### Scenario: Criação da tabela de tarefas
- GIVEN que o sistema possui uma tabela de `subjects` (disciplinas)
- WHEN a nova change for aplicada
- THEN a tabela `academic_tasks` MUST ser criada no banco de dados com os seguintes campos:
  - `title` (text)
  - `description` (text)
  - `due_date` (date)
  - `status` (text)
  - `subject_id` (referência para a tabela `subjects`)