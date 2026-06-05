#!/usr/bin/env python3
"""
Honcho Bulk Upload — Initial data ingestion for Carnie/Minh's memory.

Uploads:
  Batch 1: All of ehoy repo (text files + git log)
  Batch 2: Carnie chat logs (OpenClaw sessions)
  Batch 3: Carnie workspace files (skills, memory, config, git log)

User/owner files → owner peer
Agent/self files → agent peer
"""

import os
import sys
import json
import glob
import subprocess
import time

try:
    from honcho import Honcho
except ImportError:
    print("Installing honcho-ai SDK...")
    subprocess.check_call([sys.executable, "-m", "pip", "install", "honcho-ai", "-q"])
    from honcho import Honcho

# --- Config ---
API_KEY = os.environ.get("HONCHO_API_KEY", "")
if not API_KEY:
    env_file = os.path.expanduser("~/.openclaw/.env")
    if os.path.exists(env_file):
        with open(env_file) as f:
            for line in f:
                if line.startswith("HONCHO_API_KEY="):
                    API_KEY = line.strip().split("=", 1)[1]
                    break

if not API_KEY:
    print("ERROR: No HONCHO_API_KEY found")
    sys.exit(1)

WORKSPACE = os.path.expanduser("~/.openclaw/workspace")
EHOY = os.path.join(WORKSPACE, "ehoy")
SESSIONS_DIR = os.path.expanduser("~/.openclaw/agents/main/sessions")

# --- Init Honcho ---
print("Connecting to Honcho...")
honcho = Honcho(
    api_key=API_KEY,
    environment="production",
    workspace_id="openclaw"
)

owner = honcho.peer("owner")
agent = honcho.peer("agent-main")
print(f"Peers: owner={owner.id}, agent={agent.id}")

# --- Helpers ---
def upload_file_as_message(session, peer, filepath, label=None):
    """Upload a file's content as a message."""
    try:
        with open(filepath, 'r', encoding='utf-8', errors='replace') as f:
            content = f.read().strip()
        if not content or len(content) < 5:
            return 0
        
        prefix = f"[File: {label or os.path.basename(filepath)}]\n\n"
        msg_content = prefix + content
        
        # Honcho has message size limits — chunk if needed
        MAX_CHARS = 100000  # ~25k tokens per message
        if len(msg_content) > MAX_CHARS:
            chunks = [msg_content[i:i+MAX_CHARS] for i in range(0, len(msg_content), MAX_CHARS)]
            messages = []
            for i, chunk in enumerate(chunks):
                if i > 0:
                    chunk = f"[File: {label or os.path.basename(filepath)} (part {i+1}/{len(chunks)})]\n\n" + chunk
                messages.append(peer.message(chunk))
            session.add_messages(messages)
            return len(msg_content)
        else:
            session.add_messages([peer.message(msg_content)])
            return len(msg_content)
    except Exception as e:
        print(f"  ERROR uploading {filepath}: {e}")
        return 0

def find_text_files(directory, extensions=None, exclude_dirs=None):
    """Find all text files in a directory."""
    if extensions is None:
        extensions = {'.md', '.csv', '.txt', '.json', '.yaml', '.yml', '.py', '.sh', '.ts', '.js'}
    if exclude_dirs is None:
        exclude_dirs = {'.git', 'node_modules', '__pycache__', '.venv', 'venv'}
    
    files = []
    for root, dirs, filenames in os.walk(directory):
        dirs[:] = [d for d in dirs if d not in exclude_dirs]
        for fn in sorted(filenames):
            if any(fn.endswith(ext) for ext in extensions):
                files.append(os.path.join(root, fn))
    return files

def generate_git_log(repo_path, label):
    """Generate a formatted git log."""
    try:
        result = subprocess.run(
            ["git", "log", "--format=## %h — %ai\n**%an:** %s\n\n%b---"],
            cwd=repo_path, capture_output=True, text=True, timeout=30
        )
        if result.returncode == 0 and result.stdout.strip():
            return f"# Git History: {label}\n\n{result.stdout}"
    except:
        pass
    return None

# ============================================================
# BATCH 1: All of ehoy
# ============================================================
print("\n" + "="*60)
print("BATCH 1: ehoy repo")
print("="*60)

session_ehoy = honcho.session("bulk-upload-ehoy-2026-03-22")
session_ehoy.add_peers([owner, agent])

