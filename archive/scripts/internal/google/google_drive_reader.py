# ARCHIVED 2026-03-13: Google Drive API tools. Superseded by 'gog' skill (gogcli) which provides full Google Workspace CLI access (Drive, Gmail, Calendar, Docs, Sheets).

"""
Google Drive Document Reader - Standalone tool for reading Google Docs.

This tool reads Google Docs content and metadata via the Drive API.
Use this to fetch document content for analysis, summarization, or other processing.

Usage:
    from google_drive_reader import read_document, read_document_by_path, list_docs

    # Read a document by filename
    doc = read_document("my_notes.gdoc")
    print(doc.content)
    print(doc.created_date)

    # Read from .gdoc file path
    doc = read_document_by_path(Path.home() / "Google Drive" / "My Drive" / "doc.gdoc")

    # List documents in Drive root
    docs = list_docs(limit=10)

CLI:
    python google_drive_reader.py "filename.gdoc"     # Read specific doc
    python google_drive_reader.py --list 10           # List 10 docs in root
    python google_drive_reader.py --search "keyword"  # Search by name
"""

from pathlib import Path
from typing import Optional, List, Dict
import sys

# Add ehoy root to path for scripts imports
_ehoy_root = str(Path(__file__).parent.parent.parent.parent)
if _ehoy_root not in sys.path:
    sys.path.insert(0, _ehoy_root)

from scripts.config import CONFIG, DocumentData

# =============================================================================
# Drive API Import
# =============================================================================

try:
    from google_drive_api import (
        get_doc_content_by_filename,
        list_root_docs,
        get_drive_service,
        find_file_by_name,
        export_doc_content
    )
    DRIVE_API_AVAILABLE = True
except ImportError:
    DRIVE_API_AVAILABLE = False


# =============================================================================
# Core Functions
# =============================================================================

def read_document(filename: str, max_length: int = None) -> DocumentData:
    """Read a Google Doc by filename.

    Fetches content and metadata from Google Drive API.

    Args:
        filename: Document filename (with or without .gdoc extension)
        max_length: Max content length to fetch (default: CONFIG.max_content_length)

    Returns:
        DocumentData with content, dates, URL, and ownership info
    """
    max_length = max_length or CONFIG.max_content_length
    doc = DocumentData(filename=filename)

    if not DRIVE_API_AVAILABLE:
        doc.content = "[Error: Drive API not available]"
        doc.owned_by_me = False
        return doc

    doc_data = get_doc_content_by_filename(filename, max_length)

    if not doc_data:
        doc.owned_by_me = False
        doc.content = ""
        return doc

    doc.content = doc_data.get("content", "")
    doc.created_date = doc_data.get("createdTime", "")
    doc.modified_date = doc_data.get("modifiedTime", "")
    doc.doc_url = doc_data.get("webViewLink", "")
    doc.owned_by_me = True

    # Handle error content
    if doc.content.startswith("[Error"):
        doc.owned_by_me = True  # We found it, just couldn't export
        doc.content = ""

    return doc


def read_document_by_path(filepath: Path, max_length: int = None) -> DocumentData:
    """Read a Google Doc by its .gdoc file path.

    Extracts filename from path and fetches via Drive API.

    Args:
        filepath: Path to .gdoc file
        max_length: Max content length to fetch

    Returns:
        DocumentData with filepath set
    """
    doc = read_document(filepath.name, max_length)
    doc.filepath = filepath
    return doc


def list_docs(limit: int = 10, folder: str = "root") -> List[Dict]:
    """List Google Docs in Drive.

    Args:
        limit: Maximum number of docs to return
        folder: Folder to list from ("root" for Drive root)

    Returns:
        List of dicts with id, name, createdTime, modifiedTime
    """
    if not DRIVE_API_AVAILABLE:
        return []

    if folder == "root":
        return list_root_docs(limit=limit)

    # For non-root folders, we'd need to implement folder listing
    # For now, only root is supported
    return []


def search_docs(query: str, limit: int = 10) -> List[Dict]:
    """Search for Google Docs by name.

    Args:
        query: Search term (matches document names)
        limit: Maximum results

    Returns:
        List of matching document info dicts
    """
    if not DRIVE_API_AVAILABLE:
        return []

    try:
        service = get_drive_service()
        # Search for docs containing the query in name
        search_query = (
            f"name contains '{query}' "
            "and mimeType = 'application/vnd.google-apps.document' "
            "and 'me' in owners "
            "and trashed = false"
        )

        results = service.files().list(
            q=search_query,
            spaces="drive",
            fields="files(id, name, createdTime, modifiedTime, webViewLink)",
            pageSize=limit,
            orderBy="modifiedTime desc"
        ).execute()

        return results.get("files", [])

    except Exception as e:
        return []


