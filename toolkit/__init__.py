"""
ehoy - Toolkit Package

A collection of tools for navigating and managing personal data,
starting with Google Drive integration.

This package provides modular tools that can be used independently
or composed together for complex operations.

Core Tools:
- config: Shared configuration and data classes
- google_drive_api: Low-level Google Drive API operations
- google_drive_reader: High-level document reading interface
- google_drive_folder_tree: Folder structure and file map management
- google_drive_summaries: Document registry (searchable, stateful)
- google_drive_log: Migration audit trail (temporal)
- google_drive_summarizer: AI-powered document summarization
- google_drive_classification: AI-powered document classification
- google_drive_file_mover: File discovery and movement operations

Tasks:
- google_drive_classifier: Orchestrates document classification workflow
"""

# Core configuration
from .config import (
    CONFIG,
    DocumentData,
    SummaryResult,
    ClassificationResult,
    get_anthropic_client,
    parse_json_response
)

# Drive operations
from .google_drive_reader import (
    read_document,
    read_document_by_path,
    list_docs,
    search_docs,
    get_doc_metadata,
    batch_read,
    is_available as drive_is_available,
    get_status as drive_get_status
)

# Folder and file mapping
from .google_drive_folder_tree import (
    update_folder_tree,
    get_folder_tree,
    update_drive_map,
    get_drive_map,
    get_drive_map_timestamp,
    update_all_maps,
    get_subfolders,
    folder_exists,
    list_all_folders,
    list_files_in_folder,
    search_files
)

# Document registry
from .google_drive_summaries import (
    load_summaries,
    get_summary,
    add_or_update_summary,
    search_by_topic,
    search_by_folder,
    get_all_topics,
    get_stats as get_summary_stats
)

# Classification log
from .google_drive_log import (
    initialize_log,
    log_action,
    load_all_actions,
    get_recent_actions,
    get_actions_for_file,
    get_move_history,
    get_errors,
    get_session_summary,
    get_stats as get_log_stats
)

# AI operations
from .google_drive_summarizer import (
    generate_summary,
    generate_summary_from_filename,
    batch_summarize
)

from .google_drive_classification import (
    classify_document,
    classify_filename_only,
    batch_classify,
    get_folder_suggestion
)

# File operations
from .google_drive_file_mover import (
    get_unclassified_files,
    count_unclassified_files,
    move_file,
    move_to_unsorted,
    get_file_location
)

__version__ = "0.1.0"
__all__ = [
    # Config
    "CONFIG", "DocumentData", "SummaryResult", "ClassificationResult",
    "get_anthropic_client", "parse_json_response",
    # Drive
    "read_document", "read_document_by_path", "list_docs", "search_docs",
    "get_doc_metadata", "batch_read", "drive_is_available", "drive_get_status",
    # Folder/File maps
    "update_folder_tree", "get_folder_tree", "update_drive_map", "get_drive_map",
    "get_drive_map_timestamp", "update_all_maps", "get_subfolders", "folder_exists",
    "list_all_folders", "list_files_in_folder", "search_files",
    # Summaries
    "load_summaries", "get_summary", "add_or_update_summary", "search_by_topic",
    "search_by_folder", "get_all_topics", "get_summary_stats",
    # Log
    "initialize_log", "log_action", "load_all_actions", "get_recent_actions",
    "get_actions_for_file", "get_move_history", "get_errors", "get_session_summary",
    "get_log_stats",
    # AI
    "generate_summary", "generate_summary_from_filename", "batch_summarize",
    "classify_document", "classify_filename_only", "batch_classify", "get_folder_suggestion",
    # File ops
    "get_unclassified_files", "count_unclassified_files", "move_file",
    "move_to_unsorted", "get_file_location",
]
