#!/usr/bin/env node
/**
 * Upload a single batch of chat sessions. Called by shell wrapper.
 * Usage: node honcho-upload-batch.cjs <start> <count>
 */
const { Honcho } = require('@honcho-ai/sdk');
const fs = require('fs');
const path = require('path');

const HOME = process.env.HOME;
const SESSIONS_DIR = path.join(HOME, '.openclaw/agents/main/sessions');
const start = parseInt(process.argv[2] || '0');
const count = parseInt(process.argv[3] || '50');

const envFile = fs.readFileSync(path.join(HOME, '.openclaw/.env'), 'utf8');
const API_KEY = envFile.split('\n').find(l => l.startsWith('HONCHO_API_KEY=')).split('=').slice(1).join('=').trim();

(async () => {
    const honcho = new Honcho({ apiKey: API_KEY, environment: 'production', workspaceId: 'openclaw' });
    const owner = await honcho.peer('owner');
    const agent = await honcho.peer('agent-main');
    const session = await honcho.session('bulk-upload-chatlogs-2026-03-22');
    await session.addPeers([owner, agent]);

    const allFiles = fs.readdirSync(SESSIONS_DIR).filter(f => f.endsWith('.jsonl')).sort();
    const batch = allFiles.slice(start, start + count);
    let bytes = 0, msgs = 0, sessions = 0;

    for (const fn of batch) {
        const lines = fs.readFileSync(path.join(SESSIONS_DIR, fn), 'utf8').split('\n');
        const msgBatch = [];
        for (const line of lines) {
            if (!line.trim()) continue;
            try {
                const d = JSON.parse(line);
                if (d.type === 'message') {
                    const msg = d.message || {};
                    let text = '';
                    if (typeof msg.content === 'string') text = msg.content;
                    else if (Array.isArray(msg.content)) text = msg.content.filter(p => p?.type === 'text').map(p => p.text || '').join(' ');
                    if (!text.trim()) continue;
                    text = text.slice(0, 24500);
                    if (msg.role === 'user') msgBatch.push(owner.message(text));
                    else if (msg.role === 'assistant') msgBatch.push(agent.message(text));
                    bytes += text.length; msgs++;
                }
            } catch {}
        }
        if (msgBatch.length) {
            for (let i = 0; i < msgBatch.length; i += 15) {
                await session.addMessages(msgBatch.slice(i, i + 15));
            }
            sessions++;
        }
    }
    console.log(`${start}-${start+count}: ${sessions} sessions, ${msgs} msgs, ${bytes} bytes`);
})().catch(e => { console.error(`FATAL at ${start}: ${e.message}`); process.exit(1); });
