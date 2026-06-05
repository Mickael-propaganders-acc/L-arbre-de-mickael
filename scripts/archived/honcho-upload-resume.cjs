#!/usr/bin/env node
/**
 * Resume upload: Batch 2 (remaining chat logs) + Batch 3 (carnie workspace)
 * Batch 1 (ehoy) already uploaded successfully.
 */
const { Honcho } = require('@honcho-ai/sdk');
const fs = require('fs');
const path = require('path');
const { execSync } = require('child_process');

const HOME = process.env.HOME;
const WORKSPACE = path.join(HOME, '.openclaw/workspace');
const SESSIONS_DIR = path.join(HOME, '.openclaw/agents/main/sessions');

// Read API key
const envFile = fs.readFileSync(path.join(HOME, '.openclaw/.env'), 'utf8');
const API_KEY = envFile.split('\n').find(l => l.startsWith('HONCHO_API_KEY=')).split('=').slice(1).join('=').trim();

const TEXT_EXTS = new Set(['.md', '.csv', '.txt', '.json', '.yaml', '.yml', '.py', '.sh', '.ts', '.js']);
const SKIP_DIRS = new Set(['.git', 'node_modules', '__pycache__']);

function findTextFiles(dir) {
    const results = [];
    if (!fs.existsSync(dir)) return results;
    function walk(d) {
        for (const e of fs.readdirSync(d, { withFileTypes: true })) {
            if (e.isDirectory() && !SKIP_DIRS.has(e.name)) walk(path.join(d, e.name));
            else if (e.isFile() && TEXT_EXTS.has(path.extname(e.name))) results.push(path.join(d, e.name));
        }
    }
    walk(dir);
    return results.sort();
}

async function uploadChunked(session, msgs) {
    for (let i = 0; i < msgs.length; i += 15) {
        const chunk = msgs.slice(i, i + 15);
        await session.addMessages(chunk);
        if (i + 15 < msgs.length) await new Promise(r => setTimeout(r, 100));
    }
}

