"""
Interactive Todo Application
A command-line todo app with file-based storage and interactive menu
"""

import argparse
import sys
import json
import os
from datetime import datetime
from typing import Optional, List


class Task:
    """Represents a single todo item."""

    def __init__(self, task_id: int, description: str, priority: str = "medium", completed: bool = False):
        """Initialize a new Task."""
        if not description or not description.strip():
            raise ValueError("Task description cannot be empty")

        if priority not in ["high", "medium", "low"]:
            raise ValueError(f"Priority must be one of: high, medium, low. Got: {priority}")

        self.id = task_id
        self.description = description.strip()
        self.priority = priority
        self.completed = completed
        self.created_at = datetime.now().isoformat()

    def to_dict(self):
        """Convert task to dictionary for JSON serialization."""
        return {
            'id': self.id,
            'description': self.description,
            'priority': self.priority,
            'completed': self.completed,
            'created_at': self.created_at
        }

    @classmethod
    def from_dict(cls, data):
        """Create task from dictionary."""
        task = cls.__new__(cls)
        task.id = data['id']
        task.description = data['description']
        task.priority = data['priority']
        task.completed = data['completed']
        task.created_at = data['created_at']
        return task

    def __str__(self) -> str:
        """String representation of the task."""
        status = "X" if self.completed else "O"
        return f"[{status}] {self.id}: {self.description} (Priority: {self.priority})"


class TaskList:
    """Collection of Task objects stored in a file."""

    def __init__(self, filename="tasks.json"):
        """Initialize the task list and load from file."""
        self.filename = filename
        self.tasks = []
        self.next_id = 1
        self.load_tasks()

    def load_tasks(self):
        """Load tasks from the file."""
        if os.path.exists(self.filename):
            try:
                with open(self.filename, 'r') as f:
                    data = json.load(f)
                    self.tasks = [Task.from_dict(task_data) for task_data in data.get('tasks', [])]
                    self.next_id = data.get('next_id', 1)
            except (json.JSONDecodeError, KeyError):
                self.tasks = []
                self.next_id = 1
        else:
            self.tasks = []
            self.next_id = 1

    def save_tasks(self):
        """Save tasks to the file."""
        data = {
            'tasks': [task.to_dict() for task in self.tasks],
            'next_id': self.next_id
        }
        with open(self.filename, 'w') as f:
            json.dump(data, f)

    def add_task(self, description: str, priority: str = "medium") -> Task:
        """Add a new task to the list."""
        task = Task(self.next_id, description, priority)
        self.tasks.append(task)
        self.next_id += 1
        self.save_tasks()
        return task

    def list_tasks(self) -> list:
        """Get all tasks in the list."""
        return self.tasks

    def get_task_by_id(self, task_id: int) -> Optional[Task]:
        """Find a task by its ID."""
        for task in self.tasks:
            if task.id == task_id:
                return task
        return None

    def complete_task(self, task_id: int) -> bool:
        """Mark a task as completed."""
        task = self.get_task_by_id(task_id)
        if task:
            task.completed = True
            self.save_tasks()
            return True
        return False

    def delete_task(self, task_id: int) -> bool:
        """Delete a task by its ID."""
        task = self.get_task_by_id(task_id)
        if task:
            self.tasks.remove(task)
            self.save_tasks()
            return True
        return False


class InteractiveTodoApp:
    """Interactive todo application with menu interface."""

    def __init__(self):
        """Initialize the interactive todo application."""
        self.task_list = TaskList()

    def display_menu(self):
        """Display the main menu."""
        print("\n" + "="*50)
        print("           TODO APPLICATION")
        print("="*50)
        print("1. Add Task")
        print("2. List Tasks")
        print("3. Complete Task")
        print("4. Delete Task")
        print("5. Exit")
        print("="*50)

    def display_tasks(self):
        """Display all tasks."""
        tasks = self.task_list.list_tasks()
        if not tasks:
            print("\nNo tasks found.")
        else:
            print("\nCurrent Tasks:")
            print("-" * 50)
            for task in tasks:
                print(task)
            print("-" * 50)

    def add_task_interactive(self):
        """Interactive task addition."""
        print("\n--- ADD TASK ---")
        description = input("Enter task description: ").strip()
        if not description:
            print("Task description cannot be empty!")
            return

        print("Select priority:")
        print("1. High")
        print("2. Medium (default)")
        print("3. Low")

        priority_choice = input("Enter choice (1-3, default 2): ").strip()
        priority_map = {"1": "high", "2": "medium", "3": "low"}
        priority = priority_map.get(priority_choice, "medium")

        try:
            task = self.task_list.add_task(description, priority)
            print(f"Task added successfully! ID: {task.id}, Description: {task.description}")
        except ValueError as e:
            print(f"Error adding task: {str(e)}")

    def complete_task_interactive(self):
        """Interactive task completion."""
        print("\n--- COMPLETE TASK ---")
        self.display_tasks()

        if not self.task_list.list_tasks():
            return

        try:
            task_id = int(input("Enter task ID to mark as completed: "))
            success = self.task_list.complete_task(task_id)
            if success:
                print(f"Task {task_id} marked as completed!")
            else:
                print(f"Task {task_id} not found.")
        except ValueError:
            print("Please enter a valid task ID (number).")

    def delete_task_interactive(self):
        """Interactive task deletion."""
        print("\n--- DELETE TASK ---")
        self.display_tasks()

        if not self.task_list.list_tasks():
            return

        try:
            task_id = int(input("Enter task ID to delete: "))
            success = self.task_list.delete_task(task_id)
            if success:
                print(f"Task {task_id} deleted!")
            else:
                print(f"Task {task_id} not found.")
        except ValueError:
            print("Please enter a valid task ID (number).")

    def run(self):
        """Run the interactive application."""
        print("Welcome to the Todo Application!")

        while True:
            self.display_menu()

            choice = input("\nEnter your choice (1-5): ").strip()

            if choice == "1":
                self.add_task_interactive()
            elif choice == "2":
                self.display_tasks()
            elif choice == "3":
                self.complete_task_interactive()
            elif choice == "4":
                self.delete_task_interactive()
            elif choice == "5":
                print("Thank you for using the Todo Application. Goodbye!")
                break
            else:
                print("Invalid choice. Please enter a number between 1-5.")

            if choice in ["1", "3", "4"]:
                input("\nPress Enter to continue...")


def main():
    """Main function to run the interactive todo application."""
    parser = argparse.ArgumentParser(description="Interactive Todo Application")
    parser.add_argument('--interactive', action='store_true', help="Run in interactive mode")

    args = parser.parse_args()

    if args.interactive or len(sys.argv) == 1:  # Run interactive mode by default
        app = InteractiveTodoApp()
        app.run()
    else:
        # For backward compatibility with command-line interface
        parser.print_help()


if __name__ == "__main__":
    sys.exit(main())