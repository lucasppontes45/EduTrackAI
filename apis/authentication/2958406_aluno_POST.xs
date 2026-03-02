// Add ALUNO record
query aluno verb=POST {
  api_group = "Authentication"

  input {
    dblink {
      table = "ALUNO"
    }
  }

  stack {
    db.add ALUNO {
      data = {created_at: "now"}
    } as $aluno
  }

  response = $aluno
}