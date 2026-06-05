# ARCHIVED 2026-03-13: Google Drive API tools. Superseded by 'gog' skill (gogcli) which provides full Google Workspace CLI access (Drive, Gmail, Calendar, Docs, Sheets).

"""
Classification log - temporal record of file migrations.

This module manages the append-only classification log that records every
action taken during classification runs. Unlike document_summaries (stateful
registry), this is a temporal audit trail.

Usage:
    from google_drive_log import (
        log_action, get_recent_actions, get_actions_for_file
    )

    # Log an action
    log_action("move_complete", filename="doc.gdoc", folder="Work/Job/HUD")

    # Query recent actions
    actions = get_recent_actions(limit=10)

    # Get history for a specific file
    history = get_actions_for_file("doc.gdoc")
"""

import csv
from datetime import datetime
from pathlib import Path
from typing import Dict, List, Optional

# Handle both package and direct execution
import sys
# Add ehoy root to path for scripts imports
_ehoy_root = str(Path(__file__).parent.parent.parent.parent)
if _ehoy_root not in sys.path:
    sys.path.insert(0, _ehoy_root)

from scripts.config import CONFIG


# CSV columns
COLUMNS = [
    'timestamp', 'action', 'filename', 'filepath',
    'folder_classification', 'confidence', 'reasoning',
    'content_preview_length', 'error'
]

# Action types
ACTION_TYPES = [
    'script_started',
    'script_completed',
    'classify_start',
    'classify_complete',
    'classify_error',
    'move_complete',
    'move_error',
    'dry_run',
    'info',
    'error'
]


def _ensure_file_exists():
    """Ensure the log file exists with headers."""
    if not CONFIG.log_file.exists():
        CONFIG.log_file.parent.mkdir(parents=True, exist_ok=True)
        with open(CONFIG.log_file, 'w', newline='', encoding='utf-8') as f:
            csv.writer(f).writerow(COLUMNS)


def initialize_log():
    """Initialize the classification log file."""
    _ensure_file_exists()


def log_action(action: str, filename: str = "", filepath: str = "",
               folder: str = "", confidence: str = "", reasoning: str = "",
               content_length: int = 0, error: str = "") -> None:
    """Log an action to the classification log.

    Args:
        action: Action type (e.g., 'classify_start', 'move_complete')
        filename: Document filename
        filepath: Full file path
        folder: Target folder classification
        confidence: Classification confidence level
        reasoning: Classification reasoning
        content_length: Length of document content
        error: Error message if any
    """
    _ensure_file_exists()

    with open(CONFIG.log_file, 'a', newline='', encoding='utf-8') as f:
        csv.writer(f).writerow([
            datetime.now().isoformat(),
            action,
            filename,
            filepath,
            folder,
            confidence,
            reasoning,
            content_length,
            error
        ])


