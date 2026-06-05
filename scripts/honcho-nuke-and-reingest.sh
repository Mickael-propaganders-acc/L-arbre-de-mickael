#!/bin/bash
# Honcho full nuke + re-ingest runner — task 681.
#
# Designed to run in the background. Survives the gateway restart at the end
# (the restart picks up the updated ~/.honcho/openclaw-peers.json so future
# plugin uploads route U08HLS86GJK → owner natively).
#
# Sequence:
#   1. Snapshot queue state
#   2. Nuke 'openclaw' Honcho workspace (any in-flight plugin writes evaporate with it)
#   3. Create agent-carnie peer with metadata.agentId = main (so plugin discovers it)
#   4. Run honcho-ingest-v3.py --full
#   5. Restart gateway (plugin reloads peers file → future writes use canonical names)
#   6. Print final queue status

set -euo pipefail

LOG_DIR="/Users/minh/local/ehoy-data/backups/honcho-restart"
LOG_FILE="$LOG_DIR/ingest-run-$(date +%Y%m%d-%H%M%S).log"
mkdir -p "$LOG_DIR"

cd /Users/minh/local/ehoy
source .venv-honcho/bin/activate

exec > >(tee -a "$LOG_FILE") 2>&1

echo "===== Honcho nuke+reingest started $(date) ====="
echo "Log: $LOG_FILE"
echo

# Step 0: pre-flight health checks
echo "[$(date +%H:%M:%S)] Step 0: pre-flight health checks"
echo "  - peers file exists: $([ -f ~/.honcho/openclaw-peers.json ] && echo yes || echo NO)"
echo "  - peers file is valid JSON: $(python3 -c 'import json; json.load(open("'$HOME'/.honcho/openclaw-peers.json"))' 2>&1 && echo yes)"
echo "  - U08HLS86GJK maps to: $(python3 -c 'import json; print(json.load(open("'$HOME'/.honcho/openclaw-peers.json"))["peers"].get("U08HLS86GJK"))')"
echo "  - venv python: $(which python3)"
echo "  - honcho-ai installed: $(python3 -c 'import honcho; print(honcho.__file__)')"
echo "  - HONCHO_API_KEY available via op: $(op run --env-file=$HOME/.openclaw/.env.op -- bash -c 'test -n "$HONCHO_API_KEY" && echo yes || echo NO')"
echo "  - snapshot backup exists: $([ -f ~/local/ehoy-data/processed/honcho/snapshot/pre-nuke-snapshot-2026-05-20.json ] && echo yes || echo NO)"
echo "  - peers file backup exists: $([ -f ~/.honcho/openclaw-peers.json.bak.pre-nuke-2026-05-20 ] && echo yes || echo NO)"
echo "  - script dry-run sanity: "
op run --env-file=$HOME/.openclaw/.env.op -- python3 scripts/honcho-ingest-v3.py --dry-run --file ~/local/ehoy-data/backups/honcho-restart/sessions-today-2026-05-20/9fed809b-b1eb-4085-b10f-7f8f0f45eb7c-topic-1779257146.415779.jsonl 2>&1 | grep -E "messages|peers|span" | sed 's/^/    /'
echo

# Step 1+2: delete all sessions, then nuke workspace, then recreate agent peer.
# The Honcho API requires "no active sessions" before workspace delete, so we
# parallel-delete first via concurrent.futures.
echo "[$(date +%H:%M:%S)] Step 1: deleting all sessions in workspace (parallel)..."
op run --env-file=$HOME/.openclaw/.env.op -- python3 - <<'PY'
import os, time
from concurrent.futures import ThreadPoolExecutor, as_completed
from honcho import Honcho
h = Honcho(api_key=os.environ["HONCHO_API_KEY"], workspace_id="openclaw")

qs = h.queue_status()
print(f"  pre-nuke queue: total={qs.total_work_units} pending={qs.pending_work_units}")

# Collect all session IDs first (paginated)
start = time.time()
all_sids = []
page = 1
while True:
    sp = h.sessions(page=page, size=100)
    items = list(sp.items) if hasattr(sp,'items') else list(sp)
    if not items: break
    all_sids.extend(s.id for s in items)
    if len(items) < 100: break
    page += 1
print(f"  collected {len(all_sids)} session IDs in {time.time()-start:.1f}s")

# Parallel delete
def _del(sid):
    try:
        h.session(sid).delete()
        return None
    except Exception as e:
        return f"{sid}: {type(e).__name__}: {e}"

start = time.time()
done = 0
errors = []
with ThreadPoolExecutor(max_workers=20) as pool:
    futures = {pool.submit(_del, sid): sid for sid in all_sids}
    for fut in as_completed(futures):
        done += 1
        err = fut.result()
        if err:
            errors.append(err)
        if done % 100 == 0:
            print(f"    deleted {done}/{len(all_sids)} ({time.time()-start:.0f}s elapsed)")
print(f"  done: deleted {done - len(errors)}/{len(all_sids)} in {time.time()-start:.0f}s")
if errors:
    print(f"  errors ({len(errors)}):")
    for e in errors[:5]:
        print(f"    {e}")

print("[$(date)]  Now deleting workspace...")
time.sleep(2)
h.delete_workspace("openclaw")
print("  Workspace deleted.")

# Recreate workspace with agent-carnie peer (workspace auto-creates on first peer)
time.sleep(2)
agent = h.peer("agent-carnie")
agent.set_metadata({"agentId": "main"})
print(f"  agent-carnie metadata: {agent.get_metadata()}")
owner = h.peer("owner")
print(f"  owner peer ready: {owner.id}")
PY
echo

