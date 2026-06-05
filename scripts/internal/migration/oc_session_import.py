#!/usr/bin/env python3
"""
oc_session_import.py — Import one or many OpenClaw session JSONLs into Hermes state.db.

Mode A (single file):
    oc_session_import.py path/to/<session>.jsonl

Mode B (filtered batch — Slack channels, last N days):
    oc_session_import.py --slack-channels --days 90 [--limit 100] [--dry-run]

Design:
- Adapts the role/content/reasoning mapping from upstream PR #4120 (SHL0MS, open
  on NousResearch/hermes-agent, untested at this scale), with additions:
  * Image-block handling: copies media files from ~/.openclaw/media/ → ~/.hermes/image_cache/oc/
    and emits an inline `[image: <path>]` reference in the content string so FTS5 can
    grep by filename. Hermes' messages table is text-only — no binary column.
  * Source label preserves Slack channel + thread when available
    (e.g. `openclaw-slack-C0ABMV03NJF-1780328402.555399`), useful for searching back to
    the original Slack thread.
  * Session ids get `oc_` prefix to avoid collision with Hermes' own
    `YYYYMMDD_HHMMSS_hash` ids.
- Idempotent: skips sessions whose `oc_<uuid>` id is already in state.db.
- Read-only over OpenClaw source files.

Usage examples:

    # Smoke-test against one file (this is what we run today):
    python3 oc_session_import.py \\
      ~/.openclaw/agents/main/sessions/9b3888c2-0d5c-4354-ae99-8ef7b1745f09-topic-1780328402.555399.jsonl

    # Preview Slack-channel sessions from the last 90 days:
    python3 oc_session_import.py --slack-channels --days 90 --dry-run

    # Execute (no dry-run):
    python3 oc_session_import.py --slack-channels --days 90
"""
from __future__ import annotations

import argparse
import json
import os
import re
import shutil
import sys
from datetime import datetime, timezone
from pathlib import Path

# Hermes ships its own bundled Python; import SessionDB from it.
HERMES_PY = "/opt/homebrew/Cellar/hermes-agent/2026.5.29.2/libexec/lib/python3.14/site-packages"
if HERMES_PY not in sys.path:
    sys.path.insert(0, HERMES_PY)

try:
    from hermes_state import SessionDB
except ImportError as e:
    sys.stderr.write(f"ERROR: cannot import hermes_state.SessionDB: {e}\n")
    sys.stderr.write("Run with Hermes' bundled python:\n")
    sys.stderr.write(f"  /opt/homebrew/Cellar/hermes-agent/*/libexec/bin/python3 {sys.argv[0]}\n")
    sys.exit(2)


OC_SESSIONS_DIR = Path.home() / ".openclaw" / "agents" / "main" / "sessions"
OC_MEDIA_DIR = Path.home() / ".openclaw" / "media"
HERMES_IMAGE_CACHE = Path.home() / ".hermes" / "image_cache" / "oc"

# Reuse PR #4120's strip patterns for inbound message metadata.
_TELEGRAM_PREFIX_RE = re.compile(r"^\[Telegram\s.*?\]\s*")
_MESSAGE_ID_SUFFIX_RE = re.compile(r"\n\[message_id:\s*\d+\]\s*$")

# Topic-suffix pattern for trajectory/session filenames:
# `<uuid>-topic-<thread_ts>.jsonl` — we strip the suffix to get a clean uuid.
_TOPIC_SUFFIX_RE = re.compile(r"-topic-[0-9.]+$")


def _iso_to_epoch(ts: str | None) -> float | None:
    if not ts:
        return None
    try:
        dt = datetime.fromisoformat(ts.replace("Z", "+00:00"))
        return dt.timestamp()
    except Exception:
        return None


def _msg_ts(msg_block_ts) -> float | None:
    """Convert OpenClaw per-message ts (epoch_ms int OR iso string) to epoch_s."""
    if msg_block_ts is None:
        return None
    if isinstance(msg_block_ts, (int, float)):
        return msg_block_ts / 1000.0 if msg_block_ts > 1e12 else float(msg_block_ts)
    if isinstance(msg_block_ts, str):
        return _iso_to_epoch(msg_block_ts)
    return None


def _copy_media(media_path_str: str, oc_uuid: str) -> str | None:
    """Copy an OpenClaw inbound media file into Hermes' image_cache/oc/<uuid>/.
    Returns the dest path string (or None if source doesn't exist)."""
    src = Path(media_path_str)
    if not src.is_absolute():
        # MediaPath strings are usually absolute already, but guard anyway.
        src = OC_MEDIA_DIR / src
    if not src.exists():
        return None
    dest_dir = HERMES_IMAGE_CACHE / oc_uuid
    dest_dir.mkdir(parents=True, exist_ok=True)
    dest = dest_dir / src.name
    if not dest.exists():
        shutil.copy2(src, dest)
    return str(dest)


