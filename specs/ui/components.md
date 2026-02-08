
### `/specs/ui/components.md`
```markdown
# @specs/ui/components.md
# UI Components Specification

## Design System
### Colors
- Primary: #3B82F6 (Blue-500)
- Secondary: #10B981 (Emerald-500)
- Danger: #EF4444 (Red-500)
- Background: #F9FAFB (Gray-50)
- Surface: #FFFFFF (White)
- Text: #111827 (Gray-900)

### Typography
- Font Family: Inter, system-ui, sans-serif
- Headings: Font weight 600-700
- Body: Font weight 400
- Font sizes: Tailwind defaults

### Spacing
- Base unit: 4px (0.25rem)
- Consistent spacing scale
- Container max-width: 1280px

### Shadows
- sm: 0 1px 2px 0 rgb(0 0 0 / 0.05)
- md: 0 4px 6px -1px rgb(0 0 0 / 0.1)
- lg: 0 10px 15px -3px rgb(0 0 0 / 0.1)

## Components

### Layout Components
#### Header
- Logo/App name
- User avatar/dropdown
- Navigation menu
- Mobile hamburger menu

#### Main Layout
- Responsive grid
- Sidebar (optional)
- Content area
- Footer

### Task Components
#### TaskList
- Displays list of tasks
- Filter controls (status, date)
- Sort options
- Empty state
- Loading skeleton
- Pagination controls

#### TaskItem
- Task title and description
- Status indicator
- Due date badge
- Priority indicator
- Action buttons (edit, delete, complete)
- Expandable details

#### TaskForm
- Create/Edit task form
- Title input (required)
- Description textarea
- Due date picker
- Priority selector
- Status toggle
- Tags input
- Validation feedback
- Submit/cancel buttons

### Authentication Components
#### LoginForm
- Email input
- Password input
- Remember me checkbox
- Submit button
- Forgot password link
- Register link

#### RegisterForm
- Name input
- Email input
- Password input
- Confirm password
- Terms agreement
- Submit button
- Login link

### Chat Components
#### Chatbot
- Floating chat button
- Modal/overlay interface
- Message list
- Input area
- Send button
- Clear conversation
- Minimize/maximize

#### MessageBubble
- User/Assistant differentiation
- Timestamp
- Read status
- Typing indicator
- Error states

## Responsive Behavior
### Mobile (< 640px)
- Single column layout
- Hamburger menu
- Bottom navigation
- Full-screen modals
- Touch-friendly controls

### Tablet (640px - 1024px)
- Two column layout
- Sidebar collapse option
- Adjusted spacing
- Medium font sizes

### Desktop (> 1024px)
- Multi-column layouts
- Persistent sidebar
- Hover interactions
- Maximum content width

## Interaction Patterns
### Loading States
- Skeleton screens
- Spinner animations
- Progressive loading
- Optimistic updates

### Error States
- Inline validation
- Toast notifications
- Error boundaries
- Retry mechanisms

### Success States
- Confirmation messages
- Visual feedback
- Auto-dismiss alerts
- State updates

## Accessibility Requirements
- WCAG 2.1 AA compliance
- Keyboard navigation
- Screen reader support
- ARIA labels
- Color contrast ratios
- Focus management
- Reduced motion support