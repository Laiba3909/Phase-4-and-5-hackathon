# @specs/features/authentication.md
# Authentication Feature

## User Stories
### US-01: User Registration
**As a** new user
**I want to** create an account
**So that** I can manage my personal tasks

### US-02: User Login
**As a** registered user
**I want to** log into my account
**So that** I can access my tasks

### US-03: Session Management
**As a** logged-in user
**I want to** maintain my session
**So that** I don't need to log in repeatedly

### US-04: Protected Access
**As a** user
**I want** my tasks to be private
**So that** only I can access them

## Acceptance Criteria
### AC-01: Registration
- [ ] User can register with email and password
- [ ] Email must be valid and unique
- [ ] Password must meet security requirements (min 8 chars)
- [ ] Registration returns JWT token
- [ ] New user gets empty task list

### AC-02: Login
- [ ] User can login with email/password
- [ ] Invalid credentials return appropriate error
- [ ] Successful login returns JWT token
- [ ] Token expiration set to 24 hours

### AC-03: Session
- [ ] JWT token stored securely in client
- [ ] Token automatically included in API requests
- [ ] Session persists across page refreshes
- [ ] Token refresh mechanism available

### AC-04: Protection
- [ ] All task endpoints require valid JWT
- [ ] Users can only access their own tasks
- [ ] Unauthorized requests return 401
- [ ] Token validation on every request

## API Contracts
### POST /api/auth/register
```json
Request:
{
  "email": "user@example.com",
  "password": "SecurePass123",
  "name": "John Doe"
}

Response (201):
{
  "access_token": "jwt.token.here",
  "token_type": "bearer",
  "user": {
    "id": "uuid",
    "email": "user@example.com",
    "name": "John Doe"
  }
}

Request:
{
  "email": "user@example.com",
  "password": "SecurePass123"
}

Response (200):
{
  "access_token": "jwt.token.here",
  "token_type": "bearer",
  "user": {
    "id": "uuid",
    "email": "user@example.com",
    "name": "John Doe"
  }
}


Response (200):
{
  "id": "uuid",
  "email": "user@example.com",
  "name": "John Doe",
  "created_at": "2024-01-01T00:00:00Z"
}