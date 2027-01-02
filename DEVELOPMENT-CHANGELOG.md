# KnoxLore development changelog

Newest entries first. Written so any assistant (Claude, ChatGPT) or developer can resume. Read CLAUDE-HANDOFF.md for the standing priorities. Never claim a test that was not run.

## 2027-01-02 (part 51): county timelines for all 33 East Tennessee counties (published January 2)

- New `counties.py`, run by `build.py` after `regions.py`, builds `/timelines/` and one page per county at `/timelines/<name>-county/` (33 pages, 1,187 dated lines; Knox has 567, Hancock and Meigs 3 each). Matt asked on January 2 for work on the 2.0 goals and for it to go live.
- A story is filed under one county, scored from its map pin's place name, its title, summary and text (the words "X County" and a list of towns per county). Towns outside East Tennessee (Monteagle, Tracy City, Allardt, Fontana, Cataloochee and others) compete too, so those stories stay off. `COUNTY_OVERRIDES` in `counties.py` fixes the misfiled few by hand; set a slug to `None` to keep a region-wide story off every county. 211 stories fit no single county and are left off.
- Each line is the first sentence in the story that states the story's own filed year (the `year` column, whole years only), preferring one that names its subject and uses the year as a date. No date appears that the story does not give. Stories with a decade or no year are left off.
- Linked from the East Tennessee page (intro, and each county-named section), the Knoxville timeline, the Experiences menu and the footer. Pages are in the sitemap through `page()`.
- 35 new files, counting `counties.py` (8,885 to 8,920). Validators, SEO audit, inventory, form tests and the JS check passed. Not looked at in a browser.

## 2027-01-01: further sources for five short stories (branch `fill-content-jan1`, not published)

