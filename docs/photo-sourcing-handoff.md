# KnoxLore photo sourcing hand-off (December 22, 2026)

Stopped early at Matt's request. This lists what was added, where we searched, and what is left.

## Added and live
- 23 new image files in all; 17 are new lead photos (records in `editorial/local-images.json`, files in `site/assets/photos/`): aloha-oe-ceremony, boyd-harvey-house, brownie-mcghee, brushy-mountain-penitentiary, carmichael-inn, chesterfield-mascot, civic-coliseum, coal-creek-museum (Lewis Hine, Cross Mountain Mine 1910, LoC), daniel-house, kingsport-model-city, lloyd-branson (his 1915 painting), obed-river-and-nemo-bridge, oliver-perry-temple, parson-brownlow (Brady-Handy portrait, LoC), pressmens-home, rocky-top-song (Gatlinburg Inn postcard), sharps-ridge.
- 14 stories reuse an existing archive photo as their lead (marked `reuse_of` in local-images.json; hidden from the gallery and museum so it isn't listed twice): armistice-day-knoxville, barber-mcmurry, chapman-highway-holiday-inn, christmas-1914, christmas-1915, christmas-1916, christmas-1918, christmas-1921, hank-williams-last-night, knabe-philharmonic-society, knoxville-railroad-convention-1836, l-and-n-depot-1970-reuse-study, market-square-mall, ut-all-sing.
- 3 new Then & Now pairs in `explore.py`: Union Army monument (1901-04 vs 2010), St. John's Episcopal (c.1903 vs 2008), Southern Railway Terminal (early 1900s vs 2010).
- Extra photo `courthouse-2008` (Knox County Courthouse, 2008) is in the archive tied to knox-county but NOT used as a Then/Now pair: its angle doesn't line up with the 1903 view.

## How images were fetched
Wikimedia and loc.gov are blocked from the coding container. Images were saved from the cloud browser at screen size (up to 1280px) and converted to WebP. Better-quality originals can replace them later from the `remote` URL in each record.

## Searched
- Library of Congress Prints & Photographs, "knoxville tenn" (324 hits, first 100 reviewed): Detroit Publishing views, Barnard Civil War, postcards (PCRD 2024-25 series), Brady-Handy, Bain, Hine/NCLC. Used several. Unused candidates worth a look: Gay St. north from Wall (2016796029), Cumberland Club & Walnut St (2016815234), First Presbyterian Church (2016803201), Governor Sevier Monument (2016803204), YMCA/fire & police HQ (2016811019), Red Cross Colored Canteen 1918 (2017675102), Du Bois 1899 Knoxville photos (2001705863 etc.), 1911 Haines panorama (2007662800). Pages 2-4 of that search not reviewed.
- LoC "kingsport tenn": mostly "rights not evaluated" B.B. Gilbert prints (not usable) and HABS Netherland Inn.
- LoC "coal creek tennessee": two Hine Cross Mountain Mine photos (one used).
- LoC "brownlow": Brady-Handy portrait used; Bain/Bell collection portraits of W.P. Brownlow also free.
- LoC Highsmith "knoxville" (two pages): mostly zoo, gardens, riverboat; James White's Fort kitchen, Roane County courthouse, Blount County courthouse are unused options.
- Wikimedia Commons: the 72 license-checked rows in `/mnt/project-files/missing-images/knoxlore-missing-images.csv`, Knox County courthouse files, St. John's files, Gay Street files, Ramsey House HABS files, Union monument files.
- NYPL Digital Collections: one Thompson (Knoxville) photo; NYPL says copyright not determined, so left out.

## Not searched yet
Tennessee Virtual Archive / TSLA, UT Libraries Digital Collections, McClung Historical Collection / Knox County Public Library, National Archives catalog, TVA, DPLA, Flickr Commons, Internet Archive book scans, Smithsonian Open Access. McClung, UT and TSLA terms usually need permission for web reuse: ask before using.

## Still to do
- About 50 usable rows in the CSV still need fetching (list: rows with usable=yes whose story still has no photo). Some are weak stand-ins; skip those.
- Then/Now ideas: Gay Street 1900s views vs 2025 Commons photos (Gay_Street_Knoxville_2025a-h, CC BY-SA 4.0, angles not checked); Gay Street Bridge 1919 (only 511px) vs 2010.
- Left out on purpose: christmas-1920/1924/1925/1926, marshal-carlos (stand-ins too loose), Briceville 1891 (too small).
