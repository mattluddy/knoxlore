// KnoxLore tip form endpoint (Cloudflare Pages Function).
// Stores each submission in the knoxlore-tips D1 database (binding DB).
// Stores only what the visitor types. No IP address, cookie or user agent is kept.
const LIMITS = { Type: 60, Subject: 200, Details: 8000, Sources: 3000, 'Reply email': 254 };
const TYPES = ['Historical record', 'Personal memory', 'Folklore account', 'Correction', 'Photograph or map lead'];
const MAX_PER_HOUR = 60; // site-wide cap against floods

const json = (status, body) => new Response(JSON.stringify(body), {
  status, headers: { 'Content-Type': 'application/json', 'Cache-Control': 'no-store' },
});

function allowedOrigin(origin) {
  if (!origin) return true; // same-origin form posts from some browsers omit it
  try {
    const h = new URL(origin).hostname;
    return h === 'knoxlore.com' || h === 'www.knoxlore.com' || h === 'knoxlore-r3c.pages.dev'
      || h.endsWith('.knoxlore-r3c.pages.dev') || h === 'localhost' || h === '127.0.0.1';
  } catch { return false; }
}

export async function onRequestPost({ request, env }) {
  if (!allowedOrigin(request.headers.get('Origin'))) return json(403, { ok: false, error: 'origin' });
  if (!env.DB) return json(503, { ok: false, error: 'storage unavailable' });
  let form;
  try { form = await request.formData(); } catch { return json(400, { ok: false, error: 'bad form' }); }
  if ((form.get('_gotcha') || '').toString().trim()) return json(200, { ok: true }); // honeypot: quietly drop
  const v = {};
  for (const [k, max] of Object.entries(LIMITS)) {
    const s = (form.get(k) || '').toString().trim();
    if (s.length > max) return json(413, { ok: false, error: `${k} is too long` });
    v[k] = s;
  }
  if (!v.Subject || !v.Details) return json(400, { ok: false, error: 'Subject and details are required' });
  if (!TYPES.includes(v.Type)) v.Type = 'Historical record';
  if (v['Reply email'] && !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(v['Reply email'])) return json(400, { ok: false, error: 'Reply email looks invalid' });
  const recent = await env.DB.prepare("SELECT COUNT(*) AS n FROM tips WHERE received_at > datetime('now','-1 hour')").first('n');
  if (recent >= MAX_PER_HOUR) return json(429, { ok: false, error: 'busy' });
  await env.DB.prepare('INSERT INTO tips (type, subject, details, sources, reply_email) VALUES (?, ?, ?, ?, ?)')
    .bind(v.Type, v.Subject, v.Details, v.Sources || null, v['Reply email'] || null).run();
  return json(200, { ok: true });
}

