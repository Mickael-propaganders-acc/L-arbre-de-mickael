# ARCHIVED 2026-03-13: Google Drive API tools. Superseded by 'gog' skill (gogcli) which provides full Google Workspace CLI access (Drive, Gmail, Calendar, Docs, Sheets).

"""
Google Drive File Classifier
Classifies files from Google Drive into appropriate folders using Claude API.

This is the main orchestrator script that uses modular components:
- google_drive_folder_tree: Folder structure management
- google_drive_summaries: Document registry (stateful)
- google_drive_log: Migration audit trail (temporal)
- google_drive_summarizer: AI summary generation
- google_drive_classification: AI classification
- google_drive_file_mover: File operations
- google_drive_api: Google Drive API integration
"""

import argparse
import sys
from pathlib import Path
from typing import Optional

# Handle both package and direct execution
# Add ehoy root to path for scripts imports
_ehoy_root = str(Path(__file__).parent.parent.parent.parent)
if _ehoy_root not in sys.path:
    sys.path.insert(0, _ehoy_root)

if __name__ == "__main__" or __package__ is None:
    from scripts.config import CONFIG, DocumentData, SummaryResult, ClassificationResult
    from scripts.google_drive_folder_tree import update_folder_tree, get_folder_tree, update_drive_map
    from scripts.google_drive_summaries import add_or_update_summary
    from scripts.google_drive_log import initialize_log, log_action
    from scripts.google_drive_summarizer import generate_summary
    from scripts.google_drive_classification import classify_document
    from scripts.google_drive_file_mover import get_unclassified_files, count_unclassified_files, move_file
    from scripts.google_drive_api import get_doc_content_by_filename
    DRIVE_API_AVAILABLE = True
else:
    from .config import CONFIG, DocumentData, SummaryResult, ClassificationResult
    from .google_drive_folder_tree import update_folder_tree, get_folder_tree, update_drive_map
    from .google_drive_summaries import add_or_update_summary
    from .google_drive_log import initialize_log, log_action
    from .google_drive_summarizer import generate_summary
    from .google_drive_classification import classify_document
    from .google_drive_file_mover import get_unclassified_files, count_unclassified_files, move_file
    try:
        from .google_drive_api import get_doc_content_by_filename
        DRIVE_API_AVAILABLE = True
    except ImportError:
        DRIVE_API_AVAILABLE = False


# =============================================================================
# Core Processing Functions
# =============================================================================

def fetch_document_data(filepath: Path, use_content: bool) -> DocumentData:
    """Fetch document content and metadata from Drive API.

    Args:
        filepath: Path to the .gdoc file
        use_content: Whether to fetch content via Drive API

    Returns:
        DocumentData with content and metadata (if available)
    """
    doc = DocumentData(filename=filepath.name, filepath=filepath)

    if not use_content or not DRIVE_API_AVAILABLE:
        return doc

    print("  Fetching content via Drive API...")
    doc_data = get_doc_content_by_filename(filepath.name, CONFIG.max_content_length)

    if not doc_data:
        print("  Could not find document in Drive (may not be owned by you)")
        doc.owned_by_me = False
        return doc

    doc.content = doc_data.get("content", "")
    doc.created_date = doc_data.get("createdTime", "")
    doc.modified_date = doc_data.get("modifiedTime", "")
    doc.doc_url = doc_data.get("webViewLink", "")
    doc.owned_by_me = True

    if doc.content and not doc.content.startswith("[Error"):
        print(f"  Content: {doc.content_length} chars | Created: {doc.format_date(doc.created_date)} | Modified: {doc.format_date(doc.modified_date)}")
    else:
        print(f"  Could not fetch content: {doc.content}")
        doc.content = ""

    return doc


