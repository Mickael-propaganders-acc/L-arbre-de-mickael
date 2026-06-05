#!/usr/bin/env npx tsx
/**
 * Layer 2b: Enrich candidates that have a twitter_handle via X API v2.
 *
 * Endpoint: GET /2/users/by?usernames=a,b,c,... (up to 100 per call)
 * Cost: ~$0.01 per call; 4 calls for ~319 handles = ~$0.04. Dedup within
 * 24h UTC window means retries are free.
 *
 * Required env (resolved by `op run`):
 *   X_CLIENT_ID       op://Personal - Safe/deau452bv43l5ctswa7g52ff3u/client_id
 *   X_CLIENT_SECRET   op://Personal - Safe/deau452bv43l5ctswa7g52ff3u/credential
 *   X_REFRESH_TOKEN   op://Personal - Safe/deau452bv43l5ctswa7g52ff3u/refresh_token
 *
 * Usage:
 *   op run --env-file=~/.openclaw/.env.op -- npx tsx \
 *     scripts/hud-rerank/2026-05-22-luma-attendees/03-enrich-x-api.ts
 *
 * Reads:  ~/local/ehoy-data/processed/hud/hiring/2026-05-22-luma-attendees/candidates.jsonl
 * Writes: ~/local/ehoy-data/processed/hud/hiring/2026-05-22-luma-attendees/x-enriched.jsonl
 *
 * x-enriched.jsonl row schema:
 * {
 *   candidate_id, twitter_handle,
 *   x: {
 *     id, username, name,
 *     description, url, expanded_url, location,
 *     created_at, verified, verified_type,
 *     public_metrics: { followers_count, following_count, tweet_count, listed_count, like_count },
 *     profile_image_url
 *   } | null,
 *   x_error?: string  // when lookup failed (e.g. account suspended)
 * }
 */

import fs from 'node:fs';
import path from 'node:path';
import os from 'node:os';
import { execSync } from 'node:child_process';

const ITEM_ID = 'deau452bv43l5ctswa7g52ff3u';
const CLIENT_ID = process.env.X_CLIENT_ID;
const CLIENT_SECRET = process.env.X_CLIENT_SECRET;
const REFRESH_TOKEN = process.env.X_REFRESH_TOKEN;

if (!CLIENT_ID || !CLIENT_SECRET || !REFRESH_TOKEN) {
  console.error('❌ Missing env. Run with: op run --env-file=~/.openclaw/.env.op -- npx tsx <script>');
  process.exit(1);
}

const BASE = path.join(os.homedir(), 'local/ehoy-data/processed/hud/hiring/2026-05-22-luma-attendees');
const IN_FILE  = path.join(BASE, 'candidates.jsonl');
const OUT_FILE = path.join(BASE, 'x-enriched.jsonl');
const PROGRESS_FILE = path.join(BASE, '03-x-progress.log');

function log(msg: string) {
  const line = `[${new Date().toISOString()}] ${msg}\n`;
  process.stdout.write(line);
  fs.appendFileSync(PROGRESS_FILE, line);
}

async function refreshAccessToken(): Promise<string> {
  const body = new URLSearchParams({
    grant_type: 'refresh_token',
    refresh_token: REFRESH_TOKEN!,
    client_id: CLIENT_ID!,
  });
  const auth = Buffer.from(`${CLIENT_ID}:${CLIENT_SECRET}`).toString('base64');
  const r = await fetch('https://api.x.com/2/oauth2/token', {
    method: 'POST',
    headers: { Authorization: `Basic ${auth}`, 'Content-Type': 'application/x-www-form-urlencoded' },
    body: body.toString(),
  });
  const j = (await r.json()) as any;
  if (!r.ok || !j.access_token) {
    console.error('❌ Refresh failed:', JSON.stringify(j, null, 2));
    process.exit(1);
  }
  if (j.refresh_token && j.refresh_token !== REFRESH_TOKEN) {
    // Always stash the rotated token to a temp file as backup in case op write-back fails.
    const stash = path.join(BASE, '.x-refresh-token-rotated.txt');
    try { fs.writeFileSync(stash, j.refresh_token + '\n' + new Date().toISOString() + '\n', { mode: 0o600 }); } catch {}
    try {
      execSync(`op item edit ${ITEM_ID} --vault "Personal - Safe" "refresh_token[concealed]=${j.refresh_token}" "last_refresh=${new Date().toISOString()}" < /dev/null`, { stdio: 'pipe' });
      log('↻ refresh_token rotated; updated in 1Password (and backed up to ' + stash + ').');
    } catch (e: any) {
      log(`⚠️  refresh_token rotated; op edit failed. Backup written to ${stash}. Run manually if you want: op item edit ${ITEM_ID} --vault "Personal - Safe" "refresh_token[concealed]=${j.refresh_token}"`);
    }
  }
  return j.access_token as string;
}

