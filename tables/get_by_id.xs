// META
// group      subjects
// name       getSubjectById
// method     GET
// endpoint   /subjects/{subject_id}

// INPUTS
db.subjects.id subject_id

// FUNCTION STACK
response = db.subjects.select({id: subject_id, user_id: auth.id}).first()
precondition response "Subject not found or does not belong to the user."