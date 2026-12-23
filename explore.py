# Additional public experiences. Executed by build.py before sitemap generation.
def storylink(k):
 return f'<a href="/stories/{k}/">{E(by[k]["title"])}</a>'
def shell(title,desc,body):
 return f'<div class="shell"><div class="pagehead"><h1>{E(title)}</h1><p>{E(desc)}</p></div>{body}</div>'
def explore_page(slug,title,desc,body):
 page('/'+slug+'/',title+' | Knoxville',desc,shell(title,desc,body))
def link_card(url,title,desc,label='Explore'):
 return f'<a class="explore-card" href="{url}"><h3>{E(title)}</h3><p>{E(desc)}</p><span>{E(label)} ↗</span></a>'
experiences=[
 ('discovery','Find your next story','Choose an interest and discover an archive entry.'),
 ('latest','New in the archive','See the latest researched stories.'),
 ('gallery','Historic photo archive','Search credited photographs and maps by collection or caption.'),
 ('lists','Historical lists','Follow curated reading guides to forgotten places, people and lore.'),
 ('then-now','Then & Now','Compare historic and later images of the same area.'),
 ('time-machine','Map time machine','Move between historic city views and insurance-map editions.'),
 ('mystery-files','Mystery Files','Separate documented evidence from stories and unanswered questions.'),
 ('lore-map','Mystery & lost places map','Discover public historical landmarks associated with the archive.'),
 ('walks','Historical walking tours','Self-guided walks with progress and optional location check.'),
 ('streets','Street explorer','Read the history of major streets and the places along them.'),
 ('museum','Virtual museum','Browse credited maps, photographs, and original source records.'),
 ('today','This Day in History','Find sourced local anniversaries and a daily archive discovery.'),
 ('neighborhoods','Neighborhood histories','Explore Knoxville beyond downtown.'),
 ('east-tennessee','East Tennessee','Discover regional towns, mountain communities and lost places.'),
 ('photo-lab','Photo lab','Inspect historical images and adjust display contrast and tone.'),
 ('quiz','Knoxville history quiz','Test your knowledge and discover the stories behind each answer.'),
 ('community','Community archives','Prepare memories, photo leads, and requests for future research.'),
 ('field-journal','Your field journal','Track saved discoveries and visited landmarks on this device.'),
 ('listen','Listen to KnoxLore','Listen to selected articles with your device’s speech engine.'),
 ('reconstructions','Reading lost landscapes','Compare documented before-and-after views without inventing historical images.'),
 ('collections','Special story collections','Browse themed history, lost towns, folklore, and vintage Knoxville.'),
 ('businesses','Knoxville businesses','Pilot, Kern’s, Miller’s, lost restaurants, hotels and mills.'),
 ('postcards','Vintage Knoxville postcards','Motor courts, diners, Gay Street and the road to the Smokies.'),
 ('knoxville-1904','Knoxville in 1904','Streets, shops, homes and mills from a 1904 picture book.'),
 ('facts','Knoxville facts','Weather records, mayors, population, earthquakes and an A–Z.'),
 ('support','Support KnoxLore','Useful ways to help, and how to propose a partnership.')
]
_ways=[('Read',['short-history','questions','businesses','facts','guides','lists','collections','decades','timeline','neighborhoods','streets','east-tennessee','mystery-files','latest']),
 ('Look',['gallery','postcards','knoxville-1904','then-now','time-machine','museum','reconstructions','photo-lab','vintage']),
 ('Go',['map','walks','lore-map','field-journal']),
 ('Play and take part',['discovery','today','quiz','listen','community','support'])]