def process_file(filepath: Path, folder_tree: str, use_content: bool, dry_run: bool) -> None:
    """Process a single file: fetch, summarize, classify, move.

    Args:
        filepath: Path to file
        folder_tree: Current folder tree string
        use_content: Whether to use content-based classification
        dry_run: If True, don't actually move files
    """
    filename = filepath.name
    print(f"\nFile: {filename}")
    log_action("classify_start", filename=filename, filepath=str(filepath))

    try:
        # Fetch document data
        doc = fetch_document_data(filepath, use_content)

        # Generate summary (works with or without content)
        summary = SummaryResult()
        if use_content:
            print("  Generating summary...")
            summary = generate_summary(doc)
            if summary.summary:
                print(f"  Summary: {summary.summary[:100]}...")
                print(f"  Type: {summary.document_type} | Topics: {', '.join(summary.key_topics)}")

        # If not owned by user, force to Unsorted but still summarize
        if not doc.owned_by_me:
            result = ClassificationResult(
                folder="Unsorted",
                confidence="low",
                reasoning="Document not owned by user - cannot access content for accurate classification"
            )
            print(f"  Folder: {result.folder} (not owned by user)")
            print(f"  Confidence: {result.confidence}")
            print(f"  Reasoning: {result.reasoning}")
        else:
            # Classify
            result = classify_document(doc, folder_tree, summary)
            print(f"  Folder: {result.folder}")
            print(f"  Confidence: {result.confidence}")
            print(f"  Reasoning: {result.reasoning}")

        log_action("classify_complete", filename=filename, filepath=str(filepath),
                   folder=result.folder, confidence=result.confidence,
                   reasoning=result.reasoning, content_length=doc.content_length)

        # Determine final folder
        final_folder = result.folder if result.meets_threshold() else "Unsorted"

        # Update document summaries registry
        if use_content:
            add_or_update_summary(doc, summary, final_folder)

        # Move file
        if dry_run:
            msg = f"Would move to {'Unsorted (low confidence)' if not result.meets_threshold() else result.folder}"
            print(f"  [DRY RUN] {msg}")
            log_action("dry_run", filename=filename, filepath=str(filepath), folder=result.folder)
        else:
            move_result = move_file(filepath, result.folder, result.confidence)
            if move_result["success"]:
                folder_msg = "Unsorted (low confidence)" if move_result["low_confidence"] else move_result["message"]
                print(f"  [MOVED] {folder_msg}")
                log_action("move_complete", filename=filename,
                           filepath=move_result["new_path"], folder=final_folder)
            else:
                print(f"  [ERROR] {move_result['message']}")
                log_action("move_error", filename=filename, filepath=str(filepath),
                           folder=result.folder, error=move_result["message"])

    except Exception as e:
        print(f"  Error: {e}")
        log_action("classify_error", filename=filename, filepath=str(filepath), error=str(e))


def run_preprocessing():
    """Run preprocessing steps before classification.

    Updates folder tree and initializes logs.
    Returns the current folder tree string.
    """
    initialize_log()
    log_action("script_started")

    print("Updating folder tree...")
    folder_tree = update_folder_tree()
    print(f"Folder tree saved to {CONFIG.folder_tree_file}")

    return folder_tree


def run_classification(files: list[Path], folder_tree: str,
                       use_content: bool, dry_run: bool) -> None:
    """Run classification on a list of files.

    Args:
        files: List of file paths to process
        folder_tree: Current folder tree
        use_content: Whether to use content-based classification
        dry_run: If True, don't actually move files
    """
    mode = "content + filename" if use_content else "filename-only"
    print(f"\nProcessing {len(files)} file(s) using {mode} classification...")
    if dry_run:
        print("[DRY RUN - files will not be moved]")
    print("-" * 50)

    for filepath in files:
        process_file(filepath, folder_tree, use_content, dry_run)

    log_action("script_completed")

    # Update drive map after classification
    print("\nUpdating drive file map...")
    update_drive_map()
    print(f"Drive map saved to {CONFIG.drive_map_file}")

    print("\n" + "=" * 50)
    print("Classification complete!")
    print(f"  Action log: {CONFIG.log_file}")
    print(f"  Summary log: {CONFIG.summary_log_file}")
    print(f"  Drive map: {CONFIG.drive_map_file}")


# =============================================================================
# Main
# =============================================================================

def main():
    """Main entry point."""
    parser = argparse.ArgumentParser(
        description="Classify Google Drive files using Claude API",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python google_drive_classifier.py --content --limit 5   # Process 5 files with content
  python google_drive_classifier.py --limit 10 --dry-run  # Dry run 10 files, filename only
  python google_drive_classifier.py --content             # Process 1 file with content
        """
    )
    parser.add_argument("--content", action="store_true",
                        help="Read document content via Drive API")
    parser.add_argument("--limit", type=int, default=1,
                        help="Number of files to process (default: 1)")
    parser.add_argument("--dry-run", action="store_true",
                        help="Classify without moving files")
    args = parser.parse_args()

    # Run preprocessing
    folder_tree = run_preprocessing()

    print("\nGoogle Drive File Classifier")
    print("=" * 50)

    # Check Drive API
    use_content = args.content
    if use_content and not DRIVE_API_AVAILABLE:
        print("\n[WARNING] Drive API not available. Falling back to filename-only.\n")
        use_content = False

    # Get files
    total = count_unclassified_files()
    print(f"\nTotal unclassified .gdoc files (in root): {total}")

    files = get_unclassified_files(limit=args.limit)
    if not files:
        print(f"No unclassified .gdoc files found in {CONFIG.drive_path}")
        log_action("info", error="No unclassified files found")
        return

    # Run classification
    run_classification(files, folder_tree, use_content, args.dry_run)


if __name__ == "__main__":
    main()
