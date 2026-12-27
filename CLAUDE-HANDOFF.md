# KnoxLore handoff (current status)
Updated December 26, 2026. Read this first, then `docs/history/PICKUP-2026-12-23.md` and the newest entry in DEVELOPMENT-CHANGELOG.md. Work from the latest GitHub `main`; Cloudflare Pages deploys `site/` from `main`. Never overwrite newer work with an old ZIP.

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

## Status, December 26, 2026
- On `main`: 1,086 stories; 17 pictures are drawings marked "Illustration". This holds everything through changelog part 28.
- Matt asked for parts 25 to 28 to go live. That was for those batches only. Ask again before the next one.
- On `claude/blissful-archimedes-5mttcw`, not yet on `main`: part 32 (1,129 stories). Ask Matt before merging.
- Matt's goal (Dec 26): 1,500 fleshed-out stories (850 words or more), with the whole project kept under 10,000 tracked files (`git ls-files | wc -l`; 5,915 when set). No padding to reach the length.
- Parts 29 to 31 (1,087 stories) were published to `main` on Matt's go-ahead (Dec 26). Matt wants publishes kept to a minimum; ask before the next one.
- 18 of the newest stories have no picture yet. The Liane Russell photo's rights are not fully certain (changelog part 28); Matt chose to publish it. Stories still under 850 words: `docs/overnight/SHORT_STORIES.md`.
- Good next steps: find pictures for the stories that have none, replace more of the 17 drawings (list them by searching `Illustration · KnoxLore` in `editorial/images.json`), then the story ideas and open facts under "December 25" and "December 26" in `docs/overnight/DEFERRED_TASKS.md`.
- Picture files that no page used were removed on December 26. The old share cards in `site/assets/cards/` that no page points to were kept.

## Open work
- Source conflicts and thin stories: `docs/overnight/EDITORIAL_NOTES.md`.
- What was left undone and why: `docs/overnight/DEFERRED_TASKS.md`.
- Shortest stories first: `docs/overnight/CONTENT_INVENTORY.md`.
- Never tested: real phones, Safari, Firefox, screen readers.

## Added December 22, 2026

- `facts.py` builds `/facts/*`; `businesses.py` builds `/businesses/`. When you add a business story, add its slug to a group in `businesses.py`.
- `editorial/seo-titles.tsv` (`slug|title`) overrides the search-result title of a story. The page heading does not change.