_more={'short-history':('A short history of Knoxville','From the 1786 log house to now, in about ten minutes.'),'questions':('Common questions','Brief answers, with the stories behind them.'),'guides':('Reading guides','Every story, arranged in a sensible order by subject.'),'decades':('Decades','The twentieth century to now, ten years at a time.'),'timeline':('Timeline','Dated stories from the 1700s onward.'),'map':('Story map','Landmarks and vanished buildings, pinned and searchable.'),'vintage':('Vintage Knoxville','Diners, drive-ins, department stores and neon.')}
_info={s:(t,d) for s,t,d in experiences}|_more
page('/explore/','Explore Knoxville history: maps, photographs, walks and reading guides','All the ways into the KnoxLore archive: reading guides, historic photographs, a story map, walking tours, a quiz and more.','<div class="shell"><div class="pagehead"><h1>Explore</h1><p>Maps, photographs, walks and reading lists built from the same archive of stories.</p></div>'+''.join(f'<section class="section"><div class="sectionhead"><h2>{E(h)}</h2></div><ul class="ways">'+''.join(f'<li><a href="/{s}/"><strong>{E(_info[s][0])}</strong><span>{E(_info[s][1])}</span></a></li>' for s in ss)+'</ul></section>' for h,ss in _ways)+'</div>')
pairs=[('Market Square before the second Market House','market1889','market2022','The earlier Market House was replaced before the later building disappeared. The comparison shows the same public square from different viewpoints.','market'),
 ('Market Square','market1941','market2022','The Market House stood in the square before its demolition in 1960. These different viewpoints show the change in use; they are not precisely aligned.','market'),
 ('Gay Street river crossing','gay-bridge','gaybridge2010','The 1886 illustration shows an earlier bridge; the 2010 photograph documents a later crossing and skyline. The illustration is not a photograph.','gay-bridge'),
 ('Blount Mansion','blount','blount2019','The 1934 architectural survey documents the building plan; a later photograph shows its exterior. These are different types of evidence.','blount'),
 ('Post Office and Custom House','mcclung','custom-house','The same building photographed around 1900–1906 and in 2010, from similar corner angles. The street, utility poles and surrounding skyline changed around it.','custom-house'),
 ('Andrew Johnson Hotel','andrew-johnson','v10-photo-032','The hotel tower seen from the south around 1941 and in 2010. The viewpoints differ: the earlier photograph looks up past houses on the hillside below the hotel.','andrew-johnson'),
 ('Union Army monument, Knoxville National Cemetery','union-monument-1900s','union-monument-2010','The same monument from a similar spot, between 1901 and 1904 and in April 2010. A lightning strike in August 1904 wrecked the monument and its bronze eagle; the rebuilt monument, finished in 1906, has a marble soldier on top.','national-cemetery'),
 ("St. John's Episcopal Church",'st-johns-1903','st-johns-2008','The church from the corner of Walnut Street and Cumberland Avenue about 1903 and in February 2008, from close to the same angle. The tower and gables survive; the tower now has a red tile roof.','st-johns-cathedral'),
 ('Southern Railway Terminal','southern-station','southern-terminal-2010','The station in the early 1900s and in April 2010. The later photograph looks down from the Gay Street Viaduct, so the viewpoint is higher, and the clock tower is gone.','southern-station'),
 ('Norris Dam','norris-dam','v10-photo-081','A construction photograph from about 1933–1936 and a later view of the finished dam. The two photographs show different parts of the dam and are not aligned; the date of the later photograph is not recorded.','norris-dam'),
 ('Roane County Courthouse, Kingston','roane-courthouse-habs','roane-courthouse-2021','The front of the antebellum courthouse in an undated Historic American Buildings Survey photograph and in November 2021, from nearly the same spot. The building is little changed outside; the ground-floor center bay, enclosed with white panels in the survey photograph, is open in 2021, and the lawn now holds a memorial flag display.','kingston'),
 ('Main Street, Morristown','morristown-main-1905','morristown','The same downtown street between 1904 and 1906 and in July 2020, from different spots. The dirt street and wagons are gone, and since the 1960s a second set of sidewalks has run along the upper floors.','morristown'),
 ('Tellico Dam','tellico-dam-construction','tellico-dam-snail-darter','The dam seen from the air during construction and later from downstream. Neither photograph is dated and the angles differ. The spillway gates are the part to match.','tellico-dam-snail-darter')]
def credits(k):
 u,a,l,href=image_data(k)
 return f'<a href="{E(href,quote=True)}">{E(a)} · {E(l)}</a>'+license_details(k,l)
