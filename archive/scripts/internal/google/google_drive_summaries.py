# ARCHIVED 2026-03-13: Google Drive API tools. Superseded by 'gog' skill (gogcli) which provides full Google Workspace CLI access (Drive, Gmail, Calendar, Docs, Sheets).

"""
Document summaries registry - up-to-date log of document locations, links, and topics.

This module manages the document summaries CSV as a stateful registry that can be
queried and updated. Unlike the classification log (append-only), this registry
updates existing entries when documents are re-processed.

Usage:
    from google_drive_summaries import (
        load_summaries, get_summary, add_or_update_summary,
        search_by_topic, search_by_folder
    )

    # Load all summaries
    summaries = load_summaries()

    # Get a specific document
    doc = get_summary(filename="my_doc.gdoc")
    doc = get_summary(url="https://docs.google.com/...")

    # Add or update a summary
    add_or_update_summary(doc_data, summary_result, folder)

    # Search
    results = search_by_topic("climate")
    results = search_by_folder("Work/Job/HUD")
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

from scripts.config import CONFIG, DocumentData, SummaryResult


# CSV columns
COLUMNS = [
    'timestamp', 'filename', 'document_url', 'created_date',
    'modified_date', 'document_type', 'key_topics',
    'time_period_hint', 'summary', 'classified_folder'
]


def _ensure_file_exists():
    """Ensure the summaries file exists with headers."""
    if not CONFIG.summary_log_file.exists():
        CONFIG.summary_log_file.parent.mkdir(parents=True, exist_ok=True)
        with open(CONFIG.summary_log_file, 'w', newline='', encoding='utf-8') as f:
            csv.writer(f).writerow(COLUMNS)


def load_summaries() -> List[Dict]:
    """Load all document summaries from CSV.

    Returns:
        List of dicts with summary data
    """
    _ensure_file_exists()

    summaries = []
    with open(CONFIG.summary_log_file, 'r', newline='', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            # Parse key_topics back to list
            if row.get('key_topics'):
                row['key_topics'] = row['key_topics'].split('|')
            else:
                row['key_topics'] = []
            summaries.append(row)

    return summaries


def get_summary(filename: Optional[str] = None,
                url: Optional[str] = None) -> Optional[Dict]:
    """Get a specific document summary by filename or URL.

    Args:
        filename: Document filename (e.g., "my_doc.gdoc")
        url: Document URL

    Returns:
        Summary dict or None if not found
    """
    summaries = load_summaries()

    for s in summaries:
        if filename and s.get('filename') == filename:
            return s
        if url and s.get('document_url') == url:
            return s

    return None


def add_or_update_summary(doc: DocumentData, summary: SummaryResult,
                          folder: str) -> None:
    """Add or update a document summary in the registry.

    If a document with the same URL or filename exists, it will be updated.
    Otherwise, a new entry is added.

    Args:
        doc: Document data
        summary: Summary result
        folder: Classified folder path
    """
    summaries = load_summaries()

    # Create new record
    new_record = {
        'timestamp': datetime.now().isoformat(),
        'filename': doc.filename,
        'document_url': doc.doc_url,
        'created_date': doc.format_date(doc.created_date),
        'modified_date': doc.format_date(doc.modified_date),
        'document_type': summary.document_type,
        'key_topics': summary.key_topics,  # Keep as list for now
        'time_period_hint': summary.time_period_hint,
        'summary': summary.summary,
        'classified_folder': folder
    }

    # Find existing entry by URL (primary) or filename (fallback)
    existing_idx = None
    for i, s in enumerate(summaries):
        if doc.doc_url and s.get('document_url') == doc.doc_url:
            existing_idx = i
            break
        if s.get('filename') == doc.filename:
            existing_idx = i
            break

    if existing_idx is not None:
        summaries[existing_idx] = new_record
    else:
        summaries.append(new_record)

    # Write back
    _write_summaries(summaries)


def _write_summaries(summaries: List[Dict]) -> None:
    """Write all summaries back to CSV."""
    with open(CONFIG.summary_log_file, 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow(COLUMNS)

        for s in summaries:
            # Convert key_topics list back to string
            topics = s.get('key_topics', [])
            if isinstance(topics, list):
                topics = '|'.join(topics)

            writer.writerow([
                s.get('timestamp', ''),
                s.get('filename', ''),
                s.get('document_url', ''),
                s.get('created_date', ''),
                s.get('modified_date', ''),
                s.get('document_type', ''),
                topics,
                s.get('time_period_hint', ''),
                s.get('summary', ''),
                s.get('classified_folder', '')
            ])


def search_by_topic(query: str, case_sensitive: bool = False) -> List[Dict]:
    """Search summaries by topic keywords.

    Args:
        query: Search term
        case_sensitive: Whether search is case-sensitive

    Returns:
        List of matching summaries
    """
    summaries = load_summaries()
    results = []

    q = query if case_sensitive else query.lower()

    for s in summaries:
        topics = s.get('key_topics', [])
        if isinstance(topics, str):
            topics = topics.split('|')

        # Check topics
        for topic in topics:
            t = topic if case_sensitive else topic.lower()
            if q in t:
                results.append(s)
                break
        else:
            # Also check summary text
            summary_text = s.get('summary', '')
            st = summary_text if case_sensitive else summary_text.lower()
            if q in st:
                results.append(s)

    return results


def search_by_folder(folder_path: str, exact: bool = False) -> List[Dict]:
    """Search summaries by classified folder.

    Args:
        folder_path: Folder path to search for
        exact: If True, only exact matches; if False, includes subfolders

    Returns:
        List of matching summaries
    """
    summaries = load_summaries()
    results = []

    for s in summaries:
        classified = s.get('classified_folder', '')
        if exact:
            if classified == folder_path:
                results.append(s)
        else:
            if classified.startswith(folder_path):
                results.append(s)

    return results


def get_all_topics() -> List[str]:
    """Get all unique topics across all summaries.

    Returns:
        Sorted list of unique topic strings
    """
    summaries = load_summaries()
    topics = set()

    for s in summaries:
        doc_topics = s.get('key_topics', [])
        if isinstance(doc_topics, str):
            doc_topics = doc_topics.split('|')
        topics.update(doc_topics)

    return sorted(topics)


def get_stats() -> Dict:
    """Get statistics about the document registry.

    Returns:
        Dict with counts and breakdowns
    """
    summaries = load_summaries()

    folders = {}
    doc_types = {}

    for s in summaries:
        folder = s.get('classified_folder', 'Unknown')
        folders[folder] = folders.get(folder, 0) + 1

        doc_type = s.get('document_type', 'unknown')
        doc_types[doc_type] = doc_types.get(doc_type, 0) + 1

    return {
        'total_documents': len(summaries),
        'by_folder': folders,
        'by_type': doc_types
    }


if __name__ == "__main__":
    # CLI usage
    import argparse

    parser = argparse.ArgumentParser(description="Query document summaries registry")
    parser.add_argument("--list", action="store_true", help="List all documents")
    parser.add_argument("--search", type=str, help="Search by topic/content")
    parser.add_argument("--folder", type=str, help="List documents in folder")
    parser.add_argument("--topics", action="store_true", help="List all topics")
    parser.add_argument("--stats", action="store_true", help="Show statistics")
    parser.add_argument("--get", type=str, help="Get summary for specific filename")
    args = parser.parse_args()

    if args.list:
        summaries = load_summaries()
        for s in summaries:
            print(f"{s['filename']}: {s['classified_folder']}")
    elif args.search:
        results = search_by_topic(args.search)
        print(f"Found {len(results)} results for '{args.search}':")
        for r in results:
            print(f"  - {r['filename']}: {r['summary'][:100]}...")
    elif args.folder:
        results = search_by_folder(args.folder)
        print(f"Documents in '{args.folder}':")
        for r in results:
            print(f"  - {r['filename']}")
    elif args.topics:
        topics = get_all_topics()
        print(f"All topics ({len(topics)}):")
        for t in topics:
            print(f"  - {t}")
    elif args.stats:
        stats = get_stats()
        print(f"Total documents: {stats['total_documents']}")
        print("\nBy folder:")
        for folder, count in sorted(stats['by_folder'].items()):
            print(f"  {folder}: {count}")
        print("\nBy type:")
        for dtype, count in sorted(stats['by_type'].items()):
            print(f"  {dtype}: {count}")
    elif args.get:
        doc = get_summary(filename=args.get)
        if doc:
            print(f"Filename: {doc['filename']}")
            print(f"URL: {doc['document_url']}")
            print(f"Folder: {doc['classified_folder']}")
            print(f"Type: {doc['document_type']}")
            print(f"Topics: {', '.join(doc['key_topics'])}")
            print(f"Summary: {doc['summary']}")
        else:
            print(f"No summary found for: {args.get}")
    else:
        parser.print_help()