def _extract_image_refs(msg: dict, oc_uuid: str) -> list[str]:
    """Pull image references out of an OpenClaw message and copy media to image_cache.

    Returns a list of human-readable `[image: <path>]` strings to inline into content.

    OpenClaw messages can carry:
      - top-level `MediaPath: "/Users/.../media/inbound/<uuid>.png"`
      - top-level `MediaPaths: [list of paths]`
      - content blocks `{type: "image", source: {data, media_type}}` (rare for our setup;
        most images come in via MediaPath).
    """
    refs: list[str] = []
    for key in ("MediaPath", "MediaPaths"):
        v = msg.get(key)
        if not v:
            continue
        paths = [v] if isinstance(v, str) else list(v)
        for p in paths:
            if not p:
                continue
            dest = _copy_media(p, oc_uuid)
            if dest:
                refs.append(f"[image: {dest}]")
            else:
                refs.append(f"[image: MISSING {p}]")
    # Inline image blocks with base64 source: emit a placeholder note (we don't decode here;
    # if a session uses this style, add a follow-up to materialize it).
    cont = msg.get("content")
    if isinstance(cont, list):
        for b in cont:
            if isinstance(b, dict) and b.get("type") == "image":
                src = b.get("source", {})
                refs.append(f"[image: inline base64 media_type={src.get('media_type','?')}]")
    return refs


def _is_orphan(jsonl_name: str, indexed_files: set[str]) -> bool:
    return jsonl_name not in indexed_files


def _strip_topic_suffix(stem: str) -> str:
    """`<uuid>-topic-1780328402.555399` → `<uuid>`."""
    return _TOPIC_SUFFIX_RE.sub("", stem)


def _build_source_label(index_meta: dict | None, header: dict, jsonl_path: Path) -> str:
    """Generate a `source` string for the Hermes sessions row.

    Examples:
      openclaw-slack-C0ABMV03NJF-1780328402.555399  (with Slack origin + thread)
      openclaw-slack-C08HLS8N831                    (Slack channel only)
      openclaw-telegram-<chat_id>
      openclaw-cron
      openclaw-cli
    """
    origin = (index_meta or {}).get("origin") if isinstance(index_meta, dict) else None
    provider = None
    chat_id = None
    thread_id = None
    if isinstance(origin, dict):
        provider = origin.get("platform") or origin.get("provider")
        chat_id = origin.get("chat_id") or origin.get("channel") or origin.get("channelId")
        thread_id = origin.get("thread_id") or origin.get("topicId") or origin.get("threadTs")
    # Fallback: extract from filename — `<uuid>-topic-<thread_ts>.jsonl` implies Slack.
    if provider is None and "-topic-" in jsonl_path.stem:
        provider = "slack"
        # try to find channel + thread from filename
        m = re.search(r"-topic-([0-9.]+)$", jsonl_path.stem)
        if m:
            thread_id = m.group(1)
    if provider is None:
        provider = "cli"
    parts = ["openclaw", str(provider).lower()]
    if chat_id:
        parts.append(str(chat_id))
    if thread_id:
        parts.append(str(thread_id))
    return "-".join(parts)