def load_all_actions() -> List[Dict]:
    """Load all actions from the log.

    Returns:
        List of action dicts, oldest first
    """
    _ensure_file_exists()

    actions = []
    with open(CONFIG.log_file, 'r', newline='', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            # Convert content_length to int
            if row.get('content_preview_length'):
                try:
                    row['content_preview_length'] = int(row['content_preview_length'])
                except ValueError:
                    row['content_preview_length'] = 0
            else:
                row['content_preview_length'] = 0
            actions.append(row)

    return actions


def get_recent_actions(limit: int = 10, action_type: Optional[str] = None) -> List[Dict]:
    """Get the most recent actions from the log.

    Args:
        limit: Maximum number of actions to return
        action_type: Filter by action type (optional)

    Returns:
        List of action dicts, most recent first
    """
    actions = load_all_actions()

    if action_type:
        actions = [a for a in actions if a.get('action') == action_type]

    # Return most recent first
    return list(reversed(actions[-limit:]))


def get_actions_for_file(filename: str) -> List[Dict]:
    """Get all actions for a specific file.

    Args:
        filename: Document filename

    Returns:
        List of actions for that file, oldest first
    """
    actions = load_all_actions()
    return [a for a in actions if a.get('filename') == filename]


def get_move_history() -> List[Dict]:
    """Get history of all file moves.

    Returns:
        List of move actions with file -> folder mapping
    """
    actions = load_all_actions()
    return [a for a in actions if a.get('action') == 'move_complete']


def get_errors(limit: int = 50) -> List[Dict]:
    """Get recent error actions.

    Args:
        limit: Maximum number of errors to return

    Returns:
        List of error actions, most recent first
    """
    actions = load_all_actions()
    errors = [a for a in actions if a.get('error') or a.get('action') in ('error', 'classify_error', 'move_error')]
    return list(reversed(errors[-limit:]))


def get_session_summary() -> Dict:
    """Get summary of the most recent classification session.

    Returns:
        Dict with session stats
    """
    actions = load_all_actions()

    # Find the last session
    session_start_idx = None
    for i in range(len(actions) - 1, -1, -1):
        if actions[i].get('action') == 'script_started':
            session_start_idx = i
            break

    if session_start_idx is None:
        return {'error': 'No session found'}

    session_actions = actions[session_start_idx:]

    moves = [a for a in session_actions if a.get('action') == 'move_complete']
    errors = [a for a in session_actions if a.get('error')]

    # Count by folder
    by_folder = {}
    for m in moves:
        folder = m.get('folder_classification', 'Unknown')
        by_folder[folder] = by_folder.get(folder, 0) + 1

    return {
        'total_actions': len(session_actions),
        'files_moved': len(moves),
        'errors': len(errors),
        'by_folder': by_folder
    }


def get_stats() -> Dict:
    """Get overall statistics from the log.

    Returns:
        Dict with counts and breakdowns
    """
    actions = load_all_actions()

    by_action = {}
    by_folder = {}
    files_processed = set()

    for a in actions:
        action_type = a.get('action', 'unknown')
        by_action[action_type] = by_action.get(action_type, 0) + 1

        if action_type == 'move_complete':
            folder = a.get('folder_classification', 'Unknown')
            by_folder[folder] = by_folder.get(folder, 0) + 1

        if a.get('filename'):
            files_processed.add(a['filename'])

    return {
        'total_actions': len(actions),
        'unique_files': len(files_processed),
        'by_action': by_action,
        'by_folder': by_folder
    }


if __name__ == "__main__":
    # CLI usage
    import argparse

    parser = argparse.ArgumentParser(description="Query classification log")
    parser.add_argument("--recent", type=int, nargs='?', const=10, help="Show recent actions (default: 10)")
    parser.add_argument("--file", type=str, help="Show history for specific file")
    parser.add_argument("--moves", action="store_true", help="Show move history")
    parser.add_argument("--errors", action="store_true", help="Show recent errors")
    parser.add_argument("--session", action="store_true", help="Show last session summary")
    parser.add_argument("--stats", action="store_true", help="Show overall statistics")
    args = parser.parse_args()

    if args.recent:
        actions = get_recent_actions(limit=args.recent)
        print(f"Recent {len(actions)} actions:")
        for a in actions:
            print(f"  [{a['timestamp'][:19]}] {a['action']}: {a['filename'] or '-'}")
    elif args.file:
        actions = get_actions_for_file(args.file)
        print(f"History for '{args.file}':")
        for a in actions:
            print(f"  [{a['timestamp'][:19]}] {a['action']}: {a.get('folder_classification', '-')}")
    elif args.moves:
        moves = get_move_history()
        print(f"Move history ({len(moves)} moves):")
        for m in moves[-20:]:  # Show last 20
            print(f"  {m['filename']} -> {m['folder_classification']}")
    elif args.errors:
        errors = get_errors()
        print(f"Recent errors ({len(errors)}):")
        for e in errors[:10]:
            print(f"  [{e['timestamp'][:19]}] {e['filename']}: {e['error']}")
    elif args.session:
        summary = get_session_summary()
        print("Last session summary:")
        print(f"  Files moved: {summary.get('files_moved', 0)}")
        print(f"  Errors: {summary.get('errors', 0)}")
        if summary.get('by_folder'):
            print("  By folder:")
            for folder, count in summary['by_folder'].items():
                print(f"    {folder}: {count}")
    elif args.stats:
        stats = get_stats()
        print(f"Total actions: {stats['total_actions']}")
        print(f"Unique files: {stats['unique_files']}")
        print("\nBy action type:")
        for action, count in sorted(stats['by_action'].items()):
            print(f"  {action}: {count}")
        print("\nBy folder:")
        for folder, count in sorted(stats['by_folder'].items()):
            print(f"  {folder}: {count}")
    else:
        parser.print_help()
