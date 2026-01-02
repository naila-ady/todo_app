# Quickstart: Todo Application

## Getting Started

The Todo Application is a command-line interface tool that allows you to manage your tasks. This application runs in memory only, meaning all tasks will be lost when the application exits.

## Running the Application

To run the todo application:

```bash
python -m src.todo_app.main
```

## Basic Usage

### Adding a Task

To add a new task:

```bash
python -m src.todo_app.main add "Buy groceries"
```

To add a task with priority:

```bash
python -m src.todo_app.main add "Complete project" --priority high
```

Supported priority levels: `low`, `medium`, `high` (default: `medium`)

### Listing Tasks

To view all tasks:

```bash
python -m src.todo_app.main list
```

### Completing a Task

To mark a task as completed:

```bash
python -m src.todo_app.main complete 1
```

Replace `1` with the ID of the task you want to complete.

### Help

To see all available commands:

```bash
python -m src.todo_app.main --help
```

## Example Workflow

1. Add a task: `python -m src.todo_app.main add "Write report"`
2. Add another task with priority: `python -m src.todo_app.main add "Fix bug" --priority high`
3. View all tasks: `python -m src.todo_app.main list`
4. Complete a task: `python -m src.todo_app.main complete 1`
5. View updated list: `python -m src.todo_app.main list`

## Important Notes

- All data is stored in memory only and will be lost when the application exits
- No external dependencies are required (uses Python standard library only)
- Tasks are identified by auto-generated numeric IDs
- The application validates all inputs before processing