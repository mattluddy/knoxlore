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
 ('support','Support KnoxLore','Useful ways to help, and how to propose a partnership.')
]
_ways=[('Read',['guides','lists','collections','decades','timeline','neighborhoods','streets','east-tennessee','mystery-files','latest']),
 ('Look',['gallery','then-now','time-machine','museum','reconstructions','photo-lab','vintage']),
 ('Go',['map','walks','lore-map','field-journal']),
 ('Play and take part',['discovery','today','quiz','listen','community','support'])]
_more={'guides':('Reading guides','Every story, arranged in a sensible order by subject.'),'decades':('Decades','The twentieth century to now, ten years at a time.'),'timeline':('Timeline','Dated stories from the 1700s onward.'),'map':('Story map','Landmarks and vanished buildings, pinned and searchable.'),'vintage':('Vintage Knoxville','Diners, drive-ins, department stores and neon.')}
_info={s:(t,d) for s,t,d in experiences}|_more
page('/explore/','Explore Knoxville history: maps, photographs, walks and reading guides','All the ways into the KnoxLore archive: reading guides, historic photographs, a story map, walking tours, a quiz and more.','<div class="shell"><div class="pagehead"><h1>Explore</h1><p>Maps, photographs, walks and reading lists built from the same archive of stories.</p></div>'+''.join(f'<section class="section"><div class="sectionhead"><h2>{E(h)}</h2></div><ul class="ways">'+''.join(f'<li><a href="/{s}/"><strong>{E(_info[s][0])}</strong><span>{E(_info[s][1])}</span></a></li>' for s in ss)+'</ul></section>' for h,ss in _ways)+'</div>')
pairs=[('Market Square before the second Market House','market1889','market2022','The earlier Market House was replaced before the later building disappeared. The comparison shows the same public square from different viewpoints.','market'),
 ('Market Square','market1941','market2022','The Market House stood in the square before its demolition in 1960. These different viewpoints show the change in use; they are not precisely aligned.','market'),
 ('Gay Street river crossing','gay-bridge','gaybridge2010','The 1886 illustration shows an earlier bridge; the 2010 photograph documents a later crossing and skyline. The illustration is not a photograph.','gay-bridge'),
 ('Blount Mansion','blount','blount2019','The 1934 architectural survey documents the building plan; a later photograph shows its exterior. These are different types of evidence.','blount'),
 ('Post Office and Custom House','mcclung','custom-house','The same building photographed around 1900–1906 and in 2010, from similar corner angles. The street, utility poles and surrounding skyline changed around it.','custom-house'),
 ('Andrew Johnson Hotel','andrew-johnson','v10-photo-032','The hotel tower seen from the south around 1941 and in 2010. The viewpoints differ: the earlier photograph looks up past houses on the hillside below the hotel.','andrew-johnson'),
 ('Norris Dam','norris-dam','v10-photo-081','A construction photograph from about 1933–1936 and a later view of the finished dam. The two photographs show different parts of the dam and are not aligned; the date of the later photograph is not recorded.','norris-dam')]
def credits(k):
 u,a,l,href=image_data(k)
 return f'<a href="{E(href,quote=True)}">{E(a)} · {E(l)}</a>'+license_details(k,l)
def image_tag(k,cls='',full=False):
 u,a,_,_=image_data(k);t=f'<img class="{cls}" src="{u}" data-original="{original_url(u)}"{image_dimensions(u)} alt="{E(a,quote=True)}" loading="lazy" decoding="async">'
 return f'<a class="photo-link photo-full" href="{E(original_url(u),quote=True)}" data-lightbox aria-label="View full-size image: {E(a,quote=True)}">{t}</a>' if full else t
