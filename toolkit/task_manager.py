"""
Task Manager - CSV-based task tracking for ehoy project.

Usage:
    python toolkit/task_manager.py list [--status STATUS] [--priority PRIORITY] [--category CATEGORY]
    python toolkit/task_manager.py add "Task title" --priority high --category tooling [--notes "..."]
    python toolkit/task_manager.py update ID --status done [--notes "..."]
    python toolkit/task_manager.py complete ID
    python toolkit/task_manager.py show ID
"""

import csv
import argparse
from pathlib import Path
from datetime import date
from typing import Optional

TASKS_FILE = Path(__file__).parent.parent / "tasks" / "tasks.csv"

VALID_STATUSES = ["active", "ready", "backlog", "blocked", "done", "idea"]
VALID_PRIORITIES = ["high", "medium", "low"]


def load_tasks() -> list[dict]:
    """Load all tasks from CSV."""
    if not TASKS_FILE.exists():
        return []
    with open(TASKS_FILE, "r", newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def save_tasks(tasks: list[dict]) -> None:
    """Save tasks back to CSV."""
    if not tasks:
        return
    fieldnames = tasks[0].keys()
    with open(TASKS_FILE, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(tasks)


def list_tasks(
    status: Optional[str] = None,
    priority: Optional[str] = None,
    category: Optional[str] = None,
) -> list[dict]:
    """Query tasks with optional filters."""
    tasks = load_tasks()
    if status:
        tasks = [t for t in tasks if t["status"] == status]
    if priority:
        tasks = [t for t in tasks if t["priority"] == priority]
    if category:
        tasks = [t for t in tasks if t["category"] == category]
    return tasks


def add_task(
    title: str,
    priority: str = "medium",
    category: str = "general",
    notes: str = "",
) -> dict:
    """Add a new task. Returns the created task."""
    tasks = load_tasks()
    new_id = max((int(t["id"]) for t in tasks), default=0) + 1
    today = date.today().isoformat()

    new_task = {
        "id": str(new_id),
        "title": title,
        "status": "ready",
        "priority": priority,
        "category": category,
        "created": today,
        "updated": "",
        "notes": notes,
    }
    tasks.append(new_task)
    save_tasks(tasks)
    return new_task


def update_task(task_id: int, **fields) -> Optional[dict]:
    """Update a task by ID. Returns updated task or None if not found."""
    tasks = load_tasks()
    for task in tasks:
        if int(task["id"]) == task_id:
            for key, value in fields.items():
                if key in task and value is not None:
                    task[key] = value
            task["updated"] = date.today().isoformat()
            save_tasks(tasks)
            return task
    return None


def complete_task(task_id: int) -> Optional[dict]:
    """Mark a task as done with timestamp."""
    return update_task(task_id, status="done")


def get_task(task_id: int) -> Optional[dict]:
    """Get a single task by ID."""
    tasks = load_tasks()
    for task in tasks:
        if int(task["id"]) == task_id:
            return task
    return None


def format_task(task: dict, verbose: bool = False) -> str:
    """Format a task for display."""
    status_icons = {
        "active": "[>]",
        "ready": "[ ]",
        "backlog": "[-]",
        "blocked": "[!]",
        "done": "[x]",
        "idea": "[?]",
    }
    icon = status_icons.get(task["status"], "[ ]")
    line = f"{icon} #{task['id']} [{task['priority'][0].upper()}] {task['title']}"
    if verbose and task.get("notes"):
        line += f"\n    Notes: {task['notes']}"
    return line


def print_tasks(tasks: list[dict], verbose: bool = False) -> None:
    """Print tasks grouped by status."""
    if not tasks:
        print("No tasks found.")
        return

    # Group by status
    by_status = {}
    for task in tasks:
        status = task["status"]
        if status not in by_status:
            by_status[status] = []
        by_status[status].append(task)

    # Print in order
    order = ["active", "ready", "backlog", "blocked", "idea", "done"]
    for status in order:
        if status in by_status:
            print(f"\n## {status.upper()}")
            for task in by_status[status]:
                print(format_task(task, verbose))


def main():
    parser = argparse.ArgumentParser(description="Task manager for ehoy project")
    subparsers = parser.add_subparsers(dest="command", required=True)

    # List command
    list_parser = subparsers.add_parser("list", help="List tasks")
    list_parser.add_argument("--status", "-s", choices=VALID_STATUSES)
    list_parser.add_argument("--priority", "-p", choices=VALID_PRIORITIES)
    list_parser.add_argument("--category", "-c")
    list_parser.add_argument("--verbose", "-v", action="store_true")

    # Add command
    add_parser = subparsers.add_parser("add", help="Add a task")
    add_parser.add_argument("title", help="Task title")
    add_parser.add_argument("--priority", "-p", choices=VALID_PRIORITIES, default="medium")
    add_parser.add_argument("--category", "-c", default="general")
    add_parser.add_argument("--notes", "-n", default="")

    # Update command
    update_parser = subparsers.add_parser("update", help="Update a task")
    update_parser.add_argument("id", type=int, help="Task ID")
    update_parser.add_argument("--status", "-s", choices=VALID_STATUSES)
    update_parser.add_argument("--priority", "-p", choices=VALID_PRIORITIES)
    update_parser.add_argument("--category", "-c")
    update_parser.add_argument("--notes", "-n")
    update_parser.add_argument("--title", "-t")

    # Complete command
    complete_parser = subparsers.add_parser("complete", help="Mark task done")
    complete_parser.add_argument("id", type=int, help="Task ID")

    # Show command
    show_parser = subparsers.add_parser("show", help="Show task details")
    show_parser.add_argument("id", type=int, help="Task ID")

    args = parser.parse_args()

    if args.command == "list":
        tasks = list_tasks(args.status, args.priority, args.category)
        print_tasks(tasks, args.verbose)

    elif args.command == "add":
        task = add_task(args.title, args.priority, args.category, args.notes)
        print(f"Created: {format_task(task)}")

    elif args.command == "update":
        fields = {}
        if args.status:
            fields["status"] = args.status
        if args.priority:
            fields["priority"] = args.priority
        if args.category:
            fields["category"] = args.category
        if args.notes:
            fields["notes"] = args.notes
        if args.title:
            fields["title"] = args.title

        task = update_task(args.id, **fields)
        if task:
            print(f"Updated: {format_task(task)}")
        else:
            print(f"Task #{args.id} not found")

    elif args.command == "complete":
        task = complete_task(args.id)
        if task:
            print(f"Completed: {format_task(task)}")
        else:
            print(f"Task #{args.id} not found")

    elif args.command == "show":
        task = get_task(args.id)
        if task:
            print(f"ID:       {task['id']}")
            print(f"Title:    {task['title']}")
            print(f"Status:   {task['status']}")
            print(f"Priority: {task['priority']}")
            print(f"Category: {task['category']}")
            print(f"Created:  {task['created']}")
            print(f"Updated:  {task['updated'] or '-'}")
            print(f"Notes:    {task['notes'] or '-'}")
        else:
            print(f"Task #{args.id} not found")


if __name__ == "__main__":
    main()
