#!/usr/bin/env npx tsx
/**
 * Layer 2b: Enrich candidates that have a twitter_handle via X API v2 — via `xurl`.
 *
 * Uses the locally-installed `xurl` CLI (the canonical X-API workhorse on Carnie,
 * see architecture/x-api.md). xurl owns the OAuth2 refresh chain in ~/.xurl,
 * which is the source of truth — the 1Password refresh_token can be stale because
 * xurl rotates tokens silently on use.
 *
 * Endpoint: GET /2/users/by?usernames=a,b,c,... (up to 100 per call)
 * Cost: ~$0.01 per call; 1 call for ~89 handles = ~$0.01.
 *
 * Usage:
 *   npx tsx scripts/hud-rerank/2026-05-26-luma-events/03-enrich-x-api.ts
 *
 * Reads:  ~/local/ehoy-data/processed/hud/hiring/2026-05-26-luma-events/candidates.jsonl
 * Writes: ~/local/ehoy-data/processed/hud/hiring/2026-05-26-luma-events/x-enriched.jsonl
 */

import fs from 'node:fs';
import path from 'node:path';
import os from 'node:os';
import { execFileSync } from 'node:child_process';

const BASE = path.join(os.homedir(), 'local/ehoy-data/processed/hud/hiring/2026-05-26-luma-events');
const IN_FILE  = path.join(BASE, 'candidates.jsonl');
const OUT_FILE = path.join(BASE, 'x-enriched.jsonl');
const PROGRESS_FILE = path.join(BASE, '03-x-progress.log');

function log(msg: string) {
  const line = `[${new Date().toISOString()}] ${msg}\n`;
  process.stdout.write(line);
  fs.appendFileSync(PROGRESS_FILE, line);
}

function xurlGet(pathAndQuery: string): any {
  const out = execFileSync('xurl', [pathAndQuery], { encoding: 'utf8', maxBuffer: 100 * 1024 * 1024 });
  return JSON.parse(out);
}

function chunk<T>(arr: T[], n: number): T[][] {
  const out: T[][] = [];
  for (let i = 0; i < arr.length; i += n) out.push(arr.slice(i, i + n));
  return out;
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
  fs.writeFileSync(PROGRESS_FILE, '');
  const candidates = fs.readFileSync(IN_FILE, 'utf8').trim().split('\n').map(l => JSON.parse(l));
  const withTw = candidates.filter(c => c.twitter_handle);
  log(`Loaded ${candidates.length} candidates; ${withTw.length} have twitter_handle.`);

  const handleToCandIds = new Map<string, string[]>();
  for (const c of withTw) {
    const key = c.twitter_handle.toLowerCase();
    if (!handleToCandIds.has(key)) handleToCandIds.set(key, []);
    handleToCandIds.get(key)!.push(c.candidate_id);
  }

  const handles = Array.from(new Set(withTw.map(c => c.twitter_handle)));
  log(`Unique handles: ${handles.length}. Batching at 100 per call.`);

  const userFields = [
    'id','name','username','description','url','entities','location',
    'created_at','verified','verified_type','public_metrics','profile_image_url',
  ].join(',');

  const out: any[] = [];
  const batches = chunk(handles, 100);
  for (let i = 0; i < batches.length; i++) {
    const b = batches[i];
    log(`Batch ${i+1}/${batches.length} (${b.length} handles)...`);
    const url = `/2/users/by?usernames=${encodeURIComponent(b.join(','))}&user.fields=${userFields}`;
    let j: any;
    try {
      j = xurlGet(url);
    } catch (e: any) {
      log(`❌ xurl error: ${e.message?.slice(0, 400)}`);
      for (const h of b) {
        for (const cand_id of handleToCandIds.get(h.toLowerCase()) || []) {
          out.push({ candidate_id: cand_id, twitter_handle: h, x: null, x_error: 'xurl_failure' });
        }
      }
      continue;
    }
    const byHandle = new Map<string, any>();
    for (const r of (j.data || [])) byHandle.set(r.username.toLowerCase(), r);
    for (const e of (j.errors || [])) {
      const h = e.value || e.detail || null;
      if (h) byHandle.set(String(h).toLowerCase(), { __error: e });
    }
    for (const h of b) {
      const cand_ids = handleToCandIds.get(h.toLowerCase()) || [];
      const r = byHandle.get(h.toLowerCase());
      for (const cand_id of cand_ids) {
        if (!r) {
          out.push({ candidate_id: cand_id, twitter_handle: h, x: null, x_error: 'no_result' });
        } else if (r.__error) {
          out.push({ candidate_id: cand_id, twitter_handle: h, x: null, x_error: r.__error.title || r.__error.type || JSON.stringify(r.__error).slice(0,200) });
        } else {
          out.push({ candidate_id: cand_id, twitter_handle: h, x: flattenUser(r) });
        }
      }
    }
    if (i < batches.length - 1) await new Promise(res => setTimeout(res, 500));
  }

  fs.writeFileSync(OUT_FILE, out.map(r => JSON.stringify(r)).join('\n') + '\n');
  const ok = out.filter(r => r.x).length;
  const err = out.filter(r => r.x_error).length;
  log(`Done. Wrote ${out.length} rows to ${OUT_FILE}. resolved=${ok}, errored=${err}`);
}

main().catch(e => { console.error(e); process.exit(1); });
