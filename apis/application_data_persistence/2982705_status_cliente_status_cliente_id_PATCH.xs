// Edit Status_Cliente record
query "status_cliente/{status_cliente_id}" verb=PATCH {
  api_group = "Application data persistence"

  input {
    int status_cliente_id? filters=min:1
    dblink {
      table = "Status_Cliente"
    }
  }

  stack {
    util.get_raw_input {
      encoding = "json"
      exclude_middleware = false
    } as $raw_input
  
    db.patch Status_Cliente {
      field_name = "id"
      field_value = $input.status_cliente_id
      data = `$input|pick:($raw_input|keys)`|filter_null|filter_empty_text
    } as $status_cliente
  }

  response = $status_cliente
}