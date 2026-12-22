// KnoxLore form endpoint (Cloudflare Pages Function), used by /submit/, /contact/ and /community/.
//
// 1. Saves the message in the knoxlore-tips D1 database (binding DB).
// 2. Emails the editor through the private knoxlore-mailer Worker (service binding MAILER),
//    which sends From hello@knoxlore.com with Reply-To set to the visitor's address.
// Success is reported only when at least one of those worked. See docs/SUBMISSION-WORKFLOW.md.
//
// Only what the visitor types is stored. The IP address is held in memory for a few
// minutes to slow down repeat senders; it is never written to the database, email or logs.
const LIMITS = { Type: 60, Name: 120, Subject: 200, Page: 300, Details: 8000, 'Date and place': 200, Sources: 3000, 'Reply email': 254 };
const TYPES = [
  'Historical record', 'Personal memory', 'Folklore account', 'Correction', 'Photograph or map lead',
  'Research request', 'General question', 'Partnership or sponsorship', 'Copyright or image rights', 'Website problem',
];
const MAX_BODY = 64 * 1024;
const MAX_PER_HOUR = 60;                    // site-wide cap against floods
const MAX_PER_SENDER = 5;                   // per address...
const SENDER_WINDOW = 10 * 60 * 1000;       // ...in ten minutes (best effort, per server instance)
// Same rule as the mailer: no spaces, control characters, commas or brackets, so an address
// can never carry a second recipient or an extra header.
const EMAIL = /^[^\s@<>,;:"()[\]\\]+@[^\s@<>,;:"()[\]\\]+\.[^\s@<>,;:"()[\]\\]{2,}$/;
const senders = new Map();

const json = (status, body) => new Response(JSON.stringify(body), {
  status, headers: { 'Content-Type': 'application/json', 'Cache-Control': 'no-store' },
});
const fail = (status, error, message) => json(status, { ok: false, error, message });

function allowedOrigin(origin) {
  if (!origin) return true; // same-origin form posts from some browsers omit it
  try {
    const h = new URL(origin).hostname;
    return h === 'knoxlore.com' || h === 'www.knoxlore.com' || h === 'knoxlore-r3c.pages.dev'
      || h.endsWith('.knoxlore-r3c.pages.dev') || h === 'localhost' || h === '127.0.0.1';
  } catch { return false; }
}

function tooMany(ip, now = Date.now()) {
  if (!ip) return false;
  for (const [k, times] of senders) if (now - times[times.length - 1] > SENDER_WINDOW) senders.delete(k);
  const times = (senders.get(ip) || []).filter(t => now - t < SENDER_WINDOW);
  if (times.length >= MAX_PER_SENDER) return true;
  senders.set(ip, [...times, now]);
  return false;
}

// Single-line fields lose line breaks and control characters; long text keeps its line breaks.
const oneLine = s => s.replace(/[\u0000-\u001f\u007f\u2028\u2029]+/g, ' ').trim();
const multiLine = s => s.replace(/\r\n?/g, '\n').replace(/[\u0000-\u0009\u000b-\u001f\u007f]+/g, ' ').trim();

export function buildEmail(v, id) {
  const rows = [['Type', v.Type], ['From', v.Name || 'No name given'], ['Reply to', v['Reply email'] || 'No address given'],
    ['Subject', v.Subject], ['Page', v.Page], ['Date and place', v['Date and place']]].filter(r => r[1]);
  return {
    subject: `[KnoxLore] ${v.Type}: ${v.Subject}`,
    replyTo: v['Reply email'] || '',
    text: rows.map(([k, x]) => `${k}: ${x}`).join('\n') + `\n\n${v.Details}\n`
      + (v.Sources ? `\nSources given:\n${v.Sources}\n` : '')
      + `\n--\nSent from a form on knoxlore.com.${id ? ` Saved as message ${id} in knoxlore-tips.` : ' NOT saved in the database: this email is the only copy.'}`
      + (v['Reply email'] ? ' Replying goes to the visitor.' : ''),
  };
}

export async function onRequestPost({ request, env }) {
  if (!allowedOrigin(request.headers.get('Origin'))) return fail(403, 'origin', 'This form can only be sent from knoxlore.com.');
  if (Number(request.headers.get('Content-Length') || 0) > MAX_BODY) return fail(413, 'too large', 'That message is too long to send.');
  if (!env.DB && !env.MAILER) return fail(503, 'unavailable', 'The form is not available right now.');
  let form;
  try { form = await request.formData(); } catch { return fail(400, 'bad form', 'The form could not be read.'); }
  const text = k => { const x = form.get(k); return typeof x === 'string' ? x : ''; };
  if (text('_gotcha').trim()) return json(200, { ok: true }); // honeypot: quietly drop

  const v = {};
  for (const [k, max] of Object.entries(LIMITS)) {
    v[k] = (k === 'Details' || k === 'Sources' ? multiLine : oneLine)(text(k));
    if (v[k].length > max) return fail(413, `${k} is too long`, `“${k}” is too long. The limit is ${max.toLocaleString('en-US')} characters.`);
  }
  if (!v.Subject || !v.Details) return fail(400, 'missing', 'Please fill in the subject and the message.');
  if (!TYPES.includes(v.Type)) v.Type = 'General question';
  if (v['Reply email'] && !EMAIL.test(v['Reply email'])) return fail(400, 'email', 'That email address does not look right. Please check it.');
  if (tooMany(request.headers.get('CF-Connecting-IP'))) return fail(429, 'busy', 'That is several messages in a short time. Please wait ten minutes and try again.');

  // Name, page and date have no column of their own, so they lead the saved text.
  const saved = [['Name', v.Name], ['Page', v.Page], ['Date and place', v['Date and place']]]
    .filter(r => r[1]).map(([k, x]) => `${k}: ${x}\n`).join('') + v.Details;
  let id = null;
  if (env.DB) {
    try {
      const recent = await env.DB.prepare("SELECT COUNT(*) AS n FROM tips WHERE received_at > datetime('now','-1 hour')").first('n');
      if (recent >= MAX_PER_HOUR) return fail(429, 'busy', 'The form is very busy. Please try again in an hour.');
      // A double click or a resend of the same text is one message.
      const same = await env.DB.prepare("SELECT id FROM tips WHERE subject = ? AND details = ? AND received_at > datetime('now','-15 minutes')")
        .bind(v.Subject, saved).first('id');
      if (same) return json(200, { ok: true });
      const r = await env.DB.prepare('INSERT INTO tips (type, subject, details, sources, reply_email) VALUES (?, ?, ?, ?, ?)')
        .bind(v.Type, v.Subject, saved, v.Sources || null, v['Reply email'] || null).run();
      id = r?.meta?.last_row_id || true;
    } catch (e) { console.error('submit: database', e?.message); }
  }

  let emailed = false;
  if (env.MAILER) {
    try {
      const r = await env.MAILER.fetch('https://mailer.internal/', {
        method: 'POST', headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(buildEmail(v, id)),
      });
      const out = await r.json();
      emailed = r.ok && out.ok === true;
      if (!emailed) console.error('submit: mailer', out.error);
    } catch (e) { console.error('submit: mailer', e?.message); }
  }
  if (!emailed && typeof id === 'number') { // leave a mark so an unsent notice can be found
    try { await env.DB.prepare("UPDATE tips SET notes = 'email notice not sent' WHERE id = ?").bind(id).run(); } catch {}
  }
  if (!id && !emailed) return fail(502, 'not sent', 'Your message could not be saved or sent.');
  return json(200, { ok: true });
}
