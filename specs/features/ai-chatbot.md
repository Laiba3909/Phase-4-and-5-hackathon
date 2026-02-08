
### `/specs/features/ai-chatbot.md`
```markdown
# @specs/features/ai-chatbot.md
# AI Chatbot Feature

## User Stories
### US-10: Natural Language Task Management
**As a** user
**I want to** manage tasks using natural language
**So that** I can work more efficiently

### US-11: Task Creation via Chat
**As a** user
**I want to** create tasks by chatting
**So that** I can quickly add tasks

### US-12: Task Updates via Chat
**As a** user
**I want to** update tasks by chatting
**So that** I can modify tasks conversationally

### US-13: Task Query via Chat
**As a** user
**I want to** ask about my tasks
**So that** I can get status updates

## Acceptance Criteria
### AC-10: Chat Interface
- [ ] Chat interface accessible from main UI
- [ ] Real-time message display
- [ ] Message history within session
- [ ] Responsive design for mobile/desktop

### AC-11: Intent Recognition
- [ ] System detects task creation intent
- [ ] System detects task update intent
- [ ] System detects task query intent
- [ ] System detects task deletion intent
- [ ] Fallback to general conversation

### AC-12: Agent Routing
- [ ] Main agent routes to correct subagent
- [ ] Each subagent handles specific operations
- [ ] Agents use MCP tools for database operations
- [ ] Responses returned in natural language

### AC-13: Conversation Storage
- [ ] Chat history stored per session
- [ ] Conversations associated with user
- [ ] Stateless design for scalability
- [ ] Optional persistent chat history

## API Contracts
### POST /api/{user_id}/chat
```json
Request:
{
  "message": "Add a task to buy milk tomorrow",
  "session_id": "session-uuid-optional"
}

Response (200):
{
  "response": "I've added a task 'Buy milk' due tomorrow.",
  "session_id": "session-uuid",
  "metadata": {
    "operation": "task_created",
    "task_id": "task-uuid"
  }
}