def parse_session_jsonl(jsonl_path: Path, indexed_files: set[str], index: dict) -> dict | None:
    """Parse one OC session JSONL into a (header_meta, messages[]) structure.

    Returns None if the file isn't a valid session.
    """
    try:
        lines = jsonl_path.read_text(encoding="utf-8").strip().splitlines()
    except Exception as e:
        sys.stderr.write(f"  read failed: {e}\n")
        return None
    if not lines:
        return None

    header = json.loads(lines[0])
    if header.get("type") != "session":
        return None

    oc_uuid = header.get("id") or _strip_topic_suffix(jsonl_path.stem)
    session_id = "oc_" + oc_uuid
    started_at = _iso_to_epoch(header.get("timestamp"))

    # Find index_meta if this jsonl is referenced from the index file
    index_meta = None
    for _key, meta in index.items():
        sf = (meta or {}).get("sessionFile", "")
        if sf and Path(sf).name == jsonl_path.name:
            index_meta = meta
            break

    model = (index_meta or {}).get("model")  # may be None — backfilled from message blocks below
    source_label = _build_source_label(index_meta, header, jsonl_path)
    is_orphan = _is_orphan(jsonl_path.name, indexed_files)

    messages: list[dict] = []
    for line in lines:
        try:
            event = json.loads(line)
        except Exception:
            continue
        if event.get("type") == "model_change" and not model:
            model = event.get("modelId")
        if event.get("type") != "message":
            continue
        msg = event.get("message", {})
        role = msg.get("role", "")
        if not role:
            continue

        # Skip delivery-mirror entries that OpenClaw injects for cross-session echo.
        if role == "assistant" and msg.get("provider") == "openclaw" and msg.get("model") == "delivery-mirror":
            continue

        ts = _msg_ts(msg.get("timestamp")) or _iso_to_epoch(event.get("timestamp"))

        # Normalize content to list-of-blocks
        cont = msg.get("content", [])
        if isinstance(cont, str):
            cont_blocks = [{"type": "text", "text": cont}]
        else:
            cont_blocks = cont

        # Pull image refs (copies media to hermes image_cache as a side effect)
        image_refs = _extract_image_refs(msg, oc_uuid)

        if role == "user":
            text_parts = [b.get("text", "") for b in cont_blocks if isinstance(b, dict) and b.get("type") == "text"]
            text = "\n".join(text_parts)
            text = _TELEGRAM_PREFIX_RE.sub("", text)
            text = _MESSAGE_ID_SUFFIX_RE.sub("", text)
            if image_refs:
                text = (text.rstrip() + "\n\n" + "\n".join(image_refs)).strip()
            messages.append({
                "role": "user",
                "content": text.strip(),
                "timestamp": ts,
            })

        elif role == "assistant":
            text_parts = [b.get("text", "") for b in cont_blocks if isinstance(b, dict) and b.get("type") == "text"]
            thinking_parts = [b.get("thinking", "") for b in cont_blocks if isinstance(b, dict) and b.get("type") == "thinking"]
            tool_calls = [
                {"name": b.get("name", ""), "arguments": b.get("arguments", {})}
                for b in cont_blocks
                if isinstance(b, dict) and b.get("type") == "toolCall"
            ]
            assistant_text = "\n".join(p for p in text_parts if p).strip() or None
            reasoning_text = "\n".join(p for p in thinking_parts if p).strip() or None
            usage = msg.get("usage", {}) or {}
            messages.append({
                "role": "assistant",
                "content": assistant_text,
                "reasoning": reasoning_text,
                "tool_calls": json.dumps(tool_calls) if tool_calls else None,
                "finish_reason": msg.get("stopReason"),
                "token_count": usage.get("totalTokens") or usage.get("output"),
                "timestamp": ts,
            })

        elif role == "toolResult":
            text_parts = [b.get("text", "") for b in cont_blocks if isinstance(b, dict) and b.get("type") == "text"]
            tool_text = "\n".join(text_parts).strip()
            messages.append({
                "role": "tool",
                "content": tool_text,
                "tool_call_id": msg.get("toolCallId"),
                "tool_name": msg.get("toolName"),
                "timestamp": ts,
            })

    return {
        "session_id": session_id,
        "oc_uuid": oc_uuid,
        "started_at": started_at,
        "model": model,
        "source": source_label,
        "is_orphan": is_orphan,
        "index_meta": index_meta,
        "messages": messages,
        "src_path": str(jsonl_path),
    }


def insert_into_hermes(parsed: dict, db: SessionDB) -> dict:
    sid = parsed["session_id"]
    # Idempotency: skip if already imported
    cur = db._conn.execute("SELECT id FROM sessions WHERE id = ?", (sid,))
    if cur.fetchone():
        return {"status": "skipped-already-imported", "session_id": sid, "messages": 0}

    db.create_session(
        session_id=sid,
        source=parsed["source"],
        model=parsed["model"],
    )
    # `started_at` is auto-set to `now()` by SessionDB._insert_session_row(); overwrite
    # with the OpenClaw session header timestamp so chronology lines up in queries.
    if parsed["started_at"] is not None:
        db._conn.execute(
            "UPDATE sessions SET started_at = ? WHERE id = ?",
            (parsed["started_at"], sid),
        )
    # Backfill token counts from index_meta if present
    meta = parsed["index_meta"]
    if isinstance(meta, dict):
        db.update_token_counts(
            sid,
            input_tokens=meta.get("inputTokens", 0) or 0,
            output_tokens=meta.get("outputTokens", 0) or 0,
            cache_read_tokens=meta.get("cacheRead", 0) or 0,
            cache_write_tokens=meta.get("cacheWrite", 0) or 0,
            absolute=True,
        )
    for m in parsed["messages"]:
        ts = m.pop("timestamp", None)
        # filter Nones so SessionDB defaults apply
        clean = {k: v for k, v in m.items() if v is not None}
        if ts is not None:
            # SessionDB picks up timestamp from kwargs only if supported; pass via direct sql later
            pass
        rowid = db.append_message(session_id=sid, **clean)
        if ts is not None:
            db._conn.execute(
                "UPDATE messages SET timestamp = ? WHERE id = ?", (ts, rowid)
            )
    if parsed["is_orphan"]:
        try:
            db.set_session_title(sid, f"OpenClaw import ({parsed['oc_uuid'][:8]})")
        except Exception:
            pass
    db._conn.commit()
    return {"status": "imported", "session_id": sid, "messages": len(parsed["messages"])}