def get_doc_metadata(filename: str) -> Optional[Dict]:
    """Get just metadata for a document (no content).

    Faster than read_document when you only need dates/URL.

    Args:
        filename: Document filename

    Returns:
        Dict with id, name, createdTime, modifiedTime, webViewLink
        or None if not found
    """
    if not DRIVE_API_AVAILABLE:
        return None

    try:
        service = get_drive_service()
        return find_file_by_name(service, filename)
    except Exception:
        return None


def batch_read(filenames: List[str], max_length: int = None) -> List[DocumentData]:
    """Read multiple documents.

    Args:
        filenames: List of filenames to read
        max_length: Max content length per doc

    Returns:
        List of DocumentData objects
    """
    return [read_document(f, max_length) for f in filenames]


def is_available() -> bool:
    """Check if Drive API is available and configured."""
    return DRIVE_API_AVAILABLE


def get_status() -> Dict:
    """Get Drive API status and configuration info."""
    status = {
        "available": DRIVE_API_AVAILABLE,
        "drive_path": str(CONFIG.drive_path),
        "max_content_length": CONFIG.max_content_length
    }

    if DRIVE_API_AVAILABLE:
        try:
            # Test connection
            service = get_drive_service()
            about = service.about().get(fields="user").execute()
            status["connected"] = True
            status["user"] = about.get("user", {}).get("emailAddress", "unknown")
        except Exception as e:
            status["connected"] = False
            status["error"] = str(e)

    return status


# =============================================================================
# CLI
# =============================================================================

def safe_print(text: str):
    """Print text safely, handling encoding issues on Windows."""
    try:
        print(text)
    except UnicodeEncodeError:
        print(text.encode('ascii', 'replace').decode('ascii'))


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(
        description="Read Google Docs content and metadata",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python google_drive_reader.py "My Document.gdoc"  # Read specific document
  python google_drive_reader.py --list 5            # List 5 recent docs
  python google_drive_reader.py --search climate    # Search docs by name
  python google_drive_reader.py --status            # Check API connection
        """
    )
    parser.add_argument("filename", nargs="?", help="Document filename to read")
    parser.add_argument("--list", type=int, metavar="N", help="List N documents from root")
    parser.add_argument("--search", type=str, help="Search documents by name")
    parser.add_argument("--metadata", action="store_true", help="Show only metadata (no content)")
    parser.add_argument("--status", action="store_true", help="Show Drive API status")
    parser.add_argument("--max-length", type=int, default=3000, help="Max content length")
    args = parser.parse_args()

    if args.status:
        status = get_status()
        safe_print(f"Drive API available: {status['available']}")
        safe_print(f"Drive path: {status['drive_path']}")
        if status.get('connected'):
            safe_print(f"Connected as: {status.get('user', 'unknown')}")
        elif status.get('error'):
            safe_print(f"Connection error: {status['error']}")

    elif args.list:
        docs = list_docs(limit=args.list)
        if docs:
            safe_print(f"Recent documents ({len(docs)}):")
            for doc in docs:
                modified = doc.get('modifiedTime', '')[:10]
                safe_print(f"  [{modified}] {doc['name']}")
        else:
            safe_print("No documents found or Drive API not available")

    elif args.search:
        results = search_docs(args.search, limit=10)
        if results:
            safe_print(f"Found {len(results)} documents matching '{args.search}':")
            for doc in results:
                safe_print(f"  - {doc['name']}")
                if doc.get('webViewLink'):
                    safe_print(f"    URL: {doc['webViewLink']}")
        else:
            safe_print(f"No documents found matching: {args.search}")

    elif args.filename:
        if args.metadata:
            meta = get_doc_metadata(args.filename)
            if meta:
                safe_print(f"Filename: {meta.get('name', 'unknown')}")
                safe_print(f"Created: {meta.get('createdTime', 'unknown')[:10]}")
                safe_print(f"Modified: {meta.get('modifiedTime', 'unknown')[:10]}")
                safe_print(f"URL: {meta.get('webViewLink', 'unknown')}")
            else:
                safe_print(f"Document not found: {args.filename}")
        else:
            doc = read_document(args.filename, args.max_length)
            if doc.owned_by_me:
                safe_print(f"Filename: {doc.filename}")
                safe_print(f"Created: {doc.format_date(doc.created_date)}")
                safe_print(f"Modified: {doc.format_date(doc.modified_date)}")
                safe_print(f"URL: {doc.doc_url}")
                safe_print(f"Content length: {doc.content_length} chars")
                safe_print("-" * 50)
                if doc.content:
                    safe_print(doc.content[:2000])
                    if doc.content_length > 2000:
                        safe_print(f"\n... ({doc.content_length - 2000} more chars)")
                else:
                    safe_print("[No content available]")
            else:
                safe_print(f"Document not found or not owned by you: {args.filename}")

    else:
        parser.print_help()
