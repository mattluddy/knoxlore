# KnoxLore development changelog

Newest entries first. Written so any assistant (Claude, ChatGPT) or developer can resume. Read CLAUDE-HANDOFF.md for the standing priorities. Never claim a test that was not run.

## 2026-12-20 (night, part 4) — Petro / World's Fair snacks expanded (Claude)
- Expanded petro-worlds-fair from the UPI 1982 report only (what a Petro was, creators, the Skinny Dipper). No prices (the article gives none). Added a readable source title.
- Douglas Dam (127 words) is the next candidate; the TVA page fetch was blocked by a pending permission request in this session, so it was NOT expanded. Retry fetching https://www.tva.com/energy/our-power-system/hydroelectric/douglas and add only stated facts (dates, dimensions, capacity).
- Other articles under about 130 words: jonesborough, gatlinburg-spaceneedle, marshal-carlos, roaring-fork, morristown, newport, chandlers-deli, greeneville, foothills-parkway, holy-ghost-church, louis-drive-in, tyson-house, eugenia-williams-house.

## 2026-12-20 (night, part 3) — Header logo/tagline overlap (Claude)
- Reported by Matt: "Knoxville, Tennessee" overlapped the KnoxLore wordmark. Measured with Playwright: at 820px and wider the tagline sat beside/under the wordmark's box. Fixed with an override appended to site/assets/style-v11.css (style-v11.css is a tracked hand-maintained asset, not generated) so the tagline always stacks under the logo; cache-buster bumped to ?v=phase1b in build.py.
- Verified at 390, 820, 1040 and 1440px: no overlap; viewed crops at 390 and 1040. qa/browser_smoke.py 0 issues. Not tested on real devices or other browsers (Safari, Firefox).

## 2026-12-20 (night, part 2) — Women's Basketball Hall of Fame expanded (Claude)
- Added "The building" and "Pat Summitt and the hall's purpose" from the Tennessee Encyclopedia entry and the hall's own site. Deliberately left out hours, prices and visitor statistics (they change). The encyclopedia page does not state the founding date or first inductees; the existing inductee claim still rests on the Elmira College and earlier sources.
- Titles added for both URLs in editorial/source-titles.json.

## 2026-12-20 (night) — Ella Guru's and Annie's/Lucille's expanded (Claude)
- Re-fetched the three Knoxville History Project pages before writing. Added only what they state: Ella Guru's room size and named performers (Project's list, flagged as unverified per-date), Garth Brooks July 2, 1989 ($8, not a sellout; the "added to a songwriters' showcase" detail is a reader comment and labelled so), Melting Pot successor, Capps manager vs booker discrepancy noted; Annie's coal-storage-shack origin, Black Sheep Cafe competition, Old City preservation framing.
- Removed two sentences I had drafted that the sources did not support (rail-yard generalization, Big Ears link). Never add context from memory.
- Added readable titles for the three KHP URLs in editorial/source-titles.json.
- Validators 0 errors; qa/browser_smoke.py 0 issues. Not run: external link re-check of these pages (WebFetch returns stored copies).
- Still short: womens-basketball-hof (has sources but needs a verified pass), plus others under about 250 words.

## 2026-12-20 (late evening, part 2) — Source labels and Townsend (Claude)
- Added editorial/source-titles.json: verified human-readable titles for newly added sources whose URLs (e.g. ?p=707) produce the generic label "Original record". build.py uses it when present. Only add a title after actually reading the page.
- Expanded the Townsend article (about 130 to about 380 words) using only Tennessee History for Kids and Smoky Mountains tourism history plus the existing museum source; closing section lists what archival evidence is still needed.
- Validators 0 errors, qa/browser_smoke.py 0 issues.
- Next suggested: expand other 100-200 word articles the same way (check `editorial/articles/*.txt` by word count), re-test the unchecked audit URLs with GET, then photo diversity.

## 2026-12-20 (late evening) — Source repair pass 1 (Claude)
**Finding:** the audit's "404" label was wrong for 8 knoxvilletn.gov URLs. A direct re-check returned HTTP 403 (the server blocks automated requests) and the pages appear in search results, so they were reclassified as unverified, not dead (editorial/source-audit-confirmed.json, with a `note`). This removes a misleading "Not reachable at last check" badge from those stories. They are still not confirmed live from a browser; recheck by hand.

