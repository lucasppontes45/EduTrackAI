# Proposta: API CRUD para Disciplinas

## Why

Para permitir que os usuários gerenciem completamente suas disciplinas acadêmicas (criar, listar, visualizar, atualizar e excluir) através de uma API RESTful. Esta é uma funcionalidade central para a organização do aluno dentro do aplicativo.

## What Changes

- **Criação de Endpoints de API:** Serão criados os endpoints `POST /subjects`, `GET /subjects`, `GET /subjects/{id}`, `PATCH /subjects/{id}` e `DELETE /subjects/{id}`.
- **Segurança:** Todos os endpoints garantirão que um usuário só possa acessar e manipular as disciplinas que ele mesmo criou, utilizando o `user_id` para o isolamento dos dados.

## Impact

O backend fornecerá um conjunto completo de APIs para o gerenciamento de disciplinas, que o frontend poderá utilizar para construir a interface de usuário para esta funcionalidade. Isso estabelece um bloco de construção fundamental da aplicação.