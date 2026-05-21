// META
// group      subjects
// name       listSubjects
// method     GET
// endpoint   /subjects

// FUNCTION STACK
response = db.subjects.select({user_id: auth.id}).get()