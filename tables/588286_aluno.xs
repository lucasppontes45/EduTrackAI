table ALUNO {
  auth = false

  schema {
    int id
    timestamp created_at?=now
    text RA filters=trim
    text NOME filters=trim
    date? DATAMATRICULA?
    email EMAIL? filters=trim|lower
    password SENHA? {
      sensitive = true
    }
  }

  index = [
    {type: "primary", field: [{name: "id"}]}
    {type: "btree", field: [{name: "created_at", op: "desc"}]}
  ]
}