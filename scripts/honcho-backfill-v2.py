#!/usr/bin/env python3
"""
Honcho backfill v2 — preserves chronology properly.

Improvements over v1:
1. Per-message `created_at` set to the message's original timestamp from JSONL
   (so Honcho's Deriver sees correct conversational ordering)
2. Per-message metadata with `original_session_uuid`, `backfilled_at`, `source`
3. Per-session orientation header explaining the backfill context
4. Uses Honcho plugin 1.5.0 sessionKey format (sha256-based, deterministic, ≤100 chars)
5. Reads from audit manifest (`backfill_manifest.json`) for canonical source-of-truth
6. Tier-aware filtering — supports `--tier slack`, `--tier daily-review`, etc.
7. Per-session checkpoint file so script can resume after rate-limit interruption

Usage:
  op run --env-file=$HOME/.openclaw/.env.op -- \\
    ~/.openclaw/venvs/honcho-backfill/bin/python honcho-backfill-v2.py \\
    --manifest tasks/task-files/honcho-backfill-audit/backfill_manifest.json \\
    --tier slack \\
    [--dry-run]
"""

import os, sys, json, re, argparse, hashlib
from datetime import datetime, timezone
from collections import Counter
from pathlib import Path

from honcho import Honcho
from honcho.api_types import MessageCreateParams

# 1.5.0 sessionKey rules (mirrors plugin's buildSessionKey)
SESSION_ID_DIGEST_LEN = 24

def classify_session(session_key):
    sk = session_key.lower()
    if ":subagent:" in sk: return "subagent"
    if ":cron:" in sk: return "cron"
    if ":thread:" in sk: return "thread"
    if re.match(r"^agent:[^:]+:[^:]+", session_key): return "chat"
    return "unknown"

def extract_provider(session_key):
    # canonical: agent:<agentId>:<provider>:...
    parts = session_key.split(":")
    if len(parts) >= 3 and parts[0] == "agent":
        return parts[2]
    return None

def build_session_key_v15(openclaw_session_key, agent_id="main"):
    """Mirror of plugin 1.5.0 buildSessionKey()."""
    normalized = (openclaw_session_key or "default").strip() or "default"
    session_class = classify_session(normalized)
    agent_id = (agent_id or "main").lower()
    provider = extract_provider(normalized)
    include_provider = provider is not None and session_class not in ("cron", "subagent")
    digest = hashlib.sha256(f"{agent_id}\0{normalized}".encode()).hexdigest()[:SESSION_ID_DIGEST_LEN]
    parts = [session_class]
    if include_provider: parts.append(provider)
    parts.extend([agent_id, digest])
    return "-".join(parts)

def tier_filter(session_key, tier):
    sk = session_key
    if tier == "slack":
        return sk.startswith("agent:main:slack:") and ":thread:" in sk
    if tier == "slack-all":
        return sk.startswith("agent:main:slack:")
    if tier == "daily-review":
        return "4f3edb07-3675-4ca4-8088-c75f4fe1bd7c" in sk
    if tier == "cron-non-pocket":
        return sk.startswith("agent:main:cron:") and "cfc15c38-9712-4708-b851-bbb026af8139" not in sk
    if tier == "subagent-large":
        return sk.startswith("agent:main:subagent:")  # caller adds size filter
    if tier == "all":
        return True
    if tier == "all-except-pocket":
        return "cfc15c38-9712-4708-b851-bbb026af8139" not in sk
    return False