comparisons=''
for i,(title,a,b,desc,k) in enumerate(pairs):
 comparisons+=f'<section class="section comparison"><h2>{E(title)}</h2><div class="compare-frame" data-compare>{image_tag(b,"compare-after")}<div class="compare-before">{image_tag(a)}</div><span class="compare-tag left">Earlier</span><span class="compare-tag right">Later</span><span class="compare-line" aria-hidden="true"></span></div><label for="compare-{i}">Reveal earlier image</label><input id="compare-{i}" type="range" min="0" max="100" value="50" data-compare-range><div class="credit-pair"><small>{credits(a)}</small><small>{credits(b)}</small></div><p>{E(desc)}</p>{storylink(k)}</section>'
explore_page('then-now','Then & Now','Drag the slider over each pair. Later photographs are dated, not represented as present-day views; different camera positions are not geometrically aligned.',comparisons)
years=[('1871','map1871','Bird’s-eye rendering of the expanding city.'),('1886','map1886','A later illustration records a changing streetscape.')]
explore_page('time-machine','Knoxville map time machine','Explore two historic bird’s-eye illustrations and original Sanborn insurance atlases. They are not georeferenced overlays.', '<section class="panel"><label for="mapyear">Map year: <output id="mapyearlabel">1871</output></label><input type="range" id="mapyear" min="0" max="1" value="0" step="1"><div class="historic-map-view">'+''.join(f'<figure data-map-year="{i}"'+(' hidden' if i else '')+f'>{image_tag(k,full=True)}<figcaption>{E(desc)} · {credits(k)} <a href="{original_url(image_data(k)[0])}" target="_blank" rel="noopener">Open larger map</a></figcaption></figure>' for i,(y,k,desc) in enumerate(years))+'</div></section><section class="section"><h2>Original Sanborn atlas sheets</h2><div class="experience-grid">'+''.join(link_card(u,y+' Knoxville',d,'Open Library of Congress') for y,u,d in [('1884','https://www.loc.gov/item/sanborn08331_001/','13 sheets from December 1884.'),('1890','https://www.loc.gov/resource/g3964km.g3964km_g083311890/?st=gallery','March 1890 edition.'),('1903','https://www.loc.gov/resource/g3964km.g3964km_g083311903/?st=gallery','1903 insurance-map edition.')])+'</div><p>Atlases are public domain; Library of Congress, Geography and Map Division, Sanborn Maps Collection.</p></section>')
cases=[
 ('courthouse-spirit','Old newspaper reporting documents that the tale circulated.','The cause of the reported ringing is not established.','Locate matching original newspaper pages and corroborating records.'),
 ('tunnels','Historic street-level changes and underground building spaces are documented.','A citywide connected secret network is unproven.','Compare dated engineering plans, property surveys and restricted archival records; do not enter hidden areas.'),
 ('cavetts','The settlement and conflict are historically recorded.','The precise station site is contested.','Compare early land and treaty-era documentary sources; no private location is mapped.'),
 ('gallows','Historical records and local accounts connect the area with executions.','Later retellings vary in detail and location.','Compare contemporary newspaper references and period maps.'),
 ('mabry-apparition','The house and family history can be independently sourced.','A reported apparition is testimony, not proof of supernatural activity.','Trace the earliest version of the account and its provenance.'),
 ('clifftop-park','A historical account notes landscape work in 1893.','The park proposal and its exact location remain uncertain.','Seek correspondence, drawings and municipal documents.'),
 ('conjure','The story can be investigated in documentary and cultural context.','Later retellings may blur evidence and tradition.','Compare archival reporting and relevant cultural history.')]
case_html=''
for k,known,uncertain,nextstep in cases:
 case_html+=f'<article class="panel case"><div>{badge(by[k])}<h2>{storylink(k)}</h2></div><div class="evidence-cols"><div><h3>What is supported</h3><p>{E(known)}</p></div><div><h3>What remains unresolved</h3><p>{E(uncertain)}</p></div><div><h3>Research next</h3><p>{E(nextstep)}</p></div></div></article>'
