# How messages reach the editor

Forms on `/submit/`, `/contact/` and `/community/` post to `/api/submit` (`functions/api/submit.js`).

1. The message is checked and saved in the D1 database `knoxlore-tips`, table `tips` (binding `DB`).
2. The function calls the private Worker `knoxlore-mailer` (service binding `MAILER`), which emails **nolmgroup@gmail.com** from **hello@knoxlore.com** with Reply-To set to the visitor.
3. The visitor sees success only if at least one of the two worked. A saved message whose email failed has `notes = 'email notice not sent'`.

## Set up in Cloudflare on December 22, 2026
- Email Routing turned on for knoxlore.com only: MX, SPF and DKIM records added by Cloudflare, plus `_dmarc` TXT `v=DMARC1; p=none`. The website and Google verification records were left alone.
- `hello@knoxlore.com` forwards to nolmgroup@gmail.com (already a verified destination in the account).
- Worker `knoxlore-mailer` deployed from `workers/knoxlore-mailer/worker.js`. It has no public URL and can send only to nolmgroup@gmail.com, only from hello@knoxlore.com.
- `MAILER` binding added to the **production** settings of the `knoxlore` Pages project. Pages applies bindings at the next production deployment. Previews have no `MAILER`, so they save without emailing.
- Cost: none. Sends to a verified destination are free on the Workers Free plan.

## First live test (after deployment)
1. Send a message at https://knoxlore.com/contact/ using your own address.
2. Check nolmgroup@gmail.com, and spam. In Gmail use "Show original": SPF, DKIM and DMARC should say PASS.
3. Reply, and check the reply is addressed to the visitor's address.
4. Email hello@knoxlore.com from an outside account to test forwarding.
If nothing arrives: Cloudflare → Workers → knoxlore-mailer → Logs shows the error code, never the message.

Read saved messages: Cloudflare → D1 → knoxlore-tips → `SELECT * FROM tips ORDER BY id DESC`.
Missed notices: `SELECT * FROM tips WHERE notes = 'email notice not sent'`.

## Protections
Server-side validation and length limits, origin check, honeypot, five messages per sender in ten minutes (in memory only), sixty per hour site-wide, duplicate suppression, control characters stripped, strict reply-address check.

Tests (no real email): `node qa/test_submit.mjs`. Local preview with fake bindings: `node qa/dev_server.mjs`.
If the forms change what they store or send, update `editorial/form-config.json` and `/privacy/` (`trust.py`).