# User/owner files
user_files_ehoy = [
    "USER.md", "MEMORY.md",
]
agent_files_ehoy = [
    "SOUL.md", "AGENTS.md", "TOOLS.md", "BOOTSTRAP.md", "IDENTITY.md",
]

total_bytes = 0
file_count = 0

# Upload root-level user files
for fn in user_files_ehoy:
    fp = os.path.join(EHOY, fn)
    if os.path.exists(fp):
        b = upload_file_as_message(session_ehoy, owner, fp, f"ehoy/{fn}")
        if b:
            file_count += 1
            total_bytes += b
            print(f"  ✓ ehoy/{fn} ({b:,} bytes) → owner")

# Upload root-level agent files
for fn in agent_files_ehoy:
    fp = os.path.join(EHOY, fn)
    if os.path.exists(fp):
        b = upload_file_as_message(session_ehoy, agent, fp, f"ehoy/{fn}")
        if b:
            file_count += 1
            total_bytes += b
            print(f"  ✓ ehoy/{fn} ({b:,} bytes) → agent")

# Upload directories — user peer
user_dirs = ["log/daily", "log/diary", "tasks", "archive"]
for d in user_dirs:
    dp = os.path.join(EHOY, d)
    if os.path.isdir(dp):
        files = find_text_files(dp)
        for fp in files:
            rel = os.path.relpath(fp, EHOY)
            b = upload_file_as_message(session_ehoy, owner, fp, f"ehoy/{rel}")
            if b:
                file_count += 1
                total_bytes += b
        print(f"  ✓ ehoy/{d}/ ({len(files)} files) → owner")

# Upload directories — agent peer
agent_dirs = ["architecture", "skills"]
for d in agent_dirs:
    dp = os.path.join(EHOY, d)
    if os.path.isdir(dp):
        files = find_text_files(dp)
        for fp in files:
            rel = os.path.relpath(fp, EHOY)
            b = upload_file_as_message(session_ehoy, agent, fp, f"ehoy/{rel}")
            if b:
                file_count += 1
                total_bytes += b
        print(f"  ✓ ehoy/{d}/ ({len(files)} files) → agent")

# ehoy git log
git_log = generate_git_log(EHOY, "ehoy (menhguin/ehoy)")
if git_log:
    session_ehoy.add_messages([owner.message(f"[File: ehoy-git-history.md]\n\n{git_log}")])
    total_bytes += len(git_log)
    file_count += 1
    print(f"  ✓ ehoy git log ({len(git_log):,} bytes) → owner")

print(f"\nBatch 1 complete: {file_count} files, {total_bytes:,} bytes")

# ============================================================
# BATCH 2: Carnie chat logs
# ============================================================
print("\n" + "="*60)
print("BATCH 2: Carnie chat logs (OpenClaw sessions)")
print("="*60)

session_chatlogs = honcho.session("bulk-upload-chatlogs-2026-03-22")
session_chatlogs.add_peers([owner, agent])

jsonl_files = sorted(glob.glob(os.path.join(SESSIONS_DIR, "*.jsonl")))
chat_bytes = 0
chat_msgs = 0
sessions_processed = 0

for jf in jsonl_files:
    messages_batch = []
    with open(jf) as fh:
        session_id = os.path.basename(jf).replace('.jsonl', '')
        for line in fh:
            try:
                d = json.loads(line)
                if d.get('type') == 'message':
                    msg = d.get('message', {})
                    role = msg.get('role', '')
                    content = msg.get('content', '')
                    
                    if not content:
                        continue
                    
                    # Extract text from content
                    text = ''
                    if isinstance(content, str):
                        text = content
                    elif isinstance(content, list):
                        text = ' '.join(
                            p.get('text', '') for p in content 
                            if isinstance(p, dict) and p.get('type') == 'text'
                        )
                    
                    if not text.strip():
                        continue
                    
                    if role == 'user':
                        messages_batch.append(owner.message(text[:100000]))
                    elif role == 'assistant':
                        messages_batch.append(agent.message(text[:100000]))
                    
                    chat_bytes += len(text)
                    chat_msgs += 1
            except:
                pass
    
    if messages_batch:
        try:
            # Upload in chunks to avoid API limits
            CHUNK_SIZE = 50
            for i in range(0, len(messages_batch), CHUNK_SIZE):
                chunk = messages_batch[i:i+CHUNK_SIZE]
                session_chatlogs.add_messages(chunk)
            sessions_processed += 1
        except Exception as e:
            print(f"  ERROR on session {session_id}: {e}")

    if sessions_processed % 50 == 0 and sessions_processed > 0:
        print(f"  ... processed {sessions_processed}/{len(jsonl_files)} sessions ({chat_msgs:,} messages)")

