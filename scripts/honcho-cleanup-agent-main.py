#!/usr/bin/env python3
"""
Cleanup before ingest-resume (Round 4):

1. Set workspace metadata agentPeerMap.main = agent-carnie (canonical peer for plugin writes)
2. Delete all sessions that have agent-main as a peer (post-crash stray writes)
3. Delete the agent-main peer itself

Idempotent. Safe to re-run.
"""
import os
import sys
import time
from honcho import Honcho

API_KEY = os.environ["HONCHO_API_KEY"]
WORKSPACE = os.environ.get("HONCHO_WORKSPACE_ID", "openclaw")

h = Honcho(api_key=API_KEY, workspace_id=WORKSPACE)

print(f"base_url: {h.base_url}", flush=True)
print(f"workspace: {WORKSPACE}", flush=True)
print()

# ---- Step 1: workspace metadata ----
md = h.get_metadata() or {}
print(f"Current workspace metadata: {md}", flush=True)
md = dict(md)
md["agentPeerMap"] = {"main": "agent-carnie"}
h.set_metadata(md)
print(f"Updated workspace metadata: {h.get_metadata()}", flush=True)
print()

# ---- Step 2: find sessions with agent-main peer ----
print("Scanning all sessions for agent-main attribution...", flush=True)
all_sessions = list(h.sessions())
print(f"Total sessions in workspace: {len(all_sessions)}", flush=True)

agent_main_sessions = []
for i, s in enumerate(all_sessions, 1):
    try:
        peers = list(s.get_peers())
        peer_ids = [p.id for p in peers]
        if "agent-main" in peer_ids:
            agent_main_sessions.append(s)
    except Exception as e:
        print(f"  WARN: could not get peers for {s.id}: {e}", flush=True)
    if i % 50 == 0:
        print(f"  scanned {i}/{len(all_sessions)} sessions...", flush=True)

print(f"\nSessions with agent-main peer: {len(agent_main_sessions)}", flush=True)
for s in agent_main_sessions[:10]:
    print(f"  - {s.id}", flush=True)
if len(agent_main_sessions) > 10:
    print(f"  ... and {len(agent_main_sessions) - 10} more", flush=True)

# ---- Step 3: delete them ----
if agent_main_sessions:
    print(f"\nDeleting {len(agent_main_sessions)} sessions...", flush=True)
    deleted = 0
    for i, s in enumerate(agent_main_sessions, 1):
        try:
            s.delete()
            deleted += 1
            if i % 10 == 0:
                print(f"  deleted {deleted}/{len(agent_main_sessions)}", flush=True)
            time.sleep(0.1)  # gentle
        except Exception as e:
            print(f"  ERR deleting {s.id}: {e}", flush=True)
    print(f"Deleted {deleted} sessions.", flush=True)
else:
    print("\nNo agent-main sessions to delete.", flush=True)

# ---- Step 4: delete agent-main peer ----
print("\nLooking for agent-main peer...", flush=True)
peers = list(h.peers())
agent_main_peer = next((p for p in peers if p.id == "agent-main"), None)
if agent_main_peer:
    try:
        # SDK API: try delete method
        if hasattr(agent_main_peer, "delete"):
            agent_main_peer.delete()
            print("Deleted agent-main peer.", flush=True)
        else:
            # Fall back to direct API
            print("  no .delete() method on peer; trying workspaces API", flush=True)
            # Use the underlying client
            from honcho._client import Honcho as _H
            print(f"  peer methods: {[m for m in dir(agent_main_peer) if not m.startswith('_')]}", flush=True)
    except Exception as e:
        print(f"ERR deleting peer: {e}", flush=True)
else:
    print("agent-main peer not found (already cleaned up).", flush=True)

# ---- Verify ----
print("\nFinal state:", flush=True)
print(f"  workspace metadata: {h.get_metadata()}", flush=True)
final_peers = list(h.peers())
print(f"  peers ({len(final_peers)}):", flush=True)
for p in final_peers:
    print(f"    - {p.id}  metadata={p.get_metadata()}", flush=True)
final_sessions = list(h.sessions())
print(f"  sessions: {len(final_sessions)}", flush=True)
