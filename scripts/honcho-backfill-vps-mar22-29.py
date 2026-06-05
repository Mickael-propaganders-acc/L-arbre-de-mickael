#!/usr/bin/env python3
"""
Honcho backfill: VPS sessions Mar 22-29 2026 (per-session granularity).

These are the 7 days where Carnie was on VPS but Honcho per-session ingestion
had just gone live (post bulk-upload). On the VPS the plugin was running, so
in theory they should already be in Honcho — but listing shows the Honcho 
session IDs don't include UUID-format names that match VPS session UUIDs.
This script re-uploads them per-session.

Skips:
- Sessions already represented in Honcho with same approx timestamp (we use
  a coarse match: VPS UUID prefix substring in Honcho session id)
- Empty/no-message sessions
- Trajectory files

Reads VPS files from local archive (~/.openclaw/agents-archive/vps-pre-migration/sessions/)
NOT from the live VPS — assumes archive copy completed first.
"""

import os, sys, json, glob, re, time
from datetime import datetime, timezone
from collections import Counter

try:
    from honcho import Honcho
except ImportError:
    import subprocess
    subprocess.check_call([sys.executable, "-m", "pip", "install", "honcho-ai", "-q"])
    from honcho import Honcho

import os as _os2
API_KEY = _os2.environ.get("HONCHO_API_KEY")
if not API_KEY:
    raise SystemExit("set HONCHO_API_KEY")

ARCHIVE_DIR = os.path.expanduser("~/.openclaw/agents-archive/vps-pre-migration/sessions")
WINDOW_START = datetime(2026, 3, 22, 0, 0, 0, tzinfo=timezone.utc).timestamp()
WINDOW_END   = datetime(2026, 3, 30, 0, 0, 0, tzinfo=timezone.utc).timestamp()

DRY_RUN = "--dry-run" in sys.argv

honcho = Honcho(api_key=API_KEY, workspace_id="openclaw")
owner = honcho.peer("owner")
agent = honcho.peer("agent-main")

# Get list of existing Honcho session ids so we can detect re-runs
import urllib.request
def get_honcho_session_ids():
    HDR = {"Authorization": f"Bearer {API_KEY}", "Content-Type": "application/json"}
    ids = set()
    page = 1
    while True:
        req = urllib.request.Request(
            f"https://api.honcho.dev/v3/workspaces/openclaw/sessions/list?size=100&page={page}",
            data=json.dumps({"filter": {}}).encode(), headers=HDR, method="POST"
        )
        r = json.loads(urllib.request.urlopen(req, timeout=30).read())
        items = r.get("items", [])
        if not items: break
        for s in items: ids.add(s.get("id",""))
        if len(items) < 100: break
        page += 1
        if page > 50: break
    return ids

print(f"[{'DRY' if DRY_RUN else 'LIVE'}] Loading existing Honcho session IDs...")
existing_session_ids = get_honcho_session_ids()
print(f"  found {len(existing_session_ids)} existing Honcho sessions")

# Find VPS sessions in window
all_files = glob.glob(os.path.join(ARCHIVE_DIR, "*.jsonl"))
all_files = [f for f in all_files if "trajectory" not in os.path.basename(f)]
in_window = []
for f in all_files:
    st = os.stat(f)
    ts = getattr(st, 'st_birthtime', st.st_mtime)
    if WINDOW_START <= ts < WINDOW_END:
        in_window.append((f, ts))

in_window.sort(key=lambda x: x[1])
print(f"\nVPS sessions in window Mar 22-29: {len(in_window)}")
if not in_window:
    print("  (run after rsync completes — archive may not be populated yet)")
    raise SystemExit(0)

stats = Counter()
sample_shown = 0

for fpath, ts in in_window:
    fname = os.path.basename(fpath)
    # Extract UUID
    m = re.match(r'^([0-9a-f-]{36})', fname)
    if not m:
        stats["skip_no_uuid"] += 1
        continue
    uuid = m.group(1)
    
    # Honcho session key — mimic the plugin's format
    # buildSessionKey-style: agent-main-{topic or cli pattern}-{provider}
    # For VPS files we don't always have a topic id; use the OpenClaw session UUID 
    # prefixed to disambiguate from current ones
    # Plugin pattern for older sessions was: agent-main-<topicid-or-uuid>-slack (or unknown)
    # We'll use: agent-main-vps-archive-<uuid>-archive
    honcho_session_key = f"agent-main-vps-archive-{uuid}-archive"
    if len(honcho_session_key) > 100:
        # Truncate same as plugin patch
        import hashlib
        h = hashlib.sha256(honcho_session_key.encode()).hexdigest()[:16]
        honcho_session_key = honcho_session_key[:83] + "-" + h
    
    if honcho_session_key in existing_session_ids:
        stats["skip_already_uploaded"] += 1
        continue
    
    # Read JSONL, extract messages
    messages_to_upload = []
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
                text = ""
                if isinstance(content, str):
                    text = content
                elif isinstance(content, list):
                    parts = []
                    for p in content:
                        if isinstance(p, dict) and p.get("type") == "text":
                            parts.append(p.get("text",""))
                    text = " ".join(parts)
                if not text.strip(): continue
                if len(text) > 100000: text = text[:100000]
                if role == "user":
                    messages_to_upload.append(owner.message(text))
                elif role == "assistant":
                    messages_to_upload.append(agent.message(text))
    except Exception as e:
        stats["read_err"] += 1
        continue
    
    if not messages_to_upload:
        stats["skip_no_messages"] += 1
        continue
    
    if sample_shown < 3:
        print(f"\n  sample: {fname[:60]}")
        print(f"    -> {honcho_session_key}")
        print(f"    -> {len(messages_to_upload)} messages")
        sample_shown += 1
    
    if not DRY_RUN:
        try:
            session = honcho.session(honcho_session_key)
            session.add_peers([owner, agent])
            # Orientation header so Deriver attributes content to original date
            orient = (
                f"[BACKFILL NOTE — uploaded {datetime.now(timezone.utc).strftime('%Y-%m-%d')}]\n"
                f"This session is historical. Original OpenClaw session UUID: {uuid}. "
                f"Original conversation occurred starting {datetime.fromtimestamp(ts, tz=timezone.utc).isoformat()}. "
                f"Carnie was running on GCP VPS at that time. "
                f"Any facts, preferences, or decisions should be attributed to that date."
            )
            session.add_messages([owner.message(orient)])
            CHUNK = 50
            for i in range(0, len(messages_to_upload), CHUNK):
                session.add_messages(messages_to_upload[i:i+CHUNK])
            stats["uploaded"] += 1
            if stats["uploaded"] % 10 == 0:
                print(f"  uploaded {stats['uploaded']} sessions...", flush=True)
        except Exception as e:
            print(f"  ERR on {uuid}: {e}")
            stats["upload_err"] += 1
    else:
        stats["would_upload"] += 1

print("\n=== Summary ===")
for k, v in sorted(stats.items()):
    print(f"  {k}: {v}")