**Replaced or removed (consistently 404 on re-check)**
- newfound-gap: removed nps.gov/articles/what-we-do.htm (500 error, and a road-rehabilitation page, not a history source). The two remaining NPS sources carry the article. Rejected NPS "Highways in Harmony" as a substitute because the fetched page does not mention the road.
- norris-dam-park: luc.edu essay -> Tennessee Encyclopedia, Norris Dam State Park (confirms TVA/NPS/CCC demonstration park, CCC camp 1934, state purchase 1953).
- laurel-theatre: laureltheater.org/about -> East Tennessee Community Design Center project page (1898 church, 1982 fire).
- townsend, little-river-railroad: dead Townsend plan PDF -> Tennessee History for Kids, Little River Lumber Company (Townsend, 1901-1939 logging, railroad).
- sevierville: dead walking-tour PDF -> Tennessee Encyclopedia, Isaac Dockery (bricks for the 1896 courthouse); added the National Register courthouse record and the Sevierville Commercial Historic District nomination. Article rewritten from those sources only (courthouse dates 1895/1896 noted as a source discrepancy); length roughly doubled.
- annies-lucilles, ella-gurus: dead Knoxville History Project slug -> KHP Old City venues page (?p=58403); added KHP 2024 Old City article (Annie's opened 1983) and KHP 2019 article (Ella Guru's).
- colored-high-school: added KHP Colored High School postcard page (built 1915 on Payne Avenue). womens-basketball-hof: added wbhof.com about page. The AOL links remain flagged: they return 404 to automated requests though search results list them; check by hand.

**Verified:** build, export, validate_phase1 and validate_v11 report 0 errors (414 pages, 29,710 internal references); qa/browser_smoke.py 0 issues. Word-count figures in the QA files were not regenerated after the Sevierville rewrite.

**Still open in the source audit:** only 37 of the 595 audited URLs got a targeted GET check. The initial HEAD pass reported 30 x 404, 48 x 403, 13 x 503, 13 unverified, 1 x 502 and 1 x 405; most of those were never re-tested with GET, and many 403/503 are probably bot blocks. Re-test them (GET with a normal user agent, then a real browser) before changing any citation.

## 2026-12-20 (evening) — Phase 1 integration (Claude)
**Done**
- Compared the Phase 1 checkpoint ZIP with GitHub main (7a19ed0). The checkpoint was a superset: it already contained main's newest change (NOL Media Group + KnoxBeat footer), so nothing newer on main was overwritten.
- Integrated on branch `phase1-integration`: local WebP archival photos (site/assets/photos, 219 files), editorial/local-images.json credit manifest, OG/Twitter metadata, simplified homepage, 13 expanded articles, source-audit files, validate_phase1.py, CLAUDE-HANDOFF.md.
- Rebuilt with `python build.py`, `python export_v11.py`; generated output matches the checkpoint.
- Added qa/browser_smoke.py (Playwright + Chrome): 11 pages x phone/tablet/desktop, checks horizontal overflow, broken local images, JS page errors, single h1, footer NOL/KnoxBeat links.

**Verified (actually run)**
- validate_phase1.py and validate_v11.py: 0 errors; 414 pages, 29,706 internal references, 306 articles, 82,101 body words, 53 features of 500+ words.
- node --check on all site/assets/*.js: pass.
- qa/browser_smoke.py: 33 page/viewport checks, 0 issues (local server, no external network).

**Not tested**
- External image/source link delivery from this sandbox; Leaflet/OpenStreetMap map tiles; social-card rendering on real platforms; full WCAG/Lighthouse; real-device touch testing.

**Open items (priority order, from handoff)**
1. Real-device visual QA, then Lighthouse/WCAG.
2. Repair the 15 confirmed-404 sources (editorial/source-audit-confirmed.json) with authoritative archives; verify each supports its article.
3. Expand remaining short articles; keep documented history separate from folklore.
4. More relevant, legally reusable photos (record creator/source/license in editorial/local-images.json).
5. SEO and performance, then maps / then-and-now, discovery and related reading, design polish.

**Constraints to preserve**
- Footer links to NOL Media Group (nolmg.com) and KnoxBeat (knoxbeat.com).
- No invented history, quotes, photos or citations. No live email, tracking, payments or backend without Matt's approval.
- Workflow: edit editorial/ and generator scripts, never hand-edit site/; run build, export, both validators, qa/browser_smoke.py; commit; Cloudflare Pages deploys site/ from main. Roll back by reverting the merge commit.