def image_tag(k,cls='',full=False):
 u,a,_,_=image_data(k);t=f'<img class="{cls}" src="{u}" data-original="{original_url(u)}"{image_dimensions(u)} alt="{E(a,quote=True)}" loading="lazy" decoding="async">'
 return f'<a class="photo-link photo-full" href="{E(original_url(u),quote=True)}" data-lightbox aria-label="View full-size image: {E(a,quote=True)}">{t}</a>' if full else t
comparisons=''
for i,(title,a,b,desc,k) in enumerate(pairs):
 comparisons+=f'<section class="section comparison"><h2>{E(title)}</h2><div class="compare-frame" data-compare>{image_tag(b,"compare-after")}<div class="compare-before">{image_tag(a)}</div><span class="compare-tag left">Earlier</span><span class="compare-tag right">Later</span><span class="compare-line" aria-hidden="true"></span></div><label for="compare-{i}">Reveal earlier image</label><input id="compare-{i}" type="range" min="0" max="100" value="50" data-compare-range><div class="credit-pair"><small>{credits(a)}</small><small>{credits(b)}</small></div><p>{E(desc)}</p>{storylink(k)}</section>'
explore_page('then-now','Then & Now','Drag the slider to compare the same places decades apart. The cameras stood in different spots, so the views don’t line up exactly.',comparisons)
years=[('1871','map1871','Bird’s-eye rendering of the expanding city.'),('1886','map1886','A later illustration records a changing streetscape.')]
explore_page('time-machine','Knoxville map time machine','Explore two historic bird’s-eye illustrations and original Sanborn insurance atlases. Look for the river, the railroad and the blocks you know.', '<section class="panel"><label for="mapyear">Map year: <output id="mapyearlabel">1871</output></label><input type="range" id="mapyear" min="0" max="1" value="0" step="1"><div class="historic-map-view">'+''.join(f'<figure data-map-year="{i}"'+(' hidden' if i else '')+f'>{image_tag(k,full=True)}<figcaption>{E(desc)} · {credits(k)} <a href="{original_url(image_data(k)[0])}" target="_blank" rel="noopener">Open larger map</a></figcaption></figure>' for i,(y,k,desc) in enumerate(years))+'</div></section><section class="section"><h2>Original Sanborn atlas sheets</h2><div class="experience-grid">'+''.join(link_card(u,y+' Knoxville',d,'Open Library of Congress') for y,u,d in [('1884','https://www.loc.gov/item/sanborn08331_001/','13 sheets from December 1884.'),('1890','https://www.loc.gov/resource/g3964km.g3964km_g083311890/?st=gallery','March 1890 edition.'),('1903','https://www.loc.gov/resource/g3964km.g3964km_g083311903/?st=gallery','1903 insurance-map edition.')])+'</div><p>Atlases are public domain; Library of Congress, Geography and Map Division, Sanborn Maps Collection.</p></section>')
cases=[
 ('courthouse-spirit','In March 1874 a Knoxville newspaper reported that the courthouse bell had rung at random for three nights.','Who or what rang it. No one was ever caught.','More reports from other newspapers of 1874.'),
 ('tunnels','Gay Street was raised in 1919, and first floors became basements. Those rooms exist.','Any passage linking distant buildings.','A dated engineering drawing or city record that shows a tunnel.'),
 ('cavetts','Thirteen people died at Alexander Cavett’s fortified house in September 1793.','Exactly where the house stood.','Early land grants and surveys from the west side of the county.'),
 ('gallows','Workmen found a skeleton by the Catholic church in 1868, and an old man remembered a gallows there.','Who was hanged on the hill, and when.','Court records of executions from before 1830.'),
 ('mabry-apparition','Evelyn Hazen lived in the house, and the story of a visiting apparition is told as hers.','When she first told it, and to whom.','The earliest written version.'),
 ('clifftop-park','Frederick Law Olmsted was in Knoxville in 1893, working on something.','What it was. A park on the bluffs is one guess.','Letters or drawings in the Olmsted firm’s papers.'),
 ('conjure','Doc Mullins was a real herb doctor in the Bowery who died in 1935.','How much of his legend came from the columnist who wrote about him.','Accounts by neighbors or customers.')]
