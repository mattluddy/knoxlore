# KnoxLore handoff (current status)
Updated December 28, 2026. Read this first, then `docs/history/PICKUP-2026-12-23.md` and the newest entry in DEVELOPMENT-CHANGELOG.md. Work from the latest GitHub `main`; Cloudflare Pages deploys `site/` from `main`. Never overwrite newer work with an old ZIP.

## Published January 1, 2027

All of branch `fill-content-jan1` was merged into `main` on the owner's yes, the Cloudflare build passed and a change was seen on the live site. Notes below that call this work unpublished are out of date.

- Counts: 1,326 stories lead with something other than a map or page; 1,481 count as finished (a drawing is not a real picture); 29 lead with a drawing.
- Canva and the Library of Congress asked for a pause today; try again another day.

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
| County timelines (`/timelines/`): county town lists and hand fixes | `counties.py` (`python3 counties.py` prints counts per county) |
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

## Status, January 1, 2027 (branch `fill-content-jan1`, not published)

- Drawings: one added in the second round (gay-street-fire-1826, page 49 of the holding file). In the first round Canva made one picture, then refused the rest with "credit usage is cooling down". The one picture (people pearl-hunting on the Clinch, Canva media MAHfa-4t0iU, page 48 of the holding file) was not used: clinton-pearl-rush already leads with a real photo.
- The December 31 list of 63 is out of date, because 30 real pictures went in that evening. Of those 63, these 29 led with a map before the second round (see below) and could use a drawing (skip any that turn out to be about a specific person or building): blue-circle-hamburgers, camp-crossville, april-1974-tornadoes, gay-street-fire-1826, browns-mill-may-day, johnsons-mill-barren-creek-flood, stop-tennessee-steel-seneker, missionary-ridge-railroad-tunnel, lone-rock-stockade-tracy-city, shuttle-crafters-russellville, tazewell-1862, rhea-county-spartans, dayton-coal-and-iron-nelson-mine, hiwassee-island-excavation, holston-ordnance-works-powder-plant, battle-of-kingsport-1864, ragan-pilot-nolichucky, march-1933-tornado-pruden-kingsport, chattanooga-yellow-fever-1878, wonder-cave-monteagle, free-service-tire-johnson-city, brock-candy-chattanooga, appalachian-bear-rescue-townsend, maxwell-kirby-house-springs, moore-family-farm-hawkins, captain-james-newman-house, nick-grindstaff-hermit-iron-mountain, smallpox-camp-east-knoxville, bluff-furnace-chattanooga.
- Five short stories got a further source: neutrons-at-the-graphite-reactor, hales-bar-dam, cherokee-national-forest, cove-lake-park and campbells-station-battle, all now over 850 words.
- Map pins: nothing added. Every unpinned story has a reason in `docs/overnight/PIN_SKIPS.md`, and no new location source turned up.
- tnstateparks.com, hmdb.org and tva.com answered 403 today and were left alone.

Second round (same day): six map-led stories now lead with a real free picture (standard-knitting-mill, camp-crossville, ridgewood-barbecue-bluff-city, piney-flats, appalachian-bear-rescue-townsend, knoxville-asian-history) and one with the drawing above. The old maps stay on each page.

- Sources: Flickr search with `license=4,5,7,8,9,10,11,12` worked (1 to 3 and 6 are non-commercial or no-derivatives: do not use). The U.S. National Archives account there holds Lewis Hine's 1910 and 1933 photos.
- loc.gov answered a few queries and then 429; Openverse 429 on the first. Both left alone. To try later: LoC HAER tn0196 (Holston Army Ammunition Plant) for holston-ordnance-works-powder-plant, and LoC 2017645779 ("Which side are you on?") after reading its rights line.
- Removed: an Asheville Post Card view of Tennessee Eastman (Flickr 55025975710) for tennessee-eastman-watchman-plant; its public-domain mark rests only on the Flickr uploader.
- Seen and not used: 1933 farm views near Bulls Gap and in Sevier County (too loose for the Moore and Trotter-McMahan farms); Warren LeMay's Market Street, Johnson City, set (check the address before using it for free-service-tire-johnson-city).

## Status, December 31, 2026

27 stories now lead with a labeled drawing instead of a map (1,288 of 1,515 lead with something other than a map or page). Part 48 and these drawings were published with Matt's OK.

