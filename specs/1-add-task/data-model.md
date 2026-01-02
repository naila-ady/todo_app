# Data Model: Add Task Feature

## Task Entity

**Definition**: Represents a single todo item that can be added to the application

**Attributes**:
- `id`: Unique identifier for the task (integer, auto-generated)
- `description`: Text description of the task (string, required, non-empty)
- `priority`: Priority level of the task (string, optional, values: "high", "medium", "low", default: "medium")
- `completed`: Completion status of the task (boolean, default: False)
- `created_at`: Timestamp when the task was created (datetime, auto-generated)

**Validation Rules**:
- Description must not be empty or contain only whitespace
- Priority must be one of the allowed values if provided
- ID must be unique within the application session

**State Transitions**:
- New task: `completed = False`
- Task completion: `completed = True`
- Task reactivation: `completed = False`

## TaskList Entity

**Definition**: Collection of Task entities stored in memory during application runtime

**Attributes**:
- `tasks`: List of Task objects (list, initially empty)
- `next_id`: Counter for generating unique IDs (integer, starts at 1)

**Operations**:
- Add task: Validates and adds a new Task to the list
- Remove task: Removes a Task by ID
- Update task: Modifies Task properties
- List all tasks: Returns all tasks in the collection
- Find task by ID: Returns a specific Task by its ID
- Filter by completion status: Returns tasks based on completion status
- Filter by priority: Returns tasks based on priority level

**Constraints**:
- All tasks must have unique IDs within the session
- Task descriptions must be validated before addition
- Memory usage should be monitored for large numbers of tasks