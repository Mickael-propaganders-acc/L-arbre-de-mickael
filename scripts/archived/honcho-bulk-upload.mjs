#!/usr/bin/env node
/**
 * Honcho Bulk Upload — Initial data ingestion for Carnie/Minh's memory.
 * Uses the @honcho-ai/sdk already installed with the openclaw-honcho plugin.
 */

import { Honcho } from '@honcho-ai/sdk';
import { readFileSync, readdirSync, statSync, existsSync } from 'fs';
import { join, relative, extname, basename } from 'path';
import { execSync } from 'child_process';

// --- Config ---
const HOME = process.env.HOME;
const WORKSPACE = join(HOME, '.openclaw/workspace');
const EHOY = join(WORKSPACE, 'ehoy');
const SESSIONS_DIR = join(HOME, '.openclaw/agents/main/sessions');

let API_KEY = process.env.HONCHO_API_KEY || '';
if (!API_KEY) {
    const envFile = join(HOME, '.openclaw/.env');
    if (existsSync(envFile)) {
        const lines = readFileSync(envFile, 'utf8').split('\n');
        for (const line of lines) {
            if (line.startsWith('HONCHO_API_KEY=')) {
                API_KEY = line.split('=').slice(1).join('=').trim();
                break;
            }
        }
    }
}
if (!API_KEY) { console.error('No HONCHO_API_KEY'); process.exit(1); }

// --- Init ---
console.log('Connecting to Honcho...');
const honcho = new Honcho({ apiKey: API_KEY, environment: 'production', workspaceId: 'openclaw' });
const owner = await honcho.peer('owner');
const agent = await honcho.peer('agent-main');
console.log(`Peers ready: owner, agent-main`);

// --- Helpers ---
const TEXT_EXTS = new Set(['.md', '.csv', '.txt', '.json', '.yaml', '.yml', '.py', '.sh', '.ts', '.js']);
const SKIP_DIRS = new Set(['.git', 'node_modules', '__pycache__', '.venv', 'venv']);

function findTextFiles(dir) {
    const results = [];
    if (!existsSync(dir)) return results;
    function walk(d) {
        for (const entry of readdirSync(d, { withFileTypes: true })) {
            if (entry.isDirectory() && !SKIP_DIRS.has(entry.name)) {
                walk(join(d, entry.name));
            } else if (entry.isFile() && TEXT_EXTS.has(extname(entry.name))) {
                results.push(join(d, entry.name));
            }
        }
    }
    walk(dir);
    return results.sort();
}

function readText(fp) {
    try { return readFileSync(fp, 'utf8').trim(); } catch { return ''; }
}

function gitLog(repoPath, label) {
    try {
        const out = execSync('git log --format="## %h — %ai%n**%an:** %s%n%n%b---"', { cwd: repoPath, encoding: 'utf8', timeout: 30000 });
        return `# Git History: ${label}\n\n${out}`;
    } catch { return null; }
}

async function uploadMessages(session, msgs) {
    const CHUNK = 20;
    for (let i = 0; i < msgs.length; i += CHUNK) {
        const chunk = msgs.slice(i, i + CHUNK);
        await session.addMessages(chunk);
        // Small delay to avoid rate limiting
        if (i + CHUNK < msgs.length) await new Promise(r => setTimeout(r, 200));
    }
}

// --- Main ---
let grandTotal = 0;

// ====== BATCH 1: ehoy ======
console.log('\n' + '='.repeat(60));
console.log('BATCH 1: ehoy repo');
console.log('='.repeat(60));

const sessionEhoy = await honcho.session('bulk-upload-ehoy-2026-03-22');
await sessionEhoy.addPeers([owner, agent]);

const USER_FILES = ['USER.md', 'MEMORY.md'];
const AGENT_FILES = ['SOUL.md', 'AGENTS.md', 'TOOLS.md', 'BOOTSTRAP.md', 'IDENTITY.md'];
const USER_DIRS = ['log/daily', 'log/diary', 'tasks', 'archive'];
const AGENT_DIRS = ['architecture', 'skills'];

let b1Bytes = 0, b1Files = 0;
let msgBatch = [];

