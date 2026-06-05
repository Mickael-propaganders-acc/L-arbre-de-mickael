# ARCHIVED 2026-03-13: Package init for scripts/. All scripts superseded by OpenClaw skills and native agent tools. No remaining consumers.

"""
ehoy - Scripts Package (Metacognition Layer)

Unified tools for navigation, coordination, task management, and data retrieval.

Core Tools:
- config: Unified configuration (paths, model settings, data classes)
- mapping_utils: Shared utilities for filesystem mapping
- obsidian_mapping_*: ehoy structure mapping
- claude_config_mapping_*: .claude config structure mapping
- update_all_maps: Single trigger for all map updates
- task_manager: Task archive and management
- check_claude_code_logs: CC session log checker
- get_session_id: Session ID extraction utility

Data Retrieval (internal/):
- internal/google/: Google Drive API tools
- internal/twitter/: Twitter export analysis

Scheduler:
- Daily review: Nightly CC headless runs (via launchd/cron)
- Legacy PowerShell scripts archived in archive/legacy-daily-review/
"""

# Core configuration
from .config import (
    CONFIG,
    get_anthropic_client,
    parse_json_response
)

# Mapping utilities
from .mapping_utils import (
    generate_folder_tree,
    generate_file_map,
    get_timestamp_from_map,
    safe_print
)

# Obsidian mapping
from .obsidian_mapping_folder_tree import (
    update as update_obsidian_folder_tree,
    get as get_obsidian_folder_tree,
    get_timestamp as get_obsidian_folder_tree_timestamp
)

from .obsidian_mapping_file_map import (
    update as update_obsidian_file_map,
    get as get_obsidian_file_map,
    get_timestamp as get_obsidian_file_map_timestamp
)

# Combined map updates
from .update_all_maps import (
    update_obsidian_maps,
    update_all as update_all_maps,
    get_all_timestamps
)

__version__ = "0.1.0"
__all__ = [
    # Config
    "CONFIG", "get_anthropic_client", "parse_json_response",
    # Mapping utilities
    "generate_folder_tree", "generate_file_map", "get_timestamp_from_map", "safe_print",
    # Obsidian mapping
    "update_obsidian_folder_tree", "get_obsidian_folder_tree", "get_obsidian_folder_tree_timestamp",
    "update_obsidian_file_map", "get_obsidian_file_map", "get_obsidian_file_map_timestamp",
    # Combined maps
    "update_obsidian_maps", "update_all_maps", "get_all_timestamps",
]
