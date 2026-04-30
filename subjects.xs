api "subjects" {
  // POST /subjects - Create a new subject for the authenticated user
  post "/" {
    input {
      name: text
      description: text?
      professor_name: text?
    }
    
    // Precondition: User must be authenticated
    precondition auth.id > 0
    
    // Insert the new subject, associating it with the authenticated user
    let new_subject = subjects.insert(
      name = input.name,
      description = input.description,
      professor_name = input.professor_name,
      user_id = auth.id
    )
    
    return new_subject
  }

  // GET /subjects - List subjects for the authenticated user
  get "/" {
    // Precondition: User must be authenticated
    precondition auth.id > 0

    // Query subjects, filtering by the authenticated user's ID
    let user_subjects = subjects.query(
      filter: this.user_id == auth.id
    )
    
    return user_subjects
  }

  // GET /subjects/{id} - Get a specific subject owned by the user
  get "/{id}" {
    input {
      id: id
    }

    // Precondition: User must be authenticated
    precondition auth.id > 0

    // Find the subject by its ID
    let subject = subjects.get(id: input.id)

    // Verify that the subject belongs to the authenticated user, otherwise it will fail (Not Found)
    precondition subject.user_id == auth.id
    
    return subject
  }

  // PATCH /subjects/{id} - Update a specific subject owned by the user
  patch "/{id}" {
    input {
      id: id
      name: text?
      description: text?
      professor_name: text?
    }

    // Precondition: User must be authenticated
    precondition auth.id > 0

    // Find the subject and verify ownership
    let subject = subjects.get(id: input.id, filter: this.user_id == auth.id)

    // Update the subject record
    subject.update(
      name = input.name,
      description = input.description,
      professor_name = input.professor_name
    )
    
    return subject
  }

  // DELETE /subjects/{id} - Delete a specific subject owned by the user
  delete "/{id}" {
    input {
      id: id
    }

    // Precondition: User must be authenticated
    precondition auth.id > 0

    // Find the subject and verify ownership before deleting
    let subject = subjects.get(id: input.id, filter: this.user_id == auth.id)
    subject.delete()
    
    return "Subject deleted successfully"
  }
}