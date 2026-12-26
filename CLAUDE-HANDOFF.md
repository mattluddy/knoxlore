# KnoxLore handoff (current status)
Updated December 26, 2026. Read this first, then `docs/overnight/PICKUP-2026-12-23.md` and the newest entry in DEVELOPMENT-CHANGELOG.md. Work from the latest GitHub `main`; Cloudflare Pages deploys `site/` from `main`. Never overwrite newer work with an old ZIP.

## Rules
- Edit `editorial/` and the generator scripts, never the HTML in `site/`. Hand-maintained assets: `site/assets/style-v11.css`, `app-v11.js`, `explore-v10.js`, `story-map.js`, `almanac.js`.
- Commit to a branch. Matt reviews before merging to `main`, and merging deploys to production.
- No invented history, quotes, photos or citations. Add only facts a source you opened states. Say so when sources disagree. Keep documented history apart from folklore. Wikipedia is never a fact source.
- No tracking, payments or email lists without Matt's approval. Keep the footer links to NOL Media Group and KnoxBeat. Keep image credits and license terms.

## Where things live
| What | File |
|---|---|
| Story catalog (slug, section, evidence, year, title, summary, sources) | `editorial/topics.tsv` |
| Story text | `editorial/articles/<slug>.txt` (`## ` for subheads, plain text otherwise) |
| Reading guides (each story in exactly one) | `editorial/reading-guides.tsv` |
| Feature pages such as Unsolved, Neighborhoods, Vintage | `editorial/feature-pages.txt`, intros in `explore.py` |
| East Tennessee page, reading lists | `regions.py`, `lists.py` |
| Short history, common questions | `editorial/pages/*.txt`, `pages.py` |
| Links added inside story text | `editorial/autolinks.tsv` |
| Other names search should understand | `editorial/search-aliases.tsv` |
| Page titles and descriptions for hubs | `editorial/page-meta.tsv` |
| This Day events | `editorial/anniversaries.tsv`, `almanac.py` |
| Map locations | `editorial/places.tsv`, `storymap.py` |
| Quiz | `editorial/quiz.tsv` |
| Images | `editorial/images.json`, `local-images.json`, `image-meta.json` |
| Forms and email | `functions/`, `workers/`, `docs/SUBMISSION-WORKFLOW.md` |

## After any change
```
# Do not run tools/share_cards.py casually: every story now has a picture, so it deletes all 409 old cards and empties share-cards.json.
python3 update_dates.py && python3 build.py && python3 export_v11.py
python3 validate_phase1.py; python3 validate_v11.py; python3 qa/seo_audit.py; python3 qa/inventory.py
node qa/test_submit.mjs; node --check site/assets/app-v11.js
```
`node qa/dev_server.mjs` serves the site with the real security headers and a fake mail and database service, so forms can be tested safely. `FAIL=1 node qa/dev_server.mjs 8789` shows the error state.

## Status, December 25, 2026
- 1,035 stories, all with a picture; 38 of the pictures are drawings marked "Illustration".
- The December 25 work was pushed straight to `main` because Matt asked for it to go live. That was for this batch only. Ask again before the next one.
- Good next steps: replace more of the 38 drawings (list them by searching `Illustration · KnoxLore` in `editorial/images.json`), then the story ideas and open facts under "December 25" in `docs/overnight/DEFERRED_TASKS.md`.
- Ten or so old drawing files in `site/assets/photos/` are no longer used by their stories. They were left in place.

## Status, December 26, 2026
- An accuracy pass on existing stories is on branch `claude/magical-hawking-v543l3`, not yet merged. See DEVELOPMENT-CHANGELOG.md part 20 and "December 26" in `docs/overnight/DEFERRED_TASKS.md`.

## Open work
- Source conflicts and thin stories: `docs/overnight/EDITORIAL_NOTES.md`.
- What was left undone and why: `docs/overnight/DEFERRED_TASKS.md`.
- Shortest stories first: `docs/overnight/CONTENT_INVENTORY.md`.
- Never tested: real phones, Safari, Firefox, screen readers.

## Added December 22, 2026

- `facts.py` builds `/facts/*`; `businesses.py` builds `/businesses/`. When you add a business story, add its slug to a group in `businesses.py`.
- `editorial/seo-titles.tsv` (`slug|title`) overrides the search-result title of a story. The page heading does not change.