// Root user files
for (const fn of USER_FILES) {
    const fp = join(EHOY, fn);
    if (existsSync(fp)) {
        const text = readText(fp);
        if (text.length > 5) {
            msgBatch.push(owner.message(`[File: ehoy/${fn}]\n\n${text}`));
            b1Bytes += text.length; b1Files++;
            console.log(`  ✓ ehoy/${fn} (${text.length.toLocaleString()} bytes) → owner`);
        }
    }
}

// Root agent files
for (const fn of AGENT_FILES) {
    const fp = join(EHOY, fn);
    if (existsSync(fp)) {
        const text = readText(fp);
        if (text.length > 5) {
            msgBatch.push(agent.message(`[File: ehoy/${fn}]\n\n${text}`));
            b1Bytes += text.length; b1Files++;
            console.log(`  ✓ ehoy/${fn} (${text.length.toLocaleString()} bytes) → agent`);
        }
    }
}

// Upload batch so far
if (msgBatch.length) { await uploadMessages(sessionEhoy, msgBatch); msgBatch = []; }

// User directories
for (const d of USER_DIRS) {
    const files = findTextFiles(join(EHOY, d));
    let dirMsgs = [];
    for (const fp of files) {
        const text = readText(fp);
        if (text.length > 5) {
            const rel = relative(EHOY, fp);
            // Chunk large files at 24000 chars (API limit is 25000)
            const MAX = 24000;
            const prefix = `[File: ehoy/${rel}]`;
            if (text.length <= MAX - prefix.length - 10) {
                dirMsgs.push(owner.message(`${prefix}\n\n${text}`));
            } else {
                const chunks = [];
                for (let ci = 0; ci < text.length; ci += MAX - 200) {
                    chunks.push(text.slice(ci, ci + MAX - 200));
                }
                for (let ci = 0; ci < chunks.length; ci++) {
                    const lbl = chunks.length > 1 ? ` (part ${ci+1}/${chunks.length})` : '';
                    dirMsgs.push(owner.message(`${prefix}${lbl}\n\n${chunks[ci]}`));
                }
            }
            b1Bytes += text.length; b1Files++;
        }
    }
    if (dirMsgs.length) {
        await uploadMessages(sessionEhoy, dirMsgs);
        console.log(`  ✓ ehoy/${d}/ (${files.length} files) → owner`);
    }
}

// Agent directories
for (const d of AGENT_DIRS) {
    const files = findTextFiles(join(EHOY, d));
    let dirMsgs = [];
    for (const fp of files) {
        const text = readText(fp);
        if (text.length > 5) {
            const rel = relative(EHOY, fp);
            const MAX = 24000;
            const prefix = `[File: ehoy/${rel}]`;
            if (text.length <= MAX - prefix.length - 10) {
                dirMsgs.push(agent.message(`${prefix}\n\n${text}`));
            } else {
                const chunks = [];
                for (let ci = 0; ci < text.length; ci += MAX - 200) {
                    chunks.push(text.slice(ci, ci + MAX - 200));
                }
                for (let ci = 0; ci < chunks.length; ci++) {
                    const lbl = chunks.length > 1 ? ` (part ${ci+1}/${chunks.length})` : '';
                    dirMsgs.push(agent.message(`${prefix}${lbl}\n\n${chunks[ci]}`));
                }
            }
            b1Bytes += text.length; b1Files++;
        }
    }
    if (dirMsgs.length) {
        await uploadMessages(sessionEhoy, dirMsgs);
        console.log(`  ✓ ehoy/${d}/ (${files.length} files) → agent`);
    }
}

// ehoy git log — chunk at 24k
const ehoyGitLog = gitLog(EHOY, 'ehoy (menhguin/ehoy)');
if (ehoyGitLog) {
    const MAX_GL = 23800;
    const glMsgs = [];
    for (let gi = 0; gi < ehoyGitLog.length; gi += MAX_GL) {
        const part = Math.floor(gi / MAX_GL) + 1;
        const total = Math.ceil(ehoyGitLog.length / MAX_GL);
        const lbl = total > 1 ? ` (part ${part}/${total})` : '';
        glMsgs.push(owner.message(`[File: ehoy-git-history.md${lbl}]\n\n${ehoyGitLog.slice(gi, gi + MAX_GL)}`));
    }
    await uploadMessages(sessionEhoy, glMsgs);
    b1Bytes += ehoyGitLog.length; b1Files++;
    console.log(`  ✓ ehoy git log (${ehoyGitLog.length.toLocaleString()} bytes, ${glMsgs.length} parts) → owner`);
}

