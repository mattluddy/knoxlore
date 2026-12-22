// Private Worker "knoxlore-mailer". No public URL: only the knoxlore Pages project can call it,
// through the MAILER service binding. Deployed separately from the site (see docs/SUBMISSION-WORKFLOW.md).
// Bindings: EMAIL (send_email, destination nolmgroup@gmail.com, sender hello@knoxlore.com), FROM, TO.
const clean = (s, max) => String(s ?? "").replace(/[\u0000-\u001f\u007f]+/g, " ").trim().slice(0, max);
const EMAIL = /^[^\s@<>,;:"()[\]\\]+@[^\s@<>,;:"()[\]\\]+\.[^\s@<>,;:"()[\]\\]{2,}$/;

export default {
  async fetch(request, env) {
    if (request.method !== "POST") return Response.json({ ok: false, error: "Method not allowed" }, { status: 405 });
    try {
      const { subject, text, replyTo } = await request.json();
      if (!subject || !text) return Response.json({ ok: false, error: "Missing subject or text" }, { status: 400 });
      const reply = clean(replyTo, 254);
      const sent = await env.EMAIL.send({
        from: { email: env.FROM, name: "KnoxLore Website" },
        to: env.TO,
        ...(EMAIL.test(reply) && { replyTo: reply }),
        subject: clean(subject, 180),
        text: String(text).slice(0, 60000),
      });
      return Response.json({ ok: true, id: sent?.messageId ?? null });
    } catch (e) {
      // The code and message only: never log what a visitor wrote.
      console.error("mailer", e?.code, e?.message);
      return Response.json({ ok: false, error: e?.code ?? "SEND_FAILED" }, { status: 502 });
    }
  },
};
