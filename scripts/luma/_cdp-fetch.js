// Internal helper for scrape-guests.sh. Connects to a Chrome tab over CDP,
// runs the Luma guest-list API call with the tab's session cookies, and
// prints the aggregated paginated JSON to stdout.
//
// Usage: node _cdp-fetch.js <wsUrl> <evt-id>

const WS = require('ws');

const [wsUrl, eventId] = process.argv.slice(2);
if (!wsUrl || !eventId) {
  console.error('Usage: node _cdp-fetch.js <wsUrl> <evt-id>');
  process.exit(2);
}

const ws = new WS(wsUrl, { perMessageDeflate: false, maxPayload: 200 * 1024 * 1024 });
let nextId = 0;
const pending = new Map();

function send(method, params) {
  return new Promise((resolve, reject) => {
    const id = ++nextId;
    pending.set(id, { resolve, reject });
    ws.send(JSON.stringify({ id, method, params }));
  });
}

ws.on('message', (data) => {
  const m = JSON.parse(data);
  if (m.id && pending.has(m.id)) {
    const { resolve, reject } = pending.get(m.id);
    pending.delete(m.id);
    if (m.error) reject(new Error(m.error.message || JSON.stringify(m.error)));
    else resolve(m.result);
  }
});

ws.on('open', async () => {
  try {
    const expr = `
      (async () => {
        const entries = [];
        let cursor = null;
        let pages = 0;
        while (true) {
          const u = new URL('https://api.luma.com/event/get-guest-list');
          u.searchParams.set('event_api_id', ${JSON.stringify(eventId)});
          u.searchParams.set('pagination_limit', '100');
          if (cursor) u.searchParams.set('pagination_cursor', cursor);
          const r = await fetch(u.toString(), { credentials: 'include' });
          if (!r.ok) return { error: r.status, body: (await r.text()).slice(0, 500) };
          const j = await r.json();
          entries.push(...(j.entries || []));
          pages++;
          if (!j.has_more || !j.next_cursor || pages > 200) {
            return {
              event_api_id: ${JSON.stringify(eventId)},
              scraped_at: new Date().toISOString(),
              count: entries.length,
              pages,
              entries,
            };
          }
          cursor = j.next_cursor;
        }
      })()
    `;
    const r = await send('Runtime.evaluate', {
      expression: expr,
      returnByValue: true,
      awaitPromise: true,
    });
    if (r.exceptionDetails) {
      console.error('CDP exception:', JSON.stringify(r.exceptionDetails, null, 2));
      process.exit(1);
    }
    const value = r.result.value;
    if (value && value.error) {
      console.error('Luma API error', value.error, value.body);
      process.exit(1);
    }
    process.stdout.write(JSON.stringify(value));
    ws.close();
  } catch (e) {
    console.error(e.stack || e.message);
    process.exit(1);
  }
});

ws.on('error', (e) => { console.error('WS error:', e.message); process.exit(1); });
ws.on('close', () => {});
