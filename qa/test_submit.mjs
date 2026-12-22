// Tests the form endpoint and the mailer with fakes. Sends nothing.  node qa/test_submit.mjs
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
const load = p => import('data:text/javascript,' + encodeURIComponent(readFileSync(new URL(p, import.meta.url), 'utf8')));
const { onRequestPost } = await load('../functions/api/submit.js');
const mailer = (await load('../workers/knoxlore-mailer/worker.js')).default;
console.error = () => {};
let ip = 0;
function setup({ db = true, mail = true, recent = 0, sendFails = false } = {}) {
  const rows = [], sent = [], env = {};
  if (db) env.DB = { prepare: sql => { let a = []; const s = { bind: (...x) => (a = x, s),
    first: async () => { if (db === 'broken') throw Error('down'); return sql.includes('COUNT') ? recent : rows.find(r => r.a[1] === a[0] && r.a[2] === a[1])?.id ?? null; },
    run: async () => { if (sql.startsWith('INSERT')) { rows.push({ id: rows.length + 1, a }); return { meta: { last_row_id: rows.length } }; } rows[a[0] - 1].note = sql.match(/'([^']+)'/)[1]; } }; return s; } };
  if (mail) env.MAILER = { fetch: (u, o) => mailer.fetch(new Request(u, o), { FROM: 'hello@knoxlore.com', TO: 'nolmgroup@gmail.com',
    EMAIL: { send: async m => { if (sendFails) throw Object.assign(Error('x'), { code: 'E_TEST' }); sent.push(m); return { messageId: 'm1' }; } } }) };
  return { env, rows, sent };
}
const good = { Type: 'Correction', Subject: 'Wrong date', Details: 'It was 1897.\nNot 1898.', 'Reply email': 'visitor@example.com', Name: 'Pat' };
async function post(env, fields, { origin = 'https://knoxlore.com', addr = 'ip' + ip++ } = {}) {
  const body = new FormData(); for (const [k, v] of Object.entries(fields)) body.append(k, v);
  const r = await onRequestPost({ env, request: new Request('https://knoxlore.com/api/submit', { method: 'POST', body, headers: { Origin: origin, 'CF-Connecting-IP': addr } }) });
  return { status: r.status, ...(await r.json()) };
}
const T = {
  async 'saves and emails, From the site, Reply-To the visitor'() {
    const s = setup(), r = await post(s.env, good); assert.equal(r.status, 200); assert.equal(s.rows.length, 1);
    const m = s.sent[0]; assert.equal(m.from.email, 'hello@knoxlore.com'); assert.equal(m.to, 'nolmgroup@gmail.com'); assert.equal(m.replyTo, 'visitor@example.com');
    assert.equal(m.subject, '[KnoxLore] Correction: Wrong date'); assert.match(m.text, /1897\.\nNot 1898/); assert.equal(m.cc ?? m.bcc, undefined);
  },
  async 'no reply address means no Reply-To'() { const s = setup(); await post(s.env, { ...good, 'Reply email': '' }); assert.equal('replyTo' in s.sent[0], false); },
  async 'line breaks in the subject cannot add headers'() { const s = setup(); await post(s.env, { ...good, Subject: 'Hi\r\nBcc: x@evil.test' }); assert.doesNotMatch(s.sent[0].subject, /[\r\n]/); },
  async 'crafted reply addresses are refused'() { for (const e of ['a@b.co\r\nBcc: c@d.co', 'a@b.co,c@d.co', '<a@b.co>', 'nope']) { const s = setup(); assert.equal((await post(s.env, { ...good, 'Reply email': e })).status, 400); assert.equal(s.sent.length, 0); } },
  async 'honeypot is dropped'() { const s = setup(); assert.equal((await post(s.env, { ...good, _gotcha: 'x' })).status, 200); assert.equal(s.rows.length + s.sent.length, 0); },
  async 'missing and oversized fields are refused'() { const s = setup(); assert.equal((await post(s.env, { ...good, Details: ' ' })).status, 400); assert.equal((await post(s.env, { ...good, Details: 'x'.repeat(8001) })).status, 413); assert.equal(s.rows.length, 0); },
  async 'other sites are refused'() { const s = setup(); assert.equal((await post(s.env, good, { origin: 'https://evil.test' })).status, 403); assert.equal((await post(s.env, good, { origin: 'https://knoxlore.com.evil.test' })).status, 403); },
  async 'a resend is one message'() { const s = setup(); await post(s.env, good); assert.equal((await post(s.env, good)).ok, true); assert.equal(s.rows.length, 1); assert.equal(s.sent.length, 1); },
  async 'sixth message from one sender is refused'() { const s = setup(); let r; for (let i = 0; i < 6; i++) r = await post(s.env, { ...good, Subject: 's' + i }, { addr: 'same' }); assert.equal(r.status, 429); assert.equal(s.rows.length, 5); },
  async 'hourly cap'() { const s = setup({ recent: 60 }); assert.equal((await post(s.env, good)).status, 429); assert.equal(s.sent.length, 0); },
  async 'mail failure keeps the message and marks it'() { const s = setup({ sendFails: true }); assert.equal((await post(s.env, good)).status, 200); assert.equal(s.rows[0].note, 'email notice not sent'); },
  async 'database failure still emails'() { const s = setup({ db: 'broken' }); assert.equal((await post(s.env, good)).status, 200); assert.match(s.sent[0].text, /only copy/); },
  async 'both failing is reported as failure'() { const s = setup({ db: 'broken', sendFails: true }); const r = await post(s.env, good); assert.equal(r.status, 502); assert.equal(r.ok, false); },
  async 'no bindings is reported as failure'() { assert.equal((await post({}, good)).status, 503); },
  async 'files are ignored'() { const s = setup(); await post(s.env, { ...good, Sources: new File(['x'], 'x.jpg') }); assert.equal(s.rows[0].a[3], null); },
};
let bad = 0;
for (const [n, f] of Object.entries(T)) try { await f(); console.log('ok  ', n); } catch (e) { bad++; console.log('FAIL', n, e.message); }
console.log(bad ? `${bad} failed` : `${Object.keys(T).length} passed`); process.exit(bad ? 1 : 0);
