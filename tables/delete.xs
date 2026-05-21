// META
// group      subjects
// name       deleteSubject
// method     DELETE
// endpoint   /subjects/{subject_id}

// INPUTS
db.subjects.id subject_id

// PRECONDITIONS
precondition db.subjects.exists(subject_id, user_id=auth.id) "Subject not found or does not belong to the user."

// FUNCTION STACK
db.subjects.delete(subject_id)