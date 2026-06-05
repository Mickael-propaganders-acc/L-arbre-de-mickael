"""
Folder tree and Drive file map generation for Google Drive.

This module manages:
1. Folder structure visualization (folders only)
2. Full Drive file map (all files and folders)

Both are designed for agent navigation of the filesystem.

Usage:
    from google_drive_folder_tree import (
        update_folder_tree, get_folder_tree,
        update_drive_map, get_drive_map,
        update_all_maps
    )

    # Update folder tree only
    tree = update_folder_tree()

    # Update full file map (slower, more complete)
    file_map = update_drive_map()

    # Update both
    update_all_maps()
"""

from datetime import datetime
from pathlib import Path
from typing import List, Optional

# Handle both package and direct execution
import sys
_pkg_path = str(__import__('pathlib').Path(__file__).parent.parent)
if _pkg_path not in sys.path:
    sys.path.insert(0, _pkg_path)

from toolkit.config import CONFIG


# =============================================================================
# Folder Tree (folders only)
# =============================================================================

def generate_folder_tree(root_path: Path, max_depth: int = 4) -> str:
    """Generate a tree of folders (not files) in the drive.

    Args:
        root_path: Root directory to scan
        max_depth: Maximum depth to traverse (default 4)

    Returns:
        String representation of folder tree
    """
    lines = [root_path.name]

    def walk_dir(path: Path, prefix: str = "", depth: int = 0):
        if depth > max_depth:
            return
        try:
            dirs = sorted(d for d in path.iterdir() if d.is_dir())
            for i, d in enumerate(dirs):
                is_last = i == len(dirs) - 1
                connector = "└── " if is_last else "├── "
                lines.append(f"{prefix}{connector}{d.name}")
                extension = "    " if is_last else "│   "
                walk_dir(d, prefix + extension, depth + 1)
        except PermissionError:
            pass

    walk_dir(root_path)
    return "\n".join(lines)


