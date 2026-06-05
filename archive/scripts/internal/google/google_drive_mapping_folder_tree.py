# ARCHIVED 2026-03-13: Google Drive API tools. Superseded by 'gog' skill (gogcli) which provides full Google Workspace CLI access (Drive, Gmail, Calendar, Docs, Sheets).

"""
Google Drive folder tree mapping.

Generates a tree of folders (not files) in Google Drive.
Output: maps/google_drive_folder_tree.txt

Usage:
    python scripts/internal/google/google_drive_mapping_folder_tree.py
    python scripts/internal/google/google_drive_mapping_folder_tree.py --show

Last modified: 2026-01-21
"""

from pathlib import Path
import sys

# Add ehoy root to path for scripts imports
_ehoy_root = Path(__file__).parent.parent.parent.parent
if str(_ehoy_root) not in sys.path:
    sys.path.insert(0, str(_ehoy_root))

from scripts.config import CONFIG
from scripts.mapping_utils import generate_folder_tree, get_timestamp_from_map, safe_print


def update() -> str:
    """Update the Google Drive folder tree and return content."""
    tree = generate_folder_tree(CONFIG.drive_path, header_name="Google Drive Folder Tree")
    CONFIG.folder_tree_file.parent.mkdir(parents=True, exist_ok=True)
    CONFIG.folder_tree_file.write_text(tree, encoding="utf-8")
    return tree


def get() -> str:
    """Get current folder tree without regenerating."""
    if CONFIG.folder_tree_file.exists():
        return CONFIG.folder_tree_file.read_text(encoding="utf-8")
    return ""


def get_timestamp() -> str:
    """Get last updated timestamp."""
    return get_timestamp_from_map(get()) or "Not generated"


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description="Google Drive folder tree")
    parser.add_argument("--show", action="store_true", help="Show current without regenerating")
    parser.add_argument("--timestamp", action="store_true", help="Show last updated time")
    args = parser.parse_args()

    if args.timestamp:
        safe_print(f"Last updated: {get_timestamp()}")
    elif args.show:
        content = get()
        if content:
            safe_print(content)
        else:
            safe_print("Not generated. Run without --show to generate.")
    else:
        tree = update()
        safe_print(f"Updated: {CONFIG.folder_tree_file}")
        # Show header only
        for line in tree.split("\n")[:5]:
            safe_print(line)
