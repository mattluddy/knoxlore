# KnoxLore handoff (current status)
Updated December 27, 2026. Read this first, then `docs/history/PICKUP-2026-12-23.md` and the newest entry in DEVELOPMENT-CHANGELOG.md. Work from the latest GitHub `main`; Cloudflare Pages deploys `site/` from `main`. Never overwrite newer work with an old ZIP.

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

## Status, December 27, 2026
- On `main` and live: 1,129 stories (changelog through part 32). 1,020 are 850 words or more. 17 pictures are drawings marked "Illustration" and 61 of the newest stories have no picture.
- Parts 33 and 34 were published Dec 27 with Matt's OK: 48 more stories (1,177 in all) and 17 live stories improved.
- Parts 35 to 41 were published Dec 27 with Matt's OK (1,484 stories): part 35, 24 more stories (1,201 in all) and 28 live stories finished, and part 36, about 138 stories finished with length, maps and second sources, and part 37, 33 more stories (1,234 in all), and part 38, 37 more stories (1,271 in all), part 39, 49 more (1,320 in all), part 40, 31 more (1,351 in all), and part 41, 133 more (1,484 in all). Published Dec 28 with Matt's OK: part 43, 8 real lead photos and 3 map pins. Published Dec 27 with Matt's OK: part 42, 31 new stories (1,515 in all) and 28 finished, so 1,510 are finished and the 1,500 goal is met.
- Matt asked for everything to go live on Dec 27 (parts 29 to 32). That was for that work only. Publishes are kept to a minimum; ask before the next one.
- Matt's goal (Dec 26): 1,500 fleshed-out stories (850 words or more), with the whole project kept under 10,000 tracked files (`git ls-files | wc -l`; about 6,000 now). No padding to reach the length. Still needed: 371 new stories and 109 lengthened.
- Stories still under 850 words, with reasons: `docs/overnight/SHORT_STORIES.md`.
- Most of the 42 part 32 stories rest on one source, mostly National Register nomination forms. The second check was not line by line in every case. A second independent source for these is worth finding.
- The Liane Russell photo's rights are not fully certain (changelog part 28); Matt chose to publish it.
- The Bumpass Cove draft is deliberately unpublished, in `docs/overnight/held`.
- Outside the repo: a Cloudflare redirect rule sends www.knoxlore.com to knoxlore.com.
- Matt's to-do list and progress bars are on the Notion page "Updates and fixes" under the KnoxLore project. The bars read the first number on each line.
- Good next steps: find pictures for the stories that have none, replace drawings (search `Illustration · KnoxLore` in `editorial/images.json`), then more stories toward 1,500.
- Picture files that no page used were removed on December 26. The old share cards in `site/assets/cards/` that no page points to were kept.

## Writing toward 1,500
- Read the source before writing a fact, and quote only words seen in it. A second pass checks new text against the source.
- A site that answers with a bot check, CAPTCHA, 403 or 429 is left alone: no mirror, cache or second tool.
- A new story needs a row in `topics.tsv`, its file in `articles/`, one reading guide, and a `places.tsv` row only with a sound location (never private homes, graves or wild caves).
- Living people's private details stay out. Open cases are left as they are.

## Open work
- Source conflicts and thin stories: `docs/overnight/EDITORIAL_NOTES.md`.
- What was left undone and why: `docs/overnight/DEFERRED_TASKS.md`.
- Shortest stories first: `docs/overnight/CONTENT_INVENTORY.md`.
- Never tested: real phones, Safari, Firefox, screen readers.

## Added December 22, 2026

- `facts.py` builds `/facts/*`; `businesses.py` builds `/businesses/`. When you add a business story, add its slug to a group in `businesses.py`.
- `editorial/seo-titles.tsv` (`slug|title`) overrides the search-result title of a story. The page heading does not change.