def update_folder_tree(root_path: Optional[Path] = None,
                       output_path: Optional[Path] = None) -> str:
    """Update the folder tree file and return content.

    Args:
        root_path: Root directory to scan (default: CONFIG.drive_path)
        output_path: Where to save tree (default: CONFIG.folder_tree_file)

    Returns:
        Generated folder tree string
    """
    root_path = root_path or CONFIG.drive_path
    output_path = output_path or CONFIG.folder_tree_file

    tree = generate_folder_tree(root_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(tree, encoding="utf-8")
    return tree


def get_folder_tree(path: Optional[Path] = None) -> str:
    """Get the current folder tree from file without regenerating.

    Args:
        path: Path to tree file (default: CONFIG.folder_tree_file)

    Returns:
        Folder tree string, or empty string if file doesn't exist
    """
    path = path or CONFIG.folder_tree_file
    if path.exists():
        return path.read_text(encoding="utf-8")
    return ""


# =============================================================================
# Drive File Map (all files and folders)
# =============================================================================

def generate_drive_map(root_path: Path, max_depth: int = 4,
                       include_stats: bool = True) -> str:
    """Generate a complete map of all files and folders in the drive.

    Args:
        root_path: Root directory to scan
        max_depth: Maximum depth to traverse (default 4)
        include_stats: Include file counts per folder

    Returns:
        String representation of full drive map with timestamp
    """
    lines = []
    file_count = 0
    folder_count = 0

    # Header with timestamp
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    lines.append(f"# Google Drive File Map")
    lines.append(f"# Last updated: {timestamp}")
    lines.append(f"# Root: {root_path}")
    lines.append("")
    lines.append(root_path.name)

    def walk_dir(path: Path, prefix: str = "", depth: int = 0):
        nonlocal file_count, folder_count
        if depth > max_depth:
            return

        try:
            items = sorted(path.iterdir(), key=lambda x: (x.is_file(), x.name.lower()))
            dirs = [d for d in items if d.is_dir()]
            files = [f for f in items if f.is_file()]

            # Process directories first
            for i, d in enumerate(dirs):
                folder_count += 1
                is_last_dir = i == len(dirs) - 1 and len(files) == 0
                connector = "└── " if is_last_dir else "├── "

                # Count files in this folder for stats
                if include_stats:
                    try:
                        subfile_count = sum(1 for f in d.iterdir() if f.is_file())
                        subfolder_count = sum(1 for f in d.iterdir() if f.is_dir())
                        stats = f" ({subfile_count} files, {subfolder_count} folders)"
                    except PermissionError:
                        stats = " (access denied)"
                else:
                    stats = ""

                lines.append(f"{prefix}{connector}[DIR] {d.name}{stats}")
                extension = "    " if is_last_dir else "│   "
                walk_dir(d, prefix + extension, depth + 1)

            # Process files
            for i, f in enumerate(files):
                file_count += 1
                is_last = i == len(files) - 1
                connector = "└── " if is_last else "├── "
                lines.append(f"{prefix}{connector}{f.name}")

        except PermissionError:
            lines.append(f"{prefix}└── [ACCESS DENIED]")

    walk_dir(root_path)

    # Footer with stats
    lines.append("")
    lines.append(f"# Total: {file_count} files, {folder_count} folders")

    return "\n".join(lines)


def update_drive_map(root_path: Optional[Path] = None,
                     output_path: Optional[Path] = None,
                     max_depth: int = 4) -> str:
    """Update the full Drive file map and return content.

    This creates a complete listing of all files and folders for agent navigation.

    Args:
        root_path: Root directory to scan (default: CONFIG.drive_path)
        output_path: Where to save map (default: CONFIG.drive_map_file)
        max_depth: Maximum depth to traverse

    Returns:
        Generated drive map string
    """
    root_path = root_path or CONFIG.drive_path
    output_path = output_path or CONFIG.drive_map_file

    drive_map = generate_drive_map(root_path, max_depth)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(drive_map, encoding="utf-8")
    return drive_map


def get_drive_map(path: Optional[Path] = None) -> str:
    """Get the current drive map from file without regenerating.

    Args:
        path: Path to map file (default: CONFIG.drive_map_file)

    Returns:
        Drive map string, or empty string if file doesn't exist
    """
    path = path or CONFIG.drive_map_file
    if path.exists():
        return path.read_text(encoding="utf-8")
    return ""


def get_drive_map_timestamp(path: Optional[Path] = None) -> Optional[str]:
    """Get the last updated timestamp from the drive map.

    Args:
        path: Path to map file (default: CONFIG.drive_map_file)

    Returns:
        Timestamp string or None if not found
    """
    content = get_drive_map(path)
    for line in content.split("\n"):
        if line.startswith("# Last updated:"):
            return line.replace("# Last updated:", "").strip()
    return None


# =============================================================================
# Combined Updates
# =============================================================================

def update_all_maps(root_path: Optional[Path] = None) -> dict:
    """Update both folder tree and drive map.

    Args:
        root_path: Root directory to scan (default: CONFIG.drive_path)

    Returns:
        Dict with 'folder_tree' and 'drive_map' content
    """
    root_path = root_path or CONFIG.drive_path

    folder_tree = update_folder_tree(root_path)
    drive_map = update_drive_map(root_path)

    return {
        "folder_tree": folder_tree,
        "drive_map": drive_map
    }


# =============================================================================
# Query Functions
# =============================================================================

def get_subfolders(folder_path: str, root_path: Optional[Path] = None) -> List[str]:
    """Get immediate subfolders of a given folder path.

    Args:
        folder_path: Relative path from drive root (e.g., "Work/Job")
        root_path: Root directory (default: CONFIG.drive_path)

    Returns:
        List of subfolder names
    """
    root_path = root_path or CONFIG.drive_path
    full_path = root_path / folder_path

    if not full_path.exists() or not full_path.is_dir():
        return []

    try:
        return sorted(d.name for d in full_path.iterdir() if d.is_dir())
    except PermissionError:
        return []


def folder_exists(folder_path: str, root_path: Optional[Path] = None) -> bool:
    """Check if a folder path exists.

    Args:
        folder_path: Relative path from drive root
        root_path: Root directory (default: CONFIG.drive_path)

    Returns:
        True if folder exists
    """
    root_path = root_path or CONFIG.drive_path
    return (root_path / folder_path).is_dir()


def list_all_folders(root_path: Optional[Path] = None, max_depth: int = 4) -> List[str]:
    """Get a flat list of all folder paths.

    Args:
        root_path: Root directory (default: CONFIG.drive_path)
        max_depth: Maximum depth to traverse

    Returns:
        List of relative folder paths
    """
    root_path = root_path or CONFIG.drive_path
    folders = []

    def walk_dir(path: Path, rel_path: str = "", depth: int = 0):
        if depth > max_depth:
            return
        try:
            for d in sorted(path.iterdir()):
                if d.is_dir():
                    folder_rel = f"{rel_path}/{d.name}" if rel_path else d.name
                    folders.append(folder_rel)
                    walk_dir(d, folder_rel, depth + 1)
        except PermissionError:
            pass

    walk_dir(root_path)
    return folders


def list_files_in_folder(folder_path: str,
                         extension: Optional[str] = None,
                         root_path: Optional[Path] = None) -> List[str]:
    """List files in a specific folder.

    Args:
        folder_path: Folder path relative to drive root
        extension: Optional extension filter (e.g., ".gdoc")
        root_path: Root directory (default: CONFIG.drive_path)

    Returns:
        List of filenames
    """
    root_path = root_path or CONFIG.drive_path
    target_dir = root_path / folder_path

    if not target_dir.exists() or not target_dir.is_dir():
        return []

    try:
        files = [f.name for f in target_dir.iterdir() if f.is_file()]
        if extension:
            files = [f for f in files if f.lower().endswith(extension.lower())]
        return sorted(files)
    except PermissionError:
        return []


def search_files(pattern: str, root_path: Optional[Path] = None,
                 max_results: int = 50) -> List[str]:
    """Search for files by name pattern.

    Args:
        pattern: Search pattern (case-insensitive substring match)
        root_path: Root directory (default: CONFIG.drive_path)
        max_results: Maximum results to return

    Returns:
        List of relative file paths matching pattern
    """
    root_path = root_path or CONFIG.drive_path
    results = []
    pattern_lower = pattern.lower()

    def walk_dir(path: Path, rel_path: str = ""):
        if len(results) >= max_results:
            return
        try:
            for item in path.iterdir():
                if len(results) >= max_results:
                    return
                item_rel = f"{rel_path}/{item.name}" if rel_path else item.name
                if item.is_file() and pattern_lower in item.name.lower():
                    results.append(item_rel)
                elif item.is_dir():
                    walk_dir(item, item_rel)
        except PermissionError:
            pass

    walk_dir(root_path)
    return results


# =============================================================================
# CLI
# =============================================================================

def safe_print(text: str):
    """Print text safely, handling encoding issues on Windows."""
    try:
        print(text)
    except UnicodeEncodeError:
        # Fall back to ASCII representation
        print(text.encode('ascii', 'replace').decode('ascii'))


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description="Manage Google Drive folder tree and file map")
    parser.add_argument("--update-tree", action="store_true", help="Update folder tree file")
    parser.add_argument("--update-map", action="store_true", help="Update full drive file map")
    parser.add_argument("--update-all", action="store_true", help="Update both tree and map")
    parser.add_argument("--list-folders", action="store_true", help="List all folder paths")
    parser.add_argument("--subfolders", type=str, help="List subfolders of a path")
    parser.add_argument("--files", type=str, help="List files in folder")
    parser.add_argument("--search", type=str, help="Search files by name")
    parser.add_argument("--show-tree", action="store_true", help="Show current folder tree")
    parser.add_argument("--show-map", action="store_true", help="Show current drive map")
    parser.add_argument("--map-timestamp", action="store_true", help="Show drive map last updated time")
    args = parser.parse_args()

    if args.update_tree:
        tree = update_folder_tree()
        safe_print(f"Updated folder tree at {CONFIG.folder_tree_file}")
        safe_print(tree)
    elif args.update_map:
        safe_print("Updating drive file map (this may take a moment)...")
        drive_map = update_drive_map()
        safe_print(f"Updated drive map at {CONFIG.drive_map_file}")
        # Show just the header and stats
        lines = drive_map.split("\n")
        for line in lines[:5]:
            safe_print(line)
        safe_print("...")
        for line in lines[-3:]:
            safe_print(line)
    elif args.update_all:
        safe_print("Updating all maps...")
        result = update_all_maps()
        safe_print(f"Updated folder tree at {CONFIG.folder_tree_file}")
        safe_print(f"Updated drive map at {CONFIG.drive_map_file}")
    elif args.list_folders:
        for folder in list_all_folders():
            safe_print(folder)
    elif args.subfolders:
        subfolders = get_subfolders(args.subfolders)
        if subfolders:
            for sf in subfolders:
                safe_print(sf)
        else:
            safe_print(f"No subfolders found at: {args.subfolders}")
    elif args.files:
        files = list_files_in_folder(args.files)
        if files:
            for f in files:
                safe_print(f)
        else:
            safe_print(f"No files found in: {args.files}")
    elif args.search:
        results = search_files(args.search)
        if results:
            safe_print(f"Found {len(results)} files matching '{args.search}':")
            for r in results:
                safe_print(f"  {r}")
        else:
            safe_print(f"No files found matching: {args.search}")
    elif args.show_tree:
        tree = get_folder_tree()
        if tree:
            safe_print(tree)
        else:
            safe_print("No folder tree found. Run with --update-tree to generate.")
    elif args.show_map:
        drive_map = get_drive_map()
        if drive_map:
            safe_print(drive_map)
        else:
            safe_print("No drive map found. Run with --update-map to generate.")
    elif args.map_timestamp:
        ts = get_drive_map_timestamp()
        if ts:
            safe_print(f"Drive map last updated: {ts}")
        else:
            safe_print("No timestamp found. Run with --update-map to generate.")
    else:
        # Default: show current tree
        tree = get_folder_tree()
        if tree:
            safe_print(tree)
        else:
            safe_print("No folder tree found. Run with --update-tree to generate.")
