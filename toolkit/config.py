"""
Shared configuration and data classes for ehoy.

This module provides configuration, data classes, and utility functions
used across all tools in the package.
"""

import os
from dataclasses import dataclass, field
from pathlib import Path
from typing import Optional

from dotenv import load_dotenv
from anthropic import Anthropic

# Get the project root (parent of toolkit/)
PROJECT_ROOT = Path(__file__).parent.parent

# Load environment variables from secrets/.env
load_dotenv(PROJECT_ROOT / "secrets" / ".env")

# =============================================================================
# Configuration
# =============================================================================

@dataclass
class Config:
    """Application configuration"""
    drive_path: Path = Path("G:\\My Drive")
    data_dir: Path = PROJECT_ROOT / "data"
    max_content_length: int = 3000
    confidence_threshold: list = field(default_factory=lambda: ["high", "medium"])
    model: str = "claude-opus-4-5-20251101"

    @property
    def prompt_file(self) -> Path:
        return self.data_dir / "classification_prompt.txt"

    @property
    def folder_tree_file(self) -> Path:
        return self.data_dir / "folder_tree.txt"

    @property
    def drive_map_file(self) -> Path:
        return self.data_dir / "drive_file_map.txt"

    @property
    def summary_log_file(self) -> Path:
        return self.data_dir / "document_summaries.csv"

    @property
    def log_file(self) -> Path:
        return self.data_dir / "classification_log.csv"


CONFIG = Config()

# =============================================================================
# Data Classes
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
