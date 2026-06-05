# ARCHIVED 2026-03-13: Task management CLI (view overdue, archive done, agent board). Functionality migrated to .claude/skills/todo-task-manager/ skill, which agents invoke directly via grep+edit on CSV. The skill covers: schema, add/complete/archive/postpone/list operations, dedup checks, and daily review. The --board view (agent task grouping by status) was unique to this script but unused — agents query tasks via grep filters instead.

"""
Task Manager - View and manage tasks.

Usage:
    python scripts/task_manager.py              # Show overdue + due soon + active
    python scripts/task_manager.py --board      # Show agent task board (category == 'agent')
    python scripts/task_manager.py --archive    # Move done tasks to archive
    python scripts/task_manager.py --archive --done-notes "Completion notes here"

CSV Schema:
    todo.csv:         id,created,due,status,assigned-to,agent-id,category,title,leverage,notes
    done/todo-done.csv: id,created,due,status,assigned-to,agent-id,category,title,leverage,notes,done-session,done-notes

Last modified: 2026-01-13
"""

import csv
import argparse
from pathlib import Path
from datetime import date, datetime
from typing import Optional

PROJECT_ROOT = Path(__file__).parent.parent
TODO_FILE = PROJECT_ROOT / "tasks" / "todo.csv"
ARCHIVE_FILE = PROJECT_ROOT / "tasks" / "done" / "todo-done.csv"

# Column definitions
TODO_COLUMNS = ["id", "created", "due", "status", "assigned-to", "agent-id", "category", "title", "leverage", "notes"]
ARCHIVE_COLUMNS = TODO_COLUMNS + ["done-session", "done-notes"]


