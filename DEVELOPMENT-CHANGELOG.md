# KnoxLore development changelog

Newest entries first. Written so any assistant (Claude, ChatGPT) or developer can resume. Read CLAUDE-HANDOFF.md for the standing priorities. Never claim a test that was not run.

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
