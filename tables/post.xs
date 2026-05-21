// META
// group      subjects
// name       createSubject
// method     POST
// endpoint   /subjects

// INPUTS
text name
text description?
text professor_name?

// FUNCTION STACK
response = db.subjects.insert({name, description, professor_name, user_id: auth.id})