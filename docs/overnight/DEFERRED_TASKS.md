# Deferred, and what needs Matt

## December 26

Settled, ignore the older lines below: walland-bridge closing date (county replaced it in 1963; whether it still stands is open), road-of-remembrance byline, sanderson-case stabbing sentence (not in the story).

**For Matt**
- **15 dead source links** (404 or 410), left in place: suttree-landing and johnsons-south-side-racetrack (tn.gov PDF), vendome (AOL), womens-basketball-hof (AOL), john-hendrix (AOL), blue-circle-hamburgers (tnvacation), clover-hill-mill (two real estate listings), gallows-reanimation (Substack), blue-cat (teknovation), carousel-theatre (UT tech rider), butcher-bank-collapse (federal court PDF), black-history-upper-cumberland-plateau (Independent Herald), carson-brewer (Fontana library), knoxville-footraces (Sports Illustrated and stlshof). Several claims now rest on a dead page alone; the list by claim is in `docs/overnight/session-notes/2026-12-26.md`. The Internet Archive has snapshots of some, but web.archive.org is blocked by the cloud environment's network policy.
- **Picture rights (checked):** data.gov's USDA record marks NAIP imagery (2003–2023) public domain, and the two 1953 maps are government publications, so the "proprietary" note from the earlier round came from a third-party catalog only. USDA's metadata asks to be credited and names its FPAC Business Center; the site's aerials credit "USDA National Agriculture Imagery Program". Your call whether to lengthen that credit on all of them.
- **Calendar, Peter Staub (02-22):** no source for the day was opened apart from Wikipedia and copies of it. Confirm it or remove the line.
- **Removed calendar entries:** 11-24 old-city-hall (same dedication as the 11-12 entry; the school says November 12, the National Register form says November 24) and 09-01 free-state-of-scott (the story never mentions that company).
- **Earlier sessions and bot checks:** some earlier agents read Knoxville History Project pages through a second fetch tool after the site showed a bot check. Decide whether that is acceptable.