case_html=''
for k,known,uncertain,nextstep in cases:
 case_html+=f'<article class="panel case"><div>{badge(by[k])}<h2>{storylink(k)}</h2></div><div class="evidence-cols"><div><h3>What we know</h3><p>{E(known)}</p></div><div><h3>What we don’t</h3><p>{E(uncertain)}</p></div><div><h3>What would settle it</h3><p>{E(nextstep)}</p></div></div></article>'
explore_page('mystery-files','Mystery Files','Seven old Knoxville puzzles: what is on record, what isn’t, and what evidence might settle each one.',case_html+'<section class="section"><h2>Unsolved cases and public appeals</h2><p>These are real cases with families still waiting. If you know something, call the agency named on the page.</p>'+grid([by[k] for k in ['quarry-case','brown-case','fox-case','sanderson-case','missing']])+'</section>')
# Map of the archive's ghost stories, legends and vanished landmarks: public historic places only, from editorial/places.tsv.
pinlookup={k:(lat,lng) for k,lat,lng in pins}
_places={k:(p['lat'],p['lng'],p['status'],p['precision']) for k,p in PLACES.items()}
pinlookup|={k:v[:2] for k,v in _places.items()}
_kinds={'Haunted Knox':'Ghost story','Legends & Folklore':'Legend','Mysteries':'Mystery','Lost Knoxville':'Lost landmark'}
pinlookup|={a:pinlookup[b] for a,b in [('lady-in-white','old-gray'),('mabry-apparition','mabry-house')] if b in pinlookup and a not in pinlookup}
for _a in ('lady-in-white','mabry-apparition'):
 if _a in pinlookup and _a not in _places: _places[_a]=(*pinlookup[_a],'open','exact')
lorepins=[(k,_kinds[by[k]['section']],{'gone':'The place itself is gone.','private':'Private property; view from the street.'}.get(v[2],'A public landmark; check hours before visiting.') if v[3]=='exact' else 'Approximate location.') for k,v in _places.items() if by[k]['section'] in _kinds and not k.endswith('-case')]
lorepins.sort(key=lambda x:(list(_kinds.values()).index(x[1]),by[x[0]]['title']))
lp=[dict(slug=k,title=by[k]['title'],lat=pinlookup[k][0],lng=pinlookup[k][1],kind=typ,note=note) for k,typ,note in lorepins]
(SITE/'assets'/'lore-pins-v4.json').write_text(json.dumps(lp))
leaflet='<link rel="stylesheet" href="/assets/vendor/leaflet/leaflet.css"><script src="/assets/vendor/leaflet/leaflet.js" defer></script>'
page('/lore-map/','Knoxville mystery and lost places map','Public historical places associated with legends and bygone landmarks.',shell('Mystery and lost places map','Ghost stories, legends and vanished landmarks, pinned where they happened or where the building stood. A ghost-story pin marks a tale, not a finding. For everything in the archive, use the full story map.', '<div class="map-controls map-controls-one"><div><label for="lorefilter">Show</label><select id="lorefilter"><option value="">Everything</option>'+''.join(f'<option value="{E(t)}">{E(n)}</option>' for t,n in [('Ghost story','Ghost stories'),('Legend','Legends'),('Mystery','Mysteries'),('Lost landmark','Lost landmarks')] if any(x[1]==t for x in lorepins))+'</select></div></div><div id="lore-map" class="explore-map" aria-label="Map of legends and lost places"></div><p id="lorestatus" aria-live="polite">If the map does not load, use the list below.</p><p class="topic-guide-links"><a href="/map/">Open the full story map →</a></p>'+''.join('<section class="section"><h2>'+E(h)+'</h2><ul class="ways">'+''.join(f'<li><a href="/stories/{k}/"><strong>{E(by[k]["title"])}</strong><span>{E(by[k]["summary"])} {E(note)}</span></a></li>' for k,typ,note in lorepins if typ==t)+'</ul></section>' for t,h in [('Ghost story','Ghost stories'),('Legend','Legends'),('Mystery','Mysteries'),('Lost landmark','Lost landmarks')] if any(x[1]==t for x in lorepins))),extra=leaflet)
walks=[
 ('founders','The first Knoxville','Three places from the town’s first decades, close together on the bluff above the river.',['james-white','blount','lamar-house']),
 ('gay-culture','Gay Street, end to end','From the railroad to the old courthouse, the main street’s theaters, hotels, bank and buried storefronts.',['southern-station','gay-street','mechanics-bank-knoxville','east-tennessee-historical-society','tennessee-theatre','bijou','andrew-johnson','courthouse-spirit']),
 ('market-loop','Market Square and the blocks around it','The old farmers’ market, the marble Custom House, the library and the churches nearby.',['market','custom-house','lawson-mcghee-library','immmaculate','old-city-hall','l-and-n-station']),
 ('rail-city','The Old City and the tracks','Warehouses, saloons and the station that made them pay.',['southern-station','old-city','gay-street']),
 ('memory','Emory Place and the cemeteries','A Victorian market street, a marble church and two cemeteries side by side.',['emory-place','st-johns-lutheran','old-gray','national-cemetery']),
 ('fair','The World’s Fair site','What is left of the summer of 1982, and what came after.',['sunsphere','tennessee-amphitheater','worlds-fair','knoxville-museum-of-art','l-and-n-station']),
 ('campus','The university on the Hill','Old buildings, an ancient mound and a museum.',['ayres-hall','south-college','perkins-hall','shields-watkins-field','mcclung-museum-ut','thompson-boling-arena'])]
