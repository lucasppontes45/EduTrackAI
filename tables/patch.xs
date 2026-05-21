// META
// group      subjects
// name       updateSubject
// method     PATCH
// endpoint   /subjects/{subject_id}

// INPUTS
db.subjects.id subject_id
text name?
text description?
text professor_name?

// PRECONDITIONS
precondition db.subjects.exists(subject_id, user_id=auth.id) "Subject not found or does not belong to the user."

// FUNCTION STACK
response = db.subjects.update(subject_id, {name, description, professor_name})