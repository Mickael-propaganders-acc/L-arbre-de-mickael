#!/usr/bin/env npx tsx
/**
 * X (Twitter) OAuth 2.0 PKCE bootstrap — one-time setup.
 *
 * Reads X_CLIENT_ID, X_CLIENT_SECRET from env (resolved via 1Password).
 * Opens browser → captures callback on localhost:8080 → exchanges code for tokens
 * → saves refresh_token back to the same 1Password item as `refresh_token` field.
 *
 * After this runs successfully, `dm-export.ts` can run headless using the refresh
 * token. Refresh tokens for the X API don't expire as long as they're used periodically
 * (and `offline.access` scope is requested), so this should be a once-per-year-ish op.
 *
 * Usage (from ehoy repo root):
 *   op run --env-file=~/.openclaw/.env.op -- npx tsx scripts/internal/twitter/oauth-bootstrap.ts
 *
 * Required env (resolved by `op run`):
 *   X_CLIENT_ID      op://Personal - Safe/deau452bv43l5ctswa7g52ff3u/client_id
 *   X_CLIENT_SECRET  op://Personal - Safe/deau452bv43l5ctswa7g52ff3u/credential
 *
 * Item ID hardcoded below — if you ever rotate the 1P item, update ITEM_ID.
 */

import crypto from 'node:crypto';
import http from 'node:http';
import { execSync, spawn } from 'node:child_process';

const ITEM_ID = 'deau452bv43l5ctswa7g52ff3u'; // X Developer API Key (Personal - Safe)
const PORT = 8080;
const CALLBACK = `http://localhost:${PORT}/callback`;
const SCOPES = ['dm.read', 'users.read', 'tweet.read', 'offline.access'];

const CLIENT_ID = process.env.X_CLIENT_ID;
const CLIENT_SECRET = process.env.X_CLIENT_SECRET;

if (!CLIENT_ID || !CLIENT_SECRET) {
  console.error('❌ Missing X_CLIENT_ID / X_CLIENT_SECRET.');
  console.error('   Run via: op run --env-file=~/.openclaw/.env.op -- npx tsx scripts/internal/twitter/oauth-bootstrap.ts');
  process.exit(1);
}

// PKCE helpers
const b64url = (b: Buffer) =>
  b.toString('base64').replace(/\+/g, '-').replace(/\//g, '_').replace(/=+$/, '');
const code_verifier = b64url(crypto.randomBytes(32));
const code_challenge = b64url(crypto.createHash('sha256').update(code_verifier).digest());
const state = b64url(crypto.randomBytes(16));

const authUrl = new URL('https://x.com/i/oauth2/authorize');
authUrl.searchParams.set('response_type', 'code');
authUrl.searchParams.set('client_id', CLIENT_ID);
authUrl.searchParams.set('redirect_uri', CALLBACK);
authUrl.searchParams.set('scope', SCOPES.join(' '));
authUrl.searchParams.set('state', state);
authUrl.searchParams.set('code_challenge', code_challenge);
authUrl.searchParams.set('code_challenge_method', 'S256');

console.log('🐦 X OAuth bootstrap');
console.log(`   Scopes: ${SCOPES.join(' ')}`);
console.log(`   Callback: ${CALLBACK}`);
console.log('');
console.log('Opening browser. If it doesn\'t open, copy this URL manually:');
console.log(authUrl.toString());
console.log('');

// Open browser (macOS)
try {
  spawn('open', [authUrl.toString()], { detached: true, stdio: 'ignore' }).unref();
} catch {
  /* user will paste manually */
}

const server = http.createServer(async (req, res) => {
  if (!req.url?.startsWith('/callback')) {
    res.writeHead(404);
    res.end();
    return;
  }
  const u = new URL(req.url, `http://localhost:${PORT}`);
  const code = u.searchParams.get('code');
  const returned_state = u.searchParams.get('state');
  const error = u.searchParams.get('error');

  if (error) {
    res.writeHead(400, { 'Content-Type': 'text/html' });
    res.end(`<h1>Auth error: ${error}</h1>`);
    console.error(`❌ Authorization rejected: ${error}`);
    process.exit(1);
  }
  if (!code || returned_state !== state) {
    res.writeHead(400, { 'Content-Type': 'text/html' });
    res.end('<h1>State mismatch or missing code</h1>');
    console.error('❌ State mismatch (CSRF guard) or no code returned.');
    process.exit(1);
  }

  res.writeHead(200, { 'Content-Type': 'text/html' });
  res.end('<h1>✅ Auth complete. You can close this tab.</h1>');

  // Exchange code for tokens
  console.log('Exchanging code for tokens…');
  const body = new URLSearchParams({
    code,
    grant_type: 'authorization_code',
    redirect_uri: CALLBACK,
    code_verifier,
    client_id: CLIENT_ID,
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
  const json = (await r.json()) as any;

  if (!r.ok || !json.refresh_token) {
    console.error('❌ Token exchange failed:', JSON.stringify(json, null, 2));
    process.exit(1);
  }

  console.log(`✅ Tokens received (access_token expires in ${json.expires_in}s).`);

  // Stash refresh_token back to 1Password
  try {
    execSync(
      `op item edit ${ITEM_ID} "refresh_token[concealed]=${json.refresh_token}" "token_scopes[text]=${SCOPES.join(' ')}" "last_oauth=${new Date().toISOString().slice(0,10)}" < /dev/null`,
      { stdio: 'pipe' },
    );
    console.log('✅ refresh_token written to 1Password (Personal - Safe / X Developer API Key).');
    console.log('');
    console.log('Next: add the env-file ref. Edit ~/.openclaw/.env.op and add:');
    console.log(`  X_REFRESH_TOKEN=op://Personal - Safe/${ITEM_ID}/refresh_token`);
    console.log('');
    console.log('Then test with: npx tsx scripts/internal/twitter/dm-export.ts --participant 2758050649');
  } catch (e: any) {
    console.error('⚠️  Could not write to 1Password automatically (op CLI not available?). Run manually:');
    console.error(`   op item edit ${ITEM_ID} "refresh_token[concealed]=${json.refresh_token}" < /dev/null`);
  }

  server.close();
  process.exit(0);
});

server.listen(PORT, () => {
  console.log(`Listening on ${CALLBACK} for OAuth callback…`);
});