(async () => {
    console.log('Connecting...');
    const honcho = new Honcho({ apiKey: API_KEY, environment: 'production', workspaceId: 'openclaw' });
    const owner = await honcho.peer('owner');
    const agent = await honcho.peer('agent-main');

    // ====== BATCH 2: Chat logs (resume from session 100) ======
    console.log('\n=== BATCH 2: Chat logs (resuming) ===');
    const sessionChats = await honcho.session('bulk-upload-chatlogs-2026-03-22');
    await sessionChats.addPeers([owner, agent]);

    const jsonlFiles = fs.readdirSync(SESSIONS_DIR).filter(f => f.endsWith('.jsonl')).sort();
    let b2Bytes = 0, b2Msgs = 0, b2Sessions = 0;

    // Skip first 100 (already uploaded)
    const remaining = jsonlFiles.slice(100);
    console.log(`  Skipping first 100, processing ${remaining.length} remaining...`);

    for (const fn of remaining) {
        const lines = fs.readFileSync(path.join(SESSIONS_DIR, fn), 'utf8').split('\n');
        const msgs = [];
        for (const line of lines) {
            if (!line.trim()) continue;
            try {
                const d = JSON.parse(line);
                if (d.type === 'message') {
                    const msg = d.message || {};
                    let text = '';
                    if (typeof msg.content === 'string') text = msg.content;
                    else if (Array.isArray(msg.content)) text = msg.content.filter(p => p && p.type === 'text').map(p => p.text || '').join(' ');
                    if (!text.trim()) continue;
                    text = text.slice(0, 24500);
                    if (msg.role === 'user') msgs.push(owner.message(text));
                    else if (msg.role === 'assistant') msgs.push(agent.message(text));
                    b2Bytes += text.length; b2Msgs++;
                }
            } catch {}
        }
        if (msgs.length) {
            try { await uploadChunked(sessionChats, msgs); b2Sessions++; }
            catch (e) { console.error(`  ERR ${fn}: ${e.message.slice(0,100)}`); }
        }
        if (b2Sessions % 50 === 0 && b2Sessions > 0) {
            console.log(`  ... ${b2Sessions}/${remaining.length} sessions (${b2Msgs.toLocaleString()} msgs)`);
        }
    }
    console.log(`  Batch 2: ${b2Sessions} sessions, ${b2Msgs.toLocaleString()} msgs, ${b2Bytes.toLocaleString()} bytes`);

    // ====== BATCH 3: Carnie workspace ======
    console.log('\n=== BATCH 3: Carnie workspace ===');
    const sessionCarnie = await honcho.session('bulk-upload-carnie-2026-03-22');
    await sessionCarnie.addPeers([owner, agent]);
    let b3Bytes = 0, b3Files = 0;
    const SUBREPOS = new Set(['ehoy','peter-bot','hud-rfp-liveweb','hud-resend-emails','hud-automations','ehoy-data']);

    // Root files → agent
    for (const fn of fs.readdirSync(WORKSPACE)) {
        const fp = path.join(WORKSPACE, fn);
        if (SUBREPOS.has(fn) || fn.startsWith('.')) continue;
        if (fs.statSync(fp).isFile() && TEXT_EXTS.has(path.extname(fn))) {
            const text = fs.readFileSync(fp, 'utf8').trim();
            if (text.length > 5) {
                await sessionCarnie.addMessages([agent.message(`[File: carnie/${fn}]\n\n${text.slice(0, 24500)}`)]);
                b3Bytes += Math.min(text.length, 24500); b3Files++;
            }
        }
    }
    console.log(`  ✓ root files → agent`);

    // Skills → agent
    const skillFiles = findTextFiles(path.join(WORKSPACE, 'skills'));
    let sMsgs = [];
    for (const fp of skillFiles) {
        const text = fs.readFileSync(fp, 'utf8').trim();
        if (text.length <= 5) continue;
        const rel = path.relative(WORKSPACE, fp);
        const t = text.slice(0, 24500);
        sMsgs.push(agent.message(`[File: carnie/${rel}]\n\n${t}`));
        b3Bytes += t.length; b3Files++;
    }
    if (sMsgs.length) await uploadChunked(sessionCarnie, sMsgs);
    console.log(`  ✓ skills (${skillFiles.length} files) → agent`);

    // Memory → owner
    const memFiles = findTextFiles(path.join(WORKSPACE, 'memory'));
    let mMsgs = [];
    for (const fp of memFiles) {
        const text = fs.readFileSync(fp, 'utf8').trim();
        if (text.length <= 5) continue;
        const rel = path.relative(WORKSPACE, fp);
        mMsgs.push(owner.message(`[File: carnie/${rel}]\n\n${text.slice(0, 24500)}`));
        b3Bytes += Math.min(text.length, 24500); b3Files++;
    }
    if (mMsgs.length) await uploadChunked(sessionCarnie, mMsgs);
    console.log(`  ✓ memory (${memFiles.length} files) → owner`);

    // Git log → agent (chunked)
    try {
        const gl = execSync('git log --format="## %h — %ai\\n**%an:** %s\\n\\n%b---"', { cwd: WORKSPACE, encoding: 'utf8', timeout: 30000 });
        const full = `# Git History: carnie-the-carnifex\n\n${gl}`;
        const glMsgs = [];
        for (let i = 0; i < full.length; i += 23800) {
            const p = Math.floor(i / 23800) + 1, t = Math.ceil(full.length / 23800);
            const lbl = t > 1 ? ` (part ${p}/${t})` : '';
            glMsgs.push(agent.message(`[File: carnie-git-history.md${lbl}]\n\n${full.slice(i, i + 23800)}`));
        }
        await uploadChunked(sessionCarnie, glMsgs);
        b3Bytes += full.length; b3Files++;
        console.log(`  ✓ git log (${full.length.toLocaleString()} bytes) → agent`);
    } catch (e) { console.error('  git log error:', e.message); }

    console.log(`  Batch 3: ${b3Files} files, ${b3Bytes.toLocaleString()} bytes`);

    // Summary
    const total = b2Bytes + b3Bytes;
    console.log(`\n=== DONE ===`);
    console.log(`Total this run: ${total.toLocaleString()} bytes (~${(total/4|0).toLocaleString()} tokens, ~$${(total/4*2/1000000).toFixed(2)})`);

    const qs = await honcho.queueStatus();
    console.log(`Queue: ${qs.completedWorkUnits} done, ${qs.inProgressWorkUnits} active, ${qs.pendingWorkUnits} pending (${qs.totalWorkUnits} total)`);
})().catch(e => { console.error('FATAL:', e.message); process.exit(1); });
