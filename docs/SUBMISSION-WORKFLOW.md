# Local history submission workflow (proposal, not implemented)

Status: PROPOSAL for Matt's approval. Nothing here is live. Today `/submit/` is a local draft form (fields: Subject, Type, Details, Sources) that downloads a text file. It transmits nothing and has no inbox.

## Goals
- Let readers offer corrections, memories, photographs and leads without weakening the site's rule: never publish unverified history as fact.
- Keep documented history, personal memory and folklore clearly separate.

## Intake options (pick one; each needs Matt's approval)
1. **Email only (no backend).** Replace the download with instructions to email a dedicated address Matt controls. Simplest; no data stored on the site. Readers must use their own mail app.
2. **Hosted form service or Cloudflare-based form handler.** Adds a backend and stores personal data (names, emails). Needs a privacy notice, spam protection and a retention rule before launch. Details and limits of any service must be checked against its current documentation first.
3. **Keep the local draft form** and add a clear "send this file to ..." line. No new data collection.

## Triage (any option)
| Type | First check | Publish only if |
|---|---|---|
| Correction | Compare against the cited source and one independent source | The source supports the change; log the change in the changelog |
| Historical record | Find the original record (archive, newspaper, deed, directory) | Original is located and cited |
| Personal memory | Ask whether first-hand; ask date and place | Labeled "reported memory", never as documented fact |
| Folklore account | Record how and where it was told | Labeled folklore, separate from documented history |
| Photograph lead | Identify the rights holder and license | Written permission or verified public-domain/open license; credit recorded in `editorial/local-images.json` |

## Rules
- Never accept or publish private personal data, current addresses of private people, or crime tips (the form already says to contact the agency directly).
- Never publish a submitted photo without documented rights.
- Every accepted change goes through the normal flow: edit `editorial/`, rebuild, validate, commit, deploy from `main`.
- Reply template should say what was changed or why it was not.

## Open decisions for Matt
- Which intake option, and which email address.
- Whether to accept photographs at all at launch.
- Privacy notice text and how long to keep submissions.
