// Status possiveis dos clientes
table Status_Cliente {
  auth = false

  schema {
    int id
    timestamp created_at?=now
    text Status? filters=trim
  }

  index = [
    {type: "primary", field: [{name: "id"}]}
    {type: "btree", field: [{name: "created_at", op: "desc"}]}
  ]

  tags = [
    "projeto"
    "modulo de cadastro do clientes"
    "tabela de dominio"
  ]
}