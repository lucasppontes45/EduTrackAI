## ADDED Requirements

### Requirement: Estrutura inicial

O sistema MUST ter uma estrutura inicial para a tarefa 04.

#### Scenario:
- GIVEN que o projeto OpenSpec está iniciado
- WHEN a change tarefa-04 for criada
- THEN o spec inicial MUST existir

### Requirement: Base de dados para Subjects

O sistema MUST criar a base de dados para subjects, permitindo que cada usuário registre e gerencie suas disciplinas acadêmicas com propriedade definida, viabilizando controles de acesso e futuras automações.

#### Scenario: Criação de uma nova disciplina
- GIVEN que o sistema possui uma base de dados de usuários
- WHEN um usuário cria uma nova disciplina
- THEN a disciplina MUST ser salva na base de dados E MUST ser associada ao usuário que a criou

### Requirement: API para Gerenciamento de Disciplinas (CRUD)

O sistema MUST fornecer endpoints de API para criar, ler, atualizar e deletar (CRUD) as disciplinas. O acesso a cada disciplina MUST ser restrito ao usuário proprietário.

#### Scenario: Listar disciplinas do usuário
- GIVEN que o usuário está autenticado
- WHEN o usuário faz uma requisição GET para o endpoint `/subjects`
- THEN o sistema MUST retornar uma lista contendo apenas as disciplinas que pertencem a ele
- AND o status da resposta MUST ser 200 OK

#### Scenario: Obter uma disciplina específica
- GIVEN que o usuário está autenticado E existe uma disciplina associada a ele
- WHEN o usuário faz uma requisição GET para o endpoint `/subjects/{subject_id}`
- THEN o sistema MUST retornar os detalhes da disciplina correspondente
- AND o status da resposta MUST ser 200 OK

#### Scenario: Atualizar uma disciplina
- GIVEN que o usuário está autenticado E existe uma disciplina associada a ele
- WHEN o usuário faz uma requisição PUT para o endpoint `/subjects/{subject_id}` com novos dados
- THEN o sistema MUST atualizar a disciplina no banco de dados
- AND o status da resposta MUST ser 200 OK

#### Scenario: Deletar uma disciplina
- GIVEN que o usuário está autenticado E existe uma disciplina associada a ele
- WHEN o usuário faz uma requisição DELETE para o endpoint `/subjects/{subject_id}`
- THEN o sistema MUST remover a disciplina do banco de dados
- AND o status da resposta MUST ser 204 No Content

### Requirement: Adicionar Anotações a uma Disciplina

O sistema MUST permitir que os usuários adicionem anotações (notes) a uma disciplina existente. Cada anotação MUST ser associada a uma disciplina específica.

#### Scenario: Criar uma nova anotação para uma disciplina
- GIVEN que o usuário está autenticado E existe uma disciplina associada a ele
- WHEN o usuário faz uma requisição POST para o endpoint `/subjects/{subject_id}/notes` com o conteúdo da anotação
- THEN o sistema MUST salvar a nova anotação no banco de dados, associada à disciplina correta
- AND o status da resposta MUST ser 201 Created

### Requirement: API para Gerenciamento de Anotações (CRUD)

O sistema MUST fornecer endpoints de API para ler, atualizar e deletar (CRUD) as anotações. O acesso a cada anotação MUST ser restrito ao usuário proprietário da disciplina à qual a anotação pertence.

#### Scenario: Listar anotações de uma disciplina
- GIVEN que o usuário está autenticado E existe uma disciplina associada a ele
- WHEN o usuário faz uma requisição GET para o endpoint `/subjects/{subject_id}/notes`
- THEN o sistema MUST retornar uma lista contendo apenas as anotações que pertencem à disciplina especificada
- AND o status da resposta MUST ser 200 OK

#### Scenario: Obter uma anotação específica
- GIVEN que o usuário está autenticado E existe uma anotação associada a uma de suas disciplinas
- WHEN o usuário faz uma requisição GET para o endpoint `/subjects/{subject_id}/notes/{note_id}`
- THEN o sistema MUST retornar os detalhes da anotação correspondente
- AND o status da resposta MUST ser 200 OK

#### Scenario: Atualizar uma anotação
- GIVEN que o usuário está autenticado E existe uma anotação associada a uma de suas disciplinas
- WHEN o usuário faz uma requisição PUT para o endpoint `/subjects/{subject_id}/notes/{note_id}` com um novo conteúdo
- THEN o sistema MUST atualizar a anotação no banco de dados
- AND o status da resposta MUST ser 200 OK

