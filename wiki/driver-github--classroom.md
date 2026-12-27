# Driver `github`: classroom

[All groups](driver-github.md)

## Capabilities

### `classroom_get_an_assignment(assignment_id: int) -> Any`

Closed - Get an assignment. Deprecated.

`GET /assignments/{assignment_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `classroom_list_accepted_assignments_for_an_assignment(assignment_id: int) -> Any`

Closed - List accepted assignments for an assignment. Deprecated.

`GET /assignments/{assignment_id}/accepted_assignments`

- Flags: read-only
- A step that uses it is safe: yes

### `classroom_get_assignment_grades(assignment_id: int) -> Any`

Closed - Get assignment grades. Deprecated.

`GET /assignments/{assignment_id}/grades`

- Flags: read-only
- A step that uses it is safe: yes

### `classroom_list_classrooms() -> Any`

Closed - List classrooms. Deprecated.

`GET /classrooms`

- Flags: read-only
- A step that uses it is safe: yes

### `classroom_get_a_classroom(classroom_id: int) -> Any`

Closed - Get a classroom. Deprecated.

`GET /classrooms/{classroom_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `classroom_list_assignments_for_a_classroom(classroom_id: int) -> Any`

Closed - List assignments for a classroom. Deprecated.

`GET /classrooms/{classroom_id}/assignments`

- Flags: read-only
- A step that uses it is safe: yes