print(f"\nBatch 2 complete: {sessions_processed} sessions, {chat_msgs:,} messages, {chat_bytes:,} bytes")

# ============================================================
# BATCH 3: Carnie workspace (excluding sub-repos)
# ============================================================
print("\n" + "="*60)
print("BATCH 3: Carnie workspace files")
print("="*60)

session_carnie = honcho.session("bulk-upload-carnie-2026-03-22")
session_carnie.add_peers([owner, agent])

carnie_bytes = 0
carnie_count = 0

# Root workspace files → agent peer
exclude_subrepos = {'ehoy', 'peter-bot', 'hud-rfp-liveweb', 'hud-resend-emails', 
                    'hud-automations', 'ehoy-data', '.git', 'node_modules'}

for fn in os.listdir(WORKSPACE):
    fp = os.path.join(WORKSPACE, fn)
    if os.path.isfile(fp) and any(fn.endswith(ext) for ext in ['.md', '.json', '.yaml', '.yml', '.sh']):
        b = upload_file_as_message(session_carnie, agent, fp, f"carnie/{fn}")
        if b:
            carnie_count += 1
            carnie_bytes += b
            print(f"  ✓ carnie/{fn} ({b:,} bytes) → agent")

# Skills → agent peer
skills_dir = os.path.join(WORKSPACE, "skills")
if os.path.isdir(skills_dir):
    files = find_text_files(skills_dir)
    for fp in files:
        rel = os.path.relpath(fp, WORKSPACE)
        b = upload_file_as_message(session_carnie, agent, fp, f"carnie/{rel}")
        if b:
            carnie_count += 1
            carnie_bytes += b
    print(f"  ✓ carnie/skills/ ({len(files)} files) → agent")

# Memory → owner peer (describes user observations)
mem_dir = os.path.join(WORKSPACE, "memory")
if os.path.isdir(mem_dir):
    files = find_text_files(mem_dir, extensions={'.md', '.json'})
    for fp in files:
        rel = os.path.relpath(fp, WORKSPACE)
        b = upload_file_as_message(session_carnie, owner, fp, f"carnie/{rel}")
        if b:
            carnie_count += 1
            carnie_bytes += b
    print(f"  ✓ carnie/memory/ ({len(files)} files) → owner")

# Carnie git log → agent peer
git_log_carnie = generate_git_log(WORKSPACE, "carnie-the-carnifex (menhguin/carnie-the-carnifex)")
if git_log_carnie:
    session_carnie.add_messages([agent.message(f"[File: carnie-git-history.md]\n\n{git_log_carnie}")])
    carnie_bytes += len(git_log_carnie)
    carnie_count += 1
    print(f"  ✓ carnie git log ({len(git_log_carnie):,} bytes) → agent")

print(f"\nBatch 3 complete: {carnie_count} files, {carnie_bytes:,} bytes")

# ============================================================
# SUMMARY
# ============================================================
grand_total = total_bytes + chat_bytes + carnie_bytes
print("\n" + "="*60)
print("UPLOAD COMPLETE")
print("="*60)
print(f"Batch 1 (ehoy):        {total_bytes:>12,} bytes")
print(f"Batch 2 (chat logs):   {chat_bytes:>12,} bytes")
print(f"Batch 3 (carnie):      {carnie_bytes:>12,} bytes")
print(f"{'─'*45}")
print(f"Grand total:           {grand_total:>12,} bytes")
print(f"Estimated tokens:      {grand_total // 4:>12,}")
print(f"Estimated cost:        ${grand_total / 4 * 2 / 1000000:>11.2f}")
print()

# Check queue status
try:
    status = honcho.queue_status()
    print(f"Queue status: {status.completed_work_units} completed, {status.in_progress_work_units} in progress, {status.pending_work_units} pending")
except Exception as e:
    print(f"Queue status check failed: {e}")
