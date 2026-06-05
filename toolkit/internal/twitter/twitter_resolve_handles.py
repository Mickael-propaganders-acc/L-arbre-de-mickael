"""
Twitter Handle → User ID Resolver

Extracts handle → ID mappings from Twitter data export.
Primary source: tweets.js user_mentions entities.

Usage:
    python twitter_resolve_handles.py @handle       # Resolve specific handle
    python twitter_resolve_handles.py --build       # Rebuild cache from export
    python twitter_resolve_handles.py --stats       # Show cache statistics

Location: ehoy/toolkit/internal/twitter/
Data: ehoy-data/raw/twitter/
Output: ehoy-data/raw/twitter/handle_to_id.json
"""
import json
import re
import sys
import argparse
import io
from pathlib import Path
from collections import defaultdict

# Fix Windows console encoding for emoji/Unicode output
if sys.platform == 'win32':
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')

# ehoy root and ehoy-data root
EHOY_ROOT = Path(__file__).parent.parent.parent.parent
EHOY_DATA_ROOT = EHOY_ROOT.parent / "ehoy-data"

# Paths
DATA_ROOT = EHOY_DATA_ROOT / "raw" / "twitter"

# Auto-detect export directory
EXPORT_DIR = None
for d in DATA_ROOT.iterdir():
    if d.is_dir() and d.name.startswith("twitter-"):
        EXPORT_DIR = d
        break

if not EXPORT_DIR:
    raise FileNotFoundError("No Twitter export directory found in ehoy-data/raw/twitter/")

TWEETS_FILE = EXPORT_DIR / "data" / "tweets.js"
CACHE_FILE = DATA_ROOT / "handle_to_id.json"

MY_ID = "969181169408385025"  # @menhguin


def extract_user_mentions_streaming(tweets_path: Path) -> dict:
    """
    Extract user_mentions from tweets.js using streaming regex.
    Handles large files without loading entire JSON into memory.

    Returns dict: {handle_lower: {"id": id_str, "name": display_name, "handle": original_case}}
    """
    # Pattern to match user_mention blocks
    # Captures: name, screen_name, id_str
    mention_pattern = re.compile(
        r'"name"\s*:\s*"([^"]*)"[^}]*?'
        r'"screen_name"\s*:\s*"([^"]+)"[^}]*?'
        r'"id_str"\s*:\s*"(\d+)"',
        re.DOTALL
    )

    mappings = {}
    chunk_size = 1024 * 1024  # 1MB chunks
    overlap = 2000  # Overlap to catch patterns split across chunks

    print(f"Scanning {tweets_path.name} ({tweets_path.stat().st_size / 1024 / 1024:.1f} MB)...")

    with open(tweets_path, 'r', encoding='utf-8') as f:
        buffer = ""
        chunks_read = 0

        while True:
            chunk = f.read(chunk_size)
            if not chunk:
                # Process remaining buffer
                for match in mention_pattern.finditer(buffer):
                    name, screen_name, id_str = match.groups()
                    handle_lower = screen_name.lower()
                    if handle_lower not in mappings:
                        mappings[handle_lower] = {
                            "id": id_str,
                            "name": name,
                            "handle": screen_name
                        }
                break

            buffer += chunk
            chunks_read += 1

            # Process matches in buffer (leaving overlap for next iteration)
            search_end = len(buffer) - overlap if len(buffer) > overlap else len(buffer)

            for match in mention_pattern.finditer(buffer[:search_end]):
                name, screen_name, id_str = match.groups()
                handle_lower = screen_name.lower()
                if handle_lower not in mappings:
                    mappings[handle_lower] = {
                        "id": id_str,
                        "name": name,
                        "handle": screen_name
                    }

            # Keep overlap for next iteration
            buffer = buffer[-overlap:] if len(buffer) > overlap else buffer

            if chunks_read % 10 == 0:
                print(f"  Processed {chunks_read} MB, found {len(mappings)} unique handles...")

    return mappings


def build_cache() -> dict:
    """Build handle→ID cache from export data."""
    print("Building handle -> ID cache from Twitter export...\n")

    # Primary source: tweets.js user_mentions
    mappings = extract_user_mentions_streaming(TWEETS_FILE)

    # Add self
    mappings["menhguin"] = {
        "id": MY_ID,
        "name": "minh",
        "handle": "menhguin"
    }

    # Save cache
    CACHE_FILE.parent.mkdir(parents=True, exist_ok=True)
    with open(CACHE_FILE, 'w', encoding='utf-8') as f:
        json.dump(mappings, f, indent=2, ensure_ascii=False)

    print(f"\nCache saved to {CACHE_FILE}")
    print(f"Total mappings: {len(mappings)}")

    return mappings


def load_cache() -> dict:
    """Load cached mappings, build if missing."""
    if not CACHE_FILE.exists():
        print("Cache not found, building...\n")
        return build_cache()

    with open(CACHE_FILE, 'r', encoding='utf-8') as f:
        return json.load(f)


def resolve_handle(handle: str) -> dict | None:
    """Resolve a handle to user info."""
    # Normalize: remove @ prefix, lowercase
    handle_clean = handle.lstrip('@').lower()

    mappings = load_cache()
    return mappings.get(handle_clean)


def show_stats():
    """Show cache statistics."""
    mappings = load_cache()

    print(f"Cache file: {CACHE_FILE}")
    print(f"Total mappings: {len(mappings)}")
    print(f"\nSample entries:")

    for i, (handle, info) in enumerate(list(mappings.items())[:10]):
        print(f"  @{info['handle']} ({info['name']}) -> {info['id']}")


def main():
    parser = argparse.ArgumentParser(
        description="Resolve Twitter handles to User IDs"
    )
    parser.add_argument(
        'handle', nargs='?',
        help="Handle to resolve (e.g., @voidasuka)"
    )
    parser.add_argument(
        '--build', action='store_true',
        help="Rebuild cache from export"
    )
    parser.add_argument(
        '--stats', action='store_true',
        help="Show cache statistics"
    )

    args = parser.parse_args()

    if args.build:
        build_cache()
    elif args.stats:
        show_stats()
    elif args.handle:
        result = resolve_handle(args.handle)
        if result:
            print(f"@{result['handle']} ({result['name']})")
            print(f"User ID: {result['id']}")
        else:
            print(f"Handle '{args.handle}' not found in cache.")
            print("Try rebuilding with --build if the data should exist.")
            sys.exit(1)
    else:
        parser.print_help()


if __name__ == '__main__':
    main()
