# KnoxLore v4

Deployed and verified at https://knoxlore.com on 2026-12-20.

## Project structure

- site/ — production web root; deploy its contents directly to Cloudflare Pages or Netlify.
- editorial/topics.tsv — pipe-delimited master catalog of 106 articles and research notes, with evidence labels and sources.
- editorial/articles/ — 43 features; 20 are 500+ words, the remaining 23 are shorter.
- editorial/images.json — image source URLs, captions and license metadata.
- editorial/growth-plan.md — newsletter, shorts, partnership targets, monetization, research backlog.
- editorial/content-calendar.csv — the existing 90-day schedule (2026-12-21 through 2027-03-20).
- build.py — standard-library Python generator; run python build.py in the project root.
- site/assets/ — versioned CSS, JavaScript and approximate map pin data. Preserve these assets when rebuilding.

## Changes from v2

- Added 18 topics and expanded five existing notes; 17,431 words of article-body text.
- Redesigned editorial homepage, article pages, navigation and category cards in deep forest green and warm paper colors.
- Added filterable archive, six themed collections, historic photo/map gallery, device-local reading list, reading time, article navigation and sharing controls.
- Added map subject filter and expanded timeline content; retained existing approximate pin data.
- 123 HTML pages; internal href and src checks passed with zero missing targets.
- Versioned asset filenames to prevent stale production CSS and scripts.

## Operation

No build dependencies or server required. Deploy the site directory rather than the project root. Test locally: python -m http.server 8000 --directory site. Historic image URLs are external; source and license details appear on relevant pages. Leaflet and OpenStreetMap tiles are external dependencies for the interactive map; a text fallback is included. Map pins are approximate; public access is not implied. Some entries are brief research notes; expand only as primary records are located. Source links are subject to external changes.

The submission form creates a draft locally, not a real inbox. Do not advertise receipt until a secure backend is configured. Newsletter concept is editorial only. No analytics, ad network or email provider configured.

## v4 update
131 sourced topics, 48 article bodies and 174 HTML pages. Explore hub, 4 comparison panels, historic map viewer, mystery files, public-lore map, five self-guided landmark sequences, street explorer, museum, 12 verified calendar events, neighborhood histories, nine special thematic collections, quiz, private field journal, contribution draft, image display lab, browser read-aloud and source-based landscape interpretation. build.py invokes explore.py. CSS and scripts are versioned. Location checks happen on the reader's device only when requested; distances are straight-line, not routes. Photo previews are not an upload. No backend, email delivery, shared account, payment or sponsorship system. Historical images are remote licensed assets; map tiles and Leaflet require network access. Calendar coverage is limited; days without verified anniversaries show a labeled archive discovery. Comparisons are not aligned and later photographs have their actual dates. No synthetic archival photography.

## v5 editorial and visual archive update
131 topics; 80 article bodies, 23 of at least 500 words, 27,740 words total; 183 pages. 62 credited image records (including modern documentation and illustrations), 38 newly researched public-domain historical image records. Filterable gallery, contextual article image groups, eight curated reading lists and accessible inline source links. Photo credits CSV accompanies the release. Images remain externally hosted; availability can change. US public-domain status is not an assessment of every jurisdiction. No content automation or new backend added.

## v6 regional and nostalgia expansion
157 catalog topics (26 new), 106 article bodies and 213 generated pages. The original 131 v5 catalog rows are unchanged. New entries cover Smokies logging and vacation communities, Cades Cove, the Walker family, early Knoxville aviation, lost commercial landmarks, musicians, ballparks, and the histories of Clinton, Maryville and the Little Tennessee River valley. New East Tennessee hub, three additional curated reading lists and cross-links, 9 additional credited photographs/maps (some later documentary photographs), plus a 26-item short-video production queue. The new entries are concise sourced articles rather than long-form deep dives. Remote image availability is not guaranteed. Verify third-party licenses before separate use, and public-access rules before filming. All 213 HTML files match the sitemap and internal root-relative link targets were checked. Release package is static and has not been deployed.

## v7 expanded archive and discovery release

- 202 topics, 45 new entries, 161 developed article bodies, 23 deep dives of 500+ words and 39,007 total article-body words. Ten older research notes expanded into articles. Several of the new entries received an additional source-specific revision.
- 101 credited image records (30 added), including later documentary views and drawings. Images are externally hosted; each original record must be consulted for reuse. External image availability was not tested.
- 265 static HTML pages; full-article search, unread and image filters, reading-depth filter, latest additions, discovery picker, reading progress/history and 16 thematic reading lists.
- 71 video concepts (26 retained from v6, 45 new), plus the new expansion calendar. These are proposed content assignments, not published posts.
- All user-specific reading status remains browser-local. No backend or account required. Existing v6 story URLs remain unchanged. Not deployed.
- Validation: sitemap joined exactly to 265 HTML pages; 11,686 internal link/anchor references checked; no broken references or duplicate IDs. Search index matches article source files, scripts pass Node syntax checking. A missing local Chromium executable prevented interactive browser testing; live browser and image delivery still require final QA.

Rebuild using `python build.py` from the full project root. Deploy the **contents** of site/ (or the separately packaged Site ZIP) with your static host. Keep copies of the previous deployment for rollback.

## v8 changes (this session)
- QA: 265-page internal audit (0 broken links/dup titles), Commons API verification of all 101 hotlinked images, external-source link check, Playwright desktop/mobile + interaction tests.
- Fixes: invalid Kern's Bakery source URL replaced; Mabry House sourced to NPS record; 12 oversized Commons originals now served as 960px thumbnails (`editorial/image-meta.json`); header/nav/footer touch targets enlarged (`style-v8.css`).
- New stories (12, all with articles and sources): east-towne-mall, west-town-mall, whittle-springs, knoxville-giants, shields-watkins-field, regas-restaurant, tellico-dam-snail-darter, wrol-tv-1953, knoxville-journal-rivalry, womens-basketball-hof, blizzard-1993, dollywood-origins.
- Exports: editorial/KnoxLore-v8-Master-Topics.csv, KnoxLore-v8-Video-Queue.csv (83 concepts).
- Not done yet: images for the new stories, 300+ topic target, new experiences, SEO title trimming. See report.
