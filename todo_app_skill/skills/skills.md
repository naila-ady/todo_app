# Todo Application Skill

## Skill: Create Todo Application

### Description
This skill creates a command-line todo application with in-memory storage using Python standard library only. The application allows users to add, view, and manage tasks without any external dependencies or persistence.

### Purpose
Create a simple, secure todo application that operates entirely in memory with no access to environment variables or secret files.

### Technical Specifications
- Built using Python standard library only (no external dependencies)
- In-memory storage (no file persistence)
- Command-line interface only
- No access to .env or secret files
- Cross-platform compatibility (Windows, macOS, Linux)

### Implementation Requirements
1. **Core Components**:
   - Task model with ID, description, priority, and completion status
   - Task service for business logic operations
   - CLI command handler for user interaction
   - In-memory storage mechanism

2. **Features**:
   - Add new tasks with optional priority levels (high, medium, low)
   - List all tasks with their status and priority
   - Mark tasks as completed
   - Clear user feedback and error handling

3. **Security Constraints**:
   - No access to environment variables
   - No file system persistence
   - No network connectivity
   - No external API calls

### Usage Examples
```
# Add a new task
python -m src.todo_app.main add "Buy groceries"

# Add a task with priority
python -m src.todo_app.main add "Complete project" --priority high

# List all tasks
python -m src.todo_app.main list

# Complete a task
python -m src.todo_app.main complete 1
```

### Architecture
- **Models**: Task and TaskList entities in src/todo_app/models/
- **Services**: Business logic in src/todo_app/services/
- **CLI**: Command handling in src/todo_app/cli/
- **Main**: Application entry point in src/todo_app/main.py

### Validation Criteria
- Application runs without external dependencies
- All tasks are stored in memory only
- Proper validation of user inputs
- Clear error messages for invalid operations
- Compliance with security constraints (no secret access)