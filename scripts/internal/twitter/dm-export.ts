#!/usr/bin/env npx tsx
/**
 * X (Twitter) DM export via API v2 — headless after oauth-bootstrap.ts has been run.
 *
 * Refreshes the access_token using the stored refresh_token, then paginates DM
 * events with a given participant and writes them to JSON in ehoy-data.
 *
 * Default output: ../ehoy-data/raw/twitter/dms-<participantId>-<YYYY-MM-DD>.json
 * (resolved relative to this script's location)
 *
 * Usage:
 *   op run --env-file=~/.openclaw/.env.op -- npx tsx scripts/internal/twitter/dm-export.ts \
 *     [--participant <user_id>] [--out <path>] [--handle <screen_name>]
 *
 * Examples:
 *   # Export DMs with Asuka (default participant id)
 *   op run --env-file=~/.openclaw/.env.op -- npx tsx scripts/internal/twitter/dm-export.ts
 *
 *   # Resolve a handle to user id first, then export
 *   op run --env-file=~/.openclaw/.env.op -- npx tsx scripts/internal/twitter/dm-export.ts \
 *     --handle VoidAsuka
 *
 *   # Custom output path
 *   op run --env-file=~/.openclaw/.env.op -- npx tsx scripts/internal/twitter/dm-export.ts \
 *     --participant 2758050649 --out /tmp/asuka-dms.json
 *
 * Pagination: API v2 returns max 100 events per page. Script paginates with
 * next_token until exhausted. Twitter applies per-app rate limits — for one-off
 * exports this is fine.
 *
 * Required env (resolved by `op run`):
 *   X_CLIENT_ID       op://Personal - Safe/deau452bv43l5ctswa7g52ff3u/client_id
 *   X_CLIENT_SECRET   op://Personal - Safe/deau452bv43l5ctswa7g52ff3u/credential
 *   X_REFRESH_TOKEN   op://Personal - Safe/deau452bv43l5ctswa7g52ff3u/refresh_token
 */

import fs from 'node:fs';
import path from 'node:path';
import { execSync } from 'node:child_process';
import { fileURLToPath } from 'node:url';

const ITEM_ID = 'deau452bv43l5ctswa7g52ff3u';

// Default participant: VoidAsuka (id 2758050649)
const DEFAULT_PARTICIPANT = '2758050649';

const CLIENT_ID = process.env.X_CLIENT_ID;
const CLIENT_SECRET = process.env.X_CLIENT_SECRET;
const REFRESH_TOKEN = process.env.X_REFRESH_TOKEN;

if (!CLIENT_ID || !CLIENT_SECRET || !REFRESH_TOKEN) {
  console.error('❌ Missing required env. Run with:');
  console.error('   op run --env-file=~/.openclaw/.env.op -- npx tsx scripts/internal/twitter/dm-export.ts');
  console.error('   And confirm oauth-bootstrap.ts ran successfully (refresh_token field populated in 1P).');
  process.exit(1);
}

// Tiny CLI arg parser
function parseArgs(): Record<string, string> {
  const out: Record<string, string> = {};
  const argv = process.argv.slice(2);
  for (let i = 0; i < argv.length; i++) {
    if (argv[i].startsWith('--')) {
      const key = argv[i].slice(2);
      const val = argv[i + 1] && !argv[i + 1].startsWith('--') ? argv[++i] : 'true';
      out[key] = val;
    }
  }
  return out;
}
const args = parseArgs();

async function refreshAccessToken(): Promise<string> {
  const body = new URLSearchParams({
    grant_type: 'refresh_token',
    refresh_token: REFRESH_TOKEN!,
    client_id: CLIENT_ID!,
  });
  const auth = Buffer.from(`${CLIENT_ID}:${CLIENT_SECRET}`).toString('base64');

  const r = await fetch('https://api.x.com/2/oauth2/token', {
    method: 'POST',
    headers: {
      Authorization: `Basic ${auth}`,
      'Content-Type': 'application/x-www-form-urlencoded',
    },
    body: body.toString(),
  });
  const j = (await r.json()) as any;

  if (!r.ok || !j.access_token) {
    console.error('❌ Refresh failed:', JSON.stringify(j, null, 2));
    console.error('   Refresh tokens can expire if unused for ~6 months. Re-run oauth-bootstrap.ts.');
    process.exit(1);
  }

  // Save rotated refresh_token if it changed (X often rotates on each refresh)
  if (j.refresh_token && j.refresh_token !== REFRESH_TOKEN) {
    try {
      execSync(
        `op item edit ${ITEM_ID} "refresh_token[concealed]=${j.refresh_token}" "last_refresh=${new Date().toISOString()}" < /dev/null`,
        { stdio: 'pipe' },
      );
      console.log('  ↻ refresh_token rotated; updated in 1Password.');
    } catch {
      console.warn(`  ⚠️  refresh_token rotated but op CLI write failed. New token: ${j.refresh_token}`);
      console.warn('     Save manually or the next run will fail.');
    }
  }
  return j.access_token as string;
}

