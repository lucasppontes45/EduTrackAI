// Delete Status_Cliente record.
query "status_cliente/{status_cliente_id}" verb=DELETE {
  api_group = "Application data persistence"

  input {
    int status_cliente_id? filters=min:1
  }

  stack {
    db.del Status_Cliente {
      field_name = "id"
      field_value = $input.status_cliente_id
    }
  }

  response = null
}