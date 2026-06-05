"""
GroupChat Manager - Unified coordination log for multi-agent workflows.

Usage:
    python toolkit/groupchat_manager.py send --chat main --agent CC-235 --task 235 --content "Message here"
    python toolkit/groupchat_manager.py get                           # Show recent messages
    python toolkit/groupchat_manager.py get --chat thread-235         # Show task thread
    python toolkit/groupchat_manager.py get --agent CC-235            # Filter by agent
    python toolkit/groupchat_manager.py get --task 235                # Filter by task ID
    python toolkit/groupchat_manager.py get --limit 10                # Limit results
    python toolkit/groupchat_manager.py export-threads                # Export threads to threads/ folder
    python toolkit/groupchat_manager.py mentions                      # Show messages with @mentions

CSV Schema:
    messages.csv: msg_id,timestamp,chat_id,agent_id,task_ids,content

Message ID format: {YYYYMMDD-HHMMSS}-{agent-short}
Chat ID: main, thread-{task_id}, or ad-hoc (not recommended)

Last modified: 2026-01-13
"""

import csv
import re
import argparse
from datetime import datetime
from pathlib import Path
from typing import Optional

PROJECT_ROOT = Path(__file__).parent.parent
GC_DIR = PROJECT_ROOT / ".claude" / "scratchpad" / "groupchat"
MESSAGES_FILE = GC_DIR / "messages.csv"
THREADS_DIR = GC_DIR / "threads"

# Column definitions
MESSAGE_COLUMNS = ["msg_id", "timestamp", "chat_id", "agent_id", "task_ids", "content"]

# @mention pattern: @agent-id, @everyone, @admin
MENTION_PATTERN = re.compile(r"@([\w-]+)")


