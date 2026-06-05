# ARCHIVED 2026-03-13: Claude Code session log viewer. Superseded by 'claude --resume' (interactive session picker with search) built into Claude Code CLI. No custom script needed.

"""
View Claude Code session logs.

Usage:
    python check_claude_code_logs.py              # List recent sessions (titles only)
    python check_claude_code_logs.py --full ID    # Full chat for session ID
    python check_claude_code_logs.py --project X  # Filter by project name

Last modified: 2026-01-07
"""

import json
import argparse
from pathlib import Path
from datetime import datetime

CLAUDE_DIR = Path.home() / ".claude" / "projects"

def get_session_preview(session_path):
    """Extract first user message as title/preview."""
    try:
        with open(session_path, 'r', encoding='utf-8') as f:
            for line in f:
                data = json.loads(line)
                if data.get("type") == "user":
                    content = data.get("message", {}).get("content", "")
                    if isinstance(content, str):
                        return content[:80].replace('\n', ' ')
                    elif isinstance(content, list):
                        for block in content:
                            if isinstance(block, dict) and block.get("type") == "text":
                                return block.get("text", "")[:80].replace('\n', ' ')
        return "(no preview)"
    except Exception as e:
        return f"(error: {e})"

def get_session_timestamp(session_path):
    """Get timestamp from first message."""
    try:
        with open(session_path, 'r', encoding='utf-8') as f:
            first = json.loads(f.readline())
            ts = first.get("timestamp", "")
            return ts[:16] if ts else "(no timestamp)"
    except:
        return "(no timestamp)"

def list_sessions(project_filter=None):
    """List all sessions with previews."""
    sessions = []
    
    for project in CLAUDE_DIR.iterdir():
        if not project.is_dir():
            continue
        if project_filter and project_filter.lower() not in project.name.lower():
            continue
            
        for session_file in project.glob("*.jsonl"):
            sessions.append({
                "project": project.name,
                "id": session_file.stem,
                "path": session_file,
                "mtime": session_file.stat().st_mtime,
                "timestamp": get_session_timestamp(session_file),
                "preview": get_session_preview(session_file)
            })
    
    # Sort by modification time, newest first
    sessions.sort(key=lambda x: x["mtime"], reverse=True)
    
    print(f"\n{'='*80}")
    print(f"CLAUDE CODE SESSIONS (most recent first)")
    print(f"{'='*80}\n")
    
    current_project = None
    for s in sessions[:30]:  # Limit to 30 most recent
        if s["project"] != current_project:
            current_project = s["project"]
            print(f"\n[{current_project}]")
        
        id_short = s["id"][:12]
        print(f"  {s['timestamp']} | {id_short} | {s['preview']}")
    
    print(f"\n{'='*80}")
    print(f"Use --full <session-id> to view full chat")
    print(f"{'='*80}\n")

def view_full_session(session_id):
    """View full chat for a session."""
    # Find the session file
    for project in CLAUDE_DIR.iterdir():
        if not project.is_dir():
            continue
        for session_file in project.glob("*.jsonl"):
            if session_id in session_file.stem:
                print(f"\n{'='*80}")
                print(f"SESSION: {session_file.stem}")
                print(f"PROJECT: {project.name}")
                print(f"{'='*80}\n")
                
                with open(session_file, 'r', encoding='utf-8') as f:
                    for line in f:
                        data = json.loads(line)
                        msg_type = data.get("type", "")
                        timestamp = data.get("timestamp", "")[:16]
                        
                        if msg_type == "user":
                            content = data.get("message", {}).get("content", "")
                            if isinstance(content, list):
                                content = "\n".join(
                                    b.get("text", "") for b in content 
                                    if isinstance(b, dict) and b.get("type") == "text"
                                )
                            print(f"\n[{timestamp}] USER:")
                            print(f"{content}\n")
                            print("-" * 40)
                            
                        elif msg_type == "assistant":
                            content = data.get("message", {}).get("content", [])
                            text_parts = []
                            for block in content:
                                if isinstance(block, dict) and block.get("type") == "text":
                                    text_parts.append(block.get("text", ""))
                            print(f"\n[{timestamp}] ASSISTANT:")
                            print("\n".join(text_parts))
                            print("-" * 40)
                
                return
    
    print(f"Session not found: {session_id}")
    print("Use partial ID - it will match if contained in the full session ID")

def main():
    parser = argparse.ArgumentParser(description="View Claude Code session logs")
    parser.add_argument("--full", metavar="ID", help="View full chat for session (partial ID OK)")
    parser.add_argument("--project", metavar="NAME", help="Filter by project name")
    args = parser.parse_args()
    
    if args.full:
        view_full_session(args.full)
    else:
        list_sessions(args.project)

if __name__ == "__main__":
    main()
