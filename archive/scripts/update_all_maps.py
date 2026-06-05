# ARCHIVED 2026-03-13: Trigger script for all mapping updates. All mapping scripts archived — agents navigate directly.

"""
Update all filesystem maps (Google Drive + ehoy root + .claude config).

Single trigger point for all mapping scripts.
Run at start of Claude Code sessions or when maps need refresh.

Usage:
    python scripts/update_all_maps.py           # Update all maps
    python scripts/update_all_maps.py --timestamps  # Show when each was last updated
    python scripts/update_all_maps.py --drive   # Update Drive maps only
    python scripts/update_all_maps.py --obsidian    # Update Obsidian maps only
    python scripts/update_all_maps.py --claude  # Update Claude config maps only

Last modified: 2026-01-21
"""

import sys
from pathlib import Path

# Path setup
_ehoy_root = Path(__file__).parent.parent

# Add ehoy root to path
if str(_ehoy_root) not in sys.path:
    sys.path.insert(0, str(_ehoy_root))

# Local imports (ehoy)
from scripts import (
    obsidian_mapping_folder_tree,
    obsidian_mapping_file_map,
    claude_config_mapping_folder_tree,
)
from scripts.mapping_utils import safe_print
from scripts.config import CONFIG

# Google Drive mapping modules (now in ehoy/scripts/internal/google/)
try:
    from scripts.internal.google import (
        google_drive_mapping_folder_tree,
        google_drive_mapping_file_map,
    )
    DRIVE_AVAILABLE = True
except Exception as e:
    DRIVE_AVAILABLE = False
    _drive_import_error = str(e)


def update_drive_maps() -> dict:
    """Update Google Drive maps."""
    if not DRIVE_AVAILABLE:
        safe_print(f"  ⚠ Drive maps unavailable")
        return {}
    return {
        "google_drive_folder_tree": google_drive_mapping_folder_tree.update(),
        "google_drive_file_map": google_drive_mapping_file_map.update(),
    }


def update_obsidian_maps() -> dict:
    """Update ehoy root maps."""
    return {
        "obsidian_folder_tree": obsidian_mapping_folder_tree.update(),
        "obsidian_file_map": obsidian_mapping_file_map.update(),
    }


def update_claude_config_maps() -> dict:
    """Update Claude config (.claude) maps."""
    return {
        "claude_config_folder_tree": claude_config_mapping_folder_tree.update(),
    }


def update_all() -> dict:
    """Update all maps."""
    result = {}
    result.update(update_drive_maps())
    result.update(update_obsidian_maps())
    result.update(update_claude_config_maps())
    return result


def get_all_timestamps() -> dict:
    """Get timestamps for all maps."""
    timestamps = {
        "obsidian_folder_tree": obsidian_mapping_folder_tree.get_timestamp(),
        "obsidian_file_map": obsidian_mapping_file_map.get_timestamp(),
        "claude_config_folder_tree": claude_config_mapping_folder_tree.get_timestamp(),
    }
    if DRIVE_AVAILABLE:
        timestamps["google_drive_folder_tree"] = google_drive_mapping_folder_tree.get_timestamp()
        timestamps["google_drive_file_map"] = google_drive_mapping_file_map.get_timestamp()
    return timestamps


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description="Update all filesystem maps")
    parser.add_argument("--timestamps", "-t", action="store_true", help="Show all timestamps")
    parser.add_argument("--drive", "-d", action="store_true", help="Update Drive maps only")
    parser.add_argument("--obsidian", "-o", action="store_true", help="Update Obsidian maps only")
    parser.add_argument("--claude", "-c", action="store_true", help="Update Claude config maps only")
    args = parser.parse_args()

    if args.timestamps:
        safe_print("Map timestamps:")
        for name, ts in get_all_timestamps().items():
            safe_print(f"  {name}: {ts}")
    elif args.drive:
        safe_print("Updating Google Drive maps...")
        update_drive_maps()
        safe_print(f"  ✓ {CONFIG.google_drive_folder_tree_file}")
        safe_print(f"  ✓ {CONFIG.google_drive_file_map_file}")
    elif args.obsidian:
        safe_print("Updating Obsidian maps...")
        update_obsidian_maps()
        safe_print(f"  ✓ {CONFIG.obsidian_folder_tree_file}")
        safe_print(f"  ✓ {CONFIG.obsidian_file_map_file}")
    elif args.claude:
        safe_print("Updating Claude config maps...")
        update_claude_config_maps()
        safe_print(f"  ✓ {CONFIG.claude_config_folder_tree_file}")
    else:
        safe_print("Updating all maps...")
        update_all()
        if DRIVE_AVAILABLE:
            safe_print(f"  ✓ {CONFIG.google_drive_folder_tree_file}")
            safe_print(f"  ✓ {CONFIG.google_drive_file_map_file}")
        safe_print(f"  ✓ {CONFIG.obsidian_folder_tree_file}")
        safe_print(f"  ✓ {CONFIG.obsidian_file_map_file}")
        safe_print(f"  ✓ {CONFIG.claude_config_folder_tree_file}")
        safe_print("\nDone.")
