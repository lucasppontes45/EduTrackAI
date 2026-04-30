// Add subjects record
query subjects verb=POST {
  api_group = "Application data persistence"

  input {
    dblink {
      table = "subjects"
    }
  }

  stack {
    db.add subjects {
      data = {created_at: "now"}
    } as $subjects
  }

  response = $subjects
}