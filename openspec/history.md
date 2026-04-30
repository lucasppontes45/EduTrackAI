# Histórico de Mudanças

---

## Proposta: Script de Cálculo de Progresso (feature-progress-calculation)

### Why
Para permitir que o sistema calcule e exiba o progresso acadêmico do aluno de forma clara e visual. O cálculo da porcentagem de tarefas concluídas ajuda o aluno a gerenciar seu tempo e a se manter motivado.

### What Changes
- **Criação de Script Python:** Um novo script, `scripts/calculate_progress.py`, será criado para receber uma lista de tarefas, calcular a porcentagem de tarefas concluídas e retornar o resultado em formato JSON.

---

## Proposta: API CRUD para Disciplinas (feature-subjects-crud)

### Why
Para permitir que os usuários gerenciem completamente suas disciplinas acadêmicas (criar, listar, visualizar, atualizar e excluir) através de uma API RESTful. Esta é uma funcionalidade central para a organização do aluno dentro do aplicativo.

### What Changes
- **Criação de Endpoints de API:** Serão criados os endpoints `POST /subjects`, `GET /subjects`, `GET /subjects/{id}`, `PATCH /subjects/{id}` e `DELETE /subjects/{id}`.
- **Segurança:** Todos os endpoints garantirão que um usuário só possa acessar e manipular as disciplinas que ele mesmo criou, utilizando o `user_id` para o isolamento dos dados.