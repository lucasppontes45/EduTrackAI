// Query all ALUNO records
query aluno verb=GET {
  api_group = "Authentication"

  input {
  }

  stack {
    db.query ALUNO {
      return = {type: "list"}
    } as $aluno
  }

  response = $aluno
}