def load_tasks() -> list[dict]:
    """Load active tasks from todo.csv."""
    if not TODO_FILE.exists():
        return []
    with open(TODO_FILE, "r", newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def load_archive() -> list[dict]:
    """Load archived tasks from done/todo-done.csv."""
    if not ARCHIVE_FILE.exists():
        return []
    with open(ARCHIVE_FILE, "r", newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def save_tasks(tasks: list[dict]) -> None:
    """Save tasks to todo.csv."""
    with open(TODO_FILE, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=TODO_COLUMNS)
        writer.writeheader()
        for task in tasks:
            # Only write columns that exist in TODO_COLUMNS
            row = {k: task.get(k, "") for k in TODO_COLUMNS}
            writer.writerow(row)


def save_archive(tasks: list[dict]) -> None:
    """Save tasks to done/todo-done.csv."""
    with open(ARCHIVE_FILE, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=ARCHIVE_COLUMNS)
        writer.writeheader()
        for task in tasks:
            # Only write columns that exist in ARCHIVE_COLUMNS
            row = {k: task.get(k, "") for k in ARCHIVE_COLUMNS}
            writer.writerow(row)


def days_until_due(task: dict) -> Optional[int]:
    """Calculate days until due date. Negative = overdue."""
    due = task.get("due", "")
    if not due:
        return None
    try:
        due_date = datetime.strptime(due, "%Y-%m-%d").date()
        return (due_date - date.today()).days
    except ValueError:
        return None


def format_task_line(task: dict) -> str:
    """Format a single task for display."""
    due_str = ""
    days = days_until_due(task)
    if days is not None:
        if days < 0:
            due_str = f" [OVERDUE {-days}d]"
        elif days == 0:
            due_str = " [TODAY]"
        elif days <= 7:
            due_str = f" [due in {days}d]"
    
    category_str = f" ({task['category']})" if task.get("category") else ""
    
    return f"[{task['id'][-3:]}] {task['title']}{category_str}{due_str}"


def show_board() -> None:
    """Show agent tasks (category == 'agent') for agent task board."""
    tasks = load_tasks()

    agent_tasks = [t for t in tasks if t.get("category") == "agent"]

    if not agent_tasks:
        print("No agent tasks on the board.")
        return

    # Group by status
    by_status = {}
    for task in agent_tasks:
        status = task.get("status", "unknown")
        if status not in by_status:
            by_status[status] = []
        by_status[status].append(task)

    print("=== AGENT TASK BOARD ===\n")

    # Show in priority order: active > ready > backlog > idea
    status_order = ["active", "ready", "backlog", "idea"]
    for status in status_order:
        if status in by_status:
            print(f"[{status.upper()}]")
            for task in by_status[status]:
                agent_str = f" @{task['agent_id']}" if task.get("agent_id") else ""
                print(f"  {format_task_line(task)}{agent_str}")
            print()

    # Show any other statuses
    for status, status_tasks in by_status.items():
        if status not in status_order:
            print(f"[{status.upper()}]")
            for task in status_tasks:
                agent_str = f" @{task['agent_id']}" if task.get("agent_id") else ""
                print(f"  {format_task_line(task)}{agent_str}")
            print()

    print(f"---\nTotal: {len(agent_tasks)} agent task(s)")


def show_focused_view() -> None:
    """Show OVERDUE + DUE SOON + ACTIVE tasks only."""
    tasks = load_tasks()
    
    overdue, due_soon, active = [], [], []
    
    for task in tasks:
        days = days_until_due(task)
        if days is not None and days < 0:
            overdue.append(task)
        elif days is not None and days <= 14:
            due_soon.append(task)
        elif task.get("status") == "active":
            active.append(task)
    
    overdue.sort(key=lambda t: t.get("due", "9999"))
    due_soon.sort(key=lambda t: t.get("due", "9999"))
    
    total_ready = len([t for t in tasks if t.get("status") == "ready"])
    total_backlog = len([t for t in tasks if t.get("status") in ("backlog", "idea")])
    
    if overdue:
        print("[!] OVERDUE:")
        for task in overdue:
            print(f"  {format_task_line(task)}")
        print()

    if due_soon:
        print("[*] DUE SOON:")
        for task in due_soon:
            print(f"  {format_task_line(task)}")
        print()

    if active:
        print("[>] ACTIVE:")
        for task in active:
            print(f"  {format_task_line(task)}")
        print()
    
    if not overdue and not due_soon and not active:
        print("Nothing urgent.")
    else:
        print(f"---\n{total_ready} ready, {total_backlog} in backlog.")


def archive_done_tasks(done_notes: str = "") -> list[dict]:
    """Move all done tasks from todo.csv to done/todo-done.csv.
    
    Args:
        done_notes: Optional completion notes to add to all archived tasks.
                   If empty, each task keeps only its original notes.
    
    Returns:
        List of archived tasks.
    """
    tasks = load_tasks()
    archive = load_archive()
    
    done_tasks = [t for t in tasks if t.get("status") == "done"]
    remaining_tasks = [t for t in tasks if t.get("status") != "done"]
    
    if not done_tasks:
        print("No done tasks to archive.")
        return []
    
    today = date.today().isoformat()
    
    for task in done_tasks:
        # Convert to archive format
        archived = {k: task.get(k, "") for k in TODO_COLUMNS}
        archived["done-session"] = today
        archived["done-notes"] = done_notes
        archive.append(archived)
    
    # Save both files
    save_tasks(remaining_tasks)
    save_archive(archive)
    
    # Report
    print(f"Archived {len(done_tasks)} task(s):")
    for task in done_tasks:
        print(f"  [{task['id'][-3:]}] {task['title']}")
    
    return done_tasks


def migrate_archive_format() -> None:
    """One-time migration: convert old archive format to new format.
    
    Old: id,title,status,priority,category,project,created,done_session,notes
    New: id,created,due,status,assigned-to,agent-id,category,title,leverage,notes,done-session,done-notes
    """
    if not ARCHIVE_FILE.exists():
        print("No archive file to migrate.")
        return
    
    # Read with old format (unknown columns)
    with open(ARCHIVE_FILE, "r", newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        old_tasks = list(reader)
    
    if not old_tasks:
        print("Archive is empty.")
        return
    
    # Check if already migrated (has done_notes column)
    if "done_notes" in old_tasks[0]:
        print("Archive already in new format.")
        return
    
    migrated = []
    for task in old_tasks:
        new_task = {
            "id": task.get("id", ""),
            "title": task.get("title", ""),
            "status": task.get("status", "done"),
            "category": task.get("category", "") or task.get("project", ""),
            "created": task.get("created", ""),
            "due": "",  # Old archive didn't have due dates
            "leverage": "",  # Map priority to leverage description if needed
            "notes": task.get("notes", ""),
            "done-session": task.get("done_session", ""),
            "done-notes": "",  # New field, empty for migrated tasks
        }
        migrated.append(new_task)
    
    save_archive(migrated)
    print(f"Migrated {len(migrated)} archived tasks to new format.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Task Manager")
    parser.add_argument("--archive", "-a", action="store_true",
                        help="Move done tasks to archive")
    parser.add_argument("--done-notes", "-n", type=str, default="",
                        help="Completion notes for archived tasks")
    parser.add_argument("--migrate", action="store_true",
                        help="One-time migration of archive format")
    parser.add_argument("--board", "-b", action="store_true",
                        help="Show agent task board (category == 'agent')")
    args = parser.parse_args()

    if args.migrate:
        migrate_archive_format()
    elif args.archive:
        archive_done_tasks(args.done_notes)
    elif args.board:
        show_board()
    else:
        show_focused_view()
