// Query all Status_Cliente records
query status_cliente verb=GET {
  api_group = "Application data persistence"

  input {
  }

  stack {
    db.query Status_Cliente {
      return = {type: "list"}
    } as $status_cliente
  }

  response = $status_cliente
}