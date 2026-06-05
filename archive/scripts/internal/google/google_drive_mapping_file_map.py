# ARCHIVED 2026-03-13: Google Drive API tools. Superseded by 'gog' skill (gogcli) which provides full Google Workspace CLI access (Drive, Gmail, Calendar, Docs, Sheets).

"""
Google Drive file map.

Generates a complete map of all files and folders in Google Drive.
Output: maps/google_drive_file_map.txt

Usage:
    python scripts/internal/google/google_drive_mapping_file_map.py
    python scripts/internal/google/google_drive_mapping_file_map.py --show

Last modified: 2026-01-21
"""

from pathlib import Path
import sys

# Add ehoy root to path for scripts imports
_ehoy_root = Path(__file__).parent.parent.parent.parent
if str(_ehoy_root) not in sys.path:
    sys.path.insert(0, str(_ehoy_root))

from scripts.config import CONFIG
from scripts.mapping_utils import generate_file_map, get_timestamp_from_map, safe_print


def update(max_depth: int = 4) -> str:
    """Update the Google Drive file map and return content."""
    file_map = generate_file_map(CONFIG.drive_path, max_depth, header_name="Google Drive File Map")
    CONFIG.drive_map_file.parent.mkdir(parents=True, exist_ok=True)
    CONFIG.drive_map_file.write_text(file_map, encoding="utf-8")
    return file_map


def get() -> str:
    """Get current file map without regenerating."""
    if CONFIG.drive_map_file.exists():
        return CONFIG.drive_map_file.read_text(encoding="utf-8")
    return ""


def get_timestamp() -> str:
    """Get last updated timestamp."""
    return get_timestamp_from_map(get()) or "Not generated"


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description="Google Drive file map")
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
        safe_print("Updating Google Drive file map...")
        file_map = update()
        safe_print(f"Updated: {CONFIG.drive_map_file}")
        lines = file_map.split("\n")
        for line in lines[:5]:
            safe_print(line)
        safe_print("...")
        for line in lines[-3:]:
            safe_print(line)