def load_oc_index() -> tuple[dict, set[str]]:
    index_path = OC_SESSIONS_DIR / "sessions.json"
    if not index_path.exists():
        return {}, set()
    try:
        idx = json.loads(index_path.read_text(encoding="utf-8"))
    except Exception:
        return {}, set()
    indexed_files = set()
    for _k, meta in idx.items():
        sf = (meta or {}).get("sessionFile")
        if sf:
            indexed_files.add(Path(sf).name)
    return idx, indexed_files


def filter_slack_recent(days: int, limit: int | None) -> list[Path]:
    """Find OC session JSONLs whose mtime is within `days` and whose filename has the
    `-topic-<ts>.jsonl` Slack-thread suffix (heuristic for 'Slack-channel session')."""
    cutoff = (datetime.now(timezone.utc).timestamp()) - (days * 86400)
    out: list[Path] = []
    for p in OC_SESSIONS_DIR.glob("*-topic-*.jsonl"):
        if p.name.endswith(".trajectory.jsonl"):
            continue
        if p.stat().st_mtime < cutoff:
            continue
        out.append(p)
    out.sort(key=lambda x: x.stat().st_mtime, reverse=True)
    if limit:
        out = out[:limit]
    return out


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("file", nargs="?", help="Single OC session JSONL path to import")
    ap.add_argument("--slack-channels", action="store_true", help="Batch mode: filter Slack-channel sessions")
    ap.add_argument("--days", type=int, default=90, help="Only sessions modified in last N days (default 90)")
    ap.add_argument("--limit", type=int, default=None, help="Cap on session count")
    ap.add_argument("--dry-run", action="store_true", help="Parse + print summary, do not write")
    args = ap.parse_args()

    if not args.file and not args.slack_channels:
        ap.print_help()
        return 1

    index, indexed_files = load_oc_index()

    if args.file:
        targets = [Path(args.file).expanduser().resolve()]
    else:
        targets = filter_slack_recent(args.days, args.limit)
        print(f"[batch] {len(targets)} candidate Slack-channel sessions in last {args.days} days")

    if not targets:
        print("No sessions to import.")
        return 0

    db: SessionDB | None = None if args.dry_run else SessionDB()

    totals = {"parsed": 0, "imported": 0, "skipped": 0, "messages": 0, "errors": 0}
    for path in targets:
        if not path.exists():
            sys.stderr.write(f"missing: {path}\n")
            totals["errors"] += 1
            continue
        try:
            parsed = parse_session_jsonl(path, indexed_files, index)
        except Exception as e:
            sys.stderr.write(f"parse error {path.name}: {e}\n")
            totals["errors"] += 1
            continue
        if parsed is None:
            continue
        totals["parsed"] += 1
        if args.dry_run:
            print(
                f"[dry-run] {path.name}\n"
                f"    session_id={parsed['session_id']} source={parsed['source']} "
                f"model={parsed['model']} msgs={len(parsed['messages'])} "
                f"orphan={parsed['is_orphan']} started={parsed['started_at']}"
            )
            totals["messages"] += len(parsed["messages"])
            continue
        try:
            result = insert_into_hermes(parsed, db)
        except Exception as e:
            sys.stderr.write(f"insert error {parsed['session_id']}: {e}\n")
            totals["errors"] += 1
            continue
        if result["status"] == "imported":
            totals["imported"] += 1
            totals["messages"] += result["messages"]
            print(f"  imported {result['session_id']}  ({result['messages']} msgs)")
        else:
            totals["skipped"] += 1
            print(f"  skipped  {result['session_id']}  ({result['status']})")

    if db is not None:
        db.close()
    print("\nSummary:", totals)
    return 0


if __name__ == "__main__":
    sys.exit(main())
