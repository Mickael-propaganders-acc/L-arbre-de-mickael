# ARCHIVED 2026-03-13: Google Drive API tools. Superseded by 'gog' skill (gogcli) which provides full Google Workspace CLI access (Drive, Gmail, Calendar, Docs, Sheets).

"""
Document summarization using Claude API.

This module generates detailed summaries of documents for classification
and registry purposes.

Usage:
    from google_drive_summarizer import generate_summary, generate_summary_from_filename

    # Summarize a document
    summary = generate_summary(doc_data)

    # Summarize from filename only (when content unavailable)
    summary = generate_summary_from_filename("Meeting notes Jan 2024.gdoc")
"""

from typing import Optional

# Handle both package and direct execution
import sys
from pathlib import Path
# Add ehoy root to path for scripts imports
_ehoy_root = str(Path(__file__).parent.parent.parent.parent)
if _ehoy_root not in sys.path:
    sys.path.insert(0, _ehoy_root)

from scripts.config import (
    CONFIG, DocumentData, SummaryResult,
    get_anthropic_client, parse_json_response
)


# =============================================================================
# Prompts
# =============================================================================

SUMMARY_PROMPT = """Analyze this Google Doc and provide a detailed summary.

Filename: {filename}
Created: {created_date}
Last Modified: {modified_date}
Content (first 3000 chars):
{content}

Provide a JSON response with:
1. "summary": A detailed 2-4 sentence summary of what this document is about, its purpose, and key content
2. "document_type": The type of document (e.g., "notes", "draft", "planning doc", "meeting notes", "essay", "list", "transcript", "research", "application", "personal reflection", etc.)
3. "key_topics": Array of 3-5 key topics/themes in the document
4. "time_period_hint": If the content suggests a specific time period or project era, note it (e.g., "2019-2020 climate activism", "SMU coursework", "job application 2024")

Output JSON only, no markdown codeblocks:
{{"summary": "...", "document_type": "...", "key_topics": ["...", "..."], "time_period_hint": "..."}}"""


FILENAME_ONLY_PROMPT = """Analyze this Google Doc filename and infer what the document might be about.

Filename: {filename}
Created: {created_date}
Last Modified: {modified_date}

Note: Document content is not available (file may not be owned by user).

Based on the filename alone, provide your best inference:
1. "summary": A brief 1-2 sentence inference about what this document likely contains based on the filename
2. "document_type": The likely type of document
3. "key_topics": Array of 2-3 likely topics/themes based on filename keywords
4. "time_period_hint": If the filename suggests a time period, note it

Output JSON only, no markdown codeblocks:
{{"summary": "...", "document_type": "...", "key_topics": ["...", "..."], "time_period_hint": "..."}}"""


# =============================================================================
# Functions
# =============================================================================

def generate_summary(doc: DocumentData) -> SummaryResult:
    """Generate a detailed summary of a document using Claude.

    Args:
        doc: Document data with content

    Returns:
        SummaryResult with summary, type, topics, and time hint
    """
    # If no content, fall back to filename-only summary
    if not doc.content or doc.content.startswith("[Error"):
        return generate_summary_from_filename(
            doc.filename,
            doc.format_date(doc.created_date),
            doc.format_date(doc.modified_date)
        )

    prompt = SUMMARY_PROMPT.format(
        filename=doc.filename,
        created_date=doc.format_date(doc.created_date),
        modified_date=doc.format_date(doc.modified_date),
        content=doc.content[:CONFIG.max_content_length]
    )

    try:
        client = get_anthropic_client()
        message = client.messages.create(
            model=CONFIG.model,
            max_tokens=500,
            messages=[{"role": "user", "content": prompt}]
        )
        data = parse_json_response(message.content[0].text)
        return SummaryResult(
            summary=data.get("summary", ""),
            document_type=data.get("document_type", "unknown"),
            key_topics=data.get("key_topics", []),
            time_period_hint=data.get("time_period_hint", "")
        )
    except Exception as e:
        return SummaryResult(summary=f"[Error generating summary: {e}]")


def generate_summary_from_filename(filename: str,
                                   created_date: str = "[Unknown]",
                                   modified_date: str = "[Unknown]") -> SummaryResult:
    """Generate an inferred summary from filename only.

    Used when document content is not available (e.g., not owned by user).

    Args:
        filename: Document filename
        created_date: Created date string
        modified_date: Modified date string

    Returns:
        SummaryResult with inferred information
    """
    prompt = FILENAME_ONLY_PROMPT.format(
        filename=filename,
        created_date=created_date,
        modified_date=modified_date
    )

    try:
        client = get_anthropic_client()
        message = client.messages.create(
            model=CONFIG.model,
            max_tokens=300,
            messages=[{"role": "user", "content": prompt}]
        )
        data = parse_json_response(message.content[0].text)
        return SummaryResult(
            summary=data.get("summary", "") + " [Inferred from filename]",
            document_type=data.get("document_type", "unknown"),
            key_topics=data.get("key_topics", []),
            time_period_hint=data.get("time_period_hint", "")
        )
    except Exception as e:
        return SummaryResult(summary=f"[Error: {e}]")


def batch_summarize(docs: list[DocumentData],
                    callback: Optional[callable] = None) -> list[SummaryResult]:
    """Summarize multiple documents.

    Args:
        docs: List of DocumentData objects
        callback: Optional callback(doc, summary) called after each summary

    Returns:
        List of SummaryResults in same order as input docs
    """
    results = []
    for doc in docs:
        summary = generate_summary(doc)
        results.append(summary)
        if callback:
            callback(doc, summary)
    return results


if __name__ == "__main__":
    # CLI usage
    import argparse

    parser = argparse.ArgumentParser(description="Summarize documents")
    parser.add_argument("filename", nargs='?', help="Filename to summarize")
    parser.add_argument("--content", type=str, help="Document content (for testing)")
    args = parser.parse_args()

    if args.filename:
        doc = DocumentData(
            filename=args.filename,
            content=args.content or ""
        )
        print(f"Summarizing: {args.filename}")
        summary = generate_summary(doc)
        print(f"\nSummary: {summary.summary}")
        print(f"Type: {summary.document_type}")
        print(f"Topics: {', '.join(summary.key_topics)}")
        print(f"Time hint: {summary.time_period_hint}")
    else:
        parser.print_help()
