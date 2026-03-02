// Get Status_Cliente record
query "status_cliente/{status_cliente_id}" verb=GET {
  api_group = "Application data persistence"

  input {
    int status_cliente_id? filters=min:1
  }

  stack {
    db.get Status_Cliente {
      field_name = "id"
      field_value = $input.status_cliente_id
    } as $status_cliente
  
    precondition ($status_cliente != null) {
      error_type = "notfound"
      error = "Not Found."
    }
  }

  response = $status_cliente
}