# Step 3: full ingest
echo "[$(date +%H:%M:%S)] Step 3: running honcho-ingest-v3.py --full"
START_TS=$(date +%s)
op run --env-file=$HOME/.openclaw/.env.op -- python3 scripts/honcho-ingest-v3.py --full
END_TS=$(date +%s)
ELAPSED=$((END_TS - START_TS))
echo
echo "[$(date +%H:%M:%S)] Ingest complete. Elapsed: ${ELAPSED}s ($((ELAPSED / 60))m $((ELAPSED % 60))s)"

# Step 4: re-enable plugin + restart gateway to reload peers file
echo
echo "[$(date +%H:%M:%S)] Step 4: re-enabling honcho plugin + restarting gateway..."
python3 - <<'PY2'
import json
with open("/Users/minh/.openclaw/openclaw.json") as f:
    d = json.load(f)
d["plugins"]["entries"]["openclaw-honcho"]["enabled"] = True
with open("/Users/minh/.openclaw/openclaw.json", "w") as f:
    json.dump(d, f, indent=2)
print("  re-enabled openclaw-honcho plugin")
PY2
openclaw gateway restart || echo "  (gateway restart returned non-zero; continuing — Carnie session should self-recover)"
sleep 8
echo

# Step 5: final queue status
echo "[$(date +%H:%M:%S)] Step 5: final queue status"
op run --env-file=$HOME/.openclaw/.env.op -- python3 - <<'PY'
import os
from honcho import Honcho
h = Honcho(api_key=os.environ["HONCHO_API_KEY"], workspace_id="openclaw")
qs = h.queue_status()
print(f"  total_work_units: {qs.total_work_units}")
print(f"  completed:        {qs.completed_work_units}")
print(f"  in_progress:      {qs.in_progress_work_units}")
print(f"  pending:          {qs.pending_work_units}")
print()
# List peers
page = 1
peer_count = 0
while True:
    sp = h.peers(page=page, size=100)
    items = list(sp.items) if hasattr(sp,'items') else list(sp)
    if not items: break
    peer_count += len(items)
    if len(items) < 100: break
    page += 1
print(f"  total peers in workspace: {peer_count}")
PY
echo

# Step 6: formatting/parity check on a known session
echo
echo "[$(date +%H:%M:%S)] Step 6: post-ingest formatting check (sample session 9fed809b)"
op run --env-file=$HOME/.openclaw/.env.op -- python3 - <<'PY'
import os
from collections import Counter
from honcho import Honcho
h = Honcho(api_key=os.environ["HONCHO_API_KEY"], workspace_id="openclaw")

target = "oc-v3-slack-topic-9fed809b-2026-05-20"
try:
    s = h.session(target)
except Exception as e:
    print(f"  FAIL: test session not found: {e}")
    raise SystemExit(1)

msgs = list(s.messages())
pc = Counter(m.peer_id for m in msgs)
print(f"  session: {target}")
print(f"  metadata: {s.get_metadata()}")
print(f"  message count: {len(msgs)}")
print(f"  peers: {dict(pc)}")
# Sanity assertions
assert len(msgs) >= 60, f"too few messages: {len(msgs)}"
assert "owner" in pc, f"missing owner peer in messages: {pc}"
assert "agent-carnie" in pc, f"missing agent-carnie peer in messages: {pc}"
# Check no message starts with envelope JSON (strip parity check)
for m in msgs[:10]:
    c = (m.content or "")[:100]
    if "Conversation info (untrusted metadata):" in c:
        print(f"  WARN: leaked envelope in msg {m.id}: {c!r}")
        break
else:
    print(f"  envelope strip OK: no leaks in first 10 msgs")
# Verify metadata preservation
first = msgs[0]
fm = first.metadata or {}
if fm.get("original_sender_id") and fm.get("backfill_source") == "openclaw-jsonl-v3":
    print(f"  per-message metadata OK: {dict(fm)}")
else:
    print(f"  WARN: per-message metadata missing fields: {dict(fm)}")
print("  health check passed.")
PY
echo

# Step 7: peer-level sanity
echo "[$(date +%H:%M:%S)] Step 7: peer inventory"
op run --env-file=$HOME/.openclaw/.env.op -- python3 - <<'PY'
import os
from honcho import Honcho
h = Honcho(api_key=os.environ["HONCHO_API_KEY"], workspace_id="openclaw")
page = 1
all_peers = []
while True:
    sp = h.peers(page=page, size=100)
    items = list(sp.items) if hasattr(sp,'items') else list(sp)
    if not items: break
    all_peers.extend(items)
    if len(items) < 100: break
    page += 1
expected_canonical = {"owner", "agent-carnie", "allen", "mia", "parth", "jay-ram", "agent-peter", "agent-claude", "zac", "jiarui"}
found = {p.id for p in all_peers}
print(f"  total peers: {len(all_peers)}")
print(f"  canonical peers found: {sorted(expected_canonical & found)}")
print(f"  missing canonical: {sorted(expected_canonical - found)}")
# Verify agent-carnie has the agentId metadata
for p in all_peers:
    if p.id == "agent-carnie":
        meta = p.get_metadata()
        ok = meta.get("agentId") == "main"
        print(f"  agent-carnie.metadata.agentId = main: {'OK' if ok else 'FAIL'} (got {meta})")
        break
else:
    print("  WARN: agent-carnie peer not found")
PY
echo

echo "===== DONE $(date) ====="