grandTotal += b1Bytes;
console.log(`\nBatch 1 complete: ${b1Files} items, ${b1Bytes.toLocaleString()} bytes`);

// ====== BATCH 2: Chat logs ======
console.log('\n' + '='.repeat(60));
console.log('BATCH 2: Carnie chat logs');
console.log('='.repeat(60));

const sessionChats = await honcho.session('bulk-upload-chatlogs-2026-03-22');
await sessionChats.addPeers([owner, agent]);

const jsonlFiles = readdirSync(SESSIONS_DIR)
    .filter(f => f.endsWith('.jsonl'))
    .sort()
    .map(f => join(SESSIONS_DIR, f));

let b2Bytes = 0, b2Msgs = 0, b2Sessions = 0;

for (const jf of jsonlFiles) {
    const lines = readFileSync(jf, 'utf8').split('\n');
    let sessionMsgs = [];
    
    for (const line of lines) {
        if (!line.trim()) continue;
        try {
            const d = JSON.parse(line);
            if (d.type === 'message') {
                const msg = d.message || {};
                const role = msg.role;
                let text = '';
                
                if (typeof msg.content === 'string') {
                    text = msg.content;
                } else if (Array.isArray(msg.content)) {
                    text = msg.content
                        .filter(p => p && p.type === 'text')
                        .map(p => p.text || '')
                        .join(' ');
                }
                
                if (!text.trim()) continue;
                text = text.slice(0, 24500);
                
                if (role === 'user') sessionMsgs.push(owner.message(text));
                else if (role === 'assistant') sessionMsgs.push(agent.message(text));
                
                b2Bytes += text.length;
                b2Msgs++;
            }
        } catch {}
    }
    
    if (sessionMsgs.length) {
        try {
            await uploadMessages(sessionChats, sessionMsgs);
            b2Sessions++;
        } catch (e) {
            console.error(`  ERROR: session ${basename(jf)}: ${e.message}`);
        }
    }
    
    if (b2Sessions % 100 === 0 && b2Sessions > 0) {
        console.log(`  ... ${b2Sessions}/${jsonlFiles.length} sessions (${b2Msgs.toLocaleString()} msgs)`);
    }
}

grandTotal += b2Bytes;
console.log(`\nBatch 2 complete: ${b2Sessions} sessions, ${b2Msgs.toLocaleString()} messages, ${b2Bytes.toLocaleString()} bytes`);

// ====== BATCH 3: Carnie workspace ======
console.log('\n' + '='.repeat(60));
console.log('BATCH 3: Carnie workspace');
console.log('='.repeat(60));

const sessionCarnie = await honcho.session('bulk-upload-carnie-2026-03-22');
await sessionCarnie.addPeers([owner, agent]);

const SUBREPO_DIRS = new Set(['ehoy', 'peter-bot', 'hud-rfp-liveweb', 'hud-resend-emails', 'hud-automations', 'ehoy-data', '.git', 'node_modules']);
let b3Bytes = 0, b3Files = 0;

// Root files → agent
const rootFiles = readdirSync(WORKSPACE)
    .filter(f => !f.startsWith('.') && TEXT_EXTS.has(extname(f)) && statSync(join(WORKSPACE, f)).isFile());

let rootMsgs = [];
for (const fn of rootFiles) {
    const text = readText(join(WORKSPACE, fn));
    if (text.length > 5) {
        rootMsgs.push(agent.message(`[File: carnie/${fn}]\n\n${text}`));
        b3Bytes += text.length; b3Files++;
        console.log(`  ✓ carnie/${fn} (${text.length.toLocaleString()} bytes) → agent`);
    }
}
if (rootMsgs.length) await uploadMessages(sessionCarnie, rootMsgs);

