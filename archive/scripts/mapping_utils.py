# ARCHIVED 2026-03-13: Shared utilities for filesystem mapping scripts. All dependent mapping scripts archived — agents use grep/find directly.

"""
Shared utilities for filesystem mapping scripts.

Used by:
- google_drive_mapping_folder_tree.py
- google_drive_mapping_file_map.py
- obsidian_mapping_folder_tree.py
- obsidian_mapping_file_map.py
- update_all_maps.py (trigger script)

Last modified: 2026-01-12
"""

from datetime import datetime
from pathlib import Path
from typing import Optional


def generate_folder_tree(root_path: Path, max_depth: int = 4,
                         header_name: str = "Folder Tree") -> str:
    """Generate a tree of folders (not files) with timestamp header.

    Args:
        root_path: Root directory to scan
        max_depth: Maximum depth to traverse (default 4)
        header_name: Name for the header comment

    Returns:
        String representation of folder tree with timestamp
    """
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    lines = [
        f"# {header_name}",
        f"# Last updated: {timestamp}",
        f"# Root: {root_path}",
        "# If stale/wrong, run: python scripts/update_all_maps.py",
        "",
        root_path.name
    ]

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


def generate_file_map(root_path: Path, max_depth: int = 4,
                      include_stats: bool = True,
                      header_name: str = "File Map") -> str:
    """Generate a complete map of all files and folders.

    Args:
        root_path: Root directory to scan
        max_depth: Maximum depth to traverse (default 4)
        include_stats: Include file counts per folder
        header_name: Name for the header comment

    Returns:
        String representation of full file map with timestamp
    """
    lines = []
    file_count = 0
    folder_count = 0

    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    lines.append(f"# {header_name}")
    lines.append(f"# Last updated: {timestamp}")
    lines.append(f"# Root: {root_path}")
    lines.append("# If stale/wrong, run: python scripts/update_all_maps.py")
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

            for i, d in enumerate(dirs):
                folder_count += 1
                is_last_dir = i == len(dirs) - 1 and len(files) == 0
                connector = "└── " if is_last_dir else "├── "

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

            for i, f in enumerate(files):
                file_count += 1
                is_last = i == len(files) - 1
                connector = "└── " if is_last else "├── "
                lines.append(f"{prefix}{connector}{f.name}")

        except PermissionError:
            lines.append(f"{prefix}└── [ACCESS DENIED]")

    walk_dir(root_path)

    lines.append("")
    lines.append(f"# Total: {file_count} files, {folder_count} folders")

    return "\n".join(lines)


def get_timestamp_from_map(content: str) -> Optional[str]:
    """Extract timestamp from a map file's header."""
    for line in content.split("\n"):
        if line.startswith("# Last updated:"):
            return line.replace("# Last updated:", "").strip()
    return None


def safe_print(text: str):
    """Print text safely, handling encoding issues on Windows."""
    try:
        print(text)
    except UnicodeEncodeError:
        print(text.encode('ascii', 'replace').decode('ascii'))
