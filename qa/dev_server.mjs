// Local preview that behaves like production: applies site/_headers and _redirects, serves 404.html,
// and runs functions/api/submit.js with FAKE bindings. Nothing is stored or emailed.
//   node qa/dev_server.mjs [port]     FAIL=1 makes both fakes fail, to see the error state.
import http from 'node:http'; import zlib from 'node:zlib';
import { readFileSync, existsSync, statSync } from 'node:fs'; import { join, normalize, extname } from 'node:path';
const root = new URL('../site/', import.meta.url).pathname, port = Number(process.argv[2] || 8788);
const { onRequestPost } = await import('data:text/javascript,' + encodeURIComponent(readFileSync(new URL('../functions/api/submit.js', import.meta.url), 'utf8')));
const TYPES = { '.html': 'text/html; charset=utf-8', '.css': 'text/css; charset=utf-8', '.js': 'text/javascript; charset=utf-8', '.json': 'application/json', '.xml': 'application/xml', '.txt': 'text/plain; charset=utf-8', '.webp': 'image/webp', '.svg': 'image/svg+xml', '.png': 'image/png', '.jpg': 'image/jpeg', '.woff2': 'font/woff2', '.webmanifest': 'application/manifest+json' };
const rules = []; for (const l of readFileSync(join(root, '_headers'), 'utf8').split('\n')) { if (/^\S/.test(l)) rules.push([new RegExp('^' + l.trim().replace(/[.]/g, '\\.').replace(/\*/g, '.*') + '$'), {}]); else if (l.trim()) { const i = l.indexOf(':'); rules.at(-1)[1][l.slice(0, i).trim()] = l.slice(i + 1).trim(); } }
const redirects = new Map(readFileSync(join(root, '_redirects'), 'utf8').split('\n').filter(Boolean).map(l => { const [a, b, c] = l.split(/\s+/); return [a, [b, Number(c)]]; }));
const fail = !!process.env.FAIL, outbox = [];
const env = { DB: { prepare: sql => { const s = { bind: () => s, first: async () => { if (fail) throw Error('fake'); return sql.includes('COUNT') ? 0 : null; }, run: async () => ({ meta: { last_row_id: 1 } }) }; return s; } },
  MAILER: { fetch: async (u, o) => { if (fail) throw Error('fake'); outbox.push(JSON.parse(o.body)); return Response.json({ ok: true }); } } };
http.createServer(async (q, r) => {
  const path = decodeURIComponent(q.url.split('?')[0]);
  if (path === '/api/submit' && q.method === 'POST') {
    const chunks = []; for await (const c of q) chunks.push(c);
    const res = await onRequestPost({ env, request: new Request('http://localhost' + q.url, { method: 'POST', headers: q.headers, body: Buffer.concat(chunks) }) });
    r.writeHead(res.status, Object.fromEntries(res.headers)); return r.end(await res.text());
  }
  if (path === '/__outbox') return r.end(JSON.stringify(outbox));
  if (redirects.has(path)) { const [to, code] = redirects.get(path); r.writeHead(code, { Location: to }); return r.end(); }
  let f = join(root, normalize(path)), code = 200;
  if (existsSync(f) && statSync(f).isDirectory()) { if (!path.endsWith('/')) { r.writeHead(308, { Location: path + '/' }); return r.end(); } f = join(f, 'index.html'); }
  if (!existsSync(f) || /\/_(headers|redirects)$/.test(f)) { f = join(root, '404.html'); code = 404; }
  const h = { 'Content-Type': TYPES[extname(f)] || 'application/octet-stream', 'Cache-Control': 'public, max-age=0, must-revalidate' };
  for (const [re, x] of rules) if (re.test(path)) Object.assign(h, x);
  if (h['Content-Security-Policy']) h['Content-Security-Policy'] = h['Content-Security-Policy'].replace('; upgrade-insecure-requests', '');
  let body = readFileSync(f); if (/text|json|javascript|xml|svg/.test(h['Content-Type'])) { body = zlib.gzipSync(body); h['Content-Encoding'] = 'gzip'; }
  r.writeHead(code, h); r.end(body);
}).listen(port, () => console.log('http://localhost:' + port));