explore_page('mystery-files','Mystery Files','Investigative reading guides: documented records, uncertainty, and responsible next steps. No amateur crime investigation or trespass.',case_html+'<section class="section"><h2>Unsolved cases and public appeals</h2><p>Victim-centered records only. Contact the relevant investigating agency with genuine information, not KnoxLore.</p>'+grid([by[k] for k in ['manning','quarry-case','brown-case','fox-case','sanderson-case','missing']])+'</section>')
# Dedicated map: only public historic places, not private / crime / cave locations.
pinlookup={k:(lat,lng) for k,lat,lng in pins}
pinlookup['blount']=(35.961111,-83.915278)
lorepins=[
 ('bijou','Ghost story','Public theater; access subject to operator.'),
 ('mabry-house','Ghost story','Public museum; check admission.'),
 ('market','Lost landmark','Former Market House area; public plaza.'),
 ('gay-street','Hidden history','General Gay Street corridor; no underground access implied.'),
 ('sunsphere','Lost fairgrounds','World’s Fair landmark; public park area.')]
lp=[dict(slug=k,title=by[k]['title'],lat=pinlookup[k][0],lng=pinlookup[k][1],kind=typ,note=note) for k,typ,note in lorepins]
(SITE/'assets'/'lore-pins-v4.json').write_text(json.dumps(lp))
leaflet='<link rel="stylesheet" href="/assets/vendor/leaflet/leaflet.css"><script src="/assets/vendor/leaflet/leaflet.js" defer></script>'
page('/lore-map/','Knoxville mystery and lost places map','Public historical places associated with legends and bygone landmarks.',shell('Mystery & lost places map','Only approximate public landmark locations are shown. A ghost-story marker indicates folklore, not a supernatural finding.', '<div class="map-controls"><label for="lorefilter">Show</label><select id="lorefilter"><option value="">All locations</option><option>Ghost story</option><option>Lost landmark</option><option>Hidden history</option><option>Lost fairgrounds</option></select></div><div id="lore-map" class="explore-map" aria-label="Public landmark map"></div><p id="lorestatus" aria-live="polite">If maps are unavailable, use the list below.</p><div class="grid">'+''.join(f'<article class="card"><span class="eyebrow">{E(typ)}</span><h3>{storylink(k)}</h3><p>{E(note)}</p></article>' for k,typ,note in lorepins)+'</div>'),extra=leaflet)
walks=[
 ('founders','Knoxville’s founding landscape','Start with the town’s earliest institutions; return to the public plaza.',['james-white','blount','market']),
 ('gay-culture','Gay Street arts & commerce','Follow public downtown sidewalks and visit the cultural institutions in your own time.',['bijou','tennessee-theatre','mcclung','market']),
 ('rail-city','Railroad and downtown heritage','From the station area toward the downtown commercial district.',['southern-station','gay-street','market']),
 ('memory','Cemeteries and remembrance','Two adjacent cemeteries, each with a distinct role in Knoxville’s history.',['old-gray','national-cemetery']),
 ('fair','From fairgrounds to public park','Explore the Sunsphere and read the wider fair story.',['sunsphere'])]
walk_html='<p class="notice">These are suggested landmark sequences, not verified turn-by-turn or accessibility routes. Check sidewalk closures, hours, admission, cemetery rules and crossing conditions. GPS is optional and approximate; location stays on your device, and never triggers automatic check-ins.</p>'
for w,name,desc,stops in walks:
 walk_html+=f'<section class="panel walk" data-walk="{w}"><h2>{E(name)}</h2><p>{E(desc)}</p><progress value="0" max="{len(stops)}" aria-label="Tour progress"></progress> <span data-walk-progress aria-live="polite">0 / {len(stops)} visited</span><ol class="walk-stops">'
 for k in stops:
  lat,lng=pinlookup[k]
  mapurl=f'https://www.openstreetmap.org/?mlat={lat}&mlon={lng}#map=18/{lat}/{lng}'
  walk_html+=f'<li><div><h3>{storylink(k)}</h3><p>{E(by[k]["summary"])}</p><a href="{mapurl}" target="_blank" rel="noopener">View approximate location</a></div><label class="visit-check"><input type="checkbox" data-visit="{k}"> Mark visited</label><button class="btn alt proximity" data-lat="{lat}" data-lng="{lng}" type="button">Check distance</button><span class="small" aria-live="polite" data-proximity-status></span></li>'
 walk_html+='</ol></section>'
