# ARCHIVED 2026-03-13: Generated .claude/ folder tree maps. Agents now navigate via grep/find directly — generated maps are unnecessary overhead.

"""
Claude config (.claude) folder tree mapping.

Generates a tree of folders in the .claude config directory.
Output: maps/claude_config_folder_tree.txt

Usage:
    python scripts/claude_config_mapping_folder_tree.py
    python scripts/claude_config_mapping_folder_tree.py --show  # Show without regenerating

Last modified: 2026-01-04
"""

import sys
from pathlib import Path

_pkg_path = str(Path(__file__).parent.parent)
if _pkg_path not in sys.path:
    sys.path.insert(0, _pkg_path)

from scripts.config import CONFIG
from scripts.mapping_utils import generate_folder_tree, get_timestamp_from_map, safe_print


def update() -> str:
    """Update the Claude config folder tree and return content."""
    tree = generate_folder_tree(CONFIG.claude_config, header_name="Claude Config Folder Tree")
    CONFIG.claude_config_folder_tree_file.parent.mkdir(parents=True, exist_ok=True)
    CONFIG.claude_config_folder_tree_file.write_text(tree, encoding="utf-8")
    return tree


def get() -> str:
    """Get current folder tree without regenerating."""
    if CONFIG.claude_config_folder_tree_file.exists():
        return CONFIG.claude_config_folder_tree_file.read_text(encoding="utf-8")
    return ""


def get_timestamp() -> str:
    """Get last updated timestamp."""
    return get_timestamp_from_map(get()) or "Not generated"


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description="Claude config folder tree")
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
        safe_print(f"Updated: {CONFIG.claude_config_folder_tree_file}")
        for line in tree.split("\n")[:5]:
            safe_print(line)
