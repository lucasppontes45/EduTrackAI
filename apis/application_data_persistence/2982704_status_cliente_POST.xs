// Add Status_Cliente record
query status_cliente verb=POST {
  api_group = "Application data persistence"

  input {
    dblink {
      table = "Status_Cliente"
    }
  }

  stack {
    db.add Status_Cliente {
      data = {created_at: "now"}
    } as $status_cliente
  }

  response = $status_cliente
}