def read_messages_from_jsonl(fpath):
    """Extract (role, content_text, original_ts) from a JSONL file."""
    msgs = []
    try:
        with open(fpath) as fh:
            for line in fh:
                try:
                    d = json.loads(line)
                except: continue
                if d.get("type") != "message": continue
                msg = d.get("message", {})
                role = msg.get("role", "")
                content = msg.get("content", "")
                ts_iso = d.get("timestamp")
                text = ""
                if isinstance(content, str):
                    text = content
                elif isinstance(content, list):
                    text = " ".join(p.get("text","") for p in content if isinstance(p,dict) and p.get("type")=="text")
                if not text.strip(): continue
                if len(text) > 100000: text = text[:100000]
                if role not in ("user","assistant"): continue
                try:
                    ts = datetime.fromisoformat(ts_iso.replace("Z","+00:00")) if ts_iso else None
                except: ts = None
                msgs.append((role, text, ts))
    except Exception as e:
        return [], str(e)
    return msgs, None

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--manifest", required=True, help="path to backfill_manifest.json")
    ap.add_argument("--tier", required=True, choices=["slack","slack-all","daily-review","cron-non-pocket","subagent-large","all","all-except-pocket"])
    ap.add_argument("--min-size", type=int, default=0, help="skip sessions whose total_size < this")
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--checkpoint", default="tasks/task-files/honcho-backfill-audit/checkpoint.json")
    ap.add_argument("--limit", type=int, default=0, help="upload at most N sessions (0=all)")
    args = ap.parse_args()

    api_key = os.environ.get("HONCHO_API_KEY")
    if not api_key: raise SystemExit("set HONCHO_API_KEY")
    
    honcho = Honcho(api_key=api_key, workspace_id="openclaw")
    owner = honcho.peer("owner")
    agent = honcho.peer("agent-main")

    manifest = json.load(open(args.manifest))
    
    # Load checkpoint
    ckpt_path = Path(args.checkpoint).expanduser()
    ckpt_path.parent.mkdir(parents=True, exist_ok=True)
    if ckpt_path.exists():
        ckpt = json.load(open(ckpt_path))
    else:
        ckpt = {"done": [], "errors": [], "started_at": datetime.now(timezone.utc).isoformat()}
    done_keys = set(ckpt["done"])

    # Filter manifest
    candidates = []
    for entry in manifest:
        sk = entry.get("sessionKey","")
        if not tier_filter(sk, args.tier): continue
        if entry.get("total_size", 0) < args.min_size: continue
        if sk in done_keys: continue
        candidates.append(entry)
    
    if args.limit > 0:
        candidates = candidates[:args.limit]

    print(f"[{'DRY' if args.dry_run else 'LIVE'}] tier={args.tier} min_size={args.min_size}")
    print(f"  candidates after filter: {len(candidates)} (skipped {len(done_keys)} already done)")
    
    stats = Counter()
    backfilled_at = datetime.now(timezone.utc).isoformat()
    
    for i, entry in enumerate(candidates):
        oc_sk = entry["sessionKey"]
        # Compute the new-format honcho session key
        honcho_sk = build_session_key_v15(oc_sk, agent_id="main")
        # Tag it as a backfill so future agents can distinguish
        honcho_sk_backfill = honcho_sk + "-bf2026-05-19"
        if len(honcho_sk_backfill) > 100:
            honcho_sk_backfill = honcho_sk_backfill[:100]
        
        # Gather all messages across JSONLs (chronologically)
        all_msgs = []
        for jp in entry.get("jsonl_paths", []):
            msgs, err = read_messages_from_jsonl(jp)
            if err: stats["read_err"] += 1; continue
            all_msgs.extend(msgs)
        # Sort by timestamp
        all_msgs = [m for m in all_msgs if m[2] is not None]
        all_msgs.sort(key=lambda m: m[2])
        
        if not all_msgs:
            stats["skip_no_messages"] += 1
            done_keys.add(oc_sk); ckpt["done"].append(oc_sk)
            continue
        
        earliest_ts = all_msgs[0][2]
        latest_ts = all_msgs[-1][2]
        msg_count = len(all_msgs)
        session_class = classify_session(oc_sk)
        
        # Build orientation header
        orient_text = (
            f"[BACKFILL NOTE — uploaded {backfilled_at[:10]}]\n"
            f"This session is historical. Original OpenClaw sessionKey: {oc_sk}\n"
            f"Original conversation: {earliest_ts.isoformat()} to {latest_ts.isoformat()}\n"
            f"Session class: {session_class}. Message count: {msg_count}.\n"
            f"Carnie was running on the Mac Mini during this conversation. "
            f"Any facts, preferences, or decisions should be attributed to the dates above, "
            f"not to the upload date."
        )
        
        if args.dry_run:
            if i < 3:
                print(f"\n  sample {i}: {oc_sk[:80]}")
                print(f"    -> {honcho_sk_backfill}")
                print(f"    -> {msg_count} messages, {earliest_ts.isoformat()[:19]} → {latest_ts.isoformat()[:19]}")
            stats["would_upload"] += 1
            continue
        
        try:
            session = honcho.session(honcho_sk_backfill)
            session.add_peers([owner, agent])
            
            # Orientation header as the FIRST message, dated at session start
            orient_params = MessageCreateParams(
                peer_id="owner",
                content=orient_text,
                created_at=earliest_ts,
                metadata={
                    "backfill_marker": True,
                    "original_openclaw_session_key": oc_sk,
                    "original_session_class": session_class,
                    "original_message_count": msg_count,
                    "original_span_start": earliest_ts.isoformat(),
                    "original_span_end": latest_ts.isoformat(),
                    "backfilled_at": backfilled_at,
                    "backfill_source": "mac-mini-local-jsonl",
                }
            )
            session.add_messages([orient_params])
            
            # All real messages, in chronological order, with original timestamps
            batch = []
            CHUNK = 50
            for role, text, ts in all_msgs:
                peer_id = "owner" if role == "user" else "agent-main"
                m = MessageCreateParams(
                    peer_id=peer_id,
                    content=text,
                    created_at=ts,
                    metadata={
                        "backfilled": True,
                        "original_openclaw_session_key": oc_sk,
                        "backfilled_at": backfilled_at,
                    }
                )
                batch.append(m)
                if len(batch) >= CHUNK:
                    session.add_messages(batch)
                    batch = []
            if batch:
                session.add_messages(batch)
            
            stats["uploaded"] += 1
            done_keys.add(oc_sk); ckpt["done"].append(oc_sk)
            
            if stats["uploaded"] % 5 == 0:
                print(f"  uploaded {stats['uploaded']}/{len(candidates)}: {honcho_sk_backfill[:60]} ({msg_count} msgs)", flush=True)
                # Periodic checkpoint save
                json.dump(ckpt, open(ckpt_path,"w"), indent=2)
        except Exception as e:
            err_msg = str(e)[:200]
            print(f"  ERR on {oc_sk[:60]}: {err_msg}")
            stats["upload_err"] += 1
            ckpt["errors"].append({"key": oc_sk, "err": err_msg})
    
    json.dump(ckpt, open(ckpt_path,"w"), indent=2)
    print(f"\n=== Summary ===")
    for k, v in sorted(stats.items()):
        print(f"  {k}: {v}")
    print(f"Total in checkpoint now: {len(ckpt['done'])} done, {len(ckpt['errors'])} errors")

if __name__ == "__main__":
    main()