def ensure_messages_file() -> None:
    """Create messages.csv with headers if it doesn't exist."""
    GC_DIR.mkdir(parents=True, exist_ok=True)
    if not MESSAGES_FILE.exists():
        with open(MESSAGES_FILE, "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=MESSAGE_COLUMNS)
            writer.writeheader()


def load_messages() -> list[dict]:
    """Load all messages from messages.csv."""
    ensure_messages_file()
    with open(MESSAGES_FILE, "r", newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def save_messages(messages: list[dict]) -> None:
    """Save messages to messages.csv."""
    ensure_messages_file()
    with open(MESSAGES_FILE, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=MESSAGE_COLUMNS)
        writer.writeheader()
        for msg in messages:
            row = {k: msg.get(k, "") for k in MESSAGE_COLUMNS}
            writer.writerow(row)


def generate_msg_id(agent_id: str) -> str:
    """Generate unique message ID: {YYYYMMDD-HHMMSS}-{agent-short}."""
    timestamp = datetime.now().strftime("%Y%m%d-%H%M%S")
    # Use first 8 chars of agent_id or pad if shorter
    agent_short = agent_id[:8] if len(agent_id) >= 8 else agent_id
    return f"{timestamp}-{agent_short}"


def send_message(
    chat_id: str,
    agent_id: str,
    content: str,
    task_ids: Optional[list[str]] = None
) -> dict:
    """
    Send a message to the groupchat.

    Args:
        chat_id: Target chat (main, thread-{task_id}, or ad-hoc)
        agent_id: Sender's agent ID
        content: Message content
        task_ids: List of related task IDs (optional)

    Returns:
        The created message dict
    """
    messages = load_messages()

    msg = {
        "msg_id": generate_msg_id(agent_id),
        "timestamp": datetime.now().isoformat(),
        "chat_id": chat_id,
        "agent_id": agent_id,
        "task_ids": ",".join(task_ids) if task_ids else "",
        "content": content,
    }

    messages.append(msg)
    save_messages(messages)
    return msg


def get_messages(
    chat_id: Optional[str] = None,
    agent_id: Optional[str] = None,
    task_id: Optional[str] = None,
    limit: Optional[int] = None
) -> list[dict]:
    """
    Get messages with optional filters.

    Args:
        chat_id: Filter by chat ID
        agent_id: Filter by agent ID
        task_id: Filter by task ID (checks task_ids field)
        limit: Maximum number of messages to return

    Returns:
        List of matching messages (newest last)
    """
    messages = load_messages()

    # Apply filters
    if chat_id:
        messages = [m for m in messages if m.get("chat_id") == chat_id]
    if agent_id:
        messages = [m for m in messages if m.get("agent_id") == agent_id]
    if task_id:
        messages = [m for m in messages if task_id in m.get("task_ids", "").split(",")]

    # Apply limit (take from end, most recent)
    if limit and len(messages) > limit:
        messages = messages[-limit:]

    return messages


def get_thread(task_id: str, limit: Optional[int] = None) -> list[dict]:
    """Convenience wrapper: get messages from a task thread."""
    return get_messages(chat_id=f"thread-{task_id}", limit=limit)


def format_message(msg: dict) -> str:
    """Format a message for display."""
    ts = msg.get("timestamp", "")[:19].replace("T", " ")  # Truncate to seconds
    agent = msg.get("agent_id", "?")
    chat = msg.get("chat_id", "?")
    content = msg.get("content", "")

    # Truncate long content for display
    if len(content) > 200:
        content = content[:197] + "..."

    return f"[{ts}] @{agent} in {chat}: {content}"


def show_messages(
    chat_id: Optional[str] = None,
    agent_id: Optional[str] = None,
    task_id: Optional[str] = None,
    limit: int = 20
) -> None:
    """Print messages to stdout."""
    messages = get_messages(chat_id=chat_id, agent_id=agent_id, task_id=task_id, limit=limit)

    if not messages:
        print("No messages found.")
        return

    for msg in messages:
        print(format_message(msg))

    print(f"\n--- {len(messages)} message(s) ---")


def extract_mentions(content: str) -> list[str]:
    """Extract @mentions from message content."""
    return MENTION_PATTERN.findall(content)


def get_messages_with_mentions(target: Optional[str] = None) -> list[dict]:
    """
    Get messages that contain @mentions.

    Args:
        target: If specified, only return messages mentioning this target
                (e.g., "CC-235", "everyone", "admin")

    Returns:
        List of messages with mentions
    """
    messages = load_messages()
    result = []

    for msg in messages:
        mentions = extract_mentions(msg.get("content", ""))
        if mentions:
            if target is None or target in mentions:
                msg["_mentions"] = mentions
                result.append(msg)

    return result


def show_mentions(target: Optional[str] = None) -> None:
    """Print messages with @mentions."""
    messages = get_messages_with_mentions(target)

    if not messages:
        print("No messages with @mentions found.")
        return

    for msg in messages:
        mentions = msg.get("_mentions", [])
        print(f"{format_message(msg)}")
        print(f"  -> mentions: {', '.join('@' + m for m in mentions)}")

    print(f"\n--- {len(messages)} message(s) with mentions ---")


def export_threads() -> None:
    """
    Export thread views to threads/ folder.

    Creates one file per unique thread (chat_id starting with 'thread-').
    """
    THREADS_DIR.mkdir(parents=True, exist_ok=True)
    messages = load_messages()

    # Group by thread chat_id
    threads: dict[str, list[dict]] = {}
    for msg in messages:
        chat_id = msg.get("chat_id", "")
        if chat_id.startswith("thread-"):
            if chat_id not in threads:
                threads[chat_id] = []
            threads[chat_id].append(msg)

    if not threads:
        print("No threads to export.")
        return

    # Write each thread to its own file
    for chat_id, thread_msgs in threads.items():
        thread_file = THREADS_DIR / f"{chat_id}.csv"
        with open(thread_file, "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=MESSAGE_COLUMNS)
            writer.writeheader()
            for msg in thread_msgs:
                row = {k: msg.get(k, "") for k in MESSAGE_COLUMNS}
                writer.writerow(row)
        print(f"Exported {len(thread_msgs)} message(s) to {thread_file.name}")

    print(f"\n--- {len(threads)} thread(s) exported ---")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="GroupChat Manager")
    subparsers = parser.add_subparsers(dest="command", required=True)

    # Send command
    send_parser = subparsers.add_parser("send", help="Send a message")
    send_parser.add_argument("--chat", "-c", required=True, help="Chat ID (main, thread-123, etc.)")
    send_parser.add_argument("--agent", "-a", required=True, help="Agent ID")
    send_parser.add_argument("--task", "-t", action="append", help="Related task ID(s)")
    send_parser.add_argument("--content", "-m", required=True, help="Message content")

    # Get command
    get_parser = subparsers.add_parser("get", help="Get messages")
    get_parser.add_argument("--chat", "-c", help="Filter by chat ID")
    get_parser.add_argument("--agent", "-a", help="Filter by agent ID")
    get_parser.add_argument("--task", "-t", help="Filter by task ID")
    get_parser.add_argument("--limit", "-l", type=int, default=20, help="Max messages to show")

    # Export threads command
    subparsers.add_parser("export-threads", help="Export threads to threads/ folder")

    # Mentions command
    mentions_parser = subparsers.add_parser("mentions", help="Show messages with @mentions")
    mentions_parser.add_argument("--target", "-t", help="Filter by mention target (e.g., CC-235, everyone)")

    args = parser.parse_args()

    if args.command == "send":
        msg = send_message(
            chat_id=args.chat,
            agent_id=args.agent,
            content=args.content,
            task_ids=args.task
        )
        print(f"Sent: {format_message(msg)}")

    elif args.command == "get":
        show_messages(
            chat_id=args.chat,
            agent_id=args.agent,
            task_id=args.task,
            limit=args.limit
        )

    elif args.command == "export-threads":
        export_threads()

    elif args.command == "mentions":
        show_mentions(target=args.target)
