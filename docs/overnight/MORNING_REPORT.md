# Morning report, December 22, 2026

**Status: finished on the branch, not live.** knoxlore.com still shows last night's version. Merging `claude/bold-cori-cis7wt` into `main` publishes everything here in about two minutes.

## 1. Executive summary
KnoxLore went from an archive of short research notes toward a publication people can read for pleasure. @GROWN@ stories were substantially rewritten or expanded from sources that were actually opened, @NEW@ new stories were added, and the text grew from 437,676 to @WORDS@ words. The site has a new design, a story map, a short history of the city, thirty rewritten reading guides, and forms that email you. No page was removed and no address changed.

## 2. Most impressive improvements
- The writing. Read these first: `/stories/great-fire/`, `/stories/james-agee/`, `/stories/theotis/`, `/stories/mabry-feud/`, `/stories/conjure/`, `/stories/gay-bridge/`, `/stories/riot/`.
- `/short-history/`: Knoxville from White's fort to now in one sitting, linked throughout.
- `/map/` and seven walks, built from sourced coordinates.
- `/today/`: this day in Knoxville history, with a calendar file people can subscribe to.
- A designed share card for each of @CARDS@ stories that has no photograph of its own.

## 3. Design
New type (Libre Caslon, served from the site), new homepage led by one story, quieter colors, square corners, rules in place of boxes. Cards without a photo are now plain type instead of a gray panel. Dark mode was checked page by page; one page that was unreadable in it is fixed.

## 4. User experience
Search opens anywhere with `/` and understands other names ("worlds fair", "gay st", "market house fire", misspellings). Stories have a contents list, text size, save, read-next, nearby places and a "Cite this story" line. Long pages have a jump bar.

## 5. Stories expanded
@GROWN@ of the original 711 grew by 10 percent or more. Every one is in `CONTENT_INVENTORY.md` with its before and after length. Largest: World's Fair 268 to 1,367 words, Clinton Twelve 435 to 1,479, Blount Mansion 342 to 1,213, streetcars 413 to 1,274, Cal Johnson 373 to 1,234, the 1919 riot 741 to 1,540.

## 6. New pages
@NEW@ stories (listed at the end), plus `/short-history/`, `/questions/`, and four reading lists: women, music, the Civil War and Black Knoxville. Eleven feature pages, including Neighborhoods, Forgotten towns and Vintage Knoxville, were re-chosen from the whole archive.

## 7. Word count
| | Before | After |
|---|---|---|
| Stories | 711 | @STORIES@ |
| Words | 437,676 | @WORDS@ |
| Median story | 641 | @MEDIAN@ |
| Under 300 words | 17 | @U300@ |
| Under 500 words | 78 | @U500@ |
| Pages on the site | 819 | @PAGES@ |

Some stories got shorter because filler came out. The shortest left are police appeals, which should stay brief.

## 8. Images
Credited local images went from 304 to @IMAGES@. All have a source, license and credit recorded in `MEDIA_SOURCES.md`. No AI images are used. Smaller versions are served to phones.

## 9. SEO
Unique titles and descriptions on every page; article, breadcrumb, list and question schema; sitemap with real change dates; RSS feed; more than 1,600 links between stories inside the text. The built-in audit reports no issues and no broken internal links. Search rankings cannot be measured before it is live.

## 10. Performance
Lighthouse, simulated phone. "Before" was measured on the live site, "after" on a local server, so compare the page weights and scores with that in mind.
| Page | Before (perf / access. / best pr. / SEO) | After |
|---|---|---|
| Home | 99 / 100 / 96 / 100, 1,784 KiB | @LH_HOME@ |
| Archive | 94 / 100 / 96 / 100 | @LH_ARCHIVE@ |
| Great Fire story | 100 / 100 / 96 / 100 | @LH_FIRE@ |

## 11. Accessibility
Automated checks (axe, WCAG 2.2 A and AA rules) on 27 page types in light, dark and phone layouts: @AXE@. Checked for sideways scrolling at seven widths from 320 to 1920 pixels. **Not tested:** screen readers, Safari, Firefox, real phones.

## 12. Email from the forms
| Step | Status |
|---|---|
| Code written | Done. 15 mocked tests pass, including failures |
| Delivery configured | Done in Cloudflare for knoxlore.com. Sends from hello@knoxlore.com to nolmgroup@gmail.com, replies go to the visitor |
| Working on the live site | **No.** Starts with the next deployment |
| Message seen in the inbox | **Not verified.** Nothing real was sent |

Until you deploy, the live forms behave as they did yesterday.

## 13. Bugs fixed
Mystery Files unreadable in dark mode; story pages shifting as they loaded; archive slow on phones; map block refused by the site's own security policy; two different 1904 fires merged into one; @FIXED@ factual corrections, each logged in `EDITORIAL_NOTES.md`.

## 14. Features added
New story map and lore map, this-day almanac with calendar file, larger quiz, RSS feed, short history, questions page, citations, share cards, two more walks, four reading lists.

## 15. Security and reliability
Tight content security policy, server-side checks on every form, spam trap, rate limits, duplicate suppression, and a mail service with no public address that can only write to you. Messages are saved even if email fails, and visitors never see "sent" unless it was saved or sent.

## 16. Deployment
Not deployed. The repo says you review before `main`, and your earlier go-aheads covered earlier work only. To publish: open the branch on GitHub, create a pull request, merge. To undo: revert the merge.

## 17. Outstanding
See `DEFERRED_TASKS.md`. About half the archive has not been rewritten yet and still reads more like notes. Many good sources were blocked from this environment.

## 18. Needs your attention
1. Merge, then send one test message through `/contact/`.
2. Read `/about/`, `/privacy/`, `/terms/`, `/editorial-standards/`. The last one says AI tools help with research and drafting.
3. Spot-check a few rewritten stories against their sources before promoting them.

## 19. Next ten improvements
1. Continue the rewrites, shortest and most report-like first.
2. Ask the McClung Collection about licensing photos for the 40 most-read stories.
3. Settle the top ten source conflicts in person.
4. Test on an iPhone and with VoiceOver.
5. Submit the sitemap in Google Search Console and Bing.
6. Add verified same-spot then-and-now photographs.
7. Record short audio for the walks.
8. Tighten DMARC after a month of mail.
9. Collect reader memories through `/community/` and publish the best with permission.
10. Review which stories people search for but do not find.

## 20. Business opportunities
None of this was started. Printed walking-tour maps for hotels and Visit Knoxville; a clearly labeled local sponsor per walk or guide; school packets for the state's Tennessee history standards; a yearly book of the best stories; a members' newsletter; a partnership with the Knoxville History Project, whose work underlies many stories here and is credited throughout.

## 21. Links
On the branch until you merge. After that: knoxlore.com, `/short-history/`, `/questions/`, `/map/`, `/walks/`, `/today/`, `/guides/`, `/lists/`, `/east-tennessee/`, `/neighborhoods/`, `/lore-map/`, `/mystery-files/`, `/contact/`.

### New stories
@NEWLIST@
