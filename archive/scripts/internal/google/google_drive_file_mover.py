# ARCHIVED 2026-03-13: Google Drive API tools. Superseded by 'gog' skill (gogcli) which provides full Google Workspace CLI access (Drive, Gmail, Calendar, Docs, Sheets).

"""
File operations for Google Drive classification.

This module handles file discovery and movement operations.

Usage:
    from google_drive_file_mover import (
        get_unclassified_files, move_file, count_unclassified_files
    )

    # Get files to process
    files = get_unclassified_files(limit=10)

    # Move a file
    result = move_file(filepath, "Work/Job/HUD", confidence="high")
"""

import shutil
from pathlib import Path
from typing import List, Optional, Dict

# Handle both package and direct execution
import sys
# Add ehoy root to path for scripts imports
_ehoy_root = str(Path(__file__).parent.parent.parent.parent)
if _ehoy_root not in sys.path:
    sys.path.insert(0, _ehoy_root)

from scripts.config import CONFIG


def get_unclassified_files(limit: Optional[int] = None,
                           extension: str = ".gdoc",
                           root_path: Optional[Path] = None) -> List[Path]:
    """Get unclassified files from drive root.

    Files in the root directory are considered "unclassified" as they
    haven't been moved to a specific folder yet.

    Args:
        limit: Maximum number of files to return
        extension: File extension to filter (default: .gdoc)
        root_path: Root directory (default: CONFIG.drive_path)

    Returns:
        List of file paths
    """
    root_path = root_path or CONFIG.drive_path

    if not root_path.exists():
        return []

    try:
        files = [
            item for item in root_path.iterdir()
            if item.is_file() and item.suffix.lower() == extension.lower()
        ]
        return files[:limit] if limit else files
    except Exception:
        return []


def count_unclassified_files(extension: str = ".gdoc",
                             root_path: Optional[Path] = None) -> int:
    """Count unclassified files in drive root.

    Args:
        extension: File extension to filter
        root_path: Root directory (default: CONFIG.drive_path)

    Returns:
        Number of matching files
    """
    root_path = root_path or CONFIG.drive_path

    if not root_path.exists():
        return 0

    try:
        return sum(1 for f in root_path.iterdir()
                   if f.is_file() and f.suffix.lower() == extension.lower())
    except Exception:
        return 0


def move_file(filepath: Path,
              target_folder: str,
              confidence: str = "high",
              confidence_threshold: Optional[List[str]] = None) -> Dict:
    """Move a file to its classified folder.

    Args:
        filepath: Path to file to move
        target_folder: Target folder relative to drive root
        confidence: Classification confidence level
        confidence_threshold: List of acceptable confidence levels

    Returns:
        Dict with:
            - success: bool
            - message: str
            - new_path: str (if successful)
            - low_confidence: bool (True if moved to Unsorted due to low confidence)
            - original_folder: str (the requested folder before any overrides)
    """
    confidence_threshold = confidence_threshold or CONFIG.confidence_threshold
    result = {
        "success": False,
        "message": "",
        "new_path": "",
        "low_confidence": False,
        "original_folder": target_folder
    }

    # Low confidence -> Unsorted
    actual_folder = target_folder
    if confidence.lower() not in [c.lower() for c in confidence_threshold]:
        actual_folder = "Unsorted"
        result["low_confidence"] = True

    target_dir = CONFIG.drive_path / actual_folder
    target_path = target_dir / filepath.name

    try:
        # Create target directory if needed
        target_dir.mkdir(parents=True, exist_ok=True)

        # Handle filename collision
        if target_path.exists():
            base, ext = filepath.stem, filepath.suffix
            counter = 1
            while target_path.exists():
                target_path = target_dir / f"{base}_{counter}{ext}"
                counter += 1

        # Move the file
        shutil.move(str(filepath), str(target_path))

        result["success"] = True
        result["message"] = f"Moved to {actual_folder}"
        result["new_path"] = str(target_path)

    except PermissionError:
        result["message"] = "Permission denied"
    except FileNotFoundError:
        result["message"] = "Source file not found"
    except Exception as e:
        result["message"] = f"Move failed: {e}"

    return result


def move_to_unsorted(filepath: Path, reason: str = "") -> Dict:
    """Move a file directly to Unsorted folder.

    Convenience function for files that can't be classified.

    Args:
        filepath: Path to file to move
        reason: Optional reason for moving to Unsorted

    Returns:
        Move result dict
    """
    result = move_file(filepath, "Unsorted", confidence="high")
    if reason:
        result["message"] = f"Moved to Unsorted ({reason})"
    return result


def get_file_location(filename: str,
                      root_path: Optional[Path] = None) -> Optional[Path]:
    """Find a file anywhere in the drive.

    Args:
        filename: Filename to search for
        root_path: Root directory to search (default: CONFIG.drive_path)

    Returns:
        Path to file if found, None otherwise
    """
    root_path = root_path or CONFIG.drive_path

    # Check root first
    root_file = root_path / filename
    if root_file.exists():
        return root_file

    # Search subdirectories
    try:
        for path in root_path.rglob(filename):
            if path.is_file():
                return path
    except Exception:
        pass

    return None


def list_files_in_folder(folder_path: str,
                         extension: Optional[str] = None,
                         root_path: Optional[Path] = None) -> List[Path]:
    """List files in a specific folder.

    Args:
        folder_path: Folder path relative to drive root
        extension: Optional extension filter (e.g., ".gdoc")
        root_path: Root directory (default: CONFIG.drive_path)

    Returns:
        List of file paths
    """
    root_path = root_path or CONFIG.drive_path
    target_dir = root_path / folder_path

    if not target_dir.exists() or not target_dir.is_dir():
        return []

    try:
        files = [f for f in target_dir.iterdir() if f.is_file()]
        if extension:
            files = [f for f in files if f.suffix.lower() == extension.lower()]
        return sorted(files)
    except Exception:
        return []


if __name__ == "__main__":
    # CLI usage
    import argparse

    parser = argparse.ArgumentParser(description="File operations for Drive classification")
    parser.add_argument("--count", action="store_true", help="Count unclassified files")
    parser.add_argument("--list", type=int, nargs='?', const=10, help="List unclassified files")
    parser.add_argument("--find", type=str, help="Find a file by name")
    parser.add_argument("--folder", type=str, help="List files in folder")
    args = parser.parse_args()

    if args.count:
        count = count_unclassified_files()
        print(f"Unclassified .gdoc files: {count}")
    elif args.list:
        files = get_unclassified_files(limit=args.list)
        print(f"Unclassified files ({len(files)}):")
        for f in files:
            print(f"  {f.name}")
    elif args.find:
        location = get_file_location(args.find)
        if location:
            print(f"Found: {location}")
        else:
            print(f"Not found: {args.find}")
    elif args.folder:
        files = list_files_in_folder(args.folder)
        print(f"Files in '{args.folder}' ({len(files)}):")
        for f in files:
            print(f"  {f.name}")
    else:
        parser.print_help()