walk_html+='<p>For additional professionally researched tours, see <a href="https://knoxvillehistoryproject.org/self-guided-walking-tours/">Knoxville History Project</a> and <a href="https://www.knoxheritage.org/education/tours/">Knox Heritage</a>.</p>'
explore_page('walks','Historical walking tours','Five suggested public-landmark walks and a device-local field journal.',walk_html)
streets=[
 ('Gay Street','The commercial and cultural spine of downtown.',['gay-street','great-fire','bijou','tennessee-theatre','queen-theatre','sw-cafeteria','farragut-hotel','courthouse-spirit']),
 ('Market Street & Market Square','A gathering space, food market and civic center.',['market','sit-ins','fouche-block']),
 ('Kingston Pike','A historic westward corridor of estates and neighborhoods.',['bearden','westwood','crescent-bend','bleak-house','sequoyah-hills']),
 ('Broadway & North Knoxville','Neighborhood growth and memory.',['emory-place','old-gray','national-cemetery','old-north','fountain-city']),
 ('South Knoxville & the river','Crossings, industry and the communities south of downtown.',['henley-bridge','gay-bridge','vestal','marble','kerns','fort-dickerson'])]
st='<label for="streetselect">Choose a street or corridor</label><select id="streetselect"><option value="">All corridors</option>'+''.join(f'<option value="{i}">{E(x[0])}</option>' for i,x in enumerate(streets))+'</select>'
for i,(name,desc,slugs) in enumerate(streets):
 st+=f'<section class="section" data-street="{i}"><h2>{E(name)}</h2><p>{E(desc)}</p>{grid([by[k] for k in slugs])}</section>'
explore_page('streets','Historical street explorer','Follow relationships between streets, buildings and the stories that shaped each corridor.',st)
neighborhoods=[('West Knoxville',['bearden','sequoyah-hills','westwood','crescent-bend','bleak-house','western-plaza-lore','lakeshore-hospital-history']),('North Knoxville',['fountain-city','old-north','fourth-gill','emory-place','sharps-ridge','brookside-mills','knoxville-general-hospital','rankin-restaurant']),('Northwest Knoxville',['mechanicsville','lonsdale','beaumont','knox-college']),('South Knoxville',['vestal','kerns','marble','fort-dickerson','island-home','ijams','neubert-springs','marble-springs']),('East Knoxville',['park-city','burlington','mabry-house','beck','chilhowee','howell-nurseries','george-barber','knoxville-zoo-origins','colored-high-school']),('Downtown',['old-city','market','gay-street','fouche-block'])]
explore_page('neighborhoods','Knoxville neighborhood histories','Explore local identities through historical articles. Groupings are broad, not legal boundaries; residents’ private property must be respected.', ''.join(f'<section class="section"><h2>{E(name)}</h2>{grid([by[k] for k in slugs])}</section>' for name,slugs in neighborhoods))
theme_collections=[
 ('unsolved','Unsolved Knoxville',['manning','quarry-case','brown-case','fox-case','sanderson-case','missing']),
 ('after-dark','Knoxville after dark',['courthouse-spirit','mabry-apparition','bijou','presbyterian-ghost','baker-peters']),
 ('beneath','Beneath Knoxville',['gay-street','tunnels','caves','first-creek','sanborn']),
 ('dark-history','Knoxville’s difficult history',['great-fire','riot','urb-renewal','scarboro','mabry-feud']),
 ('forgotten-towns','Forgotten towns',['wheat','robertsville','elza','new-bethel','new-hope','happy-valley','morganton','elkmont','palmyra-plan']),
 ('never-was','Knoxville that never was',['fouche-block','wnox-auditorium','clifftop-park','sharps-ridge']),
 ('appalachian-lore','Appalachian lore',['spearfinger','wampus','apple-devil','wildman','white-mule']),
 ('vintage','Vintage Knoxville',['queen-theatre','riviera','sw-cafeteria','chilhowee','market','staubs','imperial-hotel']),
 ('historic-homes','Historic homes',['blount','ramsey','mabry-house','westwood','crescent-bend','bleak-house','james-white'])]