walks=[(w,n,d,[k for k in ks if k in pinlookup]) for w,n,d,ks in walks]
walk_html='<p class="notice">Each walk is a list of stops, not a turn-by-turn route, and we have not checked sidewalks or curb ramps along the way. Look up opening hours and cemetery rules first. The distance button is optional, and your location stays on your device.</p>'
for w,name,desc,stops in walks:
 walk_html+=f'<section class="panel walk" data-walk="{w}"><h2>{E(name)}</h2><p>{E(desc)}</p><progress value="0" max="{len(stops)}" aria-label="Tour progress"></progress> <span data-walk-progress aria-live="polite">0 / {len(stops)} visited</span><ol class="walk-stops">'
 for k in stops:
  lat,lng=pinlookup[k]
  mapurl=f'https://www.openstreetmap.org/?mlat={lat}&mlon={lng}#map=18/{lat}/{lng}'
  walk_html+=f'<li><div><h3>{storylink(k)}</h3><p>{E(by[k]["summary"])}</p><a href="{mapurl}" target="_blank" rel="noopener">View approximate location</a></div><label class="visit-check"><input type="checkbox" data-visit="{k}"> Mark visited</label><button class="btn alt proximity" data-lat="{lat}" data-lng="{lng}" type="button">Check distance</button><span class="small" aria-live="polite" data-proximity-status></span></li>'
 walk_html+='</ol></section>'
walk_html+='<p>For additional professionally researched tours, see <a href="https://knoxvillehistoryproject.org/self-guided-walking-tours/">Knoxville History Project</a> and <a href="https://www.knoxheritage.org/education/tours/">Knox Heritage</a>.</p>'
explore_page('walks','Historic walks','Seven walks past public landmarks, each a short story-by-story stroll. Tick off stops as you go; your progress is saved on this device.',walk_html)
# Hand-picked groupings live in editorial/feature-pages.txt so an editor can change them without touching code.
def _feature_pages():
 pages=[];cur=None
 for l in (ED/'feature-pages.txt').read_text().splitlines():
  l=l.strip()
  if not l or l[0]=='#': continue
  if l[0]=='=': slug,title,g=[x.strip() for x in l[1:].split('|')]; cur=dict(slug=slug,title=title,guide=g,intro='',groups=[]); pages.append(cur)
  elif l[0]=='>': cur['intro']=l[1:].strip()
  elif l[0]=='+': h,_,n=l[1:].partition('|'); cur['groups'].append([h.strip(),n.strip(),[]])
  else:
   if not cur['groups']: cur['groups'].append(['','',[]])
   for k in l.split(): assert k in by,f"feature-pages.txt {cur['slug']}: unknown story {k}"; cur['groups'][-1][2].append(k)
 return pages