**Still open**
- Calendar days with no source opened: swiss-knoxville (02-22), ijams (06-12), hiram-chamberlain (08-06), pittman-center (08-15; the town's page gives 1920 for the opening, the National Register nomination 1921), jackson-sevier-feud (10-17).
- henry-timberlake (09-30) rests on a handwritten date beside a pasted death notice; the story and calendar say so.
- knoxville-freshet (10-13): a History Project column supports the day; a later column that says an 1873 paper announced October 7 was not located.
- oliver-springs (11-02): a 1936 study says "Sunday night, November 2", but that Sunday was November 1.
- immmaculate (07-04): Knoxville's first train is July 4, 1855 in some stories and late June in others.
- Court claims about people whose families may be living, unverified: butcher-bank-collapse (the 1985 guilty pleas, Jake Butcher's 20-year term and the paroles; its sources are blocked or gone).
- Court claims with no checkable source: kid-curry, william-yardley, afro-american-league-1891, paul-y-anderson, mountain-dew.
- Quotations: only part were checked against sources. Not found in what could be opened: sit-ins, peabody, valentines-day-knoxville, steamed-hoagies, manning and a few others (mostly blocked sources; not treated as errors). mayo-seed-company's "real standard of the Knoxville Market" needs a look at the catalog page image.
- Dead links: womens-basketball-hof (1996 takeover, quote, land and opening details) and butcher-bank-collapse (the February 8, 1983 sealed order) still rest on a dead page alone.
- Small disagreements not settled: state-of-franklin (Sevier out on bail, or rescued), jgm-ramsey (which papers were lost), mcclung-survey (eight lots held back, six accounted for), silent-film-knoxville (first movie against first known motion pictures), cal-johnson against old-city (first Black movie theater, 1907 or 1908), Maude or Maud Powell, Keelin or Keelan, the Fleet Prison sentence in attakullakulla-london-1730.
- first-methodist: Ford's organization is dated July 8, 1866 (Knoxville Focus) and June 1866 (Rule, 1900); the story gives both.
- mcclung-company: McClung, Powell & Co. is dated 1882 in the story and 1880 by Rule; the story gives both. The tngenweb biography could not be reopened (error 406).
- From the older lists below, settled: the Knoxville Journal's last daily issue (December 31, 1991) and the date the Norman Thomas talk was given (February 15, 1934). Already fixed in the stories: the Carousel/Jenny Boyd Theatre, Fort Southwest Point, Tanner 1937/38, Fraterville 87/89 and convict leasing 1895/96.

## Needs you
1. **Publish.** Everything is on the branch `claude/bold-cori-cis7wt`. Merging it into `main` publishes it in about two minutes.
2. **Then test the forms once for real.** Steps are in `docs/SUBMISSION-WORKFLOW.md`. The code passes mocked tests and the email route is set up, but no message has been sent to a real inbox.
3. **Read the pages that speak for you:** `/privacy/`, `/terms/`, `/editorial-standards/` (it says AI tools help with research and drafting) and `/about/`.
4. **DMARC** for knoxlore.com is set to monitor only (`p=none`). Tighten it once mail has been flowing for a few weeks.

## Facts to settle
Sources disagree, and the stories say so. The full list is `EDITORIAL_NOTES.md`. The ones most worth a trip to the McClung Collection:
George Masa's cause of death; who negotiated for Watauga; the death toll in 1919; Regas's closing year; the Journal's closing year; when Drury Armstrong built Crescent Bend; whether H. H. Richardson had a hand in an earlier First Methodist church; Cas Walker's tax case; where the Farragut Hotel's opening falls, 1919 or 1920.

## Held back
- `held/johnson-city-little-chicago.txt`: a draft on Johnson City's nickname. No readable source for the nickname itself, so it is not on the site.

## Blocked here
- Sites this environment cannot open: wbir.com's `www` address, wjhl.com, knoxnews.com, visitknoxville.com, hmdb.org, utdailybeacon.com, smithsonianmag.com, lib.utk.edu and others. Stories that lean on them are marked in the notes.
- Not testable here: real phones, Safari, Firefox, screen readers, map tiles.

## Story facts to confirm (added 04:20 ET)
- **Carousel Theatre:** search results say UT replaced it with the Jenny Boyd Theatre on the same site, dedicated Nov. 7, 2025. The university's pages (news.utk.edu, our.tennessee.edu, theatre.utk.edu) are blocked here, so I could not read them. The story is in the past tense and stops at 2019. Please confirm and add the ending.
- **Alcoa, July 7, 1937:** the account follows a 1970 union-history thesis based mostly on union interviews and says so. Worth a careful read.
- **Smokies dedication, 1940:** the crowd figure and the motorcade come from a UNC page that could not be reopened.
- **Vendome:** no openable source gives the architect, builder or reason it came down.
- **Andrew Johnson Hotel, Staub's Theatre, Carter Mansion, Sevierville:** sources disagree on dates; each story states the disagreement or uses the better-supported date. Details in the source notes document.

## More facts to confirm (added 05:10 ET)
- **Dandridge winter battle:** one encyclopedia page misdates it. The story uses January 1864.
- **James Tanner and the banded woodpecker:** sources give both 1937 and 1938.
- **Rodgers' first automobile:** "about 1899" is as close as the sources get.
- **Andy Holt and Dick Gregory:** accounts differ on who formally refused the 1968 invitation.
- **Fort Southwest Point:** reported to have become a state park in July 2026. Worth a call before relying on it.
- **Fraterville graves:** 89 and 87 are both in print for the circle at Leach Cemetery.
- **Convict leasing:** ended 1895 or 1896 depending on the source.
- **Coal Creek Miners Museum and Fire Station No. 5:** present-day hours and use not confirmed.
- **Fort Sanders Hall:** the last source is from 2015. What stands there now is not stated in the story.
- **Bearden Christian Church:** status after 2024 not confirmed.
- **Lenoir City car works strike:** the man who died is not named in any source we could open.
- **Staub's Theatre corner:** sources differ on southeast or southwest.
- **Map pins:** the McGhee house and Montvale/Tate pins are approximate (Tate Springs only for the second). A few coordinates were taken from Wikipedia; no historical fact was.

## Quotations to look at by eye (added 06:20 ET)
A script looked for about 1,500 quotations from the changed stories in their sources and in the texts read overnight. Those it missed among tonight's additions were then looked up by hand. Two are still untraced because the sources are scans that could not be searched here:
- `elizabethton-rayon-strikes-1929`: "partisan in their peace efforts, favoring the plants." (Holly thesis, trace.tennessee.edu)
- `wildman`: "as agile as a cat" (newspaper of December 15, 1869, loc.gov)

## Added December 23, 2026
- The 11 drafts in `held/unfinished-batch-8/` were finished and published on the work branch (December 23, later).
- Facts to confirm are in `REPORT-2026-12-23.md`.
- Still report-like: Lincoln Park Methodist, Starr family, UT land grant and Knoxville College, Morristown College, Burrville/Clinton, Robertsville, Norris Dam park, Mountain View and Morningside, Ewing Gallery.

## Morning check, December 24, 2026

50 quotations added overnight were compared with their source pages: 47 match word for word. Three sat on pages that would not open (cal-johnson racetrack at WBIR, a Carson Brewer folder in the UT catalog, the Library of Congress title in dodson-house-paris-1900) and were turned into plain statements.

**Settled, ignore the older lines below:** snowball-riot (a later first-person account says a grand jury declined to send the driver to trial), south-haven airport date (city took the field over in November 1929, named it in 1930), dodson-house-paris-1900 commission (November 15, 1899), pattie-boyd attribution, quotations in general.

**Still open**
- snowball-riot: the driver's name (William Douglas Willett, or Walter D. Willett Jr. in Volopedia) needs a 1965 newspaper. The grand jury line rests on one account.
- knoxville-giants: 1921 and 1922 finishes. double-v-knoxville-homefront: claims from the thesis. sultana-monument: Hodges, Hill and Varnell.
- william-b-scott: earlier papers; a second source for the January 11, 1905 expulsion.
- sw-cafeteria: year of the Goss protest (1997 or 1998) and the architects. fouche-block: wing in 2003 or 2004.
- vendome: the 1940 columnist's sentence, the 1942 demolition, where the accident was. Coburn's visit is 1902 in knoxville-shakespeare and 1904 in vendome.
- battle-of-beans-station: Union losses by kind. julia-marcum: place of death. colonial-hotel and womans-building: details that rest only on the History Project.
- riviera-opening-1920: "Marley and Young" is probably Manley. carousel-theatre: the 2026 opening. trolley-416: the replica truck rests on one blog.
- downtown-dead-1978: UT's $6 million in 1992 and the fast-food line. rankin-restaurant: Long's since 1956. blue-circle-hamburgers: 2019 to 2025 dates.
- wnox and wnox-auditorium: the change to Top 40 is given as 1963; wivk-radio implies WNOX already played it by 1961. Wikipedia says only "the 1960s".
- fire-station-no-5: opening given as 1907, 1909 or 1912. knoxville-footraces: track in 1966 or 1967. christmas-1924: the Smokies record.
- john-hendrix: the AOL article listed as a source now opens on an error page. womens-basketball-hof: the News Sentinel link may be dead.
- murderers-hollow-kingston-road: the quoted passage is on knoxvillehistoryproject.org/bearden-history-community-discussion/, not yet listed as a source.
- Not compared with any source this time: downtown-bowling-alleys, carson-brewer. Only partly: vestal, speedway, wrol-tv-1953, sharps-ridge, magnolia-avenue, suttree-landing, clover-hill-mill, riviera-opening-1920, neubert-springs, street-photographers.

## Added December 24, 2026 (overnight): facts still open, by story

Each line says what is missing, where it was looked for and what to try next. `fox-case` (319 words) and `brown-case` (381) are the shortest stories on the site and were left alone: nothing more has been published. New facts tonight were read through a page-reading tool that returns summaries and short quotes, so spot-check quotations against the pages.

- **earl-terrell:** Only three short pieces exist online. Searched for an obituary, News Sentinel coverage and the state veterans cemetery list (no Waymon Earl Terrell in it). Next: ask the East Tennessee History Center who gave the bike, who made the memorial sculpture and where he is buried.
- **quarry-case:** The city list URL that opens is the .../unsolved_murder_cases/1960s/ page. Police and Crime Stoppers also mention an older wound of Marie's; left out as a private medical detail that adds nothing. 1969 newspaper coverage not found online.
- **fox-case:** The sheriff profile is still the only source found. Next: June 1980 Knoxville Journal or News-Sentinel on microfilm at the McClung Collection.
- **sanderson-case:** The stabbing finding rests on WVMT radio alone, which interviewed Chris Thomas of the forensic center; police say only homicide, and AP says Thomas declined to give the cause. Drop that sentence if the owner wants police wording only. Police say exit ramp; county, WVLT and WBIR say entrance ramp or just ramp; police wording kept. WATE pages would not open.
- **brown-case:** Rechecked the sheriff list: it supports the story as written. The page also prints a last home address, the exact address where she was found and the manner of death; left out on purpose. No news coverage found. Next: July 1985 newspapers on microfilm.
- **headless-sevier-statue:** Two listed sources (tnmagazine.org/?p=10027 and posterityproject 2010/03) say nothing about the statue; they cover only Sevier's grave. The 2010 Metro Pulse interview itself was not found, only quoted by others.
- **john-hendrix:** Longer than the usual +350 because the 2024 coverage of the great-grandson's book filled in his life; trim the Curtis and grave paragraphs first if needed. The passage on Ethel concerns alleged violence to a child, stated as the great-grandson's belief as published; owner may want to look at it. Aslinger's book itself not seen.
- **apple-devil:** No 1960s newspaper report found. Not opened: the 2002, 2011 and 2017 books. Next: ask the Pocahontas Times in Marlinton whether its 1960s files mention apple devils.
- **walland-bridge:** No source on the bridge's condition after 1989, or the date it closed. TDOT chapter6a Table VI-01 has row 98 'Blount 05-NonHighway-1 Little River 1918 3 Closed Spandrel Arches', almost certainly this bridge, but the text entry was not found. Try the rest of chapter 6 and Blount County Public Library.
- **neubert-springs:** Neely's 1930s dances sit awkwardly with KnoxTNToday's 1924 hotel fire (text says so plainly). Still missing: hotel opening date, size, who bought it. Searches found nothing more; try McClung Collection and old newspapers.
- **sanford-arboretum:** That the two Sanfords were brothers rests on identical parents in two Who's Who entries on TNGenWeb; no page opened says 'brother'. UT calls the later development Boxwood Park, Neely Boxwood Square (kept). Species list would need the UT record books (MS.0638); the online inventory page was empty.
- **walland-power-plant:** smokymountains.org says the power plant itself burned in 1931; the nomination (surveyed 1988, empty and unaltered) shows that is wrong, so it was not used. Whether the building still stands today was not found.
- **riverdale-school:** 1985 (planning commission) and 1986 (Dickens) both given. Not found: whether the 1997 apartment plan happened or what is there now. Try Knox County property records or Knox Heritage.
- **clover-hill-mill:** Living owners and the asking price left out on purpose. Listing pages will expire, and whether it sold is unknown. Listing calls the mill operational but gives no last milling date. The mill's own page (blountweb.com) did not load.
- **fire-station-no-5:** Catalog year is 1907 (nomination); the city, Clio and News Sentinel all say opened May 23, 1909, so the owner may prefer 1909. City department history also says stations 5, 6 and 19 closed during part of 1984-85, which clashes with the 1981-1988 closure; left out of the text.
- **suttree-landing:** City pages give the park's size as 7.5, 8, 8.25 and 8.3 acres; the existing 'about seven and a half' was kept. Names of the old firms on the site not found; the TDEC brownfield agreement linked from the city page may have them. The $746,730 is in a 'requested' column on the award announcement.
- **carson-brewer:** Still no text of a column opened. The 1.5-foot column collection (MS, UT Special Collections, scout resource 817) could be read in person. Two folder pages (53175, 52697) would not load. Tried NPCA May 1967, Now & Then 1995 and an NPS interview for mentions: none.
- **pattie-boyd:** Small gain only. Searches for the Jones will case (state supreme court, about 1931-32), Ole Bull Jones, the Chota farm's later history and Boyd's obituary found nothing openable. Next: News Sentinel June 25, 1931 and Journal Oct. 15, 1932 on microfilm at the McClung Collection. The history project's page credits the 2017 profile and the 2022 reply to Nicole Stahl; the story just says 'the author'.
- **dashiell-hammett-finsterwald:** Perelman's own text (The Last Laugh, 1981) was not found online to check; the tale still rests on Neely's 2002 column. Next: a library copy of The Last Laugh.
- **berry-hall:** Nothing found on what research was done in the building or who ran the Experiment Station there. Next: UT Special Collections, Engineering Experiment Station bulletins. '32 times' is my arithmetic (228,000 / 7,140 = 31.9). $129 million is the announced plan, not a final cost.
- **knoxville-footraces:** Expo start year: the club's race page says 1977, the history project says 1978, and WBIR's '44th time' in 2021 fits 1978; 1978 kept. Tom Black schooling: the history project has him organizing a team at Hiwassee College, the Rohe site says he had only a high school education; left as is. Papers Past's May 1974 wire story sat behind a bot check and was left alone.
- **street-photographers:** No second Knoxville source found. The Milwaukee paragraph is there because it answers the section's question; cut it if you want Knoxville only. Next: Bert Vincent's March 1945 and 1947 columns and the December 1941 council report, on microfilm at the McClung Collection.
- **road-of-remembrance:** Byline question: the story says Jack Neely found the photograph and asked around Bearden, but the page as served credits Nicole Stahl (she is also the site's poster, and other Neely pieces show her name). Left unchanged; someone should check the signature. Which mayor was Susie Johnston's uncle is not named. Next: November 1925 Journal and Sentinel on microfilm.
- **ali-akbar-artist:** No obituary, maker of the documentary, or second account of his life found. Next: Metro Pulse, late 2009 and early 2010; Bill McGowan's book.
- **dodson-house-paris-1900:** loc.gov item 2001705863 (Mr. Dodson, jeweller; good picture lead, companion to the house photo) and 2001705799 (house) would not open here, nor the Manning house, item 2001705888. Open them in a browser for photographer and call number. Where the Dodsons went after 1913 not found. All pages were read through WebFetch because the shell cannot reach them, so quotes are as WebFetch returned them.
- **riviera-opening-1920:** Organ details rest on Cinema Treasures contributors citing Wurlitzer lists. "Marley and Young" may be a misprint for Manley and Young, the Knoxville firm named in medical-arts-building and newport; left as is because the dissertation PDF did not open as text. Cinema Treasures also says Simpson took over in 1950, against the story's Wilby running it into the early 1960s. Exact opening date and opening-day film not found; try the December 1920 Journal and Sentinel. All pages were read through WebFetch because the shell cannot reach them, so quotes are as WebFetch returned them.
- **oakwood-store-shootout-1908:** No trial, sentence or later life found for Hatfield, the boys or Stallings (searched; Neely does not say). Try the Knoxville Sentinel and Journal, February to June 1908. All pages were read through WebFetch because the shell cannot reach them, so quotes are as WebFetch returned them.
- **christmas-1916:** DAHR marks the 1916 recording date unconfirmed. Neely does not say whether the Topeka veteran died. Fate of the T.L. Brown not found; try the steamboat collection in UT Special Collections (scout.lib.utk.edu resource 698). All pages were read through WebFetch because the shell cannot reach them, so quotes are as WebFetch returned them.
- **christmas-1924:** WNAV/WFBC/WNOX origins still conflict between sources; First Baptist Church records or Commerce Department radio lists for 1921 to 1925 would settle it. All pages were read through WebFetch because the shell cannot reach them, so quotes are as WebFetch returned them.
- **knoxville-christmas-parades:** Confirm Shanklin or Franklin with TAMIS. 2025 is written as planned; no report of the event itself opened, and nothing on December 2026 was checked. The city called 2015 the 43rd parade and 2017 the 45th, which does not fit a 50th in 2023. All pages were read through WebFetch because the shell cannot reach them, so quotes are as WebFetch returned them.
- **market-square-december-1900:** The exact Saturday is not stated (December 15 is likeliest; try the Journal and Tribune, December 16 to 20, 1900). Children: 11 here and at the History Project, 10 in a 1997 Neely column. The History Project says a hotel is planned for the Walnut Street site. All pages were read through WebFetch because the shell cannot reach them, so quotes are as WebFetch returned them.
- **blue-cat:** Closing date of Blue Cats not found (after August 2007). Nothing found on what is on the lot after April 2024. Neely calls the lost Armour building next door a 1940 rebuild; WBIR dates 115 East Jackson to about 1890. The year 1998 for Neptune comes from the issue path and the weekday match (February 28 was a Saturday). All pages were read through WebFetch because the shell cannot reach them, so quotes are as WebFetch returned them.
- **vendome:** Knoxville Lost and Found (a blog, no sources named) also gives: 417 W. Clinch, opened January 1890, cost $150,000, investors Herman G. Bayless, Lewis K. Burns and William J. Berg, architects Beaver and Hoffmeister, 60-plus rooms, parking lot since 1942. Left out of the story; confirm in 1889-90 newspapers or the McClung Collection. Brown gives no source for 1942 and puts the Vendome across from the YWCA; KHP says across from the YMCA. The YMCA/YWCA point needs a map check. knoxville-shakespeare says Coburn took up residence in 1902; Brown has him arriving in 1904.
- **murderers-hollow-kingston-road:** Only Neely's 2001 column (from Peters's 1894 series) covers the Young case; no court record or other account turned up. Try the Knox County Archives for 1827 circuit court minutes and the Knoxville Journal, 1894, 'An Historic Highway'. The Ebenezer article names T. L. Peters as postmaster appointed in 1905; Neely calls W. D. Peters postmaster later. Not necessarily a conflict.
- **downtown-bowling-alleys:** A photo caption in the 2015 Urban Guy post says Kevin Wright; the text says Kevin Rice throughout. WBIR's 1,250 square feet cannot be right for 11 lanes (Urban Guy says about 12,000), so no size given. Nothing new found on the Bowlitorium, Commerce Avenue or the Knoxville Bowling Center beyond the KHP page; try city directories and the McClung photo collection. Current (2026) status of Maple Hall not confirmed.
- **national-campground-greenback:** Nothing newer than September 2020 found; check The Daily Times (Maryville) for 2023 (150th year) and 2026. NPS nomination text was not reopened.
- **blue-circle-hamburgers:** The McClung Collection has a digital 'Blue Circle Collection' (cmdc.knoxlib.org, p16311coll16) that needs a script-running browser: likely photos and store list. A commercial listing titled 'former Blue Circle' exists on Crexi but showed no details. Herald Courier pages redirect to a paid gateway, not opened. Closing date of the Elizabethton branch not found. Knox TN Today spells the buyer Womecto and has it bankrupt in 1975; story unchanged.
- **johnsons-south-side-racetrack:** WBIR does not make clear which track King meant, so the story says 'one of his tracks'. WBIR also places the south track at the East Tennessee Packing Company site; KHP says the packing company set up just east of the Gay Street bridge in the early 1890s, while the track was running, so left out. KHP implies the fatal race was at the 1881 fair, but the gunfight was in October 1882. suttree-landing says about seven and a half acres; the city's 2016 release says 8 1/4 and the state 8. Next: the 1895 city map at the McClung Collection for a picture.
- **knoxville-greenways:** Year changed from 1970s to 1973 on the city's 2023 release. City pages open through WebFetch though they refused curl earlier. The city's own greenways page now says over 125 miles of paved and natural trails; not used because the counting differs. Skelton's death or current status not checked.
- **oliver-king-cockfight-1899:** What became of the boat after January 1900 not found; try the UT steamboat photographs (MS-1804), the Knoxville Journal of December 30-31, 1899 and January 1900, and government merchant vessel lists. Rule's history also names King as owner of the Dixie, a new boat built in Knoxville. Not stated anywhere that the 1888 boat was the Oliver King itself, so the story does not say it.
- **wayland-stereographs:** The summary ('took more than 300 pictures of Knoxville') has the same problem. Suggested: 'Columbus Wayland built staircases for a living, and left more than 300 pictures, most of them his own, that seem to stand up off the card.' The library page also gives his dates (1868-1950), says he was of South Knoxville, and lists pictures of Theodore Roosevelt, Taft, Alvin York and Brunswick, Georgia, so not every card shows Knoxville.
- **ymca-spy:** Three searches (Othmer with FBI, Norfolk, Camp Pendleton, Pyramidon, Trenton, Bund, Felt) gave only the Knoxville History Project article and its podcast. A federal counterintelligence history chapter at irp.fas.org was opened and does not mention Othmer. Try next: Mark Felt's memoir 'A G-Man's Life' (2006), which the story quotes; Norfolk Virginian-Pilot and New York Times, July-August 1944; Trenton newspapers.
- **snowball-riot:** Conflicts to settle from 1965 newspapers, not changed: (1) the driver is William Douglas Willett in the story and Walter D. Willett Jr. of Greeneville in Volopedia; (2) Volopedia says Yow died of a skull fracture, while the story relies on the death certificate Neely found, which looks like the better evidence; (3) the story never says how the case ended. A 2014 blog post by a former UT student (bcyesteryear.com/?p=661) says the grand jury declined to send the driver to trial, on self-defense grounds. Confirm in a February-March 1965 newspaper before adding it.
- **knoxville-suffrage-delegation-1920:** It does not name Harris or Wade. A second Knoxville History Project publication, the 'Women of the Suffrage Era' guide researched largely by Laura Still, says the delegation 'including Joe Harris and Joe E. Wade, voted in favor of suffrage' and describes the September banquet at the Lyceum, but it is the same publisher as the first source: https://knoxvillehistoryproject.org/wordpress/wp-content/uploads/2026/04/Women-of-the-Suffrage-Era-Final-Aug-16.pdf. That guide says two of the three men spoke at the banquet; the story mentions only Burn's speech. Still wanted: the 1920 House Journal, pages 91-92 (cited in 2019 Senate Joint Resolution 8026), which should print the full roll.
- **middlebrook-ghost-1894:** One search. It returned another Knoxville History Project page (https://knoxvillehistoryproject.org/?p=51585) that may retell the tale, but the fetch limit ran out before it could be opened. Best next step: the Knoxville Tribune, summer 1894, on newspapers.com or microfilm at the McClung Collection.
- **fire-memorial:** Small conflicts, not changed: the city release calls the slab granite (story: marble), the finder Billy Wood (story: Billy Woods), and says the monument was erected in 1904 (the city's own history page and the story say unveiled July 1905). The history page puts the fire in January 1904, but the slab itself says February 2. The release adds that a drunk driver hit the base in 1943, that the old base had eight sides, and that the current monument lists 18 firefighters.
- **beaumont:** No independent source for the 1898 camp, the gambling, the 1906 founding or the school. One real-estate listing title names a subdivision 'Doll Mynderse & Brownlee 4th Add', which suggests a man named Brownlee was also a partner, at least in a later addition; check a Knox County plat. The other copies of the driving tour are the same document. KCDC also opened 76 new apartments nearby, The Overlook at Beaumont, on January 14, 2026. Unopened lead: the city page for Frajan Campbell Park. The status of the 444 units added in 1953 was not established.
- **john-mcpherson-hanging-1908:** Conflict, not changed: the library says he was captured in West Virginia, the story says Radford, Virginia. A 1907 newspaper would settle it. The library page can supply facts the story lacks: the address, 128 S. Florida Street; the exact date of the hanging; the claim that he was the last person legally hanged in the county; the doctor killed in 1897, Thomas Pickens; the doctor on the road, Joseph Wardell, who was assaulted and lost his horse and buggy; and that Dr. McPherson got 10 years as an accomplice in Walker's murder and was acquitted in Smith's death.
- **conjure:** Two searches gave only the Knoxville History Project article and its podcast. Next: Bert Vincent's News-Sentinel columns, or his collected books, and the 1935 death certificate through the Tennessee State Library.
- **fort-anderson-militia-hill:** The foundation also looks after the site, so this is only partly independent of the nomination. Conflicts, not changed: the marker and foundation call Anderson a colonel, not a captain; the foundation dates the troops' arrival to January 1892, the story to December 1891. The foundation's Legacy2 page says the soldiers killed on the march over Walden Ridge were probably hit by their own side's fire, which the story does not mention. A state news release and the full nomination PDF turned up in search but were not opened (fetch limit). NOT put on the map: it is an archaeological site that relic hunters have already looted.
- **lincoln-park-methodist-church:** It does not cover the 1926 building, the girl's pennies or the diamond chip. New fact worth adding after 'The church they built is still on Pershing Street, with two-story columns across the front.': 'The congregation merged with Lynnwood United Methodist in 2022, and is called Lincoln Park-Lynnwood now.' Support: 'In 2022, we merged with Lynnwood United Methodist Church.' The direct PDF of the nomination is https://npgallery.nps.gov/GetAsset/64d1e04a-2ee0-4600-996c-66ecd89a2615
- **robinson-mill-loudon:** Nothing independent on 1849, the Holstons or the machinery. Two leads found but not opened (fetch limit): the state transportation department's mill study, https://rosap.ntl.bts.gov/view/dot/37345/dot_37345_DS1.pdf, and https://millpictures.com/mills.php?millid=1927. The Loudon County TNGenWeb mills page has only a heading, 'Robinson's Mills (1825-1849)'. The story does not say whether the mill still runs or stands today; the search did not settle it.
- **arbeely-family:** This page says Najib graduated from Maryville College in 1884 and that Fadlallah died in 1892; the story has neither. It spells the father Youssef (Joseph). On 'It isn't certain that they ever went to the fair': Orthodox History (https://www.orthodoxhistory.org/?p=1373) reports the eldest son's interview in the St. Louis Globe-Democrat, July 22, 1880, as saying the family spent a few days in Paris before sailing, and calls the father a clergyman and physician. Worth reading that interview before changing the line. Mary Arbeely's stone was not confirmed in a second source.
- **south-haven:** That article says the city bought and renamed the airfield in 1930; the story says McGhee Tyson opened there in 1929. Check before changing. The dairy, the distillery and the 1928 South Knoxville airport site were not confirmed anywhere else. On the graves: an amateur Knoxville history site citing Find a Grave (https://sites.google.com/site/tnhistoryproject/home/1820s/1822-white-or-white-baker-cemetery) confirms Moses White, 1775-1830, son of James White, but lists two children buried there in 1822, so his may not be the oldest grave. The city's park page confirms Mary James Park at 1825 McClung Avenue.
- **june-music-festival-1889:** The 2015 article names the pianist, Adele aus der Ohe, whom the story leaves unnamed, and another cellist, Giuseppe Campanari. No independent source found for the festival in two searches. Next: Knoxville Journal, Tribune and Sentinel, June 1889; Musical Courier, June 1889.
- **edward-maynard-grand-turk:** SERIOUS CONFLICT, needs a person to look: the same entry says 'Maynard's remains were repatriated, and he is buried in Knoxville, Tennessee', at Old Gray. The story and its summary say he is not under the stone, because British law kept the family from bringing him home. The association cites Find a Grave, which may simply assume a burial from the stone, so I would not change the story on this alone. Ask Old Gray Cemetery whether its burial register has him. The entry also gives his wife's full name, Eliza Jane Harper, and an 1866 wedding.
- **norman-thomas-1934:** The exact date is still missing: KHP says only a warm Thursday evening in late winter 1934, the day the new federal courthouse on Main Street was dedicated. The courthouse dedication date (GSA or National Register file) would fix it. The attendance is not given. KHP spells the sponsor 'League of Industrial Democracy'; the story uses the group's own form, 'for'. Next: News-Sentinel and Journal for that week at the McClung Collection.
- **carousel-theatre:** The last play staged in the Carousel is unsettled. Knox TN Today (June 9, 2022) billed Something Rotten as the final run, but an Arts Knoxville review calls She Kills Monsters the Carousel's finale (seen only as a search title, not opened). Next: https://artsknoxville.com/tag/she-kills-monsters/ and https://theatre.utk.edu/she-kills-monsters/. UT's alumni page (our.tennessee.edu) appears to date the dedication April 10, 2026, against the Daily Beacon's Nov. 7 and a UT news page dated Nov. 10, 2025; the story uses November 2025. The UT news page would not open (redirect loop). $20 million is the January 2024 figure, not a confirmed final cost.
- **smallpox-camp-east-knoxville:** Still missing: when the camp closed, what became of the buildings, and whether any graves were moved. Neely (2001) did not know. No burial register found. Next: Carson Brewer's 1978 News-Sentinel column on William Frost, City Council minutes for 1903 and 1928, and the 1983 sale coverage. The 1873 item is from a transcription of William Rule's history (p. 112) on a county genealogy page.
- **rankin-restaurant:** Not confirmed whether Twisters opened at 2200 N. Central in 2022 or is still there; directory pages list 'The Diner at Twisters' but none was opened. Still missing: Dot Rankin's own story and the Rankin family's first names in 1954. Try Knoxville city directories 1947-55, a Dot Rankin obituary, and Metro Pulse's archive for Neely's column.
- **trolley-416:** Sources differ on retirement: the historical society and the Illinois museum say 1937-39 for cars 408-423, Seashore says 1947 for 410 (now stated in the story). The Hicks Car Works post gives 416 a 1922 build date and 1947 retirement, against 1925 and 1937-39 elsewhere; not used. Not confirmed: whether Knoxville 379/381 still runs in Iowa today. Try the Midwest Electric Railway page at oldthreshers.com and the 50-year article at southeastiowaunion.com (found, not opened, fetch limit).
- **chesterfield-mascot:** The house and the Legg-England House are well apart on the pike (9625 Old Rutledge Pike and 8010 Rutledge Pike). Still missing: the date the Arnolds sold to Jim Henry Vineyard, Dr. Arnold's dates and family, what became of the Nicelys' museum. Searches for Arnold and Nicely genealogy, cemetery and mill records found nothing on point. Try Knox County Deed Book 191 (cited in the nomination), Laura Luttrell's and Nannie Lee Hicks's local histories at the McClung Collection, and the Knox County GIS historic gazetteer, which one site says dates the house c. 1840.
- **edward-maynard-grand-turk:** Burial place: Grand Turk is the better supported. Neely (2000) worked from William Rule's 1868 Whig accounts and says the family was refused leave to move him; the Old Gray claim comes only from a 2019 cemetery blog, with no source seen for it, and a gravestone database that just files the stone there. No record from Grand Turk itself was seen: a Times of the Islands piece on St. Thomas's churchyard does not mention him and says its newer section was not surveyed. Find a Grave refuses automated fetches. Next: the Turks and Caicos National Museum genealogy page, the Whig for mid-February 1868, the letters themselves. The gravestone listing also notes a separate military marker, not explained. Wife is Eliza in Neely and Lida Harper in the UT finding aid; both are given.
- **upper-cumberland-burial-traditions:** The report disagrees with itself in places: text says three arched crypts, the table labels six at Lavender; Stockton is Fentress County in the table and McCreary County in a figure caption; Stockton lean-tos carry dates of 1847 to 1862 although Table 2 starts lean-tos at 1860. None of that was put in the story. Roberds/Robards still needs a look at the stone. Next: work on comb graves in the Tennessee Archaeology journals (volume 7 no. 1 did not yield any; volume 4 no. 1 not opened) and the park's yearly cemetery booklets.
- **downtown-dead-1978:** Check whether the Andrew Johnson hotel has opened (the report is undated; its copyright line says 2025). Volopedia's page describes the Conference Center move as planned. The date Rich's closed is disputed (Volopedia 1958, Neely 1961, per miller-department-store), so no date is given here. The Henley store's Miller's and Hess's years are told more fully in miller-department-store. Not found: S&W closing date from a citable page, and any 1978 newspaper view of downtown. The two other listed KHP essays were not reopened.
- **lone-tree-saloon:** Part II of the History Project article (the block's 1970s decline) was not on page 1 of its ghost-walking category; check page 2 or later posts. No source opened gives Lone Tree Pass's actual opening date, final cost or current tenants, so its figures are worded as plans. The article does not settle which side of the street Chapman Drug was on.
- **june-music-festival-1889:** The Asheville page was read as OCR text, so its quotations were cleaned of scanning errors; compare with the page image (PDF at the same address with seq-1.pdf). The papers conflict on the Faust crowd: Metro Pulse has a big park crowd, the Citizen has 700; both are in the story. The Citizen says Boston Symphony Club, Neely says 40 members of the Boston Symphony. The Citizen says a bass, Fischer, was announced and did not appear (first name garbled in OCR, left out). Next: Knoxville Journal, Tribune and Sentinel for June 10 to 15, 1889, and who Chamberlain and Marshall were.
- **first-concrete-highway:** All additions come from the National Register nomination already listed. Opened with nothing on this road: CTAS list of McMinn County private acts, TDOT historic bridges chapter 2 (first 100,000 characters), TDOT anecdotes page. The 1923-24 highway department biennial report would not load; it should give McMinn mileage and cost. Next: Athens newspapers for 1920 to 1922 for the builder, the opening and the 14 versus 26 mile question. Recheck in the nomination that the Cook and Feigel contract sentences refer to the Cleveland to Charleston link, since Feigel also paved a second Bradley section in 1928-29.

## December 25

Open facts in the new stories:
- **hooper-bald-wild-boars:** Sources give 13 or 14 boars. The boar photo is labeled August 10, 1959 in one place and September 10 in another, so the caption says summer.
- **tweetsie-railroad-doe-river-gorge:** Sources differ on the opening (1881 or 1882) and the last run (July or October 1950).
- **white-caps-sevier-county:** Who wrote the 1899 book is not fully settled.
- **cloudland-hotel-roan-mountain:** An East Tennessee State thesis on the hotel would not open. Worth reading.
- **b-29-crash-clingmans-dome-1946:** No official cause found. The Army accident report would settle it.
- **daniel-boone-bar-tree:** The tree is said to have fallen in 1907, 1916 or 1920. A search result says a piece of it is in a Boones Creek museum; that page was not opened.
- **vardy-community-school:** Dates for the school and the church run from 1892 to 1899.
- **elizabethton-covered-bridge:** Death counts for the 1901 flood differ.
- **greasy-cove-horse-race:** Everything goes back to old men's memories printed in 1897. No record from 1788 was found. The accounts differ on when the jockey took sick and who offered to ride.
- **mountain-home-soldiers-home:** The VA page says the first resident came in October 1903; other sources give 1904 as the official opening. The bear and the elk are only in the VA's own page, which has mistakes in it (it puts the chapel in Maryland).
- **little-chicago-johnson-city:** One source only. johnsonsdepot.com, which most writers rely on, did not answer, and the Chronicle editorial of October 28, 1928 was not seen directly.
- **swaggerty-blockhouse:** Rests on the 2002 thesis. The 2009 article in Tree-Ring Research was blocked. Its map pin is Parrottsville, not the building.

Story ideas not written: Battle of Blue Springs (1863; the state tourism pages opened, the better sources did not), Bumpass Cove landfill (needs the 2002 ETSU thesis, etd/691), Rocky Mount and its building date (the museum says 1770-72, tree-ring work may say later), Alum Cave, the John Oliver cabin, the 1943 bus station, Buffalo Bill in Knoxville, the Harrisburg covered bridge.

## December 26

Needs Matt:
- **Publish.** This batch is on `claude/lucid-noether-11ihor`, not on `main`.
- **`tellico-dam-construction` picture.** It looked colorized and machine-enhanced. Removed in the second round, below.
- **Bumpass Cove draft, held** (`held/bumpass-cove-radioactive-inquiry.txt`). It names a real company in an allegation a federal inquiry did not substantiate, and its landfill closing month (July 1979) differs from `embreeville-mines` (December 1979).

Facts to watch:
- **rocky-mount-tree-rings** says tree-ring dating puts the Cobb House at 1827-1830. `blount.txt` was corrected to match. The Rocky Mount Museum's Cobb House page appears to carry a leftover editing note.
- **battle-of-blue-springs-1863:** quotations come from a website's transcription, not the printed Official Records.
- **netherland-inn-boatyard:** the newest source opened is from 1973, so the inn's present use is not stated.
- **Older open facts** (Doe River Gorge, Hooper Bald, the 1946 B-29, Vardy, the Boone tree): what was found is in `held/open-facts-2026-12-26.md`. No story text was changed for these.

Pictures:
- **christenberry-house** and **longs-drugstore** aerials are USDA NAIP images fetched from Microsoft's Planetary Computer. USGS marks NAIP public domain; that catalog labels the collection "proprietary".
- **haywire-mac:** the Internet Archive item states no license; public domain rests on the 1928 date.
- A photo of the Belk store at Foothills Mall was found for **proffitts** and not used: only Wikipedia tied that store to Proffitt's.

Later the same day:
- **chug-rigsby** picture: matched by name only. It is the entry "Rigsby, Austin E." in *Knox County in the World War*, which does not mention the fire department. Confirm it is the same man.
- **speedwell-academy, niota-depot, lea-springs-grainger** each rest mainly on one National Register nomination (1994, 1974, 1974), and describe the buildings as of then. Their present condition is not stated. No map pins were added for them.
- **niota-depot** would be better with a photo. Wikimedia Commons lists `Niota-depot-tn1.jpg` (not viewed; the site was refusing requests). A black-and-white Flickr copy (photo 399398798) was not used because its date and authorship looked doubtful.

## December 26, second round

- **Tellico:** the altered construction photo and its Then & Now slider were removed. The U.S. Fish and Wildlife Service has a clean picture of the finished dam (flickr.com/photos/usfwshq/52390562686), not used because the Tellico story already has one.
- **blythe-ferry** and **red-clay-cherokee-removal** differ on Hair Conrad's detachment: August 23 (2006 marker amendment) against August 28, and whether Daniel Colston replaced Conrad before or after leaving. The new story says accounts differ. Worth settling.
- **nances-ferry** reports Blythe's Ferry as three-quarters of a mile across; the nomination says about 0.4 mile. The first is what a witness said at the time; nothing was changed.
- **hales-bar-dam:** only the public summary of the 2023 engineering paper was readable. It and a 2014 Corps account disagree on whether the old lock was demolished; the story gives both.
- **ocoee-no-2-flume:** nothing opened shows it is running today, and the story does not say so.
- **kingston-pike-road** and **six-girls-childrens-mission-1890** rest on William Rule's 1900 history alone. Rule contradicts himself on when Lauritzen left his church; the story says so.
- **minvilla-fifth-avenue-motel:** the source is from 2010, when the rehabilitation was still under way.
- **Short county stories** (Mountain City, Pikeville, Huntsville, Erwin, Allardt, Wartburg) each rest mainly on one National Register form and describe buildings as of its date. Their pictures are old maps that do not mark the building, except that the Wartburg caption points out a church symbol. Photos would improve all six.

## December 26, third round

Decisions for Matt:
- Lost Sea pin: held back. The map page says caves are left out, but Tuckaleechee Caverns is already pinned. Either pin both commercial caves and say "wild caves", or remove Tuckaleechee.
- Sanderson case picture: an aerial of where remains were found is public domain and available, but not used on a police appeal story.

Claims with no live source left:
- womens-basketball-hof: the Ashe argument, DeBusk giving the land, the June 3-5 opening with about 14,000 people.
- john-hendrix: October 1887, Clinton, age 21, the "prominent family / local bully" wording.
- clover-hill-mill: the renovated house, grain bins and architectural plans.
- carson-brewer: that each column was printed with its first-run date.

Not re-verified (site showed a bot check): the Jack Neely quote and Houston Lust paragraph in buffalo-bill-knoxville-shows; the 1960 register of deeds wording in gordons-town-house.

Pins left off for lack of a sound point: christus-gardens, holbrook-college-ghost-1902, gobblers-knob (private homes), john-litton-farmsteads, twin-creeks-voorheis-estate, peabody, white-lily-factory, longs-drugstore, eugenia-williams-house, knoxville-metaphysical-library, chapman-highway-holiday-inn, j-allen-smith-house, youngs-historic-district-allardt, walnut-loo-laundry-greenlees, citizens-cemetery, fort-sanders-hall, caves.

Smallpox camp picture: an aerial of Prosser Road was not used; the camp's parcel is not confirmed.

Share cards for the four stories with new pictures have not been regenerated.

## December 26, fourth round

Stories still short, with reasons: `SHORT_STORIES.md`.

Open facts:
- mcclung-museum-ut: the Library of Congress lists John W. Green; "Webb" was seen only in search results. "They had given Fountain City its park" is doubtful: he apparently went to court to save it.
- howell-nurseries: the Sanford arboretum dates appear to conflict with Neely's 2000 column.
- Catherine Wiley: 1917 and 1895 are both given; the Tennessee Encyclopedia was seen only secondhand.
- Gammon board size: Neely says 19; "ten" is unverified.
- taft-knoxville-1911: the November 11 visit falls after the exposition dates the library gives (September 11 to October 1). The article says so; no primary account was reached.

Sites that refused automated requests on December 26, not necessarily dead links: knoxvillehistoryproject.org, upi.com, wbir.com, kgis.org, justia.com, tennesseeencyclopedia.net, knoxvilletn.gov, tn.gov, loc.gov, hmdb.org.

## December 27: job round (supersedes the older lines above about these)

- **Dead links:** the claims in womens-basketball-hof, john-hendrix, clover-hill-mill and carson-brewer that had no live source were re-sourced, reworded or removed, and the last 404 links on vendome, blue-circle-hamburgers and gallows-reanimation were dealt with. Some listed sources refuse automated requests (403), so they were not re-read; npshistory.com did not answer for black-history-upper-cumberland-plateau.
- **Court claims:** each one in butcher-bank-collapse, kid-curry, william-yardley, afro-american-league-1891, paul-y-anderson and mountain-dew was verified from an opened source or removed. Still unchecked: the 1902 trial date and venue in kid-curry.
- **This Day:** Staub (02-22) and Chamberlain (08-06) confirmed. Ijams (06-12), Pittman Center (08-15) and the Jackson letter (10-17) removed; the Jackson date is probably right and worth restoring if the letter can be opened.
- **Dec 25 ideas and open facts:** all gone through. John Oliver cabin written. The 1943 bus station is dropped: nothing open describes the terminal. Cloudland Hotel thesis still unread (bot check). Bumpass Cove stays held for Matt.
- **Dropped subjects:** sources are listed in `docs/overnight/SOURCES_FOR_DROPPED_SUBJECTS.md`. No stories written yet.
- **Source disagreements:** NOT finished. George Masa and Crescent Bend now say accounts differ. EDITORIAL_NOTES.md and the later entries above were not swept.
- **Contact form:** one test message (subject "Test message KL-1227-0445") was accepted and the mailer reported success on December 27. Matt still needs to confirm it arrived.
- **County photos:** not done. Wikimedia Commons answered 429. Reuse candidates for four stories are recorded in the session only; Mountain City and Pikeville have no photo.

## December 27: decisions Matt left to Claude

Matt wrote "Use you best judgement on all decisions". These replace the matching open items above; any of them can be reversed.

- **Bumpass Cove:** not publishing. What the draft adds to `embreeville-mines` is a radioactive dumping allegation against a company still named today, which the 1981 federal inquiry did not substantiate. Draft kept in `held/`.
- **Caves:** commercial show caves are pinned (Lost Sea added); wild caves stay off.
- **Aerial credit:** lengthened to name the USDA Farm Production and Conservation Business Center, as USDA asks.
- **Bot checks:** reading a page through a second tool after a bot check was not OK. Agents leave bot checks alone. Facts already cited stay, each with its public link.
- **1943 bus station:** dropped; no open source describes the terminal.
- **Publishing:** held. Matt wants publishes kept to a minimum.
- **www:** redirect rule added in Cloudflare (301, path and query kept), tested live.
- **County photos:** four added. Mountain City (Butler House) and Pikeville still have only maps; Wikimedia Commons answered 429 again.