#### Scenario: Deletar uma anotação
- GIVEN que o usuário está autenticado E existe uma anotação associada a uma de suas disciplinas
- WHEN o usuário faz uma requisição DELETE para o endpoint `/subjects/{subject_id}/notes/{note_id}`
- THEN o sistema MUST remover a anotação do banco de dados
- AND o status da resposta MUST ser 204 No Content

### Requirement: Adicionar Trabalhos (Assignments) a uma Disciplina

O sistema MUST permitir que os usuários adicionem trabalhos, tarefas ou provas (`assignments`) a uma disciplina existente. Cada `assignment` MUST ser associado a uma disciplina específica e conter, no mínimo, um nome, uma data de entrega (`due_date`) e um status. O status pode ser 'Pendente', 'Em Andamento' ou 'Concluído', com 'Pendente' como valor padrão na criação.

#### Scenario: Criar um novo trabalho para uma disciplina
- GIVEN que o usuário está autenticado E existe uma disciplina associada a ele
- WHEN o usuário faz uma requisição POST para o endpoint `/subjects/{subject_id}/assignments` com os dados do trabalho
- THEN o sistema MUST salvar o novo trabalho no banco de dados, associado à disciplina correta
- AND o status da resposta MUST ser 201 Created

### Requirement: API para Gerenciamento de Trabalhos (CRUD)

O sistema MUST fornecer endpoints de API para ler, atualizar e deletar (CRUD) os trabalhos (`assignments`). O acesso a cada trabalho MUST ser restrito ao usuário proprietário da disciplina à qual o trabalho pertence.

#### Scenario: Listar trabalhos de uma disciplina
- GIVEN que o usuário está autenticado E existe uma disciplina associada a ele
- WHEN o usuário faz uma requisição GET para o endpoint `/subjects/{subject_id}/assignments`
- THEN o sistema MUST retornar uma lista contendo apenas os trabalhos que pertencem à disciplina especificada
- AND o status da resposta MUST ser 200 OK

#### Scenario: Filtrar trabalhos de uma disciplina por status
- GIVEN que o usuário está autenticado E existe uma disciplina com trabalhos em diferentes status
- WHEN o usuário faz uma requisição GET para o endpoint `/subjects/{subject_id}/assignments` com um parâmetro de query `status` (ex: `?status=Pendente`)
- THEN o sistema MUST retornar uma lista contendo apenas os trabalhos que correspondem ao status fornecido
- AND o status da resposta MUST ser 200 OK

#### Scenario: Obter um trabalho específico
- GIVEN que o usuário está autenticado E existe um trabalho associado a uma de suas disciplinas
- WHEN o usuário faz uma requisição GET para o endpoint `/subjects/{subject_id}/assignments/{assignment_id}`
- THEN o sistema MUST retornar os detalhes do trabalho correspondente
- AND o status da resposta MUST ser 200 OK

#### Scenario: Atualizar um trabalho
- GIVEN que o usuário está autenticado E existe um trabalho associado a uma de suas disciplinas
- WHEN o usuário faz uma requisição PUT para o endpoint `/subjects/{subject_id}/assignments/{assignment_id}` com novos dados
- THEN o sistema MUST atualizar o trabalho no banco de dados
- AND o status da resposta MUST ser 200 OK

#### Scenario: Deletar um trabalho
- GIVEN que o usuário está autenticado E existe um trabalho associado a uma de suas disciplinas
- WHEN o usuário faz uma requisição DELETE para o endpoint `/subjects/{subject_id}/assignments/{assignment_id}`
- THEN o sistema MUST remover o trabalho do banco de dados
- AND o status da resposta MUST ser 204 No Content

### Requirement: Obter Resumo de Trabalhos por Status

O sistema MUST fornecer um endpoint que retorne um resumo da contagem de trabalhos (`assignments`) agrupados por status para uma disciplina específica.

#### Scenario: Obter resumo de trabalhos
- GIVEN que o usuário está autenticado E existe uma disciplina com vários trabalhos em diferentes status
- WHEN o usuário faz uma requisição GET para o endpoint `/subjects/{subject_id}/assignments/summary`
- THEN o sistema MUST retornar um objeto contendo a contagem de trabalhos para cada status (ex: `{"Pendente": 3, "Em Andamento": 1, "Concluído": 5}`)
- AND o status da resposta MUST ser 200 OK