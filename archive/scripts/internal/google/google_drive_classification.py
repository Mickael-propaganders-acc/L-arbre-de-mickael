# ARCHIVED 2026-03-13: Google Drive API tools. Superseded by 'gog' skill (gogcli) which provides full Google Workspace CLI access (Drive, Gmail, Calendar, Docs, Sheets).

"""
Document classification using Claude API.

This module classifies documents into the appropriate folder based on
content, metadata, and AI-generated summaries.

Usage:
    from google_drive_classification import classify_document, classify_filename_only

    # Classify with full data
    result = classify_document(doc_data, folder_tree, summary)

    # Classify from filename only
    result = classify_filename_only("Climate meeting notes.gdoc")
"""

from pathlib import Path
from typing import Optional

# Handle both package and direct execution
import sys
# Add ehoy root to path for scripts imports
_ehoy_root = str(Path(__file__).parent.parent.parent.parent)
if _ehoy_root not in sys.path:
    sys.path.insert(0, _ehoy_root)

from scripts.config import (
    CONFIG, DocumentData, SummaryResult, ClassificationResult,
    get_anthropic_client, parse_json_response
)


def load_classification_prompt() -> str:
    """Load classification prompt from file."""
    if CONFIG.prompt_file.exists():
        return CONFIG.prompt_file.read_text(encoding="utf-8")
    raise FileNotFoundError(f"Classification prompt not found at {CONFIG.prompt_file}")


def classify_document(doc: DocumentData,
                      folder_tree: str,
                      summary: Optional[SummaryResult] = None) -> ClassificationResult:
    """Classify a document using Claude API.

    Args:
        doc: Document data with content and metadata
        folder_tree: Current folder tree string
        summary: Optional pre-generated summary

    Returns:
        ClassificationResult with folder, confidence, and reasoning
    """
    summary = summary or SummaryResult()
    prompt_template = load_classification_prompt()

    prompt = prompt_template.format(
        filename=doc.filename,
        created_date=doc.format_date(doc.created_date),
        modified_date=doc.format_date(doc.modified_date),
        folder_tree=folder_tree or "[Not available]",
        summary=summary.summary,
        document_type=summary.document_type,
        key_topics=", ".join(summary.key_topics) if summary.key_topics else "[None]",
        time_period_hint=summary.time_period_hint or "[None]",
        content=doc.content[:CONFIG.max_content_length] if doc.content else "[Filename only - content not available]"
    )

    try:
        client = get_anthropic_client()
        message = client.messages.create(
            model=CONFIG.model,
            max_tokens=500,
            messages=[{"role": "user", "content": prompt}]
        )
        data = parse_json_response(message.content[0].text)
        return ClassificationResult(
            folder=data.get("folder", "Unsorted"),
            confidence=data.get("confidence", "low"),
            reasoning=data.get("reasoning", "")
        )
    except Exception as e:
        return ClassificationResult(reasoning=f"Error: {e}")


def classify_filename_only(filename: str,
                           folder_tree: str = "") -> ClassificationResult:
    """Classify a document based on filename only.

    Convenience function for when content is not available.

    Args:
        filename: Document filename
        folder_tree: Current folder tree string

    Returns:
        ClassificationResult
    """
    doc = DocumentData(filename=filename)
    return classify_document(doc, folder_tree)


def batch_classify(docs: list[DocumentData],
                   folder_tree: str,
                   summaries: Optional[list[SummaryResult]] = None,
                   callback: Optional[callable] = None) -> list[ClassificationResult]:
    """Classify multiple documents.

    Args:
        docs: List of DocumentData objects
        folder_tree: Current folder tree string
        summaries: Optional list of pre-generated summaries (same order as docs)
        callback: Optional callback(doc, result) called after each classification

    Returns:
        List of ClassificationResults in same order as input docs
    """
    results = []
    summaries = summaries or [None] * len(docs)

    for doc, summary in zip(docs, summaries):
        result = classify_document(doc, folder_tree, summary)
        results.append(result)
        if callback:
            callback(doc, result)

    return results


def get_folder_suggestion(filename: str,
                          content: str = "",
                          folder_tree: str = "") -> str:
    """Quick utility to get just the folder suggestion for a document.

    Args:
        filename: Document filename
        content: Optional document content
        folder_tree: Optional folder tree

    Returns:
        Suggested folder path string
    """
    doc = DocumentData(filename=filename, content=content)
    result = classify_document(doc, folder_tree)
    return result.folder


if __name__ == "__main__":
    # CLI usage
    import argparse
    from google_drive_folder_tree import get_folder_tree

    parser = argparse.ArgumentParser(description="Classify documents")
    parser.add_argument("filename", nargs='?', help="Filename to classify")
    parser.add_argument("--content", type=str, help="Document content")
    args = parser.parse_args()

    if args.filename:
        print(f"Classifying: {args.filename}")

        # Get current folder tree
        tree = get_folder_tree()

        doc = DocumentData(
            filename=args.filename,
            content=args.content or ""
        )

        result = classify_document(doc, tree)
        print(f"\nFolder: {result.folder}")
        print(f"Confidence: {result.confidence}")
        print(f"Reasoning: {result.reasoning}")
    else:
        parser.print_help()