def _feature(p):
 g=p['groups']; n=len({k for x in g for k in x[2]}); jump=''; ids=[re.sub(r'[^a-z0-9]+','-',h.lower()).strip('-') for h,_,_ in g]
 if len(g)>2: jump='<nav class="jumpbar" aria-label="On this page">'+''.join(f'<a href="#{i}">{E(h)}</a>' for i,(h,_,_) in zip(ids,g))+'</nav>'
 out=''
 for i,(h,note,ks) in zip(ids,g):
  ts=photos_first([by[k] for k in ks],3); inner=grid(ts,featured=not h)
  out+=f'<section class="section" id="{i}"><h2>{E(h)}</h2>'+(f'<p class="section-note">{E(note)}</p>' if note else '')+inner+'</section>' if h else inner
 return n,jump+out+f'<p class="topic-guide-links"><a href="{guide_url(p["guide"])}">Read the wider guide →</a></p>'
theme_collections=[]
for _p in _feature_pages():
 _n,_b=_feature(_p); explore_page(_p['slug'],_p['title'],_p['intro'],_b)
 if _p['slug'] not in ('streets','neighborhoods'): theme_collections.append((_p['slug'],_p['title'],[k for x in _p['groups'] for k in x[2]]))
# Museum: browsable evidence carousel alternative, not invented exhibits.
museum='<section class="section"><h2>Browse the archive by object</h2><div class="map-controls"><label for="museumfilter">Object type</label><select id="museumfilter"><option value="">All objects</option><option>Photograph</option><option>Map or illustration</option><option>Architectural drawing</option></select></div><div class="gallery-grid">'
for k in [x for x in list(images)+list(more_images) if x not in REUSED]:
 typ=photo_kind(k)
 museum+=f'<article class="gallery-item" data-object="{E(typ)}">{photo(k)}<p class="small">{typ}</p>'+ (storylink(photo_related(k)) if photo_related(k) in by else '')+'</article>'
museum+='</div></section><section class="section"><h2>Original document collections</h2><div class="experience-grid">'+''.join(link_card(u,n,'Browse records and collection descriptions.','Open source') for n,u in sources)+'</div></section>'
explore_page('museum','KnoxLore virtual museum','Photographs, maps and architectural drawings from public archives, gathered in one place online.',museum)
anniversaries=[
 ('03-19',1949,'Oak Ridge opens to the public','elza','https://www.nps.gov/places/elza-gate.htm'),
 ('04-08',1897,'The Great Fire reshapes downtown','great-fire','https://www.knoxvilletn.gov/486/History-of-Fire-Department'),
 ('05-01',1982,'The World’s Fair opens','worlds-fair','https://www.knoxvilletn.gov/1162/1982-Worlds-Fair'),
 ('05-18',1933,'TVA Act becomes law','tva','https://www.tva.com/About-TVA/Our-History/The-1930s'),
 ('06-01',1796,'Tennessee enters the Union','capital','https://www.senate.gov/states/TN/timeline.htm'),
 ('07-06',1914,'Queen Theatre opens','queen-theatre','https://knoxvillehistoryproject.org/2025/08/12/ghost-walking-the-streets-of-knoxville-early-movie-theaters/'),
 ('08-23',1961,'Civic Auditorium and Coliseum opens','civic-coliseum','https://knoxvillehistoryproject.org/knoxville-civic-auditorium-and-coliseum/'),
 ('09-03',1863,'Union forces enter Knoxville','fort-sanders','https://www.nps.gov/cane/knoxville-campaign.htm'),
 ('10-01',1928,'Tennessee Theatre opens','tennessee-theatre','https://www.tennesseetheatre.com/about-us'),
 ('10-01',1933,'Construction of Norris Dam begins','norris','https://www.tva.com/about-tva/our-history/built-for-the-people/norris-dam-no-flood-of-worry'),
 ('10-31',1982,'World’s Fair closes','worlds-fair','https://www.knoxvilletn.gov/1162/1982-Worlds-Fair'),
 ('12-01',1942,'Displacement order affects Wheat','wheat','https://www.nps.gov/places/oak-ridge-wayside-the-community-known-as-wheat.htm')]
