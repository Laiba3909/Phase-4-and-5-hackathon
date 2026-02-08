# Frontend Development Guide

## Project Structure
- `app/`: Next.js 16 App Router pages and layouts
- `components/`: Reusable React components
- `lib/`: Utility functions and API client
- `types/`: TypeScript type definitions
- `public/`: Static assets

## Development Setup
1. Install Node.js 18+ and npm/yarn
2. Install dependencies: `npm install`
3. Create `.env.local` with environment variables
4. Run dev server: `npm run dev`
5. Open http://localhost:3000

## Environment Variables


## Key Features
- **App Router**: Next.js 16 with server components
- **TypeScript**: Full type safety
- **Tailwind CSS**: Utility-first styling
- **JWT Authentication**: Token-based auth
- **AI Chatbot**: OpenAI integration
- **Real-time Updates**: WebSocket support

## Component Architecture
- **Layout Components**: Header, Sidebar, Footer
- **Task Components**: TaskList, TaskItem, TaskForm
- **Auth Components**: LoginForm, RegisterForm
- **Chat Components**: Chatbot, MessageList, InputField
- **UI Components**: Button, Modal, Toast, Loading

## State Management
- React hooks (useState, useEffect, useContext)
- Custom hooks for API calls
- Context API for global state
- URL state for filters

## API Integration
- Axios for HTTP requests
- Automatic JWT token injection
- Request/response interceptors
- Error handling middleware

## Styling
- Tailwind CSS with custom configuration
- Responsive design utilities
- Dark mode support
- Custom animations

## Testing
- Jest for unit testing
- React Testing Library
- Cypress for E2E testing
- Storybook for component development

## Code Quality
- ESLint configuration
- Prettier for formatting
- TypeScript strict mode
- Husky for git hooks