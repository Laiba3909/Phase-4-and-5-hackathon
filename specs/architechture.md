# @specs/architecture.md
# System Architecture

## High-Level Architecture


## Component Architecture

### Frontend Components
- **App Router**: Next.js 16+ with server components
- **UI Layer**: React components with Tailwind CSS
- **State Management**: React hooks and context
- **API Client**: Axios/fecth with authentication headers

### Backend Components
- **API Layer**: FastAPI with dependency injection
- **Business Logic**: Agent-based architecture
- **Data Layer**: SQLModel ORM
- **AI Integration**: OpenAI integration with MCP tools

### Database Layer
- **Primary Database**: PostgreSQL 15+
- **ORM**: SQLModel with Pydantic validation
- **Migrations**: Alembic for schema management

### Authentication Layer
- **JWT Tokens**: Bearer token authentication
- **Session Management**: Stateless JWT validation
- **Password Hashing**: bcrypt for security

### AI/ML Layer
- **Main Agent**: Routes messages to subagents
- **Subagents**: Specialized agents for each operation
- **MCP Tools**: Exposed tools for task operations
- **Conversation Store**: Stateless chat history

## Data Flow
1. User request → JWT validation → Route handler
2. Task operations → Agent routing → MCP tools → Database
3. Chat requests → OpenAI → Intent detection → Agent execution
4. Response → Frontend update → User feedback

## Security Architecture
- JWT-based authentication
- HTTPS enforced
- Input validation and sanitization
- SQL injection prevention via ORM
- CORS configuration
- Rate limiting