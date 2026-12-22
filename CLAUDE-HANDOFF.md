# KnoxLore — handoff (current status)
Updated December 21, 2026. Read this first, then the newest entries in DEVELOPMENT-CHANGELOG.md, which records what each session did and did not test. Work from the latest GitHub main in mattluddy/knoxlore; Cloudflare Pages deploys site/ from main. Never overwrite newer work with an old ZIP.

## Workflow and rules
- Edit editorial/ and the generator scripts (build.py and the modules it execs: guides, explore, lists, regions, discovery, decades). Do not hand-edit generated HTML in site/. Hand-maintained assets: site/assets/style-v11.css, app-v11.js, explore-v10.js. Part 17 of the changelog (header search, story layout, dark theme, paging) is the latest; keep dark-theme overrides in step when adding colors.
- After changes run: python build.py, python export_v11.py, python validate_phase1.py, python validate_v11.py, python qa/seo_audit.py, python qa/browser_smoke.py (serve with python -m http.server 8000 --directory site), node --check on site/assets/*.js.
- Commit to a branch; Matt reviews before merging to main (merging deploys to production).
- No invented history, quotes, photos or citations. Add only facts the cited source states; attribute them; flag conflicts between sources. Keep documented history separate from folklore.
- No live email collection, tracking, payments or backend without Matt's approval. Keep the footer links to NOL Media Group and KnoxBeat. Preserve image credits and license obligations (editorial/local-images.json).

## Status by area
1. Build and validation: done; all validators 0 errors (424 pages, 316 articles).
2. Browser/accessibility QA: automated checks done (smoke test at 3 widths, axe WCAG A/AA on 27 page types: 0 violations, Lighthouse mobile: accessibility 100, performance 98-100). Live site checked against main (identical; headers verified). A 404.html was added (unknown URLs used to return the homepage with 200) and needs checking after deploy. Still needed: real phones, Safari/Firefox, a screen-reader pass, social-card rendering.
3. Citation repair: first pass done (dead links replaced on about 9 stories; bot-blocked city URLs reclassified as unverified). Second pass done 2026-12-21: every URL on a reachable host GET-checked (editorial/source-audit-phase2.json); 3 confirmed 404s flagged. Still needed: about 180 URLs on hosts the audit environment could not reach, and replacements for the flagged 404s. Readable source labels: 321 URLs now have one in editorial/source-titles.json (taken from each page's own title tag or PDF cover); the rest fall back to host — slug, mostly on bot-blocked hosts (knoxvilletn.gov, visitknoxville.com, loc.gov, hmdb.org, tva.com).
4. Short articles: about 128 expanded from their sources (102 on 2026-12-21). Still short: 71 articles under 230 words (sunsphere, baker-peters, wildman, apple-devil, quarry-case, fox-case, sanderson-case, sprankle and others). Every short article with readable sources is done; the rest need sources from blocked hosts (visitknoxville.com, knoxvilletn.gov, hmdb.org, loc.gov, tva.com) or new research; list with a word count over editorial/articles/*.txt.
5. Images are clickable (2026-12-21): article/gallery images open full size in a viewer; preview images link to their article. Keep this when adding new image spots: use photo(k) for full-size, photo(k,href=...) or photo(k,True) for previews.
6. Photo diversity: not started (needs Wikimedia access; record every new image in editorial/local-images.json).
7. Phase 2: done: search ranking, map and lore-map fallbacks, reading-list trails on 116 stories, SEO/meta pass, _headers, submission form wiring (inactive until an endpoint is set). Not done: richer then-and-now pairs (needs verified same-location photos).

## Decisions waiting on Matt
- Form service and endpoint for /submit/ (editorial/form-config.json is empty, so nothing is collected), plus privacy wording.
- docs/NEWSLETTER-PLAN.md and docs/SUBMISSION-WORKFLOW.md are proposals.
- Newport founding/county dates conflict in the city's own page (see changelog part 13).