theme_context={
 'unsolved':("Some questions can be addressed through historical research, such as the subjects of Leola Manning's recording. Others belong to official law-enforcement investigations. This collection explicitly distinguishes those purposes: read the historical profiles and consult official agencies for case updates. It does not invite private investigation.",'case-records'),
 'after-dark':("The recurring stories of unusual experiences at Knoxville buildings are part of the city's oral history. Start with each property's verifiable architecture and social history, then consider whether the alleged event is supported by independent records. The evidence labels refer to the central claim, not every variation of the tale.",'folklore'),
 'beneath':("The underground landscape includes documented street-grade changes, waterways and geological cavities, each with a separate origin. An old photograph cannot establish a continuous tunnel network. Read the actual records and maps; no entry directions to sensitive infrastructure or caves are provided.",'hidden-city'),
 'dark-history':("Knoxville's history includes racial injustice, loss of homes and unequal treatment alongside major public tragedies. These accounts concern real people and historical consequences rather than sensationalized events. Read them alongside the civic institutions and community leaders that preserved the record.",'difficult-history'),
 'forgotten-towns':("The region's changing landscape includes displaced communities, wartime settlements and proposed places that were never built. The distinction between these categories matters: a former community had residents with memories, while an unrealized plan records the ambitions of its era.",'secret-city'),
 'never-was':("Architectural plans and proposals record possibilities, not necessarily completed projects. Some ventures constructed facilities but never achieved their intended purpose; others remained ideas. Dated records tell us what actually existed.",'downtown-buildings'),
 'appalachian-lore':("Creature narratives, traditional stories and local legends circulate through Appalachia in different forms. Preserve the cultural context, distinguish Cherokee traditions from later retellings, and avoid treating a regional story as evidence of a particular Knoxville sighting.",'folklore'),
 'vintage':("The theaters, market buildings and restaurants of earlier Knoxville help reconstruct the routines of residents. Many have closed, changed names or been replaced. Compare source dates and image captions to understand which version of a place you are reading about.",'nostalgia'),
 'historic-homes':("These surviving or reconstructed properties span different eras of local domestic architecture. Their collections and structures reveal the lives of the people who occupied them and the resources on which households depended. Historic status is not a guarantee of access.",'historic-architecture')
}
for slug,title,slugs in theme_collections:
 desc,g=theme_context[slug]
 explore_page(slug,title,desc,'<p><a href="'+guide_url(g)+'">Read the wider historical guide →</a></p>'+grid([by[k] for k in slugs],featured=True))
# Museum: browsable evidence carousel alternative, not invented exhibits.
museum='<section class="section"><h2>Browse the archive by object</h2><div class="map-controls"><label for="museumfilter">Object type</label><select id="museumfilter"><option value="">All objects</option><option>Photograph</option><option>Map or illustration</option><option>Architectural drawing</option></select></div><div class="gallery-grid">'
for k in list(images)+list(more_images):
 typ=photo_kind(k)
 museum+=f'<article class="gallery-item" data-object="{E(typ)}">{photo(k)}<p class="small">{typ}</p>'+ (storylink(photo_related(k)) if photo_related(k) in by else '')+'</article>'