// Skills → agent
const skillFiles = findTextFiles(join(WORKSPACE, 'skills'));
let skillMsgs = [];
for (const fp of skillFiles) {
    const text = readText(fp);
    if (text.length > 5) {
        const rel = relative(WORKSPACE, fp);
        const sPrefix = `[File: carnie/${rel}]`;
        if (text.length <= 24000) {
            skillMsgs.push(agent.message(`${sPrefix}\n\n${text}`));
        } else {
            const sCh = [];
            for (let si = 0; si < text.length; si += 23800) sCh.push(text.slice(si, si + 23800));
            for (let si = 0; si < sCh.length; si++) {
                const sLbl = sCh.length > 1 ? ` (part ${si+1}/${sCh.length})` : '';
                skillMsgs.push(agent.message(`${sPrefix}${sLbl}\n\n${sCh[si]}`));
            }
        }
        b3Bytes += text.length; b3Files++;
    }
}
if (skillMsgs.length) {
    await uploadMessages(sessionCarnie, skillMsgs);
    console.log(`  ✓ carnie/skills/ (${skillFiles.length} files) → agent`);
}

// Memory → owner
const memFiles = findTextFiles(join(WORKSPACE, 'memory'), new Set(['.md', '.json']));
let memMsgs = [];
for (const fp of memFiles) {
    const text = readText(fp);
    if (text.length > 5) {
        const rel = relative(WORKSPACE, fp);
        memMsgs.push(owner.message(`[File: carnie/${rel}]\n\n${text}`));
        b3Bytes += text.length; b3Files++;
    }
}
if (memMsgs.length) {
    await uploadMessages(sessionCarnie, memMsgs);
    console.log(`  ✓ carnie/memory/ (${memFiles.length} files) → owner`);
}

// Carnie git log → agent (chunked)
const carnieGitLog = gitLog(WORKSPACE, 'carnie-the-carnifex');
if (carnieGitLog) {
    const MAX_CGL = 23800;
    const cglMsgs = [];
    for (let gi = 0; gi < carnieGitLog.length; gi += MAX_CGL) {
        const part = Math.floor(gi / MAX_CGL) + 1;
        const total = Math.ceil(carnieGitLog.length / MAX_CGL);
        const lbl = total > 1 ? ` (part ${part}/${total})` : '';
        cglMsgs.push(agent.message(`[File: carnie-git-history.md${lbl}]\n\n${carnieGitLog.slice(gi, gi + MAX_CGL)}`));
    }
    await uploadMessages(sessionCarnie, cglMsgs);
    b3Bytes += carnieGitLog.length; b3Files++;
    console.log(`  ✓ carnie git log (${carnieGitLog.length.toLocaleString()} bytes, ${cglMsgs.length} parts) → agent`);
}

grandTotal += b3Bytes;
console.log(`\nBatch 3 complete: ${b3Files} items, ${b3Bytes.toLocaleString()} bytes`);

// ====== SUMMARY ======
console.log('\n' + '='.repeat(60));
console.log('UPLOAD COMPLETE');
console.log('='.repeat(60));
console.log(`Batch 1 (ehoy):        ${b1Bytes.toLocaleString().padStart(15)} bytes`);
console.log(`Batch 2 (chat logs):   ${b2Bytes.toLocaleString().padStart(15)} bytes`);
console.log(`Batch 3 (carnie):      ${b3Bytes.toLocaleString().padStart(15)} bytes`);
console.log('─'.repeat(45));
console.log(`Grand total:           ${grandTotal.toLocaleString().padStart(15)} bytes`);
console.log(`Estimated tokens:      ${(grandTotal / 4 | 0).toLocaleString().padStart(15)}`);
console.log(`Estimated cost:        $${(grandTotal / 4 * 2 / 1000000).toFixed(2).padStart(14)}`);

try {
    const qs = await honcho.queueStatus();
    console.log(`\nQueue: ${qs.completedWorkUnits} done, ${qs.inProgressWorkUnits} active, ${qs.pendingWorkUnits} pending`);
} catch (e) {
    console.log(`Queue status: ${e.message}`);
}
