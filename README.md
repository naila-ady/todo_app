# Todo Application

A simple command-line todo application with in-memory storage built using Python standard library only.

## Features

- Add new tasks with optional priority levels (high, medium, low)
- List all tasks with their status and priority
- Mark tasks as completed
- Clear user feedback and error handling

## Technical Specifications

- Built using Python standard library only (no external dependencies)
- In-memory storage (no file persistence)
- Command-line interface only
- No access to .env or secret files
- Cross-platform compatibility (Windows, macOS, Linux)

## Usage

### Add a new task
```bash
python -m src.todo_app.main add "Buy groceries"
```

### Add a task with priority
```bash
python -m src.todo_app.main add "Complete project" --priority high
```

### List all tasks
```bash
python -m src.todo_app.main list
```

### Complete a task
```bash
python -m src.todo_app.main complete 1
```

## Security Notes

This application follows strict security guidelines:
- No access to .env files or secret files
- No external API calls
- All data remains local to the application
- No network access required

## Architecture

- **Models**: Task and TaskList entities in src/todo_app/models/
- **Services**: Business logic in src/todo_app/services/
- **CLI**: Command handling in src/todo_app/cli/
- **Main**: Application entry point in src/todo_app/main.py