museum+='</div></section><section class="section"><h2>Original document collections</h2><div class="experience-grid">'+''.join(link_card(u,n,'Browse records and collection descriptions.','Open source') for n,u in sources)+'</div></section>'
explore_page('museum','KnoxLore virtual museum','An online exhibit of archival photographs, maps and architectural drawings; no physical collection is implied.',museum)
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
explore_page('today','This Day in Knoxville History','Dates below have source support. If no anniversary is verified for today, enjoy a featured story without implying it happened on this date.', '<div class="panel"><h2 id="today-title">Today’s archive discovery</h2><p id="today-msg">Select a date below to explore verified anniversaries.</p><div id="daily-card"></div><label for="anniversarydate">Browse by date</label><input type="date" id="anniversarydate"></div><section class="section"><h2>Verified anniversary calendar</h2><div class="timeline">'+''.join(f'<article class="event" data-anniversary="{date}"><time>{date} · {y}</time><h3>{E(title)}</h3><p>{storylink(k)} · <a href="{u}">Date source</a></p></article>' for date,y,title,k,u in anniversaries)+'</div></section><div id="daily-pool" hidden>'+''.join(f'<div>{card(t)}</div>' for t in T if t['confidence']=='Documented')+'</div>')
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
qhtml='<form id="historyquiz">'
for i,(q,opts,ans,k) in enumerate(quiz):
 qhtml+=f'<fieldset class="panel quiz-question" data-answer="{ans}"><legend>{E(q)}</legend>'+''.join(f'<label><input type="radio" name="q{i}" value="{j}" required> {E(opt)}</label>' for j,opt in enumerate(opts))+f'<p class="quiz-explain" hidden>Answer: {E(opts[ans])}. Read {storylink(k)}.</p></fieldset>'