quiz=[
 ('Which Knoxville building served as the territorial governor’s residence?',['Blount Mansion','Tennessee Theatre','Sunsphere'],0,'blount'),
 ('In which year did Knoxville host the World’s Fair?',['1976','1982','1992'],1,'worlds-fair'),
 ('What industry helped Knoxville earn the nickname Marble City?',['Textiles','Paper','Stone quarrying and fabrication'],2,'marble'),
 ('Which event helped create the Secret City?',['Manhattan Project','World’s Fair','Civil War'],0,'oak-ridge'),
 ('Which building once occupied Market Square?',['National Capitol','Market House','WNOX auditorium'],1,'market'),
 ('Which theater opened on October 1, 1928?',['Queen Theatre','Tennessee Theatre','Riviera'],1,'tennessee-theatre'),
 ('Which local neighborhood developed around a lumber company?',['Vestal','Sequoyah Hills','Old City'],0,'vestal'),
 ('Was a citywide secret tunnel network conclusively documented?',['Yes','No, the evidence remains incomplete','Every tunnel is open to the public'],1,'tunnels'),
 ('Which river is crossed by Henley Bridge?',['Mississippi','Cumberland','Tennessee'],2,'henley-bridge'),
 ('Which artist used a studio at Historic Westwood?',['Adelia Armstrong Lutz','Beauford Delaney','Nikki Giovanni'],0,'adelia-lutz')]
