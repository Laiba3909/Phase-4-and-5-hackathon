
### `/specs/features/task-crud.md`
```markdown
# @specs/features/task-crud.md
# Task CRUD Operations

## User Stories
### US-05: Create Task
**As a** user
**I want to** create new tasks
**So that** I can track things I need to do

### US-06: View Tasks
**As a** user
**I want to** view all my tasks
**So that** I can see what needs to be done

### US-07: Update Task
**As a** user
**I want to** update task details
**So that** I can modify tasks as needed

### US-08: Delete Task
**As a** user
**I want to** delete tasks
**So that** I can remove completed or unnecessary tasks

### US-09: Complete Task
**As a** user
**I want to** mark tasks as complete
**So that** I can track progress

## Acceptance Criteria
### AC-05: Create Task
- [ ] User can create task with title
- [ ] Optional description and due date
- [ ] Task created with default "pending" status
- [ ] Created task appears in task list
- [ ] Returns 201 with task details

### AC-06: List Tasks
- [ ] User can view all their tasks
- [ ] Tasks can be filtered by status
- [ ] Tasks can be sorted by date/priority
- [ ] Pagination support (optional)
- [ ] Returns 200 with task array

### AC-07: Update Task
- [ ] User can update task title, description, due date
- [ ] Only task owner can update
- [ ] Returns 200 with updated task
- [ ] Invalid task ID returns 404

### AC-08: Delete Task
- [ ] User can delete their tasks
- [ ] Returns 204 on successful deletion
- [ ] Invalid task ID returns 404
- [ ] Deleted task removed from all views

### AC-09: Complete Task
- [ ] User can toggle task completion
- [ ] Task status changes between pending/completed
- [ ] Completed at timestamp recorded
- [ ] Returns 200 with updated task

## API Contracts
### GET /api/tasks
```json
Response (200):
{
  "tasks": [
    {
      "id": "uuid",
      "title": "Buy groceries",
      "description": "Milk, eggs, bread",
      "status": "pending",
      "due_date": "2024-12-31",
      "created_at": "2024-01-01T00:00:00Z",
      "updated_at": "2024-01-01T00:00:00Z",
      "completed_at": null
    }
  ],
  "total": 1,
  "page": 1,
  "per_page": 20
}


Request:
{
  "title": "Buy groceries",
  "description": "Milk, eggs, bread",
  "due_date": "2024-12-31"
}

Response (201):
{
  "id": "uuid",
  "title": "Buy groceries",
  "description": "Milk, eggs, bread",
  "status": "pending",
  "due_date": "2024-12-31",
  "created_at": "2024-01-01T00:00:00Z",
  "updated_at": "2024-01-01T00:00:00Z",
  "completed_at": null
}

Request:
{
  "title": "Updated title",
  "description": "Updated description",
  "due_date": "2024-12-31",
  "status": "completed"
}

Response (200):
{
  "id": "uuid",
  "title": "Updated title",
  "description": "Updated description",
  "status": "completed",
  "due_date": "2024-12-31",
  "created_at": "2024-01-01T00:00:00Z",
  "updated_at": "2024-01-01T00:00:00Z",
  "completed_at": "2024-01-01T01:00:00Z"
}

Request:
{
  "status": "completed"
}

Response (200):
{
  "id": "uuid",
  "title": "Buy groceries",
  "description": "Milk, eggs, bread",
  "status": "completed",
  "due_date": "2024-12-31",
  "created_at": "2024-01-01T00:00:00Z",
  "updated_at": "2024-01-01T01:00:00Z",
  "completed_at": "2024-01-01T01:00:00Z"
}

Response: 204 No Content