function chunk<T>(arr: T[], n: number): T[][] {
  const out: T[][] = [];
  for (let i = 0; i < arr.length; i += n) out.push(arr.slice(i, i + n));
  return out;
}

async function lookupBatch(usernames: string[], token: string): Promise<any[]> {
  const userFields = [
    'id','name','username','description','url','entities','location',
    'created_at','verified','verified_type','public_metrics','profile_image_url',
  ].join(',');
  const u = new URL('https://api.x.com/2/users/by');
  u.searchParams.set('usernames', usernames.join(','));
  u.searchParams.set('user.fields', userFields);
  const r = await fetch(u.toString(), { headers: { Authorization: `Bearer ${token}` } });
  if (r.status === 429) {
    const reset = r.headers.get('x-rate-limit-reset');
    const wait = reset ? Math.max(1, Math.ceil((parseInt(reset)*1000 - Date.now())/1000)) : 60;
    log(`429; sleeping ${wait}s`);
    await new Promise(res => setTimeout(res, wait * 1000));
    return lookupBatch(usernames, token);
  }
  const j = (await r.json()) as any;
  if (!r.ok) {
    log(`❌ batch failed (${r.status}): ${JSON.stringify(j).slice(0,400)}`);
    return [];
  }
  return [...(j.data || []), ...((j.errors || []).map((e: any) => ({ __error: e })))];
}

function flattenUser(u: any) {
  const expanded = u.entities?.url?.urls?.[0]?.expanded_url || null;
  return {
    id: u.id,
    username: u.username,
    name: u.name,
    description: u.description || null,
    url: u.url || null,
    expanded_url: expanded,
    location: u.location || null,
    created_at: u.created_at || null,
    verified: u.verified ?? null,
    verified_type: u.verified_type ?? null,
    public_metrics: u.public_metrics || null,
    profile_image_url: u.profile_image_url || null,
  };
}

async function main() {
  fs.writeFileSync(PROGRESS_FILE, ''); // truncate
  const candidates = fs.readFileSync(IN_FILE, 'utf8').trim().split('\n').map(l => JSON.parse(l));
  const withTw = candidates.filter(c => c.twitter_handle);
  log(`Loaded ${candidates.length} candidates; ${withTw.length} have twitter_handle.`);

  const handleToCandId = new Map<string, string>();
  for (const c of withTw) handleToCandId.set(c.twitter_handle.toLowerCase(), c.candidate_id);

  // Dedupe handles (some candidates share? shouldn't, but safe)
  const handles = Array.from(new Set(withTw.map(c => c.twitter_handle)));
  log(`Unique handles: ${handles.length}. Batching at 100 per call.`);

  const token = await refreshAccessToken();
  log('Got access token.');

  const out: any[] = [];
  const batches = chunk(handles, 100);
  for (let i = 0; i < batches.length; i++) {
    const b = batches[i];
    log(`Batch ${i+1}/${batches.length} (${b.length} handles)...`);
    const results = await lookupBatch(b, token);
    const byHandle = new Map<string, any>();
    for (const r of results) {
      if (r.__error) {
        // Errors include a "value" field with the handle
        const h = r.__error.value || r.__error.detail || null;
        if (h) byHandle.set(String(h).toLowerCase(), { __error: r.__error });
      } else {
        byHandle.set(r.username.toLowerCase(), r);
      }
    }
    for (const h of b) {
      const cand_id = handleToCandId.get(h.toLowerCase())!;
      const r = byHandle.get(h.toLowerCase());
      if (!r) {
        out.push({ candidate_id: cand_id, twitter_handle: h, x: null, x_error: 'no_result' });
      } else if (r.__error) {
        out.push({ candidate_id: cand_id, twitter_handle: h, x: null, x_error: r.__error.title || r.__error.type || JSON.stringify(r.__error).slice(0,200) });
      } else {
        out.push({ candidate_id: cand_id, twitter_handle: h, x: flattenUser(r) });
      }
    }
    // tiny politeness delay between batches
    if (i < batches.length - 1) await new Promise(res => setTimeout(res, 500));
  }

  fs.writeFileSync(OUT_FILE, out.map(r => JSON.stringify(r)).join('\n') + '\n');
  const ok = out.filter(r => r.x).length;
  const err = out.filter(r => r.x_error).length;
  log(`Done. Wrote ${out.length} rows to ${OUT_FILE}. resolved=${ok}, errored=${err}`);
}

main().catch(e => { console.error(e); process.exit(1); });