async function resolveHandle(handle: string, token: string): Promise<string> {
  const r = await fetch(`https://api.x.com/2/users/by/username/${encodeURIComponent(handle)}`, {
    headers: { Authorization: `Bearer ${token}` },
  });
  const j = (await r.json()) as any;
  if (!r.ok || !j.data?.id) {
    console.error('❌ Handle lookup failed:', JSON.stringify(j, null, 2));
    process.exit(1);
  }
  console.log(`   @${handle} → ${j.data.id}`);
  return j.data.id;
}

async function exportDMs() {
  console.log('🐦 X DM export');

  const token = await refreshAccessToken();

  let participantId = args.participant ?? DEFAULT_PARTICIPANT;
  if (args.handle) {
    participantId = await resolveHandle(args.handle, token);
  }

  // Default output path: ehoy-data/raw/twitter/dms-<id>-<date>.json
  const today = new Date().toISOString().slice(0, 10);
  const __dirname = path.dirname(fileURLToPath(import.meta.url));
  // scripts/internal/twitter → ehoy → workspace → ehoy-data
  const defaultOut = path.resolve(__dirname, '../../../..', 'ehoy-data/raw/twitter', `dms-${participantId}-${today}.json`);
  const outPath = args.out ?? defaultOut;

  console.log(`   participant: ${participantId}`);
  console.log(`   output: ${outPath}`);
  console.log('');

  const events: any[] = [];
  const includes: { users: any[]; tweets: any[]; media: any[] } = { users: [], tweets: [], media: [] };
  let pageToken: string | undefined;
  let page = 0;

  while (true) {
    const url = new URL(`https://api.x.com/2/dm_conversations/with/${participantId}/dm_events`);
    url.searchParams.set('max_results', '100');
    url.searchParams.set(
      'dm_event.fields',
      'id,created_at,sender_id,text,event_type,attachments,referenced_tweets,dm_conversation_id',
    );
    url.searchParams.set('expansions', 'sender_id,attachments.media_keys,referenced_tweets.id');
    url.searchParams.set('user.fields', 'username,name');
    url.searchParams.set('tweet.fields', 'created_at,author_id,text');
    if (pageToken) url.searchParams.set('pagination_token', pageToken);

    const r = await fetch(url, { headers: { Authorization: `Bearer ${token}` } });

    // Handle rate limits gracefully
    if (r.status === 429) {
      const reset = parseInt(r.headers.get('x-rate-limit-reset') ?? '0', 10);
      const waitSec = Math.max(1, reset - Math.floor(Date.now() / 1000));
      console.log(`   rate-limited; waiting ${waitSec}s…`);
      await new Promise((res) => setTimeout(res, waitSec * 1000));
      continue;
    }

    const j = (await r.json()) as any;
    if (!r.ok) {
      console.error('❌ DM fetch failed:', JSON.stringify(j, null, 2));
      process.exit(1);
    }

    const data = j.data ?? [];
    events.push(...data);
    if (j.includes?.users) includes.users.push(...j.includes.users);
    if (j.includes?.tweets) includes.tweets.push(...j.includes.tweets);
    if (j.includes?.media) includes.media.push(...j.includes.media);

    page++;
    console.log(`   page ${page}: +${data.length} events (running total ${events.length})`);

    pageToken = j.meta?.next_token;
    if (!pageToken) break;
  }

  // Dedupe includes (X repeats users across pages)
  const dedupeBy = <T extends Record<string, any>>(arr: T[], key: keyof T): T[] => {
    const seen = new Set();
    return arr.filter((x) => (seen.has(x[key]) ? false : (seen.add(x[key]), true)));
  };

  const payload = {
    participantId,
    handle: args.handle ?? null,
    exportedAt: new Date().toISOString(),
    pageCount: page,
    eventCount: events.length,
    events,
    includes: {
      users: dedupeBy(includes.users, 'id'),
      tweets: dedupeBy(includes.tweets, 'id'),
      media: dedupeBy(includes.media, 'media_key' as any),
    },
  };

  fs.mkdirSync(path.dirname(outPath), { recursive: true });
  fs.writeFileSync(outPath, JSON.stringify(payload, null, 2));
  console.log('');
  console.log(`✅ ${events.length} DM events written → ${outPath}`);
}

exportDMs().catch((e) => {
  console.error('Unexpected error:', e);
  process.exit(1);
});