exec((ROOT/'almanac.py').read_text(),globals())
explore_page('field-journal','Your field journal','Places you have visited and stories you have saved. It is kept on this device only, with no account.', '<div class="stat-grid"><div class="panel"><h2 id="journal-visited">0</h2><p>Landmarks marked visited</p></div><div class="panel"><h2 id="journal-saved">0</h2><p>Saved stories</p></div><div class="panel"><h2 id="journal-badge">New explorer</h2><p>Milestone</p></div></div><div id="journal-list" class="grid"></div><p><a class="btn" href="/walks/">Explore walks</a> <a class="btn alt" href="/saved/">Saved stories</a></p><button class="btn alt" type="button" id="exportjournal">Export journal</button>')
explore_page('community','Community archives','Help preserve local memories and put names to unidentified photographs.','<div class="article prose"><p>Many of the best clues to Knoxville history sit in shoeboxes and family stories. You can describe a memory or a photograph here and send it to the editor. Photographs themselves cannot be uploaded: describe the picture, and say if you are willing to share a copy.</p><p>Please leave out private details about living people, anything about minors, and tips about open criminal cases.</p>'+message_form(['Personal memory','Photograph or map lead','Folklore account','Research request','Correction'],'What or who is it about?',('The memory, photograph or question','Who told you, or what is written on the back?'),date=True)+FORM_NOTE+'</div>')
lab='<section class="panel"><label for="labphoto">Choose an archival photograph</label><select id="labphoto">'+''.join(f'<option value="{i}">{E(image_data(k)[1])}</option>' for i,k in enumerate(['market1889','market1941','streetcars','great-fire','fort-sanders','courthouse-current']))+'</select><div class="lab-image">'+''.join(f'<figure data-lab-photo="{i}"'+(' hidden' if i else '')+f'>{image_tag(k,full=True)}<figcaption>{credits(k)}</figcaption></figure>' for i,k in enumerate(['market1889','market1941','streetcars','great-fire','fort-sanders','courthouse-current']))+'</div><div class="lab-controls"><label>Contrast <input type="range" min="50" max="170" value="100" id="contrast"></label><label>Brightness <input type="range" min="65" max="145" value="100" id="brightness"></label><label>Warm tone <input type="range" min="0" max="100" value="0" id="sepia"></label><button class="btn alt" id="resetlab" type="button">Restore original view</button></div></section><p>These are temporary display adjustments, not AI restoration or historical colorization. The original file is unchanged; adjusted colors are not evidence.</p>'
explore_page('photo-lab','Historical photograph lab','Adjust the contrast, brightness and warmth of an old photograph to bring out details. The original is never changed.',lab)
listen_slugs=['james-white','worlds-fair','great-fire','courthouse-spirit','market','marble','gay-street','oak-ridge','bearden','robertsville']
listenhtml='<div class="notice">Uses the device’s built-in text-to-speech when available. No recorded voiceover or uploaded audio. Voice availability depends on your browser.</div><div class="panel"><label for="listenstory">Choose a story</label><select id="listenstory">'+''.join(f'<option value="{k}">{E(by[k]["title"])}</option>' for k in listen_slugs)+'</select><label for="speechrate">Speed</label><select id="speechrate"><option value=".85">Slower</option><option value="1" selected>Normal</option><option value="1.2">Faster</option></select><div class="actions"><button type="button" class="btn" id="playstory">Read aloud</button><button type="button" class="btn alt" id="pausestory">Pause / resume</button><button type="button" class="btn alt" id="stopstory">Stop</button></div><p id="speechstatus" role="status"></p></div><div id="listen-text">'+''.join(f'<section class="section" data-listen="{k}"'+(' hidden' if i else '')+f'><h2>{storylink(k)}</h2><p>{E(by[k]["summary"])}</p><div class="speech-body">'+''.join(f'<p>{E(p.removeprefix("## "))}</p>' for p in (ED/'articles'/f'{k}.txt').read_text().strip().split('\n\n'))+'</div></section>' for i,k in enumerate(listen_slugs))+'</div>'
explore_page('listen','Listen to KnoxLore','Ten stories your phone or computer can read aloud to you.',listenhtml)
explore_page('reconstructions','Reading lost landscapes','What old photographs and maps can tell you about places that have changed.', '<section class="section"><h2>Market Square before and after</h2><div class="credit-pair">'+photo('market1889')+photo('market2022')+'</div><div class="panel"><h3>What changed?</h3><div class="diagram-pair"><div><strong>Historic square</strong><div class="diagram-street">Public square<div class="diagram-house">Market House</div></div></div><div><strong>Later square</strong><div class="diagram-street">Open pedestrian gathering space</div></div></div><p class="small">Original conceptual diagram, not to scale; it shows a shift in use, not a surveyed building footprint. Source: <a href="https://knoxvillehistoryproject.org/downtown-market-square/">Knoxville History Project</a>.</p></div></section><section class="section"><h2>Early river crossings</h2><div class="credit-pair">'+photo('gay-bridge')+photo('gaybridge2010')+'</div><p>Compare the bridge shown in the 1886 illustration with a 2010 view of the later bridge. Exact architectural reconstructions require additional engineering drawings.</p>'+storylink('gay-bridge')+'</section>')
explore_page('support','Support KnoxLore','The most useful support is free: a correction, a source, a photograph with names on it.','<div class="article prose"><h2>Send what you know</h2><p>A date from a family Bible can settle a question that newspapers left open. <a href="/submit/">Tell us something</a>, or help <a href="/community/">identify a photograph</a>.</p><h2>Support the institutions behind the stories</h2><p>KnoxLore depends on work done by others. The <a href="https://knoxvillehistoryproject.org/">Knoxville History Project</a>, the <a href="https://www.easttnhistory.org/">East Tennessee Historical Society</a>, the <a href="https://www.beckcenter.net/">Beck Cultural Exchange Center</a> and the <a href="https://www.knoxcountylibrary.org/calvin-m-mcclung-collection">McClung Historical Collection</a> collect, research and preserve the record. They are independent of KnoxLore and have not endorsed it.</p><h2>Partnerships and sponsorship</h2><p>KnoxLore has no advertising, shop, membership or donation page today. Museums, bookshops, tour guides, preservation groups and local businesses with an idea are welcome to <a href="/contact/?type=Partnership%20or%20sponsorship">get in touch</a>. Any sponsored material would be labeled, and it would not change what a story says.</p></div>')
