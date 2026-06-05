# ARCHIVED 2026-03-13: Central config for ehoy scripts. All scripts that depended on this (mapping, Google Drive, Plaid) have been superseded by OpenClaw skills (gog, ibkr) and native agent tools (grep/find). No remaining consumers.

"""
Configuration for ehoy - unified config for navigation, coordination, and data retrieval.

This module provides configuration for:
- Local navigation and coordination (maps, tasks, obsidian)
- External data source retrieval (Google Drive, Twitter, etc.)
- Data classes used by retrieval scripts
"""

import os
from dataclasses import dataclass, field
from pathlib import Path
from typing import Optional

from dotenv import load_dotenv
from anthropic import Anthropic

# Get the project root (parent of scripts/)
PROJECT_ROOT = Path(__file__).parent.parent

# ehoy-data root (sibling repo - for raw data exports)
EHOY_DATA_ROOT = PROJECT_ROOT.parent / "ehoy-data"

# Load environment variables from secrets/.env
load_dotenv(PROJECT_ROOT / "secrets" / ".env")

# =============================================================================
# Configuration
# =============================================================================

@dataclass
class Config:
    """Unified configuration for ehoy navigation and data retrieval"""
    # Local directories
    maps_dir: Path = PROJECT_ROOT / "archive" / "maps"
    obsidian_vault: Path = PROJECT_ROOT
    claude_config: Path = PROJECT_ROOT / ".claude"
    tasks_dir: Path = PROJECT_ROOT / "tasks"

    # External data sources
    drive_path: Path = Path.home() / "Google Drive" / "My Drive"
    ehoy_data_raw: Path = EHOY_DATA_ROOT / "raw"
    ehoy_data_processed: Path = EHOY_DATA_ROOT / "processed"

    # Aliases for backward compatibility
    @property
    def data_dir(self) -> Path:
        """Deprecated: use ehoy_data_processed for classification outputs"""
        return self.ehoy_data_processed / "classification"

    @property
    def ehoy_data_dir(self) -> Path:
        """Deprecated: use ehoy_data_raw or ehoy_data_processed"""
        return self.ehoy_data_raw

    # Model settings
    model: str = "claude-opus-4-5-20251101"

    # Classification settings (for Drive scripts)
    max_content_length: int = 3000
    confidence_threshold: list = field(default_factory=lambda: ["high", "medium"])

    # Map file paths
    @property
    def obsidian_folder_tree_file(self) -> Path:
        return self.maps_dir / "obsidian_vault_folder_tree.txt"

    @property
    def obsidian_file_map_file(self) -> Path:
        return self.maps_dir / "obsidian_vault_file_map.txt"

    @property
    def claude_config_folder_tree_file(self) -> Path:
        return self.maps_dir / "claude_config_folder_tree.txt"

    # Google Drive maps
    @property
    def google_drive_folder_tree_file(self) -> Path:
        return self.maps_dir / "google_drive_folder_tree.txt"

    @property
    def google_drive_file_map_file(self) -> Path:
        return self.maps_dir / "google_drive_file_map.txt"

    # Aliases for backward compatibility with ehoy-data scripts
    @property
    def folder_tree_file(self) -> Path:
        return self.google_drive_folder_tree_file

    @property
    def drive_map_file(self) -> Path:
        return self.google_drive_file_map_file

    # Classification paths
    @property
    def prompt_file(self) -> Path:
        return self.data_dir / "classification_prompt.txt"

    @property
    def summary_log_file(self) -> Path:
        return self.data_dir / "document_summaries.csv"

    @property
    def log_file(self) -> Path:
        return self.data_dir / "classification_log.csv"


CONFIG = Config()

# =============================================================================
# Data Classes (for Google Drive scripts)
# =============================================================================

@dataclass
class DocumentData:
    """Holds document content and metadata.

    Used to pass document information between tools.

    Attributes:
        filename: Document filename (e.g., "notes.gdoc")
        filepath: Local path to .gdoc file (if applicable)
        content: Document text content
        created_date: ISO timestamp of creation
        modified_date: ISO timestamp of last modification
        doc_url: Google Docs web URL
        owned_by_me: Whether current user owns the document
    """
    filename: str
    filepath: Optional[Path] = None
    content: str = ""
    created_date: str = ""
    modified_date: str = ""
    doc_url: str = ""
    owned_by_me: bool = True

    @property
    def content_length(self) -> int:
        return len(self.content) if self.content else 0

    def format_date(self, date_str: str) -> str:
        return date_str[:10] if date_str else "[Unknown]"


@dataclass
class SummaryResult:
    """Holds AI-generated document summary.

    Attributes:
        summary: 2-4 sentence summary of document
        document_type: Type classification (notes, draft, essay, etc.)
        key_topics: List of 3-5 key topics/themes
        time_period_hint: Detected time period or project era
    """
    summary: str = "[No summary available]"
    document_type: str = "unknown"
    key_topics: list = field(default_factory=list)
    time_period_hint: str = ""


@dataclass
class ClassificationResult:
    """Holds document classification result.

    Attributes:
        folder: Target folder path
        confidence: Confidence level (high/medium/low)
        reasoning: AI explanation for classification
    """
    folder: str = "Unsorted"
    confidence: str = "low"
    reasoning: str = "No reasoning provided"

    def meets_threshold(self, threshold: list = None) -> bool:
        threshold = threshold or CONFIG.confidence_threshold
        return self.confidence.lower() in threshold

# =============================================================================
# Anthropic Client (singleton)
# =============================================================================

_client: Optional[Anthropic] = None


def get_anthropic_client() -> Anthropic:
    """Get or create Anthropic client singleton."""
    global _client
    if _client is None:
        api_key = os.getenv("ANTHROPIC_API_KEY")
        if not api_key:
            raise ValueError("ANTHROPIC_API_KEY not found in environment variables")
        _client = Anthropic(api_key=api_key)
    return _client


# =============================================================================
# Utility Functions
# =============================================================================

def parse_json_response(response_text: str) -> dict:
    """Parse JSON from Claude response, handling markdown codeblocks."""
    import json
    text = response_text.strip()

    # Handle markdown codeblocks
    if "```json" in text:
        start = text.find("```json") + 7
        end = text.find("```", start)
        text = text[start:end].strip()
    elif "```" in text:
        start = text.find("```") + 3
        end = text.find("```", start)
        text = text[start:end].strip()

    return json.loads(text)
