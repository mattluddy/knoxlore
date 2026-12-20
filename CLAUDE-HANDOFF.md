# KnoxLore — Phase 1 handoff
December 20, 2026. Work from the latest GitHub main in mattluddy/knoxlore; Cloudflare deploys site/ from main. Do not overwrite newer work with an old ZIP. Roll back via the preceding commit if needed.

## Completed checkpoint
- 306 sourced articles, 414 static pages, 82,101 article-body words, 53 features of 500+ words; 13 articles expanded this pass. Complete topic and article source files in editorial/.
- 219 verified Wikimedia archival assets now locally hosted in site/assets/photos/ (WebP, 25.4 MiB). Original source, creator, license, dimensions and modifications tracked in editorial/local-images.json. Article captions show source/credit; preview cards use compact credit links. Maintain credit anchors and never strip license obligations.
- Homepage simplified; mobile typography, focus, touch targets and reduced-motion support updated. OG/Twitter metadata added across site; footer links to NOL Media Group and KnoxBeat preserved.
- Source audit: 595 pre-update distinct URLs; targeted GET on 37 entries yielded 18 HTTP200, 3 HTTP206, 15 HTTP404 and one HTTP500. Some servers reject automation, so unresolved links were flagged, not indiscriminately removed. Two broken sources replaced and six topics supplemented. Review editorial/source-audit-phase1.json and editorial/source-audit-confirmed.json.
- Validation: 414 pages, 29,706 internal references, no static validation errors. See editorial/phase1-QA.json; browser interactions, social-platform card rendering and full WCAG/Lighthouse still need testing.

## Next work, in priority order
1. Pull latest main; inspect live deployment and compare actual page source with repository. Run python build.py, python export_v11.py, python validate_phase1.py, and python validate_v11.py (the latter may need its historical baseline ../knoxlore-v10). Run node --check on current JS. Use local HTTP server: python -m http.server 8000 --directory site.
2. Browser QA on phone/tablet/desktop: homepage, archive/search, gallery, image loading, article navigation and controls, credit anchors, timeline and map. Check performance, keyboard focus, contrast, screen-reader labels and social previews. Do not claim tests that weren't run.
3. Continue citation repair manually with authoritative archives (Knox County Public Library, Tennessee State Library & Archives, Library of Congress, NPS, UT, local historic organizations). Replace definitively unavailable sources with relevant records, preserving historical provenance. Verify each source actually supports the article.
4. Expand remaining short articles into sourced features; prioritize lost Knoxville, neighborhoods, local landmarks, regional history and oral histories. Distinguish documented fact from legend. No invented quotes, fabricated archival photography, or unsupported allegations.
5. Improve photo diversity for articles that lack relevant photos; reuse only explicitly licensed/public-domain assets, preserve creator/source/license and alteration notes. Use the existing local-image manifest and regenerate the site.
6. Then move into Phase 2 discovery and retention: sharpen search relevance, curate story trails, better then-and-now comparisons, map access/fallbacks, newsletter plan, and local history submission workflow. Do not add live email collection, tracking, payments or a backend without Matt's approval. Existing submission tool drafts locally only.
7. Keep changes focused, test, commit to a branch and review before merging. Cloudflare production deployment follows main; upload only each reviewed release.