Later the same day more batches got through (6 to 8 at a time, with pauses of hours), for 42 drawings in all. Matt said to wrap it up and publish on December 31. 63 stories from that pass still lead with a map and have no drawing yet: battle-of-island-flats-1776, frontier-congregations, henry-stuart-letter-1776, knoxville-boosters-1887, knoxville-shakespeare, board-of-aldermen-1816, constitutional-convention-1796, christmas-1924, knoxville-singing-conventions, french-broad-ferries, nances-ferry, ghosts-of-the-hill, john-hendrix, standard-knitting-mill, blue-circle-hamburgers, house-hasson-hardware, camp-crossville, eastman-aniline-explosion, april-1974-tornadoes, knoxville-drive-ins, broadway-speedway, bell-cabin-kingston-pike-dig, webb-mountain-cloudburst-1938, b-29-crash-clingmans-dome-1946, gay-street-fire-1826, blount-county-before-the-war, browns-mill-may-day, embreeville-mines, johnsons-mill-barren-creek-flood, stop-tennessee-steel-seneker, missionary-ridge-railroad-tunnel, lone-rock-stockade-tracy-city, mountain-city-fiddlers-1925, shuttle-crafters-russellville, clinton-pearl-rush, cardiff-boom-town-roane, tazewell-1862, de-courcy-cumberland-gap, battle-of-rogersville-1863, rhea-county-spartans, dayton-coal-and-iron-nelson-mine, hiwassee-island-excavation, rolley-hole-marbles-standing-stone, holston-ordnance-works-powder-plant, battle-of-kingsport-1864, flood-of-may-1901-watauga-nolichucky, ragan-pilot-nolichucky, wheeler-wagon-train-sequatchie-1863, march-1933-tornado-pruden-kingsport, chattanooga-yellow-fever-1878, wonder-cave-monteagle, free-service-tire-johnson-city, brock-candy-chattanooga, sandhill-cranes-hiwassee-refuge, appalachian-bear-rescue-townsend, maxwell-kirby-house-springs, moore-family-farm-hawkins, captain-james-newman-house, rockwood-mine-explosion-1926, nick-grindstaff-hermit-iron-mountain, smallpox-camp-east-knoxville, krystal-chattanooga-1932, bluff-furnace-chattanooga. Canva design DAHfRu2Abe4 is the holding file used to export full-size copies. Matt asked for a second improvement pass on finished work.

**Afternoon of December 31 (published December 31 and seen live):** 14 drawings gave way to real pictures, so 28 drawings still lead. Wikimedia Commons and Openverse answered 429 and Tennessee Virtual Archive 403, so those searches are still undone. Build with Python 3.12 or newer: `build.py` does not run on the Mac's 3.9 (`~/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/bin/python3.12` worked).

**Evening of December 31 (published):** 30 stories that led with a map or old printed page now lead with a real picture, so 1,319 of 1,515 lead with something else. Each old map stays on its page, except the postcard on lester-mcclain, which is already on the Neyland Stadium story. The caption says so when a picture shows the place or a related person rather than the event. Commons category and article-image lookups are now done for all the map-led stories; file-name searches got through 100 of 440 before Commons asked for a pause. The validators, SEO audit, form tests and script check passed.

## Status, December 30, 2026
- Part 48 is on branch `photos-pins-dec30`, **not published**. Matt said (Dec 30) not to take anything live until he says.
- After part 48: 1,261 of 1,515 stories lead with something other than a map or page; 554 of 687 place stories have a pin.
- Matt asked for a small chart after each round of work showing how much got done.
- Commons has been searched by name and by National Register number. On Dec 31 the free sources were worked through (article pictures, Commons categories, file names, register numbers, Library of Congress). Commons full search by subject name stayed too busy, so most of those queries never ran; it could be retried. The rest likely needs new photos or permissions from archives or owners.

## Status, December 28, 2026
- Current through changelog part 47 (part 46 was published Dec 28 with Matt's OK; part 47, Dec 29, is live once it is on `main`): 1,515 stories, 1,510 finished, so the 1,500 goal is met. 8,123 tracked files of 10,000.
- Every story has a real picture and two or more sources; 5 stay under 850 words.
- Now being worked: stories that lead with a map or printed page (948 of 1,515 lead with something else) and map pins (550 of 687, live; the rest are explained in `docs/overnight/PIN_SKIPS.md`). Matt asked for both on Dec 28. Leads and source notes: the Dec 28 section of `docs/photo-sourcing-handoff.md`.
- Never pass off a made-up picture as historical. Since December 31, 2026 Matt has asked for drawings where a story has no usable photo: they are made with Canva's image tool, captioned "Illustration for KnoxLore, not a historical picture" (the site carries no notes about AI, by Matt's Dec 28 decision), flagged `"illustration": true` in editorial/local-images.json, and the old map stays lower on the page. No drawings for crime or missing-person cases, specific real people, or specific buildings. Otherwise a story keeps its real map.
- The file count is a limit, not a goal; the all-projects dashboard no longer scores it.
- Matt asked for everything to go live on Dec 27 (parts 29 to 32). That was for that work only. Publishes are kept to a minimum; ask before the next one.
- Matt's goal (Dec 26): 1,500 fleshed-out stories (850 words or more), with the whole project kept under 10,000 tracked files. Met. No padding to reach the length.
- Stories still under 850 words, with reasons: `docs/overnight/SHORT_STORIES.md`.
- Most of the 42 part 32 stories rest on one source, mostly National Register nomination forms. The second check was not line by line in every case. A second independent source for these is worth finding.
- The Liane Russell photo's rights are not fully certain (changelog part 28); Matt chose to publish it.
- The Bumpass Cove draft is deliberately unpublished, in `docs/overnight/held`.
- Outside the repo: a Cloudflare redirect rule sends www.knoxlore.com to knoxlore.com.
- Matt's to-do list and progress bars are on the Notion page "Updates and fixes" under the KnoxLore project. The bars read the first number on each line.
- Good next steps: real photos for map-led stories, then only the map pins that `docs/overnight/PIN_SKIPS.md` could still resolve (never private homes, graves, wild caves or crime scenes).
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
