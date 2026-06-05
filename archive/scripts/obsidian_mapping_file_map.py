# ARCHIVED 2026-03-13: Generated ehoy file maps. Agents navigate via grep/find directly — static maps add maintenance burden without benefit.

"""
ehoy root file map.

Generates a complete map of all files and folders in the ehoy root.
Output: maps/obsidian_vault_file_map.txt

Usage:
    python scripts/obsidian_mapping_file_map.py
    python scripts/obsidian_mapping_file_map.py --show  # Show without regenerating

Last modified: 2026-01-03
"""

import sys
from pathlib import Path

_pkg_path = str(Path(__file__).parent.parent)
if _pkg_path not in sys.path:
    sys.path.insert(0, _pkg_path)

from scripts.config import CONFIG
from scripts.mapping_utils import generate_file_map, get_timestamp_from_map, safe_print


def update(max_depth: int = 4) -> str:
    """Update the ehoy root file map and return content."""
    file_map = generate_file_map(CONFIG.obsidian_vault, max_depth, header_name="ehoy root File Map")
    CONFIG.obsidian_file_map_file.parent.mkdir(parents=True, exist_ok=True)
    CONFIG.obsidian_file_map_file.write_text(file_map, encoding="utf-8")
    return file_map


def get() -> str:
    """Get current file map without regenerating."""
    if CONFIG.obsidian_file_map_file.exists():
        return CONFIG.obsidian_file_map_file.read_text(encoding="utf-8")
    return ""


def get_timestamp() -> str:
    """Get last updated timestamp."""
    return get_timestamp_from_map(get()) or "Not generated"


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description="ehoy root file map")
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
        safe_print("Updating ehoy root file map...")
        file_map = update()
        safe_print(f"Updated: {CONFIG.obsidian_file_map_file}")
        lines = file_map.split("\n")
        for line in lines[:5]:
            safe_print(line)
        safe_print("...")
        for line in lines[-3:]:
            safe_print(line)
