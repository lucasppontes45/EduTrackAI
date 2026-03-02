// Delete ALUNO record.
query "aluno/{aluno_id}" verb=DELETE {
  api_group = "Authentication"

  input {
    int aluno_id? filters=min:1
  }

  stack {
    db.del ALUNO {
      field_name = "id"
      field_value = $input.aluno_id
    }
  }

  response = null
}