- neutrons-at-the-graphite-reactor (Neutron News history by ORNL's Jeremy Rumsey), hales-bar-dam (Marion County history site), cherokee-national-forest (NRCCC summary) and cove-lake-park (Living New Deal). campbells-station-battle (History of War) also got one. All five are now over 850 words.
- Second round: one labeled drawing (gay-street-fire-1826) and six real pictures (Flickr free licences and U.S. National Archives) now lead map-led stories.

## 2026-12-31 (part 50): 30 real pictures in place of maps (published December 31)

- 30 more stories lead with a real picture (1,319 of 1,515 now lead with something other than a map or page). All are Wikimedia Commons files, public domain or CC BY / CC BY-SA, with the license read from each file's page.
- When an old lead is a shared USGS sheet, its `-map` entry must use the story's own local file name, not the sheet's, or the validator reports duplicates. When the old lead was borrowed (`reuse_of`), drop it instead of moving it.
- Left out: a California bear photo for the bear rescue story, and pictures only loosely tied to their story.

## 2026-12-31 (part 49): 27 labeled drawings

- December 31, later: 15 more labeled illustrations (42 in all).

- 27 history and legend stories lead with a new drawing in the style of their period, captioned as not a historical picture. The maps they replace stay on the page.
- Editorial standards page now says the site does this.
- Second pass: removed a pistol from the marshal drawing, blanked invented shop signs, brightened one dark scene, held back four drawings.
- Published with part 48, with Matt's OK.

## 2026-12-30 (part 48): 313 real photos and one map pin (published December 31)

- 313 stories that led with a map or printed page now lead with a real photo (948 to 1,261 of 1,515).
- Final batch: Commons category and file-name lookups (`generator=categorymembers` / `allimages`), which work when Commons search is busy, plus more Library of Congress and article pictures. Where a story's picture was shared by another story (`reuse_of`), the old entry moved to `<slug>-map` and the borrower was repointed to it.
- Openverse answered 429 to the first request and was left alone.
- A later batch of 58: lead images of the subject's own Wikipedia article (very good for people), plus Library of Congress (`loc.gov/pictures/search/?q=...&fo=json`, answered normally).
- Don't put a caption that starts with a double quote in the photo TSV; the validator reads it as CSV quoting.
- The last 90 were found by National Register reference number (from each story's sources, looked up in Wikidata P649 and Commons `insource:` search). Much better than name search: try it first next time. Old maps moved to `<slug>-map` gallery entries, so none were lost. Sources are all Wikimedia Commons (mostly Brian Stansberry); licenses are CC BY, CC BY-SA or public domain.
- Deery Inn pinned (554 of 687) from the National Park Service NRHP map service, which answers again. The other 133 unpinned places all have a reason in `docs/overnight/PIN_SKIPS.md`.
- Validators and SEO audit passed. Form tests and the JS check did not run (no Node on the Mac); no script or form changed. One story page was looked at in a browser.
- On the Mac: `build.py` needs Python 3.12 (system 3.9 fails). `sips` cannot write WebP; photos were encoded in a browser canvas, thumbnails too.

## 2026-12-29 (part 47): real photos for the Mountain City story and five Pikeville stories

- butler-house-mountain-city, pikeville-south-main-street, bledsoe-county-jail-pikeville, dr-james-ross-house-pikeville, pikeville-chapel-ame-zion-church and lincoln-school-pikeville now lead with a real photo (Brian Stansberry, Wikimedia Commons, CC BY 3.0); each old map stays lower on the page. Non-map leads: 942 to 948 of 1,515. 8,123 files.
- Validators, SEO audit, inventory, form tests and the JS check passed.
- Next leads: john-bridgman-house-pikeville and bledsoe-county-courthouse still lead with a map. No file named for either was seen in Commons' Pikeville, Tennessee category (the last few files were not read).

## 2026-12-28 (part 46): 38 more real photos; parts 44 to 46 published

- 38 more stories lead with a real photo, portrait or engraving in place of a map or page (904 to 942 of 1,515). Sources: TVA, Corps of Engineers and other government photos, open-license Flickr, the National Park Service, books published before 1931, and pictures already in the archive.
- Published parts 44 (map pins), 45 and 46 with Matt's OK.
- Validators, form tests and sample story pages in Chromium were checked. Real phones, Safari and Firefox were not.

## 2026-12-28 (part 45): real photos for map-led stories (published Dec 28 with part 46)

- 17 stories lead with a real photo, postcard or portrait in place of a map (887 to 904 of 1,515). Sources: Boston Public Library postcards marked "No known restrictions" (Digital Commonwealth), public-domain National Park Service images, and two pictures already in the archive.
- Leads not used yet are in `docs/photo-sourcing-handoff.md`.
- Validators, form tests and two sample story pages in Chromium were checked. Real phones, Safari and Firefox were not.

## 2026-12-28 (part 44): map pins for place stories (published Dec 28 with part 46)

- 196 pins added: 354 to 550 of 687 place stories (657 pins on the map in all).
- 137 stay off, each with a reason in `docs/overnight/PIN_SKIPS.md`.
- Every new pin passed a Census county check. Positions come from nomination forms, the Census geocoder, USGS place names and other pages; many are approximate, and many "open" statuses rest on old nominations.
- Project validators passed and the map loaded in Chromium. Pins were not each checked by eye, and real phones, Safari and Firefox were not tested.

## 2026-12-28 (part 42): goal reached, 31 new stories and 28 finished (published Dec 27 with Matt's OK)
31 new stories with USGS map pictures; 28 older stories got a map in place of a drawing or no picture. 1,515 stories, 1,510 finished, 8,086 files. validate_phase1, validate_v11, seo_audit, inventory, test_submit, node --check all passed; 4 pages and a sheet of the 31 older stories' maps looked at.
Not finished (left short on purpose, sources do not support 850 words): sanderson-case, brown-case, fox-case, earl-terrell, quarry-case.
Still worth reviewing (published as is): the maps for the older stories are area maps with coordinates estimated, not looked up, and several share the same downtown Knoxville crop. Fact checks were spot checks; some sources were blocked or paywalled (Peter Range family details, Bluff Furnace photo descriptions, Shaver and Grayson pages unchecked). yancey-brownlow-1860 rests on one partisan book. ephraim-dodd and medals-missionary-ridge rest mainly on one article each.

## 2026-12-28 (part 41): 133 new stories (published Dec 27 with Matt's OK)
133 new stories with USGS map pictures; 1,484 stories, 1,451 finished, 7,872 files. validate_phase1, validate_v11, seo_audit, inventory, test_submit, node --check all passed; 4 pages looked at. Fact checks were spot checks, not line by line; some sources were blocked (403/406/bot check) or partly paywalled, so claims resting only on them are unchecked. Two checkers reported reading locally saved copies of pages that now refuse requests (Tipton-Haynes, Magnavox, appalachianhistory); recheck those live before relying on them.
Still worth reviewing (published as is):
- Thin or non-independent sources: nora-chambers (all Lee University), coker-creek-gold (two informal pages), old-roane-county-courthouse (one independent source), leonora-whitaker-christy-del-rio, clinton-pearl-rush, byrd-creek-dam, waldo-cohn, emma-bell-miles, shuttle-crafters, moonpie, brock-candy, holston-ordnance.
- Sensitive: nickajack-cave (Johnny Cash suicidal intent; unnamed 1992 diver), phil-douglas (1922 arrest), mountain-city-fiddlers (Klan co-sponsorship, from a 2025 interview), mary-walker (names an interviewed person).
- Possible overlaps: hales-bar-dam-leaks with hales-bar-dam; several stories share a paragraph with an older one (rugby, cumberland-gap, oak-ridge-85, Big Nine).
- Many map points are estimates.

## 2026-12-28 (part 40): 31 new stories (published Dec 27 with Matt's OK)

Written on `claude/lucid-dijkstra-603z3l` in a timed 15-minute run given wholly to new stories.

- 31 new stories (now 1,351), each 850 words or more with two or more cited sources and a federal topographic map crop, mostly Chattanooga and Hamilton County from National Register nominations. Several map points are estimates; the maps show the area.
- Every new story was spot-checked by a second reader against its nomination only (not the web sources); 2 small errors fixed (turnbull-ice-cream-cones-chattanooga, bachman-school-walden). This was not a line-by-line check.
- Narrow second sources (one point or a free opening only): first-congregational-lindsay-street, stone-fort-land-company-district, chattanooga-model-electric-home, oak-grove-school-chattanooga, bohannon-post-livingston, highland-park-methodist-south. Several others are Chattanoogan.com items, some reprinting state announcements.
- To check: whether "A newspaper reported in February 1960" in first-congregational-lindsay-street is supported; the St. Elmo road is "Johnson Turnpike" there and "St. Elmo Turnpike" in the incline story.

## 2026-12-28 (part 39): 49 new stories, 23 earlier and 15 new stories fact checked (published Dec 27 with Matt's OK)

Written on `claude/lucid-dijkstra-603z3l` in a timed 15-minute run.

- 49 new stories (now 1,320), each 850 words or more with two or more opened sources and a federal topographic map crop, mostly from National Register nominations: Chattanooga, Marion, Bledsoe, Sequatchie, Johnson, Sullivan, Overton, Pickett and Fentress counties and others. Maps show the area, not the building.
- Line-by-line fact check by separate readers: 23 stories from part 38 and earlier (4 small errors in 4 stories, plus calderwood-alcoa-village, now 916 feet, 24 gates and a tunnel of about 2,150 feet, which closes that open doubt) and 15 of the new ones (1 error, hill-road-trail-of-tears). The other 34 new stories were read once by one more reader only.
- Second sources added: cocke-county-memorial-building, card-auto-company-cleveland, ymca-spy (also lengthened; its new sources do not name Othmer). Maps added to rural-mount, arcadia-fain-plantation, smallpox-camp-east-knoxville and eight more live stories.
- Not independent or narrow second sources: dr-vaught-office-shouns, maymead-farm, alfred-johnson-farm, james-beaty-store-grimsley, dunlap-community-building-nya, aj-wright-farm-shady-valley, signal-knitting-mills, chattanooga-national-cemetery, ketners-mill-sequatchie-river, marion-post-62-south-pittsburg, first-baptist-church-knoxville, signal-mountain-grammar-school, shavin-house-frank-lloyd-wright.
- To check: the Fairmount hotel fire (1901 in the nomination, 1900 in search results not opened); the mason's name Denton Skile in the Shavin story; the Hales Bar leak figure (2,000 cubic feet per second in the Nickajack nomination, up to 1,700 in hales-bar-dam); whether Allardt Presbyterian was later delisted. henry-hoss-house and ae-perkins-house-jacksboro each cite a TNGenWeb page that refused the checker.
- Dropped as too thin or already covered: Bellview School, Forbus, Fentress jail, Kettlefoot tower, Morrison Farm, Whitwell church, Dunlap clubhouse and courthouse, Standing Stone, Richland, Preston Farm, Central United Methodist.
- Still open, unchanged: morgan-county-courthouse, swans-bakery, chilhowee, holbrook college name, Maynardville bank closing, kings-alley.

## 2026-12-28 (part 38): 37 new stories, 36 live stories finished further, 23 facts checked (published Dec 27 with Matt's OK)

Written on `claude/lucid-dijkstra-603z3l` in a timed 15-minute run.

- 37 new stories (now 1,271), each 850 words or more with two or more opened sources, mostly from National Register nominations. 35 have a federal topographic map crop; arcadia-fain-plantation and rural-mount still need a picture. Maps show the area, not the building.
- 36 live stories got a second opened source or more detail from the sources they had, and 19 live stories got an area map. Many second sources give background, not facts about the subject itself.
- About 28 open doubts looked at. Corrected: blue-springs-lutheran-church, wbir-tower, washington-college-two-centuries, swift-memorial-college, george-washington-school-kingsport, watts-bar-dam, pryor-brown-garage, pattie-boyd, johnson-city-tree-streets, johnsons-mill-barren-creek-flood (August 2, not 8, by a report dated August 4), toreador-ely-bull-ride, johnson-city-warehouse-district, paper-box, elihu-embree-emancipator (Bishop Elijah Embree Hoss).
- Still open, unchanged: morgan-county-courthouse, swans-bakery, chilhowee, holbrook college name, Maynardville bank closing, kings-alley. The Calderwood nomination gives the dam as 916 feet and 24 gates; calderwood-alcoa-village says 708 and 22.
- ymca-spy: a draft second source (Listverse) disagreed with the story's dates, so it was not used.
- Weak or not independent second sources: allen-birdwell-farm-greene-county, booker-farm-union-county, alexander-doak-hall-farm, keener-johnson-farm, broyles-darwin-house, greenberry-wilson-home-place, phillips-house-morristown, ae-perkins-house-jacksboro, aquone-judge-samuel-cole-williams, craig-marble-quarry-friendsville, center-abernathy-store-copperhill, blue-circle-hamburgers, body-in-the-box-1904, knoxville-christmas-1904, idonia-nelson-diary-1898.
- The watkins-witt-house-arrowhill map point came from a hard-to-read coordinate.
- Dropped as too thin: Neas Farm, Kitzmiller, Stone-Penn, Hill-Hance, Samuel George, Fowler Mill, Wiggins, Montrose Court, Kesterson-Watkins.
- Each draft was read once by one more reader. No independent line-by-line fact check.

## 2026-12-28 (part 37): 33 new stories (published Dec 27 with Matt's OK)

Written on `claude/lucid-dijkstra-603z3l` in a timed ten-minute run.

- 33 new stories (now 1,234), each 850 words or more, on historic places around East Tennessee, mostly from National Register nominations. Each has a federal topographic map crop as its picture. Maps show the area, not the building. All but henderson-chapel-rutledge list two or more opened sources.
- Dropped as too thin: Meigs County Bank, Samuel A. Patton Building, Broad Street United Methodist (Cleveland), Cumberland Presbyterian Church of Loudon, Black Creek Fire Lookout Tower. Skipped as already covered: Ocoee No. 3, South Holston, Oliver Springs bank, Etowah.
- Each writer checked its own text against its sources and one more reader read every story once. No independent line-by-line fact check.
- Second sources that are not independent: peoples-bank-of-friendsville, happy-valley-school-blount-county, buzzards-roost-ducktown and ducktown-town-plan (companion National Register studies), brooks-general-store-rugby (same author), broylesville, first-united-presbyterian-athens, salem-church-washington-college, and the Encyclopedia of Scott County pages. Narrow ones, covering one or two details: shelby-street-post-office-bristol, first-presbyterian-cleveland, rockwood-post-office-deer, polk-county-courthouse-benton, friends-church-maryville, ocoee-street-historic-district-cleveland. Blogs: blue-springs-lutheran-church, washington-ferry-hastings-locke.
- To check: the Benton contractor (OCR "Forcum-Oames", written Forcum-James); the November 1985 listing date for the Shelby Street post office (search result only); the sculptor's name Fabia Cotte at St. Luke's; the house counts in buzzards-roost-ducktown (our tally); when Maynardville State Bank finally closed; whether the Johnson City warehouse district was later reduced.
- To check against older stories, nothing changed: washington-college-two-centuries says Nettie McCormick paid for Salem Church, the nomination says $3,500 of $10,073.76; swift-memorial-college has William Franklin as pastor until 1914, the St. Marks nomination says he retired in 1926; the casualty count for the Battle of Blue Springs differs from the live battle story.

## 2026-12-27 (part 36): ten-minute push on finished stories (published Dec 27 with Matt's OK)

Written on `claude/lucid-dijkstra-603z3l`. No new stories. Aim: move the finished count.

- 76 short live stories brought past 850 words from opened sources. A good part of the added text is background (the person, street, custom or event around the story), not new facts about the subject itself.
- 68 stories got a real picture: 62 are crops of federal topographic maps placed from each National Register form's own coordinates or from the town, and 6 reuse a picture already on the site. The map sheets' years were not read, so captions say "20th-century". Maps show the area, not the building. Private homes, farms and graves were left without a map.
- Second sources added where an opened page backs a fact in the story. Seven found links were judged too weak and not counted, with three more from batch two: christmas-1915, knoxville-christmas-1904, christmas-1921, usual-horrors-christmas-1899, thomas-addition-sevierville, washington-college-two-centuries, rhea-mims-hotel, central-methodist-third-avenue, idonia-nelson-diary-1898, gay-street-three-in-the-morning-1901.
- Every addition was read once as a diff. No independent line-by-line fact check.
- To check (sources disagree with existing text, nothing changed): johnson-city-tillinghast-golf (first nine 1919 or 1921; later holes 1940s or 1942), abston-garage-oliver-springs (1915 or 1922), johnson-city-tree-streets (whether Robert Young's cabin still stands at Winged Deer Park), pryor-brown-garage (stable fire 1913 or 1916), paper-box (when Park Avenue got its name), pattie-boyd (Bert Vincent's column began in 1933), chilhowee (fair closed 1918 or 1919), watts-bar-dam (lock and bridge dates), headless-sevier-statue (1889 or 1897), holbrook-college-ghost-1902 (college name in 1902), kings-alley (renewal dates), toreador-ely-bull-ride (when Jenkins became nationally known), morgan-county-courthouse-wartburg (1904 or 1905).

## 2026-12-27 (part 35): 24 new stories, 28 live stories finished (published Dec 27 with Matt's OK)

Written on `claude/lucid-dijkstra-603z3l` in a timed 15-minute run that Matt ended early.

- 24 new stories (now 1,201), each 850 words or more, on historic places around East Tennessee. 22 have two or more opened sources; card-auto-company-cleveland and cocke-county-memorial-building have one. Three have a picture (two federal maps and a photo already on the site). No map pins yet.
- 28 live stories finished. 20 were brought past 850 words with sourced additions, 6 got a second source (will-lenoir, tlanuwa-hawk-cliff-citico, hattie-love, john-eck-letters-fort-summit-1864, alfred-anderson, knoxville-mardi-gras), and craigmiles-hall-and-house-cleveland and embree-house-limestone-station got a picture.
- Four part 34 stories got a picture and are finished: sixteen-tunnel-morgan-county, bethel-methodist-church-morristown, trinity-methodist-athens, jellico-commercial-historic-district.
- 987 stories now count as finished (qa/finish_line.py).
- Each writer checked its own text against its sources and one more reader read the new stories and every live addition. There was no independent line-by-line fact check.
- Weak or narrow second sources: rocky-springs-presbyterian-church (cabin-rental blog), tlanuwa-hawk-cliff-citico (a 1916 reprint of Mooney), kay-ice-cream (food blog), ocoee-no-1-parksville-dam (TVA's page), tilson-farm-flag-pond, will-lenoir, hattie-love, john-eck-letters-fort-summit-1864 and alfred-anderson (background only).
- To check in older text, not changed: christenberry-house says about 1913, a city report says 1920s; swans-bakery credits WBIR, e-WV credits WDIB; wbir-tower gives November 1 for the North Dakota tower, a search summary said August 1963; cherokee-national-forest and the first CCC camp.
- To check in new text: the 3,000 Fords in card-auto-company-cleveland, where the story says the nomination's figure is probably a running total.
- Checks run: build, both validators, SEO audit, inventory, form tests, and a load of six pages at phone or tablet width.

## 2026-12-27 (part 34): 28 new stories, 7 live stories finished (published Dec 27)

Written on `claude/lucid-dijkstra-603z3l` in a timed 15-minute run.

- 28 new stories (now 1,177), each 850 words or more, on historic places in the counties around Knoxville. 24 have two or more opened sources; dr-fred-stone-hospital, abston-garage-oliver-springs, piney-flats and molyneux-chevrolet-rockwood-fire-hall have one. 7 have a picture (five federal maps, two photos already on the site). None has a map pin yet.
- Pictures finished 7 live stories: knoxville-waterworks-fight, buckets-to-paid-firemen, cumberland-gap-town-english-boom, oneida-and-western-bridge, smokies-panther-question, boone-dam-sinkhole and watauga-dam-stopped-by-war. The Cumberland Gap and Oneida stories also got a new paragraph and a second source. The panther is a Florida one and its caption says it was not photographed in the Smokies.
- 952 stories now count as finished (qa/finish_line.py).
- Each writer checked its own text against its sources and one more reader read the stories. There was no independent line-by-line fact check. The English Mountain newspaper quotes were checked against the page image.
- Second sources that are not independent: TVA's own lake pages (south-holston-dam, melton-hill-dam, fort-patrick-henry-dam, ocoee-no-3-dam) and the statewide study by the same authors (english-mountain-fire-tower). Narrow ones, covering one detail only: maden-hall-farm, nance-building-rutledge, bethel-methodist-church-morristown, trinity-methodist-athens.
- To check: whether Kingsport schools finished integrating in 1965 (nomination, attributed) or 1966 (search results only); whether Fort Patrick Henry's $951 an acre covers every tract; the Abston and Tanner listing dates, taken from search results.
- Checks run: build, both validators, SEO audit, inventory, form tests, and a load of six pages at phone or tablet width.

## 2026-12-27 (part 33): 20 new stories, 10 live stories improved (published Dec 27)

Written on `claude/lucid-dijkstra-603z3l` in a timed 10-minute run.

- 20 new stories (now 1,149), each 850 words or more, mostly Knox County National Register places. 16 have two or more opened sources; general-building, hotpoint-living-conditioned-home, maxwell-kirby-house-springs and new-salem-methodist-church-stock-creek do not. None has a picture or a map pin yet.
- Second sources added to ar-brown-house-erwin, pikeville-south-main-street, scenic-drive-blows-ferry, wartburg-presbyterian-church, boone-dam-sinkhole, johnson-city-clinchfield-depot and watauga-dam-stopped-by-war. The last three still need a picture.
- Public domain pictures added to john-oliver-cabin (National Park Service) and smokies-river-otters-return (U.S. Fish and Wildlife Service; not taken in the Smokies, and the caption says so).
- hales-bar-dam brought past 850 words from a source it already used.
- Each writer checked its own text against its sources, and one more reader read every story through. There was no independent line-by-line fact check.
- To check: a Visit Knoxville page (403, not opened) reportedly mentions a 1919 fire at Asbury Methodist that the nomination does not. The new Bethel Cemetery story leaves out the acreage because mabry-house says four and the nomination says 2.4.
- Dropped as too thin or already covered: Airplane Service Station, Park City Junior High School, Statesview, Christenberry Club Room.

## 2026-12-27 (part 32): toward 1,500 fleshed-out stories (published Dec 27)

- 42 new stories (now 1,129), each 850 words or more. No pictures yet. Many rest on a single National Register nomination form.
- 80 existing stories brought to 850 words or more with sourced additions. 1,020 stories now meet that length.
- A second helper checked the new text, not exhaustively and often against the writer's saved copy of the source.
- Checks run: build, both validators, SEO audit, inventory, form tests, phone-width load of the new pages.

## 2026-12-27 (part 31): decisions, four county photos, Lost Sea pin (published Dec 26)

- Four county stories now lead with a photo already used on the site instead of an old map (Huntsville, Wartburg, Allardt, Erwin). Four unused map files removed.
- Lost Sea pinned (346 of 423). Map note now says wild caves are left out.
- Aerial photo credits name the USDA business center.
- Live change outside the repo: a Cloudflare redirect rule sends www.knoxlore.com to knoxlore.com.
- Checks run: build, both validators, SEO audit, inventory, form tests, and a phone-width load of eight changed stories and the map.

## 2026-12-27 (part 30): recorded source disagreements now shown to readers (published Dec 26)

- Re-read the recorded disagreements in `docs/overnight/EDITORIAL_NOTES.md` story by story. Where a story, summary or This Day line stated one side flatly, it now says accounts differ or names the other figure.
- Wording comes from the project notes; no sources were reopened. Most new edits had a second check.
- Two have no recorded other side (Watauga negotiator, Sanford arboretum date), so those stories only say sources differ.
- Checks run: build, both validators, SEO audit, inventory, form tests. No browser test this round.

## 2026-12-27 (part 29): closing listed jobs (published Dec 26)

- One new story, the John Oliver cabin (now 1,087). It has no picture or map pin. Cades Cove corrected: John W. Oliver was a great-grandson.
- Unsourced or dead-linked claims re-sourced, reworded or removed in ten stories; court claims in six verified or removed.
- This Day: three entries with no openable source removed (June 12, August 15, October 17). Every day still has an entry.
- Open facts gone through; details and what is still open are under "December 27" in `docs/overnight/DEFERRED_TASKS.md`. Sources for dropped subjects: `docs/overnight/SOURCES_FOR_DROPPED_SUBJECTS.md`.
- A second helper checked the story, court, calendar and most link changes. The last three link fixes (vendome, blue-circle, gallows) had no second check.
- Checks run: build, both validators, SEO audit, inventory, form tests. No browser test this round.

## 2026-12-27 (part 28): pictures for 10 of the new stories (merged to main)

- 7 new image files: hellbender (USFWS), the X-10 reactor building in 1950 and Liane Russell (both from NPS pages), and scans from books for Kiffin Rockwell, Old Tassel (Timberlake's map), WUOT (Ayres Hall arch, 1922) and Swift Memorial College (1910). 3 reuse pictures already on the site: Rose Glen, the Kingsport Press strike and the Citico hawks.
- The printed captions under the Rockwell, Ayres Hall and Swift College pictures were checked on the page scans.
- Rights question for Matt: the Liane Russell photo is credited only to "U.S. Department of Energy" on the NPS page. If an Oak Ridge contractor made it, it may not be public domain. Matt was told this on December 27 and asked for all ten pictures to go live.
- 18 of the 28 new stories still have no picture. Wikimedia Commons answered 429 on the first request, so it was not searched; try it another day. y12.doe.gov answered 403 and loc.gov 503.

## 2026-12-26 (part 27): 28 new stories and two phone layout fixes (merged to main with parts 25 and 26)

- 28 new stories (1058 to 1086), each written from opened sources and checked by a second agent. 28 of them have no picture yet; 2 have a map pin.
- This Day: February 4, February 29, August 16 and October 22 now have an entry. The February 29 and August 16 lines are worded to match what their sources support.
- Phones: long story lists show as compact rows. The map page lists 30 places until you search, filter or press "Show all".
- Matt asked on December 26 for all of this to go live. Ask again before the next merge.
- Weaker points to revisit: some new stories rest mainly on one source (the 1826 Gay Street fire, the paid fire department, Tlanuwa, Rose Glen).
- A writing agent reached PubMed material through Europe PMC after PubMed showed a bot check. The second check removed those sources and the claims that rested on them.

## 2026-12-26 (part 26): pins and story length (merged to main December 26)

- Map: 17 more story pins (328 to 345 of 417 place stories). 72 stay off: 28 with no single spot, 21 private homes, 16 with no sound source, 5 graves, 2 caves.
- Length: stories at 850 words or more went from 679 to 870 of 1,058. Each batch was checked by a second agent, which cut padding and unsupported lines.
- 188 are still under 850, listed with reasons in `docs/overnight/SHORT_STORIES.md`.
- Corrections found on the way include: the UT president's office has left Andy Holt Tower; Sanders, not Saunders (Lenoir Cotton Mill); Chapel on the Hill is three bays wide, not long; Bob Eberly was Jimmy Dorsey's singer; Greenlee's Bike Shop has closed; the Clifftop Park title no longer asserts a disputed year.
- Open facts: `docs/overnight/DEFERRED_TASKS.md`, "December 26, fourth round".

## 2026-12-26 (part 25): filling the gaps (merged to main December 26)

- Map: 95 story pins added (233 to 328 of 417 place stories).
- This Day: 40 empty dates filled from events the stories already state. Still empty: February 4, February 29, August 16, October 22.
- Sources: 28 more stories have two or more (991 to 1,019). Four dead links replaced.
- Length: 23 of the shortest stories lengthened.
- Pictures: drawings replaced on wampus, murderers-hollow-kingston-road, proffitts and potters-field-coffins-1903. 17 drawings remain.
- Corrections: Scott County jail held prisoners until 2008, not 1963; Lea Springs left the National Register in 2023; Duke Ellington very likely did not play Gordon's Town House; other smaller ones from the second-pass checks.
- Updated: bearden-christian-church (the chapel stays) and st-marys-hospital (construction has begun).
- Open facts and decisions: `docs/overnight/DEFERRED_TASKS.md`, "December 26, third round".

Added text and pins were checked by a second pass, except the two "Updated" items and the pictures, which were checked once. Not checked: Safari, Firefox, real phones, screen readers. `tools/share_cards.py` was not run.

## 2026-12-26 (part 24): both December 26 lines of work brought together

Parts 20-21 (fixes to existing stories, pull request 2) and parts 22-23 (23 new stories) were written side by side and were brought together on `claude/lucid-noether-11ihor`. Published to `main` on December 26 because Matt asked.

- 1,058 stories; 21 still use a drawing.
- Both lines had replaced the same four drawings. Kept: the 1953 maps for dante-saucer-1957 and cavetts and the 2021 aerial for longs-drugstore (parts 20-21), and the sharper 2012 aerial for christenberry-house (part 23).
- Repo tidy: removed picture files no page used, the v6-v10 CSV exports and working files that no script reads, `export_v10.py`, `validate_v10.py` and three finished holding files. Finished reports moved to `docs/history/`. README rewritten; the old one is in `docs/history/RELEASE-NOTES.md`.
- Not brought in: an unmerged December 23 commit on `claude/project-thread-h78xpn` with other versions of five stories (walland-bridge, rockford-railroad-bridge, walker-mill-hydroelectric-station, luther-brannon-house, john-noble-wilford). `main` has its own later versions of all five; merging would have replaced them.

Checked after combining: build, export, validate_phase1, validate_v11, seo_audit, inventory, test_submit and node --check.

## 2026-12-26 (part 23): 14 more stories, 4 pictures, one altered photo removed

Written on `claude/lucid-noether-11ihor`; combined with parts 20 and 21 in part 24.

- 14 new stories: old-scott-county-jail, ar-brown-house-erwin, youngs-historic-district-allardt, wartburg-presbyterian-church, butler-house-mountain-city, pikeville-south-main-street, dunlap-coke-ovens, ocoee-no-2-flume, hales-bar-dam, blythe-ferry, meigs-county-courthouse, kingston-pike-road, minvilla-fifth-avenue-motel, six-girls-childrens-mission-1890. Each was checked against its sources by a second pass and has a picture (thirteen use old maps), a reading guide and search aliases. Total is now 1,058. Six This Day entries and links to Blythe Ferry were added.
- Better pictures for market-square-mall, armistice-day-knoxville, george-reneau-blind-street-musician and daniel-boone-bar-tree.
- Removed the tellico-dam-construction photo, which looked colorized and machine-altered, and the Tellico Then & Now slider that used it. No clean construction photo was found.
- A contact-sheet pass over the other pictures found no other one that looked altered. Subtle upscaling would not show at that size.
- Open facts and decisions: `docs/overnight/DEFERRED_TASKS.md`, "December 26, second round".

Checked: build, validate_phase1, validate_v11, seo_audit, inventory, test_submit and node --check. A few new and changed pages were looked at in Chromium. Not checked: Safari, Firefox, real phones, screen readers, and whether outside links open.

## 2026-12-26 (part 22): 9 new stories, half the remaining drawings replaced

Written on `claude/lucid-noether-11ihor`; combined with parts 20 and 21 in part 24.

- 9 new stories: alum-cave, battle-of-blue-springs-1863, buffalo-bill-knoxville-shows, harrisburg-covered-bridge, netherland-inn-boatyard, rocky-mount-tree-rings, speedwell-academy, niota-depot, lea-springs-grainger. Each has a picture, a reading guide and search aliases. Total is now 1,044. The last three each rest mainly on one National Register nomination.
- 21 drawings replaced; 21 remain. 11 weaker pictures swapped for better ones.
- blount.txt corrected: the Cobb House now shown at Rocky Mount was built after Blount governed, according to tree-ring dating.
- Open facts and decisions: `docs/overnight/DEFERRED_TASKS.md`, "December 26". Photo leads: `docs/photo-sourcing-handoff.md`, "December 26".

Checked: build, validate_phase1, validate_v11, seo_audit, inventory, test_submit (15 passed) and node --check. A selection of new and changed pages was looked at in Chromium at desktop or phone width. Not checked: Safari, Firefox, real phones, screen readers, and whether outside links open.

## 2026-12-26 (part 21): second round on existing stories

Same branch and pull request. No new stories. 59 story texts changed.

- Fact fixes include: the Remington perjury convictions in knoxville-fifteen-reeves-roost, Scott County census figures in black-history-upper-cumberland-plateau, who burned the southern bridges in 1861, ages in cumberland-gap and david-farragut-stoney-point, and several disagreements between stories.
- Catalog summaries brought into line with their stories (capital, silent-film-knoxville, first-breweries, pressmens-home, knollwood, albert-miller-lea and others), and three quiz questions corrected.
- Nine thin stories lengthened from sources.
- Some dead source links replaced or removed; more calendar days supported.
- A last pass checked court outcomes and more Cherokee and Civil War stories, including an altered quotation in nancy-ward-nanyehi and the verdicts in white-caps-sevier-county and knoxville-22.
- Picture rights for the two new aerials and two maps checked against official records: public domain.

## 2026-12-26 (part 20): accuracy pass on existing stories

On branch `claude/magical-hawking-v543l3`, not merged. No new stories.

- Stories that disagreed with each other: Market House demolition and fire, the Arnstein Building date, Theodore Camp's trial and the Bleak House date now agree or give both accounts (10 stories). The other disagreements on the December 23 list already gave both sides.
- Open facts: errors or unsupported statements fixed in berry-hall, walland-bridge, ali-akbar-artist, christmas-1916, quarry-case, mountain-home-soldiers-home, elizabethton-covered-bridge, hooper-bald-wild-boars, swaggerty-blockhouse, b-29-crash-clingmans-dome-1946, daniel-boone-bar-tree, john-mcpherson-hanging-1908, arbeely-family, knoxville-giants, snowball-riot, wnox, wnox-auditorium and others.
- This Day: 82 entries whose day was not in the story were checked. 67 confirmed, Karl Z. Morgan moved to September 27, a duplicate school dedication and an entry its story never mentions removed, 13 still unchecked. Confirmed days were written into many of those stories.
- All source links were requested once. 15 are gone (404 or 410); they are listed in `docs/overnight/DEFERRED_TASKS.md`. No live replacement was verified.

A second round followed:
- An independent re-read of the round's article edits (four fixes).
- Most of the unworked December 24 open list: fort-anderson-militia-hill, trolley-416, robinson-mill-loudon (new title), norman-thomas-1934, chesterfield-mascot (summary) and first-concrete-highway (title no longer says "Tennessee's first").
- The half-checked stories read line by line; small fixes in wrol-tv-1953, colonial-hotel, magnolia-avenue, neubert-springs and speedway.
- Four drawings replaced with federal aerial photographs and USGS maps (christenberry-house, longs-drugstore, dante-saucer-1957, cavetts). 38 stories still use a drawing. **For Matt:** the public-domain wording on the two aerials and two maps follows the project's usual line; it was not read on the source pages, and the Planetary Computer NAIP record lists its license field as "proprietary" (USDA Farm Service Agency).

A last pass re-read the second round (two wording fixes and a dated caption for the Long's aerial), settled the Knoxville Journal's last daily issue in sentinel-newsboys and downtown-dead-1978, and supported five more calendar days.

Three thin stories were then lengthened from two older books: siege-supply-boats-french-broad (Orlando Poe's account of the booms), first-methodist and mcclung-company (William Rule's 1900 history). The First Methodist calendar line (07-08) was reworded, since Rule describes services before that date.

Checked: build, export_v11, validate_phase1, validate_v11, seo_audit, inventory, test_submit (15 passed), node --check, and the changed story pages opened in Chromium at 390px and 1200px (no load or script errors, broken local images or sideways scrolling). The changes were checked by the agent that made them and spot-checked, not by a second full read. Not checked: tennesseeencyclopedia.net links (the site rate-limited the checker), Safari, Firefox, real phones, screen readers.

## 2026-12-25 (part 19): 14 new stories, more real pictures

Published straight to `main` in this session because Matt asked for it to go live.

- 14 new stories: white-caps-sevier-county, john-muir-cumberland-walk-1867, cloudland-hotel-roan-mountain, tweetsie-railroad-doe-river-gorge, hooper-bald-wild-boars, b-29-crash-clingmans-dome-1946, john-hunt-morgan-greeneville-1864, daniel-boone-bar-tree, vardy-community-school, elizabethton-covered-bridge, greasy-cove-horse-race, mountain-home-soldiers-home, little-chicago-johnson-city, swaggerty-blockhouse. Each has a picture, a map location, a reading guide, search aliases and links from other stories. Total is now 1,035.
- 15 drawings replaced: 5 with new federal aerial photographs (sanford-arboretum, citizens-cemetery, chandlers-deli, little-switzerland-modern-houses, webb-mountain-cloudburst-1938) and 10 with pictures already in the archive. 42 stories still use a drawing.
- 8 This Day entries added.
- Open facts: `docs/overnight/DEFERRED_TASKS.md`, "December 25". Photo leads: `docs/photo-sourcing-handoff.md`, "December 25".

Checked: validate_phase1, validate_v11, seo_audit, inventory, test_submit (15 passed) and node --check. Ten of the new pages were looked at in Chromium at desktop and phone width. Not checked: Safari, Firefox, real phones, screen readers, and whether older outside links still open.

## 2026-12-24 (part 18): checking and clean-up

- 50 overnight quotations compared with their sources: 47 match, 3 turned into plain statements because the page would not open.
- Facts checked in 61 stories, 29 corrected. 8 sources added.
- 23 drawings replaced, 13 with new image files and 10 with pictures already in the archive. 62 stories still use a drawing.
- Text scan of every story for typos: 2 fixes. Link scan of the built site: about 179,000 internal links and images, none broken.
- Open facts: `docs/overnight/DEFERRED_TASKS.md`, "Morning check". Photo leads: `docs/photo-sourcing-handoff.md`.

Checked: validate_phase1, validate_v11, seo_audit, test_submit and the inventory. Not checked: whether outside links still open.

## 2026-12-24 (part 17): short stories, real pictures, missing facts

- 50 short stories expanded from opened sources, 9,304 words added in all (sizes 474 to 1,051 words afterward). fox-case and brown-case were left as they are.
- 40 drawings replaced: 25 new image files and 15 reused from the archive with new captions. 85 stories still use a drawing.
- 56 map locations added (262 to 318). Second sources added for 10 one-source stories. Factual corrections in about 17 stories, among them blue-circle-hamburgers, john-hendrix, knoxville-greenways, christmas-1916, christmas-1924 and upper-cumberland-burial-traditions.
- Open facts by story: `docs/overnight/DEFERRED_TASKS.md`. Photo leads: `docs/photo-sourcing-handoff.md`.

Checked: validate_phase1, validate_v11, seo_audit, test_submit and the inventory run clean. The license of every new image file was read on its Commons page. Not checked: new quotations against full page text (sources were read through a summarizing tool), and leftover loc.gov license pages.

## 2026-12-24 (part 16): every story has a picture

Compared with `main`: 248 stories gain a first picture, 126 of them photos, maps or printed pages and 122 of them drawings marked "Illustration". No story is left without one. The last round added 43 photos and 8 drawings; 29 of the photos replaced drawings from the round before. Sources, unused leads and permission requests: `docs/photo-sourcing-handoff.md`.

Checked: validate_phase1, validate_v11, seo_audit and test_submit run clean. Every Wikimedia Commons photo from the earlier round was compared with its Commons record: licenses match, and one credit (attakullakulla-london-1730) now names the engraver, Isaac Basire. Three story pages were looked at in a browser on the preview build.

## 2026-12-24 (part 15)

The seven never-checked stories were checked. bud-ogle-place is fully checked. vestal, magnolia-avenue, speedway, wrol-tv-1953, sharps-ridge and womens-basketball-hof are partly checked. Two wording fixes (bud-ogle-place, womens-basketball-hof) and one added open source each. Merged to `main` and live.

Not verified: claims resting on Knoxville History Project pages (that site was not requested), magnolia-avenue's "first electric line in East Tennessee", and sharps-ridge's statement that Julius Ochs built a house there (Compass says only that he dreamed of building a mansion).

For Matt: womens-basketball-hof has a dead News Sentinel link, still listed. The new WVLT source supports only the 1999 opening, the Summitt and Cronan push and local government support. Keep the old link, or cut the claims that rest on it (Jackson plan, 1996, Ashe, DeBusk land, opening weekend, first class).

## 2026-12-24 (part 14)

71 more stories lengthened and checked, 19 with fact or wording fixes only. `/saved/` left out of the sitemap and marked noindex. Merged to `main` and live.

### Left to do
| Item | Count |
| --- | --- |
| Stories under 600 words | 12 |
| Stories at 600-749 words | 117 |
| Stories at 750-849 words | 260 |
| Stories with no picture | 248 |
| Never fact-checked: vestal, magnolia-avenue, speedway, wrol-tv-1953, sharps-ridge, womens-basketball-hof, bud-ogle-place | 7 |
| Partly checked, some details unverified (notes of this round) | about 19 |

### For Matt
- sinatra-softball: the May 1941 date came from a page fetched after a bot check.
- suttree-landing: an earlier round cites a city report from a mirror host while knoxvilletn.gov was refusing. Keep or remove.
- knoxville-christmas-parades: the 1928-1982 history can no longer be checked (the source now shows a bot check).
- knoxville-girl: the replacement link does not cover the WNOX, marker or John Mague statements. womens-basketball-hof still has a dead link.
- Market House demolition: stories say 1960, board-of-aldermen-1816 gives 1961 and says others give 1960.
- Cades Cove 1850 population (685 or 671) is still open.
- www.knoxlore.com still serves its own copy. Redirecting it needs a Cloudflare rule.
- Source rules: some agents batched or looped requests to one site, and one asked for a second address of the same History Project article.

## 2026-12-24 (part 13) — stories of 600 to 749 words, shortest first (Claude, cloud session)

- 225 stories expanded or rewritten by one agent, then checked against sources by a second before commit (plus small fixes to irish-town-st-patricks-day and national-cemetery). Checks covered added and changed text; older text in the same stories was mostly not re-verified. Source files were saved for the check, but live links were mostly not reopened.
- Word counts now: 140 at 850 to 1,100, 16 over, 56 at 750 to 849, 12 at 600 to 749, and 1 shorter than before (dodson-house-paris-1900, 610 to 543). Where short, sources ran out. Still to do: 188 stories at 600 to 749 and 12 under 600, sitewide.
- Facts corrected include: Earl Henry (316 Indianapolis survivors, not 216); John Sevier's appointment (Madison, not Monroe); mabry-apparition (Mabry and O'Conner did not shoot each other: O'Conner shot the elder Mabry, whose son and O'Conner then killed each other); Lewis Buckner's Sevier County percentage, an Oak Ridge "1,500 people" figure and a West Knoxville assessed value removed as unsupported.
- The 1776 Henry Stuart letter may be a Watauga forgery; henry-stuart-letter-1776 and battle-of-island-flats-1776 now say so.

**Owner review**
- nina-simone-ut-1964: the eyewitness accounts and several details rest on a column that now shows a bot check.
- ethel-beck: arrest and death passage rests on one source (Beck Center).
- legal-moonshine quotes a living person (Stephen Callahan); only an admission-type quote kept.
- crooked-street, eldad-camp-greystone: the Camp/Ashby mistreatment accusation rests on hobbyist blogs.
- bat-creek-stone: the forgery case (Mainfort and Kwas 2004) could not be read (refused) and is reported through McCulloch, who argues against it.
- airship-over-knoxville-1910: newspaper reprints come from what appears to be one person's website.
- burrville-clinton: the John Lieb land gift and the "as near the river Clinch" quote could not be re-verified.
- gem-theatre-vine: the Paul James quote, the lost-business list, the parking lot and one Booker quote could not be re-verified.
- scenic-drive-blows-ferry gives street numbers of private homes from a public 2006 planning report.
- gallows and gallows-reanimation overlap and could be merged.

**Source access**
- Pages that refused or showed bot checks were not used. Exceptions: one writer got past a Knoxville History Project bot check through another address and reported deleting the copy unused; another retried a bot-checked page once with the same request, got the article and used it (sinatra-softball, May 1941 dating).

## 2026-12-23 (part 12) — short stories, waves 2 and 3 (Claude, cloud session)

- About 80 more stories under 600 words expanded or rewritten, then checked against sources by a second agent. Many of the later checks were time-limited spot checks, not line-by-line reads.
- oakwood-store-shootout-1908 left as it was: the draft used a second site of the same publisher after the first showed a bot check.
- Old claims that could not be re-verified (pages refused or bot-checked): much of belcaro, christmas-1925, neubert-springs, littons-fountain-city; parts of otis-stephens, knoxville-girl, george-reneau-blind-street-musician, the 1915 paragraph of christmas-1914, riviera-opening-1920.
- Owner calls: bell-cabin-kingston-pike-dig uses a thesis from UT TRACE after an aggregator (core.ac.uk) refused; the Market House fire is 1959 in market-square-mall and 1960 elsewhere; the Arnstein Building is 1905 or 1907.

- Then seven more: first-methodist, fire-station-no-5, snakey-martin-mills, forest-avenue-lonsdale-christian-churches, ella-gurus, federal-whiskey-tax-book, john-eck-letters-fort-summit-1864.
- All 136 changed story pages opened at 390px and 1200px (external requests blocked): no load, script, local-image or sideways-scrolling problems.

## 2026-12-23 (part 11) — 48 short stories worked on, wave 1 (Claude, cloud session)

- The shortest stories under 600 words, each written by one agent and fact-checked by a second against the sources. Slugs: every article changed in this commit.
- 45 are now over 600 words. Still under: earl-terrell (495, no further source), neubert-springs (about 535), apple-devil (about 584).
- Read before publishing: no-business-creek, 1933 section (names Jerome Boyatt, taken from jail and killed by a mob; relatives may be living).
- Disagreements left open: Holbrook College fire (holbrook-college-ghost-1902 against fountain-city); Theodore Camp "acquitted" (crooked-street, gallows-reanimation) against "charge dropped"; night-prowler-fountain-city-1918 overlaps wampus.
- Pages that refused access or showed bot checks: parts of neubert-springs, littons-fountain-city, rankin-restaurant and bruce-wheeler are carried over unverified.

## 2026-12-23 (part 10) — the five stories under 300 words expanded (Claude, cloud session)

- quarry-case (125 words before), brown-case (255), sanderson-case (272), walland-bridge (273), fox-case (288). No story is now under 300 words.
- New sources: East Tennessee Valley Crime Stoppers and a WATE report carried by Yahoo (quarry); the county's release as printed by Forensic magazine (Sanderson); the Walland Bridge National Register form, the Blount County survey and TDOT's bridge-company chapter.
- Fox is still short (about 320 words). The sheriff publishes three sentences on the case.
- Not opened: the city's 1960s unsolved list and wate.com (both refused). The city link is kept from the earlier version.
- Open points: the Luten firm's Knoxville office dates from 1915 (Register form) or is first listed in 1921 (TDOT survey); the story gives both. The quarry details rest on the Crime Stoppers account and one WATE interview.
- Checked against the sources by the writer only, not independently.

## 2026-12-23 (part 9) — 16 new stories, 70 rewritten, site pages improved (Claude, cloud session)

- **Pick up from here:** `docs/history/PICKUP-2026-12-23.md`.
- 16 new stories (1,021 now): wivk-radio, tennessee-valley-church-2008, knoxville-22, j-allen-smith-house, todd-helton, covenant-health-park, sarah-moore-greene, dave-thomas-knoxville, jellico-dynamite-explosion-1906, webb-mountain-cloudburst-1938, mascot-zinc-mines, carl-smith-maynardville, mossy-creek-jefferson-city, burning-of-maryville-1864, elihu-embree-emancipator, embreeville-mines.
- 70 older stories rewritten from newly opened sources. Lists and corrections by group are in `docs/overnight/session-notes/`.
- Out-of-date facts corrected: the Brannon House burned in 2014; most of Morristown College was demolished by 2017; Andy Smalls (Marshal Andy) died March 1, 2026; Nikki Giovanni died December 9, 2024; the Carousel Theatre has been replaced.
- Verified: build, export_v11, validate_phase1, validate_v11, seo_audit, inventory, test_submit, node --check: no errors. 98 pages (every changed story and 12 hub pages) opened in Chromium at 390px and 1200px: no broken images, script errors or sideways scrolling. Not tested: Safari, Firefox, a screen reader. 18 rewritten stories have had no independent fact-check; see the pickup note.
- Short history expanded to about 2,300 words, 15 more common questions, 25 more quiz questions, about 200 search terms, and most page introductions rewritten.

## 2026-12-23 (part 8) — 121 short stories restored, 11 held drafts published (Claude, cloud session)

- 121 stories that fell under 500 words in retelling got their dropped names, dates, figures, quotations and source disagreements back. The plain voice is kept. Checked against the two earlier versions; sources not reopened.
- 26 public summaries were corrected where they went further than their stories.
- The 11 drafts in held/unfinished-batch-8 were checked against their sources and published. 1,005 stories now; 24 under 500 words.
- share_cards.py removed 145 cards no page uses.
- Verified: build, export_v11, validate_phase1, validate_v11, seo_audit, inventory, test_submit, node --check.

## 2026-12-23 (part 7) — 18 photos from Commons categories (Claude, cloud session)

- First pictures for tuckaleechee-caverns, tennessee-school-for-the-deaf, wdvx, old-butler, y-12-break-in, spring-city-bus-train-collision, eastman-aniline-explosion, bristol-speedway-1961, see-rock-city-barns, ernie-and-bernie-show, ruby-tuesday and pilot-company, plus 6 extras. Three are TVA photographs of Main Street in Butler in 1940 (National Archives).
- Then first pictures for gatlinburg-sky-lift, pigeon-forge-old-mill, wiley-oakley and treaty (Royce's 1884 map), plus 2 extras.

## 2026-12-23 (part 6) — Summary check, 5 more Hine photos (Claude, cloud session)

- Compared the numbers and names in all 994 summaries with their articles, and checked the doubtful ones against the article or its source. No summary was wrong. circle-park and pride-of-the-southland-band were missing a date that their summary gives, and now have it (Volopedia).
- 5 awkward sentences fixed (bulls-gap, south-college, alvin-nielsen, ritz-theatre-clinton, ut-land-grant-knoxville-college).
- 5 more Lewis Hine photos: norris-dam (2), norris, norris-dam-park, gatlinburg-white-oak-flats.
- 5 National Park Service pictures: hazel-creek-proctor, harvey-broome and planting-by-the-signs (first pictures for each), cades-cove and elkmont (extras).
- The Knoxville postcard on gsmnp-dedication now has a caption that says why it is there. v10-photo-067 moved from gsmnp-dedication to tyson-mccarter-place.
- One dead source link replaced (colored-high-school).

## 2026-12-23 (part 5) — 20 Lewis Hine photos from 1933, 12 more stories retold (Claude, cloud session)

- 20 photographs that Lewis Hine made for TVA in October and November 1933 (National Archives, public domain): 7 for loyston, which had none, and 13 for norris, norris-dam, tva, kingsport-model-city, clinchfield-railroad-erwin, pi-beta-phi-settlement-school, gatlinburg-white-oak-flats, bulls-gap, powell-station and sevierville.
- 4 National Park Service photos: apple-stack-cake (2), leconte-lodge, smoky-mountain-conservation-association-1923.
- 12 more stories retold, and 10 more summaries rewritten.
- File names with double quotes break the row parser in new-photos-v10.tsv, so the quotes were dropped from the names there and in images.json.
- Verified: build and all validators, no errors. Every changed story page opened at 390px and 1200px in Chromium: no broken images, no sideways scrolling. Not tested: Safari, Firefox, a screen reader.

## 2026-12-23 (part 4) — 55 more stories retold, 9 more photos (Claude, cloud session)

- 55 report-style stories and their summaries retold. List in `docs/overnight/EDITORIAL_NOTES.md`.
- 9 lead photos from Wikimedia Commons: alvin-weinberg, tail-of-the-dragon, red-wolves-smokies, john-mitchel-nowhere-else, admiral-kimmel-first-creek-1947, clinch-river-breeder-reactor, kenny-chesney, cosby-ramp-festival, featherstonhaugh-knoxville-1834.
- Verified: the same validators as part 3, no errors. Every changed story page opened in Chromium at 390px and 1200px: no broken images, no sideways scrolling. Not tested: Safari, Firefox, a screen reader.

## 2026-12-23 (part 3) — 80 stories retold, 47 more stories with photos (Claude, cloud session)

**Done**
- 80 report-style stories retold as plain stories, and about 110 summaries rewritten. List in `docs/overnight/EDITORIAL_NOTES.md`.
- 24 new photos (21 National Park Service, 3 Library of Congress) and 23 archive reuses.
- Source links checked by request (still running when this was written). Four dead so far, listed in `docs/overnight/EDITORIAL_NOTES.md`.

**Verified (actually run)**
- build, export_v11, validate_phase1, validate_v11, seo_audit, inventory, test_submit, node --check: no errors.
- Every changed story page opened in Chromium at 390px and 1200px: no broken images, no sideways scrolling.
- Not tested: Safari, Firefox, a screen reader.

## 2026-12-23 (part 2) — 65 more photos (Claude, cloud session)

**Done**
- 47 lead photos and 18 extra photos from the Library of Congress, the 1922 UT yearbook, the Energy Department and Wikimedia Commons. 11 more stories reuse a photo already in the archive (`reuse_of`). After merging the new overnight stories, 456 of 994 stories have no photo.
- After the merge, 7 more lead photos (Taft, Howard Baker, Sandburg, Carry Nation, Rachmaninoff, Santa Anna, Ellington, all Library of Congress) and 6 more archive reuses for the new stories.
- `docs/photo-sourcing-handoff.md` lists the sources that worked and what is still waiting.

**Verified (actually run)**
- build, export_v11, validate_phase1, validate_v11, seo_audit, inventory, test_submit, node --check: no errors.
- All 79 changed story pages opened in Chromium at 390px and 1200px: no broken images, no sideways scrolling.
- Not tested: Safari, Firefox, a screen reader.

## 2026-12-23 (part 21) — New stories and expansions, overnight (Claude, cloud session)

Work in progress on `claude/exciting-johnson-u78m8b`, pushed at least hourly. Not merged to main.

**Done**
- New stories: Elvis on Market Square, Evelyn Bryan Johnson, the 1957 Louis Armstrong bombing, Little Switzerland, red wolves in the Smokies, Camp Crossville, Dragging Canoe, the Scruffy City nickname, Tuckaleechee Caverns.
- New stories, second batch: the elk's return, Bonny Kate Sevier, David Chapman; Rachmaninoff's last recital, Ida Cox, Howard Baker, Joseph Wood Krutch, Mary Costa, John Cullum, Tennessee Ernie Ford, Carl and Pearl Butler; the New Market wreck, Cross Mountain, the Spring City bus collision, the I-75 fog disaster, the Eastman explosion, the Clinch River breeder reactor, Phipps Bend, the April 1974 tornadoes; the Calutron Girls, George Koval, Ebb Cade, the Oak Ridge 85, the Y-12 break-in, Alvin Weinberg, the Friendship Bell, the Treasury silver. A second agent checked the last 24 against their saved sources.
- New stories, third batch: Lester McClain, Condredge Holloway, Ernie and Bernie, Ray Mears, Johnny Majors, the Inner City Church fire, the 1998 championship, Big John Tate, wrestling at Chilhowee Park; Mahala Mullins, LeConte Lodge, Wiley Oakley, Tsali, Russell Gregory, the Uktena, the Little People, George Went Hensley, the CCC, Thunder Road. All checked the same way.
- Rewritten from the same sources so they read as stories: Vestal, Lindbergh Forest, Russell Briscoe, Berry Hall, the 1927 street plan, Carrick Hall, Melrose, International House, the Armory Field House.
- New stories, fourth batch: the Airplane Filling Station, Boomsday, the Dogwood Arts Festival, Goss v. Board of Education, Greek Knoxville, Jewish Knoxville, the Love Kitchen, St. Mary's Hospital, James Mason and the schools for the deaf.
- New stories, fifth batch, drowned and vanished towns: Loyston, Old Butler, Proctor on Hazel Creek, the Road to Nowhere, Bean Station, Rhea Springs, Tremont, Old Harrison.
- Twenty thin stories expanded with new sources, several of them corrected: Buddy's, Blue Circle, Litton's, Goody's, Ruby Tuesday, Mayo's, House-Hasson, the WBIR tower, the Wampus, George Masa, steamed hoagies, Henry Timberlake, WDVX, the Pilot Light, Fire Station No. 5, Clover Hill Mill, Kress, the Rockford bridge, the J.B. Jones house, Hensley Settlement. What changed in each is in EDITORIAL_NOTES.
- Twenty-two more expanded: Knoxville General Hospital, Barber and McMurry, Tellico Blockhouse, Hawkins County marble, Giffin's pool, Freels Cabin, Johnson Bible College, Gallows Hill, Brynyffynon, East Towne Mall, Haywire Mac, UT's alma mater, baseball in the Fork, Mardi Gras, the weather kiosk, the 1891 convention, Nance's Ferry, Carnicus, Oldtown, baseball at Rugby, the 1871 view, the Polo Field.
- Also retold: Louis' Drive-In, Knoxville's suffrage delegation, Death in 1900, Calderwood, the Christmas Stump, King's Alley, Townsend, legal moonshine.
- New collection pages: Christmas in Knoxville (/christmas/) and Knoxville sports history (/sports-history/). The Christmases of 1915, 1918, 1921 and 1926 were retold from the reopened sources.
- New stories, sixth batch, film and music: All the Way Home, October Sky, A Walk in the Spring Rain, the lost bars of the Strip, the Louvin Brothers, Superdrag and the V-Roys, Knoxville Opera, Kenny Chesney. New collection page: Knoxville at the movies (/movies/). The Bearden story no longer says Ingrid Bergman's cement slab is still there.
- New stories, seventh batch, customs and the early frontier: the New Madrid earthquakes at Knoxville, the French Broad volcano hoax, the Cosby Ramp Festival, planting by the signs, Attakullakulla in London, apple stack cake, ginseng digging.
- Also retold from reopened sources: Dugout Doug's, Norman Thomas, Toreador Ely, the Oakwood shootout, Gordon's Town House, the Cumberland creature, Ben Hur Avenue, Crooked Street, Rich's.
- New stories, eighth batch, roadside: See Rock City barns, Bristol's first race, Christus Gardens, Knoxville's drive-ins, Magic World, the Tail of the Dragon, the American chestnut, the Gatlinburg Sky Lift. New "Roadside" group on /vintage/.
- Also retold: Rocky Top (the song), the city flag, the 1982 European pavilion, Isaac Gammon, the Road of Remembrance, Speedway Circle, the first concrete highway. The Gatlinburg Space Needle story now notes the disputed Sky Lift date.
- **Out-of-date fact corrected:** the Masonic Temple on Locust Street (the McGhee mansion) was still described as standing. Demolition began on November 23, 2026 (News Sentinel, WBIR). The story, summary, map status and the Lawson McGhee Library story now say so.
- New story: Mrs. Richardson and the first cemetery flags (1874).
- Twenty-nine report-style stories expanded or retold with new sources and independently fact-checked: Hank Williams's last night, the Mabry feud, the Graphite Reactor, the Overmountain Men, the WNOX auditorium, the Conservation Exposition, Shields-Watkins Field, Fulton Sylphon, Bush's beans, Mayfield, Pilot, Regal, Kay's, Long's; the Savage garden, Clinch River ferries, Charles Dabney, Perry's Camp, Shakespeare at Staub's, William Gibbs McAdoo, singing conventions, Snakey Martin's mills, Riverdale Mill, the Walland power plant, the Orme Wilson storehouse, the Briceville church, Craig's Chapel, Dunbar School, the Ritz in Clinton.
- Also retold: Loo's laundry and Greenlee's, the KUB building, the department stores, Ali Akbar, the Philharmonic Society, the University Center, the newcomers of the 1790s, Carolyn P. Brown, Pryor Brown's garage, the city stables, the Lyceum, the Paper Box building, the 1867 flood, the Boyd arch, the Swan Silvertones, Matilda, Brownie McGhee, Catherine Wiley.
- Fifteen more retold and checked: the Tennessee Theatre, how Dollywood began, the Body Farm, the ghosts of the Hill, Nixon at Neyland, the Holston bank building, the Medical Arts Building, the Fulton infirmary, Jefferson Hall, Perkins Hall, the Orange and White and the Beacon, the UT law school, First Christian Church, the Racheff house, the Daugherty building.
- New stories, ninth batch, mostly from Jack Neely's "Secret History" columns in Metro Pulse (1997 to 2002), each checked line by line against the column: the Oliver King, the Middlebrook ghost, the Dorsey Brothers at Deane Hill, Jefferson and the college lottery, Lorenzo Dow and the jerks, Featherstonhaugh's hour in Knoxville, the meteor on Gay Street, the tightrope in the cholera summer, Carry Nation, the skeleton on Wall Avenue, the June Festival of 1889, Hugh Heiskell, Sinatra at UT (marked Disputed: the year is not settled).
- New stories, tenth batch, same method: Santa Anna's visit in 1876, the hijacked plane over Oak Ridge in 1972, the Dolly Parton statue in Sevierville, the 1856 Whig rally, Duke Ellington at the Senators Club, the smallpox camp, Edward Maynard, the XYZ shooting at St. John's, Idonia Nelson's diary, Sam Luttrell and Rush Strong, Professor Kane's trial.
- New stories, eleventh batch, same method: John Nevin of Ballymoney, Gay Street at three in the morning, Francis Baker, President Taft in 1911, Odette Keun, Tom Howard, the Fourth of July in 1902, Potter's Field, Lee Sellers, Admiral Kimmel, the box in the river, United Flight 823 (checked against the Civil Aeronautics Board report), the red dots on Gay Street, laughing gas in 1823, the Night Prowler, Corbin Rowe.
- New stories, twelfth batch, same method: the thing in the Dante pasture, James Brown's arrest, Hemingway's telegram, digging up John Sevier, the Flat Creek wreck, John McPherson, Holbrook College, Bennett Jared, Woman in Hiding, Shacktown and Vanntown, the Hodgson brothers, John Mitchel, Carl Sandburg, the blacksmith's house on Clinton Pike.
- New stories, thirteenth batch, same method: the 1867 flood, Brownlow's last day (his death date is now April 29 across the site), Martin Condon, Madison Drake (checked against his 1880 memoir), the 1910 airship, the Sphinx of Jackson Avenue, the Roxy, where Cedar Bluff is, Reagan on Gay Street, the Market Square bell, Dashiell Hammett.
- New stories, fourteenth batch, same method: the Lynnhurst gate, Murderer's Hollow, William Walker's monument, Martin Parmelee, Jane Parker's scream, Christmas 1899, Sanford's arboretum, the Cherokee Boulevard mound, the Broadway Speedway, the Dodson house in Paris, the Worker's Club, the Old City ghost.
- New collection page, /visitors/, for the famous people who came through.
- New stories, fifteenth batch, same method: the 1913 earthquake, the 1958 Chattanooga riot, Lucille Thornburgh, the Bell house dig, James Weir, Agee at Knoxville High, William Swan, Judge Gibson, Labor Day 1889, Box of Moonlight, Captain Rule's vacation, Christmas 1898, Thanksgiving 1887.
- Twenty-four older report-like stories retold from reopened sources (chestowee-1714 and parton-brothers-civil-war from fuller ones). The Masonic Temple stories now say that demolition began November 23, 2026.
- Those twenty-four were then checked line by line against their sources by separate reviewers and corrected (92 changes), and given new summaries.

**Verified (actually run)**
- build, export_v11, validate_phase1, validate_v11, seo_audit, inventory, test_submit, node --check: no errors.

## 2026-12-23 — Lead photos for 135 stories (Claude, cloud session, branch `claude/modest-allen-nph9f3`)

**Done**
- Lead photos for 135 stories that had none, and 8 extra photos, mostly from Wikimedia Commons (Brian Stansberry's East Tennessee series, TVA photographs, Harper's Weekly). 341 stories still have no photo.
- Two Then & Now pairs in `explore.py`: Morristown Main Street and Tellico Dam.
- `docs/photo-sourcing-handoff.md` lists the pictures found but not imported, and the ones rejected on rights.

**Verified (actually run)**
- build, export_v11, validate_phase1, validate_v11, seo_audit, inventory, test_submit, node --check: no errors. Eight story pages and the two new sliders looked at in Chromium on a desktop-width screen.
- Not tested: phone widths, Safari, Firefox, a screen reader. Not every new photo page was opened.

**Open**
- The session was cut off about 1:12 AM Eastern and did not resume until 6:31 AM, so the later part of the planned night's work was not done.
- `champ-ferguson-tinker-dave-beatty` uses a 381px source and looks small.

## 2026-12-22 (part 20) — Picture albums, more businesses and pictures (Claude, cloud session)

**Done**
- `/postcards/` and `/knoxville-1904/`: picture albums built by `albums.py` from `editorial/postcards.tsv`, `editorial/knoxville-1904.tsv` and `editorial/albums.json` (image sizes). Images are in `site/assets/gallery/`: `<id>.webp` and `<id>-s.webp`. An unknown related story stops the build.
- Pictures for about 60 stories that had none, from the Boston Public Library, the Library of Congress and the 1904 book.
- Business stories: C. M. McClung & Co., Lay's Packing, Swan's Bakery, House-Hasson, Mayo's, and the Kingston Pike motor courts.

**Watch out**
- Before adding a picture to a story, check that the slug is not already in `local-images.json`. Two originals (market, gay-street) were briefly overwritten and restored before publishing; validate_v11's gallery count caught it.

## 2026-12-22 (part 19) — Businesses, facts pages and new stories (Claude, cloud session)

The work of the night of December 21 in this session had never been pushed. It was saved first (tag `local-overnight-save`), then merged on top of main without removing anything from main. Eight of its stories were dropped because main already covered the same subjects.

**Done**
- `/businesses/`: a hub over the business stories, built by `businesses.py`. It lists slugs by kind of business; an unknown slug stops the build.
- 13 new business stories: Pilot, Clayton Homes, Ruby Tuesday, Proffitt's, Goody's, Regal, Standard Knitting Mill, Fulton Sylphon, steamed hoagies, Blue Circle, Litton's, Buddy's, Mayfield.
- `/facts/`: population, weather records, white Christmases, mayors, National Register, earthquakes, famous people and an A–Z, built by `facts.py` from `editorial/{weather-records,national-register,earthquakes}.json` and `mayors.tsv`.
- Four other new stories: Neyland Stadium, John Hendrix, Peyton Manning, WBIR tower.
- `editorial/seo-titles.tsv` holds optional search-result titles (59 characters or fewer).

**Verified (actually run)**
- build, export_v11, validate_phase1, validate_v11, seo_audit, inventory, test_submit, node --check: no errors. Browser smoke in Chromium at four widths: no issues.
- Not tested: real phones, Safari, Firefox, a screen reader.

**Open**
- Sources disagree on when Standard Knitting Mill closed; the story says so.
- Business histories lean on company profiles (FundingUniverse), which often repeat what the company said about itself.

## 2026-12-21 (part 18) — Search help, filler trim and more expansions (Claude, cloud session)

Parts 17 and 18 were merged to main at Matt's request and checked on knoxlore.com.

**Done**
- Search suggests the nearest match for a misspelled query; the 404 page suggests stories that match the address. A code review found six problems in these (Enter after a correction returned nothing, among others); fixed and re-tested.
- Removed generic advice and filler from about 70 stories; an audit restored a few facts and caveats cut with it.
- Fixed subheads printing as raw text in two older stories (and stray blank lines and doubled commas).
- Added sourced detail to about 70 more; the new text was fact-checked against sources and fixes applied. One unconfirmed byline (Jane Jacobs story) removed; two others corrected or reworded.

**Verified (actually run)**
- build, export_v11, validate_phase1, validate_v11, seo_audit, node --check: 0 errors. Browser smoke: 0 issues. Misspelled searches and 404 suggestions tested in Chromium.
- Article text 437,676 words. Stories of 500+ words went from 659 to 633 because filler was cut.

**Open**
- Road of Remembrance additions were checked from quoted fragments only. Several thesis scans have poor OCR.
- Same cautions as part 17 on source conflicts and untested browsers.

## 2026-12-21 (part 17) — Reader tools, design pass and story expansion (Claude, cloud session)

**Done**
- Header search on every page (button, "/" or Ctrl+K) using site/assets/quick-index.json, written by build.py.
- Story pages: title and sticky sidebar share one grid, contents box above the story on phones, text-size buttons, earlier/later links.
- Archive, category, latest and photo lists load in steps; filters are kept in the URL. Saved and history lists render from the index (saved page 1.2 MB to 8 KB).
- Timeline grouped by decade with a jump bar; dark theme with a footer switch; home-screen icons and web manifest; breadcrumb data; back-to-top; "Pick up where you left off".
- Fixed: Topics and Explore menus were clipped and invisible on phones (predated this session).
- About 110 stories grew or had sources replaced; article text 423,323 to 437,227 words. Longer introductions on category, decade, region, reading-list and reading-guide pages.
- Independent spot fact-checks of the new text; their corrections are applied.
- Removed every Wikipedia mention and link from article files and the catalog. Claims were re-attributed to a fetched source or cut.
- A code review found and we fixed: the search window's full-text link, filters not reapplying after Back, a crash on corrupted stored visits (explore-v10.js), Ctrl+K with Caps Lock, Escape in the search box.
- A second fact-check pass fixed unsupported lines in 10 more articles and two summaries, and removed an 1894-report section in bat-creek-stone that could not be confirmed.
- Phone hero buttons are full width; printed stories show link addresses.

**Verified (actually run)**
- build, export_v11, validate_phase1, validate_v11, seo_audit, node --check: 0 errors.
- Browser smoke (JS port of qa/browser_smoke.py, 14 pages at 4 widths, bundled Chromium): 0 issues. axe on 21 pages in light, dark and phone layouts: no real violations (the timeline contrast flag disappears when deferred rendering is off).
- Not tested: real phones, Safari, Firefox, a screen reader. Fact-checks were samples and targeted searches, not a full read.

**Open**
- Some claims cut with Wikipedia may be true and worth restoring from a source that could not be fetched (for example Jo Ann Allen's death on December 3, 2025, cut from clinton-twelve because only search results supported it).
- Sources differ and need an owner check: George Masa's cause of death; the Watauga negotiator's name; the Moses School origin; John Sevier's congressional terms; a date in staubs. Horace Kephart's birth date rests on NCpedia alone, not re-fetched.
- Many stories under about 600 words remain; several hosts were blocked (see blocked-source notes in earlier parts).

## 2026-12-21 (part 16) — Launch update (Claude, cloud session)

**Done**
- Stories grew from 578 to 680: new rounds from Tennessee Encyclopedia, Knoxville History Project and UT TRACE theses (handle + PDF bitstream cited; labels "University of Tennessee TRACE — Author, thesis (year)").
- Expanded about 55 short stories (under 300 words) with new sources; no Wikipedia. About 40 remain short where no solid source was reachable (crime/missing cases, living businesses, blocked sites such as obergatlinburg.com, wdvx.com, knoxvilletn.gov).
- Launch fixes in build.py: og:image uses the story's own photo or the first page photo, else /assets/share-card.jpg (1200x630); every <title> ends "| KnoxLore"; asset tags ?v=launch1/launch2; Leaflet self-hosted at /assets/vendor/leaflet/ (build.py, explore.py); site/_redirects sends /stories and /stories/ to /archive/; compact mobile header (CSS appended to style-v11.css).
- Title-cased 197 auto-generated source labels.

**Verified (actually run)**
- Launch audit (Playwright, desktop + iPhone 13): 732 internal links OK, no broken images, no missing alt, no console errors except blocked map tiles, no overflow. Map loads Leaflet locally with 17 markers. Every publish ran build, export, both validators, seo_audit and browser_smoke with 0 issues. Matt confirmed the live 404 page works.

**Open**
- saved/ page is about 1.1 MB HTML (images already lazy). search-index-v11.json about 2 MB. Old v10 assets still in /assets/.

## 2026-12-21 (part 14) — Wikimedia Commons photos so far (Claude, cloud session)

**Done**
- Published the Commons photo agent's work to date (it is still running): 22 lead photos incl. South College, Hodges Library, Watts Bar, Cherokee, Douglas and Fontana dams, Clingmans Dome, Newfound Gap, Mingus Mill, Mabry-Hazen House, Bleak House, Crescent Bend, Immaculate Conception, First Christian Church, Fort Dickerson, K-25 (Ed Westcott, public domain).
- Six stories had both a Commons and a Library of Congress photo. Kept LoC for tennessee-theatre (marquee) and ijams (quarry); Commons for henley-bridge, cumberland-gap, kingston (courthouse) and norris-dam-park. The LoC Fort Southwest Point photo moved to the new fort-southwest-point story.

**Verified (actually run)**
- Every photo checked by eye; CC entries all have artist and license URL; no missing or orphan photo files; build, export, both validators, seo_audit, browser_smoke (33 checks, 0 issues), node --check.

## 2026-12-21 (part 13) — 38 Library of Congress lead photos (Claude, cloud session)

**Done**
- tile.loc.gov added to the research environment (swapped for the redundant npshistory.com) so Library of Congress images can be downloaded.
- Two agents searched the Library of Congress for the 244 stories with no lead photo that were not already queued for Commons. 46 candidates staged; 8 dropped on review (treaty duplicate of james-white, unreadable fort-dickerson map, blue-cat and knoxville-department-stores not the subject, coal-creek-war 1910 child-labour photo, jackson-sevier-feud monument, cracked jonesborough panorama, robert-neyland stadium). 38 added.
- Only items whose LoC record says "No known restrictions on publication" or public domain (Highsmith, Detroit Publishing, FSA/OWI incl. TVA, HABS/HAER, NCLC/Hine, Bain, Margolies, Sanborn). Rights wording recorded in staging; credits link to the LoC item page; license_url points to https://www.loc.gov/legal/.
- images.json first field for these is "LoC <item id>" (not a Commons file); local-images.json carries path, credit, source and remote URL.
- Built and committed from a separate worktree so the still-running Commons photo agent's uncommitted edits were not included.

**Verified (actually run)**
- Every photo checked by eye on a contact sheet; build, export, both validators, seo_audit, browser_smoke (33 checks, 0 issues, served from the worktree), node --check.

## 2026-12-21 (part 12) — 24 more new stories, third round (Claude, cloud session)

**Done**
- 24 new stories (386 total). Smokies (NPS cultural landscape inventories and National Register forms): cable-mill, dan-lawson-place, henry-whitehead-place, elijah-oliver-place, tipton-oliver-place, cades-cove-churches, twin-creeks-voorheis-estate, last-buildings-sugarlands-greenbrier. Knoxville: lone-tree-saloon, downtown-bowling-alleys, city-stables-and-hack-cabs, magnolia-avenue, hobos-on-the-strip, fairmont-emoriland, scenic-drive-blows-ferry, isaac-gammon. Oak Ridge and Big South Fork: jb-jones-house, woodland-scarboro-historic-district, lora-blevins-farmstead, no-business-creek, charit-creek-lodge, hicks-family-ballad-singers, free-state-of-scott, black-history-upper-cumberland-plateau.
- Restraint notes: the Tackett graves at Charit Creek are told only as a story told; the No Business and Scott County killings are told in brief without naming suspects; Hobo's leaves out drug and personal remarks; possibly living private people are not named.
- Source conflicts are stated in the text (e.g. who built the Lora Blevins farmstead; Whitehead's front-section date and logs; Voorheis donation year and acreage).

**Verified (actually run)**
- Quote check (remaining flags were OCR typos such as "Soott" and mis-paired quote marks); build, export, both validators, seo_audit, browser_smoke (33 checks, 0 issues), node --check.

## 2026-12-21 (part 11) — 24 more new stories (Claude, cloud session)

**Done**
- Second research round from leads found in part 10. 24 new stories (362 total): hattie-love, arbeely-family, sultana-monument, first-breweries, ymca-spy, flatt-scruggs-wrol, jesse-owens-bandleader, bicentennial-park, knoxville-iron-company-v-harbison, museum-of-appalachia, archie-campbell, johnson-bible-college, fort-southwest-point, hopecote, village-of-concord, gobblers-knob, freels-cabin, luther-brannon-house, george-jones-memorial-church, y-12-beta-3, knoxville-bicycle-boom, john-litton-farmsteads, avent-cabin, carter-shields-cabin.
- Notes: the YMCA spy arrest was 1944 (the KHP URL's 2015 is the publication date). Bicentennial Park leaves out a later owner's criminal case entirely. Sultana death tolls are given as the source's range, not one figure. Source conflicts are stated in the text.
- Skipped as out of scope or duplicates: Tennessee Knitting Mills (Columbia), Arrowmont (covered by pi-beta-phi-settlement-school), Battle of Knoxville (fort-sanders), 1919 riot (riot), Scenic Drive (sequoyah-hills).

**Verified (actually run)**
- Quote check against fetched sources (remaining flags were mis-paired quote marks); build, export, both validators, seo_audit, browser_smoke (33 checks, 0 issues), node --check.

## 2026-12-21 (part 10) — Ten new stories (Claude, cloud session)

**Done**
- Matt asked for the ten strongest missing stories to be written, then said to add them on a branch for his review. New slugs: kid-curry, mountain-dew, lady-in-white, lost-in-the-smokies, jackson-sevier-feud, knoxville-girl, gem-theatre-vine, hank-williams-last-night, butcher-bank-collapse, strong-hall-ghost (rows appended to editorial/topics.tsv, bodies in editorial/articles/).
- Each is about 690 words, written only from sources that were opened and read; conflicts between sources are stated in the text. Open checks: Kid Curry officers' fate (1901 vs 1914; check 1901 papers); Gem Theatre address, move and demolition dates; first "Knoxville Girl" record year; Hartman building still standing (undated KHP page); C.H. Butcher Jr. sentence length.
- Reading guides: each new slug added to one guide (city-events, industry, folklore x2, case-records, founding-statehood, recorded-music x2, difficult-history, fairs).
- guides.py and discovery.py now use len(T) instead of a hardcoded 306.
- export_v11.py also refreshed one Photo-Credits caption (ayres-hall) to match current image metadata.

**Verified (actually run)**
- build.py, export_v11.py, validate_phase1.py, validate_v11.py (0 errors; 316 topics, 424 pages), qa/seo_audit.py (0 issues, all pages in sitemap), node --check on site/assets/*.js.

**Not tested**
- qa/browser_smoke.py: Playwright is not installed in this environment.

## 2026-12-21 (part 10) — 22 new stories from newly mined sources (Claude, cloud session)

**Done**
- Three research agents mined the Knoxville History Project, the Tennessee Encyclopedia, Volopedia, Knox Planning, NPGallery, the East Tennessee Historical Society, the Atomic Heritage Foundation, NPS History, the Knoxville Museum of Art and Historic Old City Knoxville for subjects KnoxLore did not cover. 22 new stories added (338 total): ut-creamery, pryor-brown-garage, kings-alley, boyd-memorial-arch, ben-hur-avenue, swan-silvertones, jacob-building-rock, happy-holler, lindbergh-forest, campbells-station-battle, tellico-blockhouse, summer-school-of-the-south, lenoir-cotton-mill, christmas-stump, knoxville-museum-of-art, alexander-guest-house, chapel-on-the-hill, k-25, x-10-graphite-reactor, oak-ridge-checking-stations, oscar-blevins-farmstead, old-city-saloon-era.
- Two agents wrote Happy Holler and two wrote the Knoxville Museum of Art; each pair was merged by hand. Conflicts between sources are stated in the text (e.g. Happy Holler's name: bootlegging per the nomination vs. its entertainment per KHP; the museum campaign: $9.5M per the encyclopedia vs. $11M per the museum).
- Each new story added to a reading guide; 42 source labels added.
- Merged first with the other Claude session's ten new stories (fdd46d3); no overlapping subjects.
- Candidate subjects found but not yet written are listed in the agents' reports (KHP: Hattie Love, the Damascus Nine, Sultana memorial, first breweries; TE: Museum of Appalachia, Archie Campbell, Knoxville Iron Co. v. Harbison; NPS: Freels Cabin, other Big South Fork farmsteads).

**Verified (actually run)**
- Quotes checked against fetched source text (remaining flags were mis-paired quote marks, checked by eye); build, export, both validators, seo_audit, browser_smoke (33 checks, 0 issues), node --check.

**Not reachable**
- knoxtntoday.com and communitydc.org (proxy), sah-archipedia.org and torchbearer.utk.edu (site 403), web.archive.org (connections dropped).

## 2026-12-21 (part 9) — Tip form connected to Cloudflare (Claude, cloud session)

**Done**
- Matt asked for the Cloudflare setup. Created D1 database `knoxlore-tips` (id d698ca9b-fd0c-4af9-8758-4af0191b3134) with table `tips` (id, received_at, type, subject, details, sources, reply_email, status, notes) and bound it as `DB` to the knoxlore Pages project (production and preview). KnoxBeat and other projects untouched.
- `functions/api/submit.js`: POST-only Pages Function. Honeypot, field length limits, allowed-origin check, site-wide cap of 60 per hour. Stores only the typed fields; no IP, cookie or user agent.
- `editorial/form-config.json`: endpoint `/api/submit`; new `how`, `retention` and `consent` wording (build.py now reads them and accepts `/api/` endpoints). Matt should review that wording.
- Reading tips: Cloudflare dashboard → Storage & Databases → D1 → knoxlore-tips → Console, e.g. `SELECT * FROM tips WHERE status='new' ORDER BY id DESC;`

**Verified (actually run)**
- `wrangler pages dev` locally with a local D1: valid post stored; bad origin 403; honeypot quietly dropped; missing details 400; bad email 400; unknown type stored as "Historical record"; GET /api/submit 404. Browser test of the real /submit/ form showed the thank-you message.
- Build, export, both validators, seo_audit, browser_smoke (33 checks, 0 issues).

**Not tested**
- The production endpoint until after deploy; no email notification is sent for new tips.

## 2026-12-21 (part 8) — Section and archive cards redesigned (Claude, cloud session)

**Done**
- Every card now has a visual header: the story photo, or a photo whose related story it is, else a section-tinted "year plate" over a crop of the 1871 map. Summaries clamp at three lines; the whole card is clickable; credit button stays above the card link.

**Verified (actually run)**
- axe WCAG A/AA at 390 and 1440 px on /, /people/, /archive/, /history/, a story page, /lists/, /latest/: 0 violations.

## 2026-12-21 (part 7) — Then/now additions (Claude, cloud session)

- /then-now/ now shows the 1889 Market Square comparison first (Matt's request).
- Added three comparisons built from photos already on the site:
  - Post Office and Custom House: c. 1900–1906 and 2010, nearly the same corner view.
  - Andrew Johnson Hotel: from the south, c. 1941 and 2010.
  - Norris Dam: construction in the 1930s and the finished dam; the caption says these are different parts of the dam and are not aligned.
- Each pair was checked visually and shows the same structure. Captions use only what the image records state.
- Considered and not added:
  - Fort Loudoun: the 1765 map detail is too small for a slider.
  - Courthouse engravings: no record shows they are the same site.
  - Gay Street views: no matching modern view.

## 2026-12-21 (part 6) — Last reachable short articles expanded (Claude, cloud session)

- Rewrote these articles from their sources: western-plaza-lore, overhill-towns, early-knoxville-baseball, presbyterian-ghost, adelia-lutz, knoxville-department-stores.
- baker-peters is unchanged; its only source (VisitKnoxville) returns 403.
- presbyterian-ghost: corrected to the library's account that the original accounts named no specific ghost. Laura Still's "till daylight" variant is noted.
- early-knoxville-baseball: the first game is dated May 4 (Hardy, citing the Whig) and May 8, 1867 (the KHP caption). Both dates are given.
- Every short article whose sources this environment can read has now been expanded. The remaining short articles cite hosts that block automated access (visitknoxville.com, knoxvilletn.gov, hmdb.org, loc.gov, tva.com) or that could not be reached.
- Checks: build, export, both validators (0 errors), seo_audit (no issues), browser_smoke (33 checks, 0 issues).

## 2026-12-21 (part 5) — 24 more articles expanded (Claude, cloud session)

- Rewrote from their cited sources only; quotes checked against the fetched text:
  - stick-mcghee, henley-bridge, perkins-hall, bob-booker, swiss-knoxville, knoxville-freshet.
  - dugout-doug, rugby, charles-dabney, crooked-street, hodges-library, ayres-hall.
  - imperial-hotel, signor-grimaldi, sterchi-furniture, clarence-brown, norris, andrew-johnson.
  - lizzie-french, vagabondia, white-lily-factory, bearden, lakeshore-hospital-history, speedway.
- Corrections:
  - charles-dabney: the source names no painter or 1919 date for the portrait; the Lloyd Branson attribution was removed.
  - signor-grimaldi: it was the son's father who claimed kinship with the clown.
  - bob-booker: no source describes his book as about 1919; that description was removed.
  - stick-mcghee: an unsourced 1942 enlistment year was dropped.
  - dugout-doug: the 1962 Twist event was a near riot, not a promotion.
  - vagabondia: Vagabondia was a house and a book, and the novel is described by Burnett's son as drawn from Knoxville.
- Conflicts stated in the text, not resolved:
  - imperial-hotel: the fire was in 1916 or 1917.
  - sterchi-furniture: founders and Emporium dates.
  - andrew-johnson: the Mid-Day Merry-Go-Round began in 1935 or 1936.
  - hodges-library: 1967 or 1969.
  - knoxville-freshet: the bridge location.
  - lakeshore-hospital-history: donated or sold, 1874.
  - lizzie-french: by 1880 or in the 1880s.
  - bearden: who named Erin.
  - bob-booker: five or six books.
- One source for stick-mcghee (VisitKnoxville) returns 403 to automated checks.
- Checks: build, export, validate_phase1 and validate_v11 (0 errors), seo_audit (no issues), browser_smoke (33 checks, 0 issues).

## 2026-12-21 (part 4) — Every image clickable; 24 more articles expanded (Claude, cloud session)

- Images, per Matt's direction:
  - Images in articles and on gallery, museum, decade, time-machine and photo-lab pages open the full-size original in an in-page viewer (a dialog with Close, Escape, a backdrop click and an "Open original file" link). Without JavaScript the link opens the original file. If the original cannot load, the viewer falls back to the local copy.
  - Preview images that stand for an article (story cards on the home page, archive and related lists; the home feature band; reading guides; reading lists) link to that article. Decade tiles link to their decade page.
  - The home hero map opens the full 1871 map.
  - The drag-to-compare sliders on /then-now/ are left unlinked so dragging still works.
  - The code lives in photo(..., href=...) in build.py and image_tag(..., full=True) in explore.py, with a lightbox block at the end of site/assets/app-v11.js and .photo-link/.lightbox styles in style-v11.css. Cache-busters were bumped to phase1d.
  - Tested in Chromium: no unlinked images on any page except the sliders and an empty upload preview on /community/. The viewer opens, closes and returns focus. axe WCAG A/AA reports 0 violations, including with the viewer open.
- Rewrote 24 short articles from their cited sources:
  - cormac, cumberland-creature, palmyra-plan, national-cemetery, mcclung, dempster.
  - queen-theatre, old-city, crescent-bend, fouche-block, treaty, blairs-ferry.
  - norris-dam, silent-film-knoxville, urb-renewal, barber-mcmurry, george-barber, caswell-baseball.
  - neubert-springs, gordons-town-house, laura-cansler, sevier-county-origins, alcoa-industry, hoskins-library.
  - Quotes were checked against the fetched sources.
- Conflicts stated in the text rather than resolved:
  - mcclung: the collection was established in 1919 or 1921; topics.tsv still says 1921.
  - cormac: when McCarthy moved to El Paso.
  - crescent-bend: built 1832 or 1834; the 27828 vs 2728 Kingston Pike address; museum since 1977 vs "most of the last 60 years".
  - laura-cansler: who the first school served; her age at marriage.
  - caswell-baseball: Satchel Paige.
  - barber-mcmurry: Hoskins Library 1930 vs 1931.
- Corrections:
  - urb-renewal: the Delaney and Giovanni family homes were lost to urban renewal, not surviving.
  - silent-film-knoxville: Aunt Sally Visits Knoxville was not described as promotional.
  - norris-dam: Albert Kahn's actual role.
  - gordons-town-house: what convinced Neely.
  - neubert-springs: the gazebo is made of "twisted roots". The article is shorter because its only source is a caption.
- Citations:
  - annies-lucilles and ella-gurus gained two reachable KHP sources (When Downtown Was Dead; the Knoxville Music Guide) alongside the now-private KHP post, which stays flagged.
  - Note: the Tennessee Encyclopedia URL for Barber & McMurry uses the slug "baker-and-murray-architects" but serves the right entry.
- Checks: build, export, validate_phase1 and validate_v11 (0 errors), seo_audit (no issues), browser_smoke (33 checks, 0 issues), node --check.

## 2026-12-21 (part 3) — 24 more articles expanded, 267 source labels (Claude, cloud session)

- Rewrote 24 short articles from their cited sources only: louis-drive-in, oak-ridge-jackson-square, market-square-mall, kay-ice-cream, brown-case, fox-case, missing, knauffl, vestal, beaumont, gallows-reanimation, caves, cavetts, ramsey, joseph-delaney, old-north, conjure, catherine-wiley, mabry-feud, blue-cat, fourth-gill, riot, haley, manning.
- Every direct quotation was checked against the fetched source text. The Market Square quotes come from a scanned 1960 MPC report, so they were checked by reading the page images.
- Corrections made along the way:
  - mabry-feud: Swan was Mabry's brother-in-law and partner, not a "business associate".
  - blue-cat: Annie's opened in a railroad coal-storage shack.
  - fox-case: the KCSO profile has no contact appeal, so the article no longer refers to one.
  - haley: dropped an unsourced claim that his work popularized genealogy.
  - fourth-gill: dropped unsourced architecture dating.
- Conflicts between sources are reported side by side and attributed, not resolved:
  - riot: Tennessee Encyclopedia vs. Knoxville History Project on deaths in 1919.
  - catherine-wiley: Knoxville Museum of Art vs. KHP on her illness.
- Crime and missing-person articles leave out home addresses, graphic details and unnamed suspects.
- Added 267 readable source labels to editorial/source-titles.json. They come from each page's own title tag or a PDF cover, reformatted as "Publisher — Title". Bot-check and error pages were excluded.
- Checks: build, export, validate_phase1 and validate_v11 (0 errors), seo_audit (no issues), browser_smoke (33 checks, 0 issues), node --check.

## 2026-12-21 (part 2) — Live-site check, 404 page, link recheck, 24 articles expanded (Claude, cloud session)
- Network: this session moved to a "KnoxLore research" cloud environment that can reach knoxlore.com, Wikimedia and the 18 most-cited source hosts (KHP, Tennessee Encyclopedia, NPS/NPGallery, Volopedia, TVA, LOC, tn.gov, Knox TN Today, Visit Knoxville, UT digital collections, Wikipedia, hmdb, city site). Other hosts (e.g. www.npshistory.com, knoxfocus, church/business sites) are still unreachable.
- Live site: 30 sampled pages plus CSS/JS/sitemap/robots on knoxlore.com are byte-identical to main. _headers rules verified live with curl -I (nosniff, referrer policy, permissions policy, 7-day photo cache).
- Found and fixed: there was no 404.html, so Cloudflare Pages served the homepage with HTTP 200 for every unknown URL (soft 404s). build.py now writes site/404.html (noindex, no canonical/og:url, links to search, home, guides and featured stories). Validators skip it for canonical/OG checks; validate_v11 checks it exists and is noindex. NOT yet verified live (needs a deploy).
- Source recheck: all 615 cited URLs; 313 reachable hosts were GET-checked (266 OK, 39 bot-check 403s from hmdb/knoxvilletn/loc/tva, 3 nps.gov 500s, 2 rate-limited, 3 confirmed 404). Full results: editorial/source-audit-phase2.json. The 3 confirmed 404s were added to source-audit-confirmed.json (so story pages show "Not reachable at last check"): KHP ?p=58403 (page now private per the WordPress API; used by annies-lucilles and ella-gurus; no public replacement found), the THC Emory Place nomination PDF (first-christian-church), and a THC Courier page (norris-dam-park). 302 URLs on unreachable hosts remain unchecked.
- Articles expanded strictly from their cited sources (quotes machine-checked against the fetched text): marshal-carlos, tyson-house, pigeon-forge-old-mill, roaring-fork (by me); tyson-park, giffin-pool, north-hills, custom-house, belcaro, morganton, fort-loudoun, snowball-riot, park-city, wnox-auditorium, sharps-ridge, immmaculate, fire-memorial, iron-foundry, kerns, bleak-house, lonsdale, paper-box, tennessee-valley-fair, vendome (by four helper agents, each reviewed).
- Corrections found while reading sources:
  - tyson-house: architect is George F. Barber (both the NR nomination and Volopedia), not Charles I. Barber; summary fixed.
  - belcaro: the house was demolished in March 1996 (Knox TN Today, Tumblin 2017); title changed from "Tuscan-inspired" to "an Italianate villa on Black Oak Ridge" (source wording); summary updated.
  - giffin-pool: the 1944/1965 dates came from a reader comment, not the oral history; now marked unverified, summary updated.
  - snowball-riot: the "third death" is not supported by the source (death certificate gives other causes).
  - sharps-ridge, paper-box, wnox-auditorium, kerns, park-city, north-hills, fort-loudoun: smaller corrections listed in the commit; source conflicts are stated in the articles, not resolved by guessing.
- topics.tsv: added the nomination PDFs actually used for kerns, north-hills, park-city and the Lonsdale driving-tour PDF; paper-box summary no longer overstates a radio connection. Readable titles added to editorial/source-titles.json.
- Verified: build, export, validate_phase1, validate_v11 0 errors; seo_audit clean; browser_smoke 0 issues; node --check OK.
- Still short (under ~230 words): about 140 articles. Many cite hosts this environment cannot reach.

## 2026-12-21 — Accessibility and Lighthouse pass (Claude, cloud session)
- Ran axe-core (WCAG 2.0/2.1 A and AA rules) on 27 page types at 390px and 1440px: 0 violations. axe was sanity-checked against a page with planted errors. Its "could not determine" contrast items were the homepage hero (text over a gradient); measured from screenshots with the text hidden, the weakest hero text is about 8:1.
- Ran Lighthouse (mobile, local server) on /, /archive/, /stories/kress-building/, /guides/, /map/. Fixed what it found:
  - Heading order: 23 listing pages jumped from h1 to h3 card titles. build.py page() now inserts a visually hidden h2 (Stories / Events / Reading guides / Experiences) before the first list when that happens; /discovery/ gets "Your next story". No page now skips a heading level.
  - Touch targets: story table-of-contents links were 16px tall; now at least 24px (appended to style-v11.css).
  - Homepage LCP 4.0s -> 2.4s: added site/assets/photos/map1871-640.webp (81 KB, downscaled from the 960px local copy) and a srcset on the hero; recorded as a variant in editorial/local-images.json.
  - CSS cache-buster bumped to ?v=phase1c.
- Result: accessibility 100 on all four re-tested pages; performance 98-100. /map/ scored 92 here only because this sandbox blocks unpkg/OSM (console errors and a layout shift when the map box is hidden); not re-tested with the network.
- Verified: build, export, validate_phase1, validate_v11 0 errors; seo_audit clean; browser_smoke 33 checks 0 issues; node --check on all JS.
- NOT tested: real phones, Safari/Firefox, screen readers, the live site (knoxlore.com not reachable from this sandbox).

## 2026-12-20 (night, part 13) — Morristown, Greeneville, Newport expanded (Claude)
- Each expanded only from its linked web source (Downtown Morristown page; American Battlefield Trust page; City of Newport history page), attributed in the text. PDFs (NPS reports, National Register nominations) were NOT read, so their claims in the older paragraphs are unchanged and unverified by me.
- Newport: the city page contradicts itself (established 1893 vs header "Founded in 1903"; Cocke County 1783 vs the article's 1797 from the General Assembly). The article reports the conflict and states 1797 only as the existing claim; verify against the legislative record.
- Morristown: the page does not give a founding date or use the name Skymart; the article says so. Dollar figures are the page's, unadjusted.
- Greeneville: includes Johnson's enslavement of five people and emancipation dates as stated by the American Battlefield Trust; a second source (NPS) should be added when readable.

## 2026-12-20 (night, part 12) — Douglas Dam and Jonesborough expanded (Claude)
- Douglas Dam (about 127 to 366 words) from TVA's own page: dates, dimensions, reservoir figures, purposes, recreation. TVA gives two capacity figures (111 MW and 182 MW summer) on one page without explanation; the article states both and does not choose. Settlement and displacement history is flagged as still needing local records.
- Jonesborough (about 120 to about 430 words) from the Tennessee Encyclopedia entry: charter, naming, State of Franklin years, incorporation, county seat, historic district buildings, storytelling festival. Facts are attributed to the encyclopedia; State of Franklin dates flagged for specialist verification.
- Readable source titles added. Still short: morristown, greeneville, newport, foothills-parkway, gatlinburg-spaceneedle, marshal-carlos, roaring-fork, chandlers-deli, holy-ghost-church, louis-drive-in, tyson-house, eugenia-williams-house and others.

## 2026-12-20 (night, part 11) — SEO and performance pass (Claude)
- Added qa/seo_audit.py (static audit of site/: titles, descriptions, canonical, h1 count, OG tags, image alt/dimensions/lazy loading, duplicates, sitemap coverage). Baseline: all 414 pages already had titles, descriptions, canonical, one h1, OG tags and sitemap entries, no duplicate titles or descriptions. Found 40 titles over 70 chars and 45 meta descriptions over 170.
- build.py now clips only the <title>, meta description and og:description (titles over 70 chars drop the " | KnoxLore" suffix, then clip at a word boundary; descriptions clip to 160 with an ellipsis). On-page text and JSON-LD keep the full wording. After the change the audit reports no issues.
- Validated all 414 JSON-LD blocks parse and have @type.
- Added site/_headers (written by build.py): nosniff, strict-origin-when-cross-origin referrer policy, Permissions-Policy (geolocation self only, for the optional walks GPS), 7-day cache on /assets/photos/*. No CSP (Leaflet loads from unpkg.com). JS/CSS caching left at the platform default because some files are edited in place without renaming.
- Removed 11 unreferenced old assets (style-v5/v7/v8/v9/v10, app-v4/v7/v10, explore-v5, map-v3, search-index-v7). search-index-v10.json kept (still referenced somewhere in the repo's python).
- Homepage weight checked locally: about 820 KB of images, hero uses fetchpriority=high, below-fold images lazy, CSS 38 KB, JS 8 KB.
- NOT tested: Lighthouse / real Core Web Vitals, whether Cloudflare Pages serves the _headers rules as written (verify with curl -I after deploy), Google Search Console or rich-result validation, mobile network speed.

## 2026-12-20 (night, part 10) — Phase 2: reading-list trails on story pages (Claude)
- Story pages that belong to a curated reading list (116 of 306) now show "Continue this reading list": list title, position (story N of M), and previous/next story links; up to two lists per story. Implemented as a post-step at the end of lists.py (lists are defined after story pages are written); idempotent per build; styles appended to site/assets/style-v11.css.
- Tested: rebuild, validate_phase1 and validate_v11 0 errors (internal links valid), smoke test 0 issues, desktop 1200 and phone 390 render with no overflow, links checked on /stories/staubs/.
- Not done: trails for the other 190 stories (they are in no list; guides cover them), then-and-now (still 2 Market Square pairs; adding pairs needs verified public-domain/open-license same-location photos with credits recorded in editorial/local-images.json, and the sandbox cannot download from Wikimedia Commons).

## 2026-12-20 (night, part 9) — Phase 2: form-service submission (Claude)
- Matt chose a form service. Added editorial/form-config.json (endpoint empty) and build.py/app-v11.js support. Empty endpoint: /submit/ output is byte-identical to before (verified with git diff). With an https endpoint: Send button, optional reply email, required consent checkbox, honeypot, privacy notice, and a "download a draft instead" button.
- Tested in headless Chrome: default mode downloads a draft and sends no requests; with a fake endpoint intercepted (https://forms.example.test, never contacted), consent is required, one POST is made, the honeypot suppresses sending, no JS errors. Config was restored to empty afterward.
- NOT done: choosing a service, real endpoint, real end-to-end submission, privacy/retention wording sign-off by Matt, service-specific field names or CORS behavior. The site is NOT collecting anything yet.
- Phase 2 still open: story trails, richer then-and-now.

## 2026-12-20 (night, part 8) — Phase 2: /lore-map/ fallback (Claude)
- Same fix as /map/: hides the empty map box when Leaflet is unavailable and reports tile failures (site/assets/explore-v10.js, edited directly; build.py does not regenerate it). Tested with unpkg.com blocked at 390 and 1440px: map hidden, message shown, 5 list cards, no JS errors. Tile-error path and normal rendering untested (sandbox cannot reach OSM/unpkg).
- Caveat: the JS filename was not bumped, so visitors with a cached copy may see the old behavior until their cache refreshes.
- Phase 2 still open: story trails, richer then-and-now.

## 2026-12-20 (night, part 7) — Phase 2 planning docs (Claude)
- Added docs/SUBMISSION-WORKFLOW.md and docs/NEWSLETTER-PLAN.md. Both are PROPOSALS awaiting Matt's decisions; no code, form, tracking or data collection was added. /submit/ remains a local draft download.
- Phase 2 still open: story trails, richer then-and-now, /lore-map/ fallback (same pattern as /map/ in explore.py).

## 2026-12-20 (night, part 6) — Phase 2: search relevance (Claude)
- /archive/ search now ranks matches when a query is present and the sort is "Editorial order": title word match first, then summary/card text, then full-text-only hits. Other sort choices are unchanged; clearing the query restores editorial order. Edited site/assets/app-v11.js directly (build.py does not generate it; verified a rebuild keeps the edit).
- Tested in headless Chrome: "market", "jazz", "kress building" return title matches first and in non-increasing score order; nonsense query returns 0; clearing returns all 306; no JS errors; smoke test 0 issues.
- Not done: synonyms/typo tolerance, searching from the homepage box, weighting by confidence level. Mobile touch behavior untested.

## 2026-12-20 (night, part 5) — Phase 2: map fallback (Claude)
- /map/: if Leaflet fails to load, the empty grey map box is now hidden (it was left visible) and the existing status message points to the location list, which already lists all 17 places. Added a tileerror handler that says so if OpenStreetMap tiles fail. Script renamed map-v3.js to map-v4.js (generated by build.py; old file left in site/ unused).
- Tested: headless Chrome with unpkg.com blocked at 390 and 1440px: map hidden, message shown, 17 list cards, no JS errors; node --check passes; smoke test 0 issues.
- NOT tested: tile-error path and normal Leaflet rendering (sandbox cannot reach unpkg or OSM); /lore-map/ has the same pattern in explore.py and was not changed yet.
- Phase 2 still open: search relevance (app-v11.js uses simple includes matching), story trails, richer then-and-now, newsletter plan document (no live collection), submission workflow doc.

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

## 2026-12-21 (part 15) — overnight content push

- Home page subject and decade tiles now carry credited photo backgrounds.
- 140 new stories across fourteen rounds (Knoxville History Project, Tennessee Encyclopedia, NPS/National Register sources); site now 526 stories.
- About 100 short articles expanded from their cited sources plus new ones; source conflicts stated in text (e.g. Kuwohi tower 1955/1959, convict-lease end 1895/1896, Pizza Palace 1960/1961).
- Ed Westcott story rewritten from three sources; Howell Nurseries set to 44 acres per the garden; Emory Place postmaster named James J. Ashe (Matt's call).
- Civic Coliseum wording changed to KHP's exact phrase ("without regard to social segregation").
- Stories drafted with Wikipedia as a source were re-sourced or dropped; relative source URLs in eight Tennessee Encyclopedia stories fixed.
- Wikimedia Commons lead photos added for further stories.
- Six Ed Westcott public-domain wartime Oak Ridge photos added (Wikimedia Commons, PD federal work).

## 2026-12-22 (overnight session, on branch claude/bold-cori-cis7wt, not yet on main)
Full account: `docs/history/MORNING_REPORT.md` and `docs/history/OVERNIGHT_PROGRESS.md`.
- New design (type, layout, home page, story pages, maps, forms, footer), new pages (`/short-history/`, `/questions/`, `/lore-map/`, `/latest/`, trust pages), This Day almanac, quiz bank, RSS.
- New and expanded stories; every source link checked; image credits audited; 73 stories given a photograph by the image pass.
- Forms: email through a private Worker with visitor Reply-To. Mock-tested only; needs one live test after publishing.
- `typography.py` curls quotation marks in visible text at build time. Keep typing straight quotes in `editorial/`.
- Correction: detail added to 52 stories without its sources open was withdrawn, checked, and restored only where supported.

## 2026-12-22 (late evening) — three rewrites and one correction

- Rewrote Walland Bridge, Walker Mill and the Apple Devil in the site's narrative style, with added sources for the last two.
- Otis Stephens: his obituary gives his law degree as UT, 1983; the page now states this beside the Harvard claim.
- Drafts of six other stories were dropped because main already held newer expansions of the same pages.
- The build removed 43 generated text share cards for stories that now have photographs. No page refers to them.

## 2026-12-28 (part 43) — real lead photos and map pins

- 8 stories lead with a real photo in place of a map; all reuse pictures already recorded in the archive.
- 3 map pins added from National Register nomination forms.
- Published with Matt's OK.
