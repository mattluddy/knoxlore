# Overnight progress, Dec 22 2026 (ET)
- 00:46 Reconciled: tree clean, main = branch = live site (5e552c9). Nothing overwritten.
- 00:52 Continuation scheduled for 03:42.
- 00:53 Cloudflare email set up for knoxlore.com (details in docs/SUBMISSION-WORKFLOW.md). KnoxBeat's settings were read for reference, not changed.
- 00:55 Seven agents started: six on stories, one on photographs.
- 01:00 Form delivery code, 15 mocked tests passing; homepage, typography, trust pages, headers. 38 pages at 7 widths: no overflow, no script or security-policy errors.

## 01:05 to 01:22
- 91 stories expanded by 10% or more so far; 437,676 to 467,000+ words.
- 1,600+ links between stories added inside article text.
- Search: "worlds fair", "gay st", "trains", "oakridge" and "market house fire" now find the right story; article words are searched when titles find little.
- Story-page layout shift 0.045 to 0. Lighthouse mobile (local): home 99, story 100, timeline 100, archive 99; other categories 100.
- Timeline reserves the right height for each decade, so the scrollbar no longer jumps.

## 01:33 to 03:42
- Usage limit reached; all work was saved. Resumed 03:42.
## 03:42 to 03:55
- Short history of Knoxville and a common-questions page (24 answers). Checking the drafts against our own stories corrected five claims before publication.
- Market Square and Underground Gay Street fully rewritten.
- Eleven feature pages re-curated from the whole archive (for example Forgotten towns 9 to 26 stories, Vintage 7 to 35); walks went from five thin ones to seven.

## 03:55 to 04:03
- 749 stories now (38 new); 202 grown by 10% or more. Seventeen new Knox County, Blount County and regional stories integrated and proofread.
- Thirty reading guides retitled where vague and rewritten; four new reading lists (women, music, Civil War, Black Knoxville); East Tennessee page re-curated from about 80 to 147 stories.
- "Cite this story" on every story page.
- Bugs found by testing and fixed: Mystery Files was unreadable in dark mode; the archive scored 88 on mobile (now 100); story pages shifted slightly while loading (now 0).
- Forms retested end to end against fakes, success and failure paths. Axe: 0 violations in light, dark and phone.

## 04:15-04:30 ET
- Integrated three more research batches (36 stories: regional places, Knoxville landmarks, Knoxville people), proofread, corrected years, summaries and source lists.
- Rewrote by hand, from sources read in full: Scopes, National Cemetery, Chilhowee Park, the 1913 Conservation Exposition, the Knaffl house, the Carousel, Long's, the Pilot Light, the Tennessee Amphitheater, the Bottom and urban renewal, Giffin's pool, the McClung Collection, South College, Scarboro (Kattie Strickland), Halloween, Happy Valley, the Oak Ridge laboratory, Jackson Square, Grove Center.
- Each draft was then audited line by line against its sources and unsupported phrases were removed.
- Checked source links. Of about 1,700 tested so far, two were dead (both removed). Other failures are sites that block automated checks or hosts closed to this sandbox, so they are unproven, not broken.
- Still running: images, map coordinates, one regional batch.

### 04:31-04:45 ET

- Lore map restyled to match the story map: markers coloured by kind, open rings for places that are gone, no scroll-wheel trap.
- 54 more stories rewritten by hand from their sources and checked against them line by line. These were the ones that read most like a string of "according to" sentences. Several are shorter than before; facts cut are repeated qualifications, building measurements and lists.
- Corrections found on the way: the 1916 river freeze was reported *at* three miles below town, not for three miles; the Bearden church's "one day" is now given as the framework only.

### 04:45-05:05 ET: a mistake, withdrawn and redone

- **What went wrong.** To put back detail that the rewrites had cut, I wrote additions to 52 stories without their sources open, and committed them (390bba6f) with a message that called them "documented". That was wrong. The text was on this branch only and was never live.
- **What was done about it.** All of it was withdrawn (6445b1d0). Each passage was then compared with the original article, and the doubtful claims with the cited pages, fetched again. Supported passages were restored, moved to where they belong in the story, and read through in place. About 45 sentences or clauses that could not be supported were cut.
- **Errors caught by the check:** the old sailor's naval career in the Grimaldi story had been given to his father; the snail darter count of 100,000 is the university's present figure, not a 2001 one; "Alma Mater" copyright year.
- Eleven other stories (Buffat homestead, Chesterfield, Fire Station No. 5, Happy Valley, J.B. Jones house, Keener house, Brannon house, Grove Center, Jackson Square, Pilot Light, Richard Currey) were expanded from their original text on the same basis.

### 05:05-05:15 ET

- Twelve more shortened stories given back detail, written with the original text open.
- Curly quotation marks in all visible text (`typography.py`); every page checked for stray or unbalanced marks.
- Section introductions rewritten in plainer words.
- Image pass finished: 73 stories gained a picture. All 73 looked at. Media log rebuilt with every added record.
- Forms (mock), accessibility (27 pages, light, dark and phone) and browser checks rerun: clean.

### 05:15-05:46 ET

- About 75 more stories rewritten by hand, each with its sources open, then checked against them and corrected before commit. They were chosen because they still read like reports, broadest interest first: Kid Curry, Franklin, the Butcher banks, K-25, Campbell's Station, Greeneville, Hank Williams' last night, Smokey, Kings Mountain, Blount College, Harriman, Morristown, Christmas 1914/1920/1924, the Fourth of July, the Black Cultural Center, McClung Museum, Circle Park, George Masa, the 1921 jail riot, the Queen Theatre, the Arbeelys, the 1918 flu, the YMCA spy, Mountain Dew, Flatt and Scruggs and others. The commit list names all of them.
- Kid Curry: four Library of Congress newspaper pages added; the fate of the two wounded policemen is now settled in the story.
- About 35 stories had research notes left in the reader's text ("KnoxLore has not resolved..."). Reworded as plain sentences; the uncertainty itself was kept.
- 28 summaries over 160 characters tightened; share cards redrawn (517; stories with a photograph use the photograph).
- Left alone on purpose: the recent unsolved cases (Brown, Sanderson, Fox) and the missing-persons story.

## 05:46-06:20 ET
- Rewrote the first breweries, South Haven, the Chapman Highway Holiday Inn, Mardi Gras, Western Plaza, the WNOX auditorium, Karl Z. Morgan and the Alumni Memorial Building.
- Checked about 1,500 quotations by script. Corrected the King story, which quoted a paraphrase as his words. Untraced ones are in `DEFERRED_TASKS.md`.
- Final checks: link crawl of 868 pages and 91,386 internal links, none broken; axe clean in three layouts; forms tested against mock and failing servers; Lighthouse rerun. Figures are in `MORNING_REPORT.md`.

