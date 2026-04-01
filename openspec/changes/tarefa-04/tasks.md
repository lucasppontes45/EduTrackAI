# Tasks for Tarefa-04

## Database Schema
- [x] Create the `subjects` table with fields: `id`, `created_at`, `name`, `description`, `professor_name`, `user_id`.
- [x] Create the `notes` table with fields: `id`, `created_at`, `content`, `subject_id`.
- [x] Create the `assignments` table with fields: `id`, `created_at`, `name`, `description`, `due_date`, `status`, `subject_id`.

## API Endpoints for Subjects
- [x] Implement `POST /subjects` to create a new subject for the authenticated user.
- [x] Implement `GET /subjects` to list all subjects for the authenticated user.
- [x] Implement `GET /subjects/{subject_id}` to retrieve a specific subject.
- [x] Implement `PUT /subjects/{subject_id}` to update a subject.
- [x] Implement `DELETE /subjects/{subject_id}` to delete a subject.

## API Endpoints for Notes
- [x] Implement `POST /subjects/{subject_id}/notes` to create a new note for a subject.
- [x] Implement `GET /subjects/{subject_id}/notes` to list all notes for a subject.
- [x] Implement `GET /subjects/{subject_id}/notes/{note_id}` to retrieve a specific note.
- [x] Implement `PUT /subjects/{subject_id}/notes/{note_id}` to update a note.
- [x] Implement `DELETE /subjects/{subject_id}/notes/{note_id}` to delete a note.

## API Endpoints for Assignments
- [x] Implement `POST /subjects/{subject_id}/assignments` to create a new assignment, setting a default status of 'Pendente'.
- [x] Implement `GET /subjects/{subject_id}/assignments` to list assignments, including filtering by `status`.
- [x] Implement `GET /subjects/{subject_id}/assignments/{assignment_id}` to retrieve a specific assignment.
- [x] Implement `PUT /subjects/{subject_id}/assignments/{assignment_id}` to update an assignment.
- [x] Implement `DELETE /subjects/{subject_id}/assignments/{assignment_id}` to delete an assignment.

## Summary Endpoints
- [x] Implement `GET /subjects/{subject_id}/assignments/summary` to return a count of assignments grouped by status.

## Security and Authorization
- [x] Ensure all endpoints properly restrict access to the data's owner (the authenticated user).