qhtml+='<button class="btn" type="submit">Check answers</button> <button class="btn alt" type="reset">Start over</button><p id="quiz-result" role="status"></p></form>'
explore_page('quiz','Knoxville history quiz','Ten questions from the research archive. Explore the source-linked explanations after checking your answers.',qhtml)
explore_page('field-journal','Your field journal','Track discoveries on this device; no account, cloud sync or location history is collected.', '<div class="stat-grid"><div class="panel"><h2 id="journal-visited">0</h2><p>Landmarks marked visited</p></div><div class="panel"><h2 id="journal-saved">0</h2><p>Saved stories</p></div><div class="panel"><h2 id="journal-badge">New explorer</h2><p>Milestone</p></div></div><div id="journal-list" class="grid"></div><p><a class="btn" href="/walks/">Explore walks</a> <a class="btn alt" href="/saved/">Saved stories</a></p><button class="btn alt" type="button" id="exportjournal">Export journal</button>')
explore_page('community','Community archives','Help preserve local memories and put names to unidentified photographs.','<div class="article prose"><p>Many of the best clues to Knoxville history sit in shoeboxes and family stories. You can describe a memory or a photograph here and send it to the editor. Photographs themselves cannot be uploaded: describe the picture, and say if you are willing to share a copy.</p><p>Please leave out private details about living people, anything about minors, and tips about open criminal cases.</p>'+message_form(['Personal memory','Photograph or map lead','Folklore account','Research request','Correction'],'What or who is it about?',('The memory, photograph or question','Who told you, or what is written on the back?'),date=True)+FORM_NOTE+'</div>')
lab='<section class="panel"><label for="labphoto">Choose an archival photograph</label><select id="labphoto">'+''.join(f'<option value="{i}">{E(image_data(k)[1])}</option>' for i,k in enumerate(['market1889','market1941','streetcars','great-fire','fort-sanders','courthouse-current']))+'</select><div class="lab-image">'+''.join(f'<figure data-lab-photo="{i}"'+(' hidden' if i else '')+f'>{image_tag(k,full=True)}<figcaption>{credits(k)}</figcaption></figure>' for i,k in enumerate(['market1889','market1941','streetcars','great-fire','fort-sanders','courthouse-current']))+'</div><div class="lab-controls"><label>Contrast <input type="range" min="50" max="170" value="100" id="contrast"></label><label>Brightness <input type="range" min="65" max="145" value="100" id="brightness"></label><label>Warm tone <input type="range" min="0" max="100" value="0" id="sepia"></label><button class="btn alt" id="resetlab" type="button">Restore original view</button></div></section><p>These are temporary display adjustments, not AI restoration or historical colorization. The original file is unchanged; adjusted colors are not evidence.</p>'
explore_page('photo-lab','Historical photograph lab','Inspect a selected photograph by adjusting display contrast, brightness and warmth.',lab)
listen_slugs=['james-white','worlds-fair','great-fire','courthouse-spirit','market','marble','gay-street','oak-ridge','bearden','robertsville']
listenhtml='<div class="notice">Uses the device’s built-in text-to-speech when available. No recorded voiceover or uploaded audio. Voice availability depends on your browser.</div><div class="panel"><label for="listenstory">Choose a story</label><select id="listenstory">'+''.join(f'<option value="{k}">{E(by[k]["title"])}</option>' for k in listen_slugs)+'</select><label for="speechrate">Speed</label><select id="speechrate"><option value=".85">Slower</option><option value="1" selected>Normal</option><option value="1.2">Faster</option></select><div class="actions"><button type="button" class="btn" id="playstory">Read aloud</button><button type="button" class="btn alt" id="pausestory">Pause / resume</button><button type="button" class="btn alt" id="stopstory">Stop</button></div><p id="speechstatus" role="status"></p></div><div id="listen-text">'+''.join(f'<section class="section" data-listen="{k}"'+(' hidden' if i else '')+f'><h2>{storylink(k)}</h2><p>{E(by[k]["summary"])}</p><div class="speech-body">'+''.join(f'<p>{E(p.removeprefix("## "))}</p>' for p in (ED/'articles'/f'{k}.txt').read_text().strip().split('\n\n'))+'</div></section>' for i,k in enumerate(listen_slugs))+'</div>'
explore_page('listen','Listen to KnoxLore','Read or listen to ten existing sourced stories using your browser’s speech functionality.',listenhtml)
explore_page('reconstructions','Reading lost landscapes','Source-based visual interpretation, not fabricated archival photography or a claim of exact architectural reconstruction.', '<section class="section"><h2>Market Square before and after</h2><div class="credit-pair">'+photo('market1889')+photo('market2022')+'</div><div class="panel"><h3>What changed?</h3><div class="diagram-pair"><div><strong>Historic square</strong><div class="diagram-street">Public square<div class="diagram-house">Market House</div></div></div><div><strong>Later square</strong><div class="diagram-street">Open pedestrian gathering space</div></div></div><p class="small">Original conceptual diagram, not to scale; it shows a shift in use, not a surveyed building footprint. Source: <a href="https://knoxvillehistoryproject.org/downtown-market-square/">Knoxville History Project</a>.</p></div></section><section class="section"><h2>Early river crossings</h2><div class="credit-pair">'+photo('gay-bridge')+photo('gaybridge2010')+'</div><p>Compare the bridge shown in the 1886 illustration with a 2010 view of the later bridge. Exact architectural reconstructions require additional engineering drawings.</p>'+storylink('gay-bridge')+'</section>')
explore_page('support','Support KnoxLore','The most useful support is free: a correction, a source, a photograph with names on it.','<div class="article prose"><h2>Send what you know</h2><p>A date from a family Bible can settle a question that newspapers left open. <a href="/submit/">Tell us something</a>, or help <a href="/community/">identify a photograph</a>.</p><h2>Support the institutions behind the stories</h2><p>KnoxLore depends on work done by others. The <a href="https://knoxvillehistoryproject.org/">Knoxville History Project</a>, the <a href="https://www.easttnhistory.org/">East Tennessee Historical Society</a>, the <a href="https://www.beckcenter.net/">Beck Cultural Exchange Center</a> and the <a href="https://www.knoxcountylibrary.org/calvin-m-mcclung-collection">McClung Historical Collection</a> collect, research and preserve the record. They are independent of KnoxLore and have not endorsed it.</p><h2>Partnerships and sponsorship</h2><p>KnoxLore has no advertising, shop, membership or donation page today. Museums, bookshops, tour guides, preservation groups and local businesses with an idea are welcome to <a href="/contact/?type=Partnership%20or%20sponsorship">get in touch</a>. Any sponsored material would be labeled, and it would not change what a story says.</p></div>')
