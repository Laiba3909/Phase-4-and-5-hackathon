### `/specs/api/rest-endpoints.md`
```markdown
# @specs/api/rest-endpoints.md
# REST API Endpoints Specification

## Base URL
`https://api.todoapp.com/v1` (or localhost:8000 for development)

## Authentication
All endpoints except `/auth/*` require JWT token in Authorization header:



## Endpoints

### Authentication
#### POST /api/auth/register
Register a new user

#### POST /api/auth/login
Login existing user

#### GET /api/auth/me
Get current user info

#### POST /api/auth/logout
Invalidate token (optional)

### Tasks
#### GET /api/tasks
List all tasks for current user
Query params: `status`, `page`, `per_page`

#### POST /api/tasks
Create new task

#### GET /api/tasks/{task_id}
Get specific task

#### PUT /api/tasks/{task_id}
Update entire task

#### PATCH /api/tasks/{task_id}
Partial task update

#### DELETE /api/tasks/{task_id}
Delete task

### Chat
#### POST /api/{user_id}/chat
Send chat message to AI agent

## Response Format
```json
{
  "data": {}, // or [] for lists
  "meta": {
    "timestamp": "2024-01-01T00:00:00Z",
    "version": "1.0"
  },
  "error": null // or error object if failed
}
{
  "error": {
    "code": "VALIDATION_ERROR",
    "message": "Invalid input data",
    "details": {
      "field": "title",
      "issue": "Required field missing"
    }
  }
}
{
  "error": {
    "code": "UNAUTHORIZED",
    "message": "Invalid or expired token"
  }
}
{
  "error": {
    "code": "NOT_FOUND",
    "message": "Resource not found"
  }
}
{
  "error": {
    "code": "INTERNAL_ERROR",
    "message": "An unexpected error occurred"
  }
}