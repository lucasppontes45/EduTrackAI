# System Context
## Overview
This project is an academic management backend built using XanoScript and Spec-Driven Development.
## Purpose
Allow users to manage academic subjects and related data.
## Core Entities
- Users (native Xano authentication)
- Subjects (academic disciplines owned by users):
  - `id`: integer, primary key
  - `created_at`: timestamp
  - `name`: text, not null
  - `description`: text
  - `professor_name`: text  
  - `user_id`: integer, foreign key to `users` table
- Notes (anotações de uma disciplina):
  - `id`: integer, primary key
  - `created_at`: timestamp
  - `content`: text, not null
  - `subject_id`: integer, foreign key to `subjects` table
- Assignments (trabalhos ou tarefas de uma disciplina):
  - `id`: integer, primary key
  - `created_at`: timestamp
  - `name`: text, not null
  - `description`: text
  - `due_date`: timestamp
  - `status`: text, not null (e.g., 'Pendente', 'Em Andamento', 'Concluído')
  - `subject_id`: integer, foreign key to `subjects` table
## Relationships
- Each subject belongs to one user.
- Each note belongs to one subject.
- Each assignment belongs to one subject.
- A subject can have many notes.
- A subject can have many assignments.
## API Endpoints
### Subjects
- `GET /subjects`: Lists all subjects for the authenticated user.
- `GET /subjects/{subject_id}`: Retrieves a specific subject owned by the authenticated user.
- `POST /subjects`: Creates a new subject for the authenticated user.
- `PUT /subjects/{subject_id}`: Updates a specific subject owned by the authenticated user.
- `DELETE /subjects/{subject_id}`: Deletes a specific subject owned by the authenticated user.
### Notes

- `GET /subjects/{subject_id}/notes`: Lists all notes for a specific subject owned by the authenticated user.
- `POST /subjects/{subject_id}/notes`: Adds a new note to a specific subject owned by the authenticated user.
- `GET /subjects/{subject_id}/notes/{note_id}`: Retrieves a specific note owned by the authenticated user.
- `PUT /subjects/{subject_id}/notes/{note_id}`: Updates a specific note owned by the authenticated user.
- `DELETE /subjects/{subject_id}/notes/{note_id}`: Deletes a specific note owned by the authenticated user.
### Assignments
- `GET /subjects/{subject_id}/assignments`: Lists all assignments for a specific subject. Can be filtered by `status` (e.g., `?status=Pendente`).
- `POST /subjects/{subject_id}/assignments`: Adds a new assignment to a specific subject.
- `GET /subjects/{subject_id}/assignments/summary`: Retrieves a summary of assignments by status for a specific subject.
- `GET /subjects/{subject_id}/assignments/{assignment_id}`: Retrieves a specific assignment.
- `PUT /subjects/{subject_id}/assignments/{assignment_id}`: Updates a specific assignment.
- `DELETE /subjects/{subject_id}/assignments/{assignment_id}`: Deletes a specific assignment.
## Expected EvolutionS
The system will later include automation tasks and integrations.