# ARCHIVED 2026-03-13: Claude Code session ID extractor. Superseded by $CLAUDE_SESSION_ID env var (built into Claude Code) and 'claude --resume' interactive picker.

"""
Get current Claude Code session ID.

Finds the most recently modified .jsonl file in ~/.claude/projects/
and returns the session ID (filename without extension).

Usage:
    python scripts/get_session_id.py              # Returns session ID
    python scripts/get_session_id.py --verify     # Also shows last message preview
    python scripts/get_session_id.py --project ehoy  # Filter by project name

Last modified: 2026-01-09
"""

import argparse
import json
from pathlib import Path
from datetime import datetime


def get_claude_projects_dir() -> Path:
    """Get the Claude projects directory."""
    return Path.home() / ".claude" / "projects"


def find_recent_sessions(project_filter: str = None, limit: int = 5) -> list[dict]:
    """Find recent session files, optionally filtered by project name."""
    projects_dir = get_claude_projects_dir()
    
    if not projects_dir.exists():
        return []
    
    sessions = []
    for jsonl_file in projects_dir.rglob("*.jsonl"):
        # Filter by project name if specified
        if project_filter and project_filter.lower() not in str(jsonl_file).lower():
            continue
        
        stat = jsonl_file.stat()
        sessions.append({
            "id": jsonl_file.stem,
            "path": jsonl_file,
            "modified": datetime.fromtimestamp(stat.st_mtime),
            "size": stat.st_size,
        })
    
    # Sort by modification time, most recent first
    sessions.sort(key=lambda x: x["modified"], reverse=True)
    return sessions[:limit]


def get_last_message(session_path: Path) -> str:
    """Get preview of last message in session."""
    try:
        with open(session_path, "r", encoding="utf-8") as f:
            lines = f.readlines()
            if not lines:
                return "(empty)"
            
            # Find last human or assistant message
            for line in reversed(lines):
                try:
                    data = json.loads(line)
                    if "message" in data:
                        msg = data["message"]
                        if isinstance(msg, dict) and "content" in msg:
                            content = msg["content"]
                            if isinstance(content, str):
                                preview = content[:100].replace("\n", " ")
                                return f"{preview}..." if len(content) > 100 else preview
                except json.JSONDecodeError:
                    continue
            return "(no messages found)"
    except Exception as e:
        return f"(error: {e})"


def main():
    parser = argparse.ArgumentParser(description="Get current Claude Code session ID")
    parser.add_argument("--verify", "-v", action="store_true", help="Show last message preview")
    parser.add_argument("--project", "-p", type=str, default="ehoy", help="Filter by project name (default: ehoy)")
    parser.add_argument("--list", "-l", action="store_true", help="List recent sessions")
    parser.add_argument("--limit", "-n", type=int, default=5, help="Number of sessions to show")
    parser.add_argument("--output", "-o", type=str, help="Write output to file (for environments with stdout issues)")
    args = parser.parse_args()
    
    sessions = find_recent_sessions(project_filter=args.project, limit=args.limit)
    
    lines = []
    
    if not sessions:
        lines.append(f"No sessions found for project filter: {args.project}")
    elif args.list:
        lines.append(f"Recent sessions (project filter: {args.project}):")
        lines.append("")
        for s in sessions:
            age = datetime.now() - s["modified"]
            age_str = f"{age.seconds // 60}m ago" if age.seconds < 3600 else f"{age.seconds // 3600}h ago"
            lines.append(f"  {s['id']}")
            lines.append(f"    Modified: {s['modified'].strftime('%Y-%m-%d %H:%M:%S')} ({age_str})")
            if args.verify:
                preview = get_last_message(s["path"])
                lines.append(f"    Preview: {preview}")
            lines.append("")
    else:
        # Just output the most recent session ID
        current = sessions[0]
        lines.append(current["id"])
        
        if args.verify:
            lines.append(f"Modified: {current['modified'].strftime('%Y-%m-%d %H:%M:%S')}")
            preview = get_last_message(current["path"])
            lines.append(f"Preview: {preview}")
    
    output = "\n".join(lines)
    
    if args.output:
        Path(args.output).write_text(output)
        print(f"Output written to: {args.output}")
    else:
        print(output)


if __name__ == "__main__":
    main()
