# Knoxville Facts: reference pages built from committed data files. Executed by build.py.
# Data: editorial/weather-records.json (NWS/ACIS daily record), national-register.json (NPS), earthquakes.json (USGS), mayors.tsv.
_MON=['January','February','March','April','May','June','July','August','September','October','November','December']
def fdate(s,year=True):
 y,m,d=s.split('-'); return f'{_MON[int(m)-1]} {int(d)}'+(f', {y}' if year else '')
def num(x): return f'{x:g}'
def table(caption,heads,rows,cls=''):
 """Accessible data table. Cells are trusted HTML built here; the first column is the row header."""
 h=''.join(f'<th scope="col">{x}</th>' for x in heads)
 b=''.join('<tr>'+f'<th scope="row">{r[0]}</th>'+''.join(f'<td>{c}</td>' for c in r[1:])+'</tr>' for r in rows)
 return f'<div class="table-wrap" tabindex="0" role="region" aria-label="{E(re.sub("<[^>]+>","",caption),quote=True)}"><table class="fact-table {cls}"><caption>{caption}</caption><thead><tr>{h}</tr></thead><tbody>{b}</tbody></table></div>'
def bar(v,top): return f'<span class="fact-bar" aria-hidden="true"><i style="width:{max(.5,100*v/top):.1f}%"></i></span>'
def srcs(items): return '<section class="section" id="story-sources"><h2>Sources</h2><ul class="source-list">'+''.join(f'<li><a href="{E(u,quote=True)}">{E(l)}</a></li>' for l,u in items)+'</ul><p class="small">Compiled December 2026. <a href="/submit/">Suggest a correction.</a></p></section>'
fact_pages=[
 ('population','Knoxville population by decade','How the city and Knox County grew, from 1900 to 2020.'),
 ('weather-records','Knoxville weather records','The hottest, coldest, wettest and snowiest days since 1871.'),
 ('white-christmas','White Christmases in Knoxville','Every Christmas Day with measurable snow on record.'),
 ('mayors','Mayors of Knoxville','A list from 1815 to today, with stories about the people on it.'),
 ('national-register','Knox County on the National Register',"Historic places on the nation's official list."),
 ('earthquakes','Earthquakes near Knoxville','The strongest recorded within about 60 miles since 1900.'),
 ('famous-people','Famous people from Knoxville','Writers, musicians, actors and athletes, and what ties them here.'),
 ('a-z','A–Z of Knoxville history','Every story in the archive, in alphabetical order.'),
]
def fact_page(slug,title,desc,lead,body,sources=None,meta=None,schema_extra=None):
 path=f'/facts/{slug}/' if slug else '/facts/'
 crumbs='<div class="crumb"><a href="/">Home</a> / '+('<a href="/facts/">Knoxville facts</a>' if slug else 'Knoxville facts')+'</div>'
 more='' if not slug else '<section class="section"><h2>More Knoxville facts</h2><div class="experience-grid">'+''.join(link_card(f'/facts/{s}/',t,d,'See the facts') for s,t,d in fact_pages if s!=slug)+'</div></section>'
 items=[{'@type':'ListItem','position':1,'name':'Home','item':D+'/'},{'@type':'ListItem','position':2,'name':'Knoxville facts','item':D+'/facts/'}]
 if slug: items.append({'@type':'ListItem','position':3,'name':title,'item':D+path})
 graph=[{'@type':'WebPage','name':title,'description':desc,'url':D+path,'dateModified':'2026-12-22','inLanguage':'en-US'},{'@type':'BreadcrumbList','itemListElement':items}]+(schema_extra or [])
 page(path,title,desc,f'<div class="shell facts"><div class="pagehead">{crumbs}<h1>{E(title)}</h1><p>{lead}</p></div>{body}{srcs(sources) if sources else ""}{more}</div>',schema={'@context':'https://schema.org','@graph':graph},meta_title=meta)
def story(k,label): return f'<a href="/stories/{k}/">{E(label)}</a>'

# --- Population ---------------------------------------------------------
city={1900:32637,1910:36346,1920:77818,1930:105802,1940:111580,1950:124769,1960:111827,1970:174587,1980:175045,1990:169761,2000:173890,2010:178874,2020:190740}
county={1800:None,1890:59557,1900:74302,1910:94187,1920:112926,1930:155902,1940:178468,1950:223007,1960:250523,1970:276293,1980:319694,1990:335749,2000:382032,2010:432226,2020:478971}
_rows=[];_prev=None
for y,v in city.items():
 ch='' if _prev is None else f'{100*(v-_prev)/_prev:+.1f}%'.replace('-','−'); _prev=v
 _rows.append([str(y),f'{v:,}'+bar(v,200000),ch or '–',f'{county[y]:,}'])
fact_page('population','Knoxville population by decade','Knoxville and Knox County population from the 1900 to 2020 censuses, with the annexations of 1917 and 1962 that explain the biggest jumps.',
 'Knoxville had 190,740 residents at the 2020 census, the most ever counted in the city. Knox County had 478,971.',
 '<section class="section">'+table('Census population of Knoxville and Knox County',['Census','City of Knoxville','City change','Knox County'],_rows)+'</section>'
 '<div class="prose"><h2>Why the city doubled between 1910 and 1920</h2><p>Most of that growth came from redrawing the map. Knoxville annexed surrounding communities in 1917, including '+story('lonsdale','Lonsdale')+', '+story('beaumont','Beaumont')+' and much of '+story('vestal','Vestal')+'. Boosters called it the “114 percent city.”</p>'
 '<h2>The lost decade</h2><p>The 1950s were the hardest years on the chart. The city lost about 10 percent of its people as mills closed and families moved to new suburbs outside the line.</p>'
 '<h2>The big annexation of 1962</h2><p>Knoxville answered by moving the line. In 1962 it took in Bearden, '+story('fountain-city','Fountain City')+' and other large communities, and the 1970 census shows the result. City signs of the era claimed about 180,000 people. The Knoxville History Project has pointed out that it took decades for the count to catch up with the claim.</p>'
 '<h2>About the numbers</h2><p>The figures come from the U.S. Census Bureau. Those for 1900 to 2010 are as tabulated by Knoxville-Knox County Planning. For 1990 some references give the first published city count of 165,121 instead of the 169,761 used here.</p></div>',
 [('Knoxville-Knox County Planning — Historical population','https://knoxplanning.org/data/population/historical'),('U.S. Census Bureau — QuickFacts, Knoxville city, Tennessee','https://www.census.gov/quickfacts/knoxvillecitytennessee'),('U.S. Census Bureau — Population of States and Counties, 1790–1990 (PDF)','https://www2.census.gov/library/publications/decennial/1990/population-of-states-and-counties-us-1790-1990/population-of-states-and-counties-of-the-united-states-1790-1990.pdf'),('Knoxville History Project — The Big 1-8-0','https://knoxvillehistoryproject.org/the-big-1-8-0/')],
 meta='Knoxville, TN Population by Decade, 1900–2020')

# --- Weather --------------------------------------------------------------
W=json.loads((ED/'weather-records.json').read_text()); W['hot']=[x for x in W['hot'] if x[0]>=102]; _wsrc=[('Applied Climate Information System (NOAA Regional Climate Centers) — daily data, Knoxville Area','https://scacis.rcc-acis.org/'),('National Weather Service, Morristown, Tennessee','https://www.weather.gov/mrx/')]
def deg(x): return f'{num(x)}°F'.replace('-','−')
_mrows=[[_MON[int(m)-1],f'{v[4]:.0f}° / {v[5]:.0f}°',f'{v[6]:.1f} in.',f'{deg(v[0])}<br><small>{fdate(v[1])}</small>',f'{deg(v[2])}<br><small>{fdate(v[3])}</small>'] for m,v in W['months'].items()]
_seas=sorted(W['seasons'],key=lambda s:-s[1])[:10]
_xs=[r for r in W['xmas'] if r[4] not in('M','T') and float(r[4])>0]
fact_page('weather-records','Knoxville weather records','Record high and low temperatures, the snowiest days and winters, and the wettest days in Knoxville, Tennessee, from daily observations since 1871.',
 'The hottest temperature on record in Knoxville is <strong>105°F</strong>, on June 30 and July 1, 2012. The coldest is <strong>−24°F</strong>, on January 21, 1985.',
 '<div class="fact-stats"><div><b>105°F</b><span>Highest, June 30 and July 1, 2012</span></div><div><b>−24°F</b><span>Lowest, January 21, 1985</span></div><div><b>17.5 in.</b><span>Most snow in a day, February 13, 1960</span></div><div><b>6.14 in.</b><span>Most rain in a day, July 16, 1917</span></div></div>'
 '<section class="section">'+table('Averages and records by month',['Month','Average high / low','Average rain and melted snow','Record high','Record low'],_mrows)+'<p class="small">Averages are for 1991–2020, calculated by KnoxLore from the daily record. Where a record was tied, the date shown is the most recent for highs and the earliest for lows.</p></section>'
 '<div class="fact-cols">'+table('Hottest days',['Date','High'],[[fdate(d),deg(v)] for v,d in W['hot'][:10]])+table('Coldest mornings',['Date','Low'],[[fdate(d),deg(v)] for v,d in W['cold'][:10]])
 +table('Snowiest days',['Date','Snowfall'],[[fdate(d),f'{v:.1f} in.'] for v,d in W['snow'][:10]])+table('Wettest days',['Date','Rain and melted snow'],[[fdate(d),f'{v:.2f} in.'] for v,d in W['wet'][:10]])+'</div>'
 '<section class="section">'+table('Snowiest winters',['Winter','Total snowfall'],[[f'{s[0]}–{str(s[0]+1)[2:]}',f'{s[1]:.1f} in.'+bar(s[1],60)] for s in _seas])+'</section>'
 f'<div class="prose"><h2>How often does it reach 100 in Knoxville?</h2><p>Not often. The thermometer has reached 100°F or more on {W["d100"]} days since 1871, most recently on {fdate(W["last100"])}. The summer of 1936 had the most days at 90°F or above, with {W["days90"][0][1]}.</p>'
 f'<h2>How often does it fall below zero?</h2><p>There have been {W["below0"]} such days in the record. The most recent was {fdate(W["lastbelow0"])}.</p>'
 '<h2>When is the first freeze?</h2><p>Between 1991 and 2020 the typical first freeze came around November 2 and the typical last freeze around the end of March. Individual years varied by weeks on either side.</p>'
 '<h2>The storms people remember</h2><p>Daily totals are counted by calendar day, so a storm that spans two days can be larger than any figure in these tables. The '+story('blizzard-1993','Blizzard of 1993')+' is the best-known example, and '+story('knoxville-freshet','the great flood of 1867')+' came four years before daily records begin.</p>'
 '<h2>About the record</h2><p>These figures come from the official “Knoxville Area” daily record, which joins the city’s successive weather stations into one series. Moving a thermometer can shift its readings, so small differences between the 1880s and today should not be over-read. Snowfall was measured from 1884, with gaps in the winters of 1995–96, 1996–97 and 2000–01 to 2003–04. Data were read through '+fdate(W['end'])+', and recent values may still be revised.</p></div>',
 _wsrc,meta='Knoxville, TN Weather Records: Hottest, Coldest, Snowiest')

# --- White Christmas ------------------------------------------------------
_xm=sorted([r for r in W['xmas'] if r[2]!='M'],key=lambda r:float(r[2]));_xh=sorted([r for r in W['xmas'] if r[1]!='M'],key=lambda r:-float(r[1]))
_meas=[r for r in W['xmas'] if r[4]!='M'];_tr=[r[0][:4] for r in _meas if r[4]=='T']
_big=max(float(r[4]) for r in _xs)
_xbody=('<section class="section">'+table('Christmas Days with measurable snowfall',['Year','Snowfall','High / low'],[[r[0][:4],f'{float(r[4]):.1f} in.'+bar(float(r[4]),_big),f'{deg(float(r[1]))} / {deg(float(r[2]))}'] for r in reversed(_xs)])+'</section>'
 '<div class="prose"><h2>The biggest Christmas snow</h2><p>In 1969 seven inches fell on Christmas Day. No other Christmas comes close. The next largest was in 2010, with 2.5 inches. The 1915 entry looks odd, because the same day reached 62°F, but that is how it stands in the official record.</p>'
 f'<h2>Close calls</h2><p>A trace of snow, meaning flakes that did not add up to a tenth of an inch, was recorded in {", ".join(_tr[:-1])} and {_tr[-1]}.</p>'
 f'<h2>The coldest and warmest Christmases</h2><p>The coldest was {_xm[0][0][:4]}, when the temperature fell to {deg(float(_xm[0][2]))} and rose no higher than {deg(float(_xm[0][1]))}. The warmest was the year before: {deg(float(_xh[0][1]))} in {_xh[0][0][:4]}, eight weeks after the '+story('worlds-fair','World’s Fair')+' closed.</p>'
 '<h2>What counts as a white Christmas?</h2><p>Forecasters usually mean at least one inch of snow on the ground on Christmas morning, whenever it fell. This page counts something slightly different, snow that fell on December 25, because that is what the long daily record shows best. A Christmas with old snow on the ground and clear skies would be missing here.</p>'
 '<p>Snowfall was not recorded before 1884, and the observation is missing for 1996, 2000, 2001 and 2003.</p>'
 '<h2>Christmas in the archive</h2><p>KnoxLore also has stories about how the city kept the holiday, among them '+story('dickens-knoxville-christmas','Dickens and the Knoxville Christmas')+', '+story('christmas-1914','the municipal tree of 1914')+', '+story('chug-rigsby','the fireman Santa Claus')+' and '+story('knoxville-christmas-parades','a century of Christmas parades')+'.</p></div>')
fact_page('white-christmas','White Christmases in Knoxville','Every Christmas Day with measurable snowfall in Knoxville since 1884, with the odds, the biggest Christmas snow and the coldest and warmest Christmases.',
 f'Measurable snow has fallen in Knoxville on Christmas Day {len(_xs)} times in {len(_meas)} years of snowfall records. That is about one year in {round(len(_meas)/len(_xs))}. The most recent was in {_xs[-1][0][:4]}.',
 _xbody,_wsrc,meta='White Christmas in Knoxville, TN: History and Odds')

# --- Mayors ---------------------------------------------------------------
_mayors=[l.split('|') for l in (ED/'mayors.tsv').read_text().splitlines() if l and not l.startswith('#')]
fact_page('mayors','Mayors of Knoxville','A list of the mayors of Knoxville, Tennessee, from Thomas Emmerson in 1815–16 to Indya Kincannon, with links to stories about the people who held the office.',
 'Indya Kincannon has been mayor since 2019. The first was Thomas Emmerson, who took office when the town began electing its own government in 1815 or 1816.',
 '<section class="section">'+table('Mayors of Knoxville',['Years','Mayor'],[[E(y),story(k,n) if k else E(n)] for y,n,k in reversed(_mayors)],'mayors')+'</section>'
 '<div class="prose"><h2>How this list was made</h2><p>The names and years follow The Political Graveyard, a long-running reference on American politicians, which warns that its list may be incomplete. The City of Knoxville’s own history gives 1816 for Emmerson’s election. In the 1850s the office changed hands so often that several names share a single year.</p>'
 '<h2>Some names to know</h2><p>William Rule was mayor in 1873 and again in 1898–99, and was also one of the city’s best-known newspaper editors. Peter Staub built '+story('staubs','the opera house that carried his name')+', and Peter Kern ran a bakery and confectionery on Market Square. '+story('dempster','George Dempster')+' gave the world the Dumpster. '+story('cas-walker','Cas Walker')+' held the office twice, briefly each time.</p><p>Madeline Rogero, elected in 2011, was the first woman to serve. Kincannon is the second.</p>'
 '<p>See also '+story('board-of-aldermen-1816','the town’s first elected board')+' and '+story('old-city-hall','the building that served as City Hall')+'.</p></div>',
 [('The Political Graveyard — Knoxville, Tennessee','https://politicalgraveyard.com/geo/TN/ofc/knoxville.html'),('City of Knoxville — Mayor’s Office','https://www.knoxvilletn.gov/')],meta='List of Mayors of Knoxville, Tennessee (1815–Today)')

# --- National Register ----------------------------------------------------
NRl=json.loads((ED/'national-register.json').read_text())
_kind={'building':'Building','district':'District','site':'Site','structure':'Structure'}
_first=sorted(NRl,key=lambda r:(r[2],r[3]))[0]
fact_page('national-register','Knox County on the National Register',f'A list of {len(NRl)} Knoxville and Knox County listings on the National Register of Historic Places, with the year each was listed and links to KnoxLore stories.',
 f'The National Park Service’s records show {len(NRl)} listings in Knoxville and the rest of Knox County, from grand districts to a gas station shaped like an airplane.',
 '<section class="section">'+table('National Register listings in Knox County',['Place','Type','Listed','Record'],[[story(r[4],r[0]) if r[4] else E(r[0]),_kind[r[1]],r[2],f'<a href="https://npgallery.nps.gov/AssetDetail/NRIS/{r[3]}" aria-label="National Park Service record for {E(r[0],quote=True)}">{r[3]}</a>'] for r in NRl],'register')+'</section>'
 '<div class="prose"><h2>What the list means</h2><p>The National Register is the federal government’s list of places judged worth preserving. A listing is an honor and can open the way to tax credits for repairs. By itself, it does not stop a private owner from changing or demolishing a building.</p>'
 '<p>The first Knox County listing was '+story('blount','Blount Mansion')+' in 1966, the year the program began. A district can include dozens or hundreds of buildings under one name.</p>'
 '<h2>Before you visit</h2><p>Many of these places are private homes, so addresses are left out here. The list comes from Park Service mapping data read in December 2026, and may include buildings that have since been altered or lost. The Park Service record is the place to check for detail.</p>'
 '<p>For more, see '+'<a href="/historic-homes/">historic homes</a> and <a href="/guides/historic-architecture/">architecture and historic homes</a>.</p></div>',
 [('National Park Service — National Register of Historic Places','https://www.nps.gov/subjects/nationalregister/index.htm'),('National Park Service — NPGallery digital archive','https://npgallery.nps.gov/NRHP')],meta='National Register of Historic Places in Knoxville, TN')

# --- Earthquakes ----------------------------------------------------------
Q=json.loads((ED/'earthquakes.json').read_text()); Q=[q for q in Q if q[1]>=3.5]
def _place(p): return re.sub(r'^(\d+) km ([NSEW]+) of ',lambda m:f'{max(1,round(int(m.group(1))*.6214))} mi {m.group(2)} of ',p) if not p.startswith('0 ') else p
fact_page('earthquakes','Earthquakes near Knoxville','The strongest recorded earthquakes within about 60 miles of Knoxville, Tennessee, since 1900, and why East Tennessee has so many small ones.',
 'The strongest earthquake recorded near Knoxville since 1900 was a magnitude 4.7 on November 30, 1973, centered close to Alcoa, about 11 miles from downtown.',
 '<section class="section">'+table('Earthquakes of magnitude 3.5 or more within about 62 miles of downtown Knoxville, 1900 to December 2026',['Date','Magnitude','Location','Miles from downtown'],[[f'<a href="https://earthquake.usgs.gov/earthquakes/eventpage/{q[4]}">{fdate(q[0])}</a>',f'{q[1]:.1f}',E(_place(q[2])),str(q[3])] for q in Q])+'</section>'
 '<div class="prose"><h2>Does Knoxville get earthquakes?</h2><p>Yes, often, and nearly all are too small to feel. The city sits in the Eastern Tennessee Seismic Zone, a belt of small, deep earthquakes that runs from northeastern Alabama toward southwestern Virginia. It is one of the most active areas in the eastern United States.</p>'
 '<h2>Recent shakes</h2><p>A magnitude 4.1 on the morning of May 10, 2025, centered southeast of Greenback, was felt across the region. It followed a 4.3 near Crab Orchard in August 2021 and a 4.4 near Decatur in December 2018.</p>'
 '<h2>Reading the older entries</h2><p>Before modern instruments, magnitudes were estimated from newspaper reports of what people felt and what fell off shelves. Locations for the early 1900s are approximate. The distances here are calculated by KnoxLore from the coordinates in the federal catalog.</p></div>',
 [('U.S. Geological Survey — Earthquake catalog search','https://earthquake.usgs.gov/earthquakes/search/'),('U.S. Geological Survey — Information by region: Tennessee','https://www.usgs.gov/programs/earthquake-hazards/science/information-region-tennessee')],meta='Earthquakes Near Knoxville, TN: Strongest on Record')

# --- Famous people ----------------------------------------------------------
_ppl=[('Writers',[('cormac','Cormac McCarthy','Grew up in Knoxville and set his novel Suttree along its riverfront.'),('james-agee','James Agee','Turned his Fort Sanders childhood into A Death in the Family.'),('nikki','Nikki Giovanni','Knoxville-born poet who spent part of her youth on Mulvaney Street.'),('burnett','Frances Hodgson Burnett','Began her writing career here before The Secret Garden.'),('haley','Alex Haley','Author of Roots, who made a home in Knoxville later in life.'),('richard-marius','Richard Marius','Novelist and historian who grew up near Lenoir City.')]),
('Film and television',[('patricia-neal','Patricia Neal','Learned to act on Knoxville stages and won an Oscar for Hud.'),('clarence-brown','Clarence Brown','UT engineer who directed Garbo and gave his university a theater.'),(None,'Quentin Tarantino','Born in Knoxville on March 27, 1963. He moved to California at age four.'),(None,'Johnny Knoxville','Born Philip John Clapp in Knoxville on March 11, 1971. He took his stage name from the city.'),('archie-campbell','Archie Campbell','Went from Knoxville radio to Hee Haw.')]),
('Musicians',[('dolly-parton','Dolly Parton','Never lived here, but got her start on Knoxville radio and television.'),('everly-brothers','The Everly Brothers','Went to West High School and worked in local radio.'),('roy-acuff','Roy Acuff','The Maynardville fiddler learned his trade in Knoxville before Nashville.'),('grace-moore','Grace Moore','Opera and film star from Jellico who spent part of her childhood in the city.'),('brownie-mcghee','Brownie McGhee','Knoxville-born blues guitarist and singer.'),('howard-armstrong-louie-bluie','Howard Armstrong','String-band virtuoso known as Louie Bluie.')]),
('Artists',[('delaney','Beauford Delaney','Knoxville-born painter who became a leading figure in Paris.'),('joseph-delaney','Joseph Delaney','Beauford’s brother, a painter of New York crowds.'),('catherine-wiley','Catherine Wiley','Impressionist painter and teacher.'),('lloyd-branson','Lloyd Branson','The portraitist who taught a generation of Knoxville artists.')]),
('Sports',[('pat-summitt','Pat Summitt','Coached the Lady Vols from 1974 and won eight national titles.'),('robert-neyland','Robert Neyland','The general whose name is on the stadium.'),('peyton-manning','Peyton Manning','Tennessee quarterback from 1994 to 1997.')]),
('Public life',[('david-farragut-stoney-point','David Farragut','The Navy’s first admiral, born near Knoxville.'),('william-hastie','William Hastie','Knoxville-born, the first Black federal judge.'),('edward-terry-sanford','Edward Terry Sanford','Supreme Court justice from Knoxville.'),('cas-walker','Cas Walker','Grocer, politician and broadcaster.'),('william-gibbs-mcadoo','William Gibbs McAdoo','Ran Knoxville’s streetcars before becoming Treasury secretary.')])]
_pb=''
for h,items in _ppl:
 _pb+=f'<section class="section"><h2>{h}</h2><ul class="people-list">'+''.join('<li><strong>'+(story(k,n) if k else E(n))+f'</strong><span>{E(d)}</span></li>' for k,n,d in items)+'</ul></section>'
fact_page('famous-people','Famous people from Knoxville','Famous people born in, raised in or closely tied to Knoxville, Tennessee, including Cormac McCarthy, Patricia Neal, Quentin Tarantino and Pat Summitt.',
 'Some were born here, some grew up here and some only passed through on the way to somewhere else. Each entry says which.',_pb+'<div class="prose"><p>Browse <a href="/people/">all the people in the archive</a>, including many who should be better known.</p></div>',
 [('Biography — Quentin Tarantino','https://www.biography.com/movies-tv/quentin-tarantino'),('Turner Classic Movies — Johnny Knoxville','https://www.tcm.com/tcmdb/person/369041%7C0/Johnny-Knoxville'),('Other entries: see the sources on each linked story','https://knoxlore.com/people/')],meta='Famous People From Knoxville, Tennessee')

# --- A–Z --------------------------------------------------------------------
def _sort(t):
 s=re.sub(r'^[“"\'‘’]+','',t['title']); s=re.sub(r'^(The|A|An) ','',s); return s.lower()
_az=collections.OrderedDict()
for t in sorted(T,key=_sort):
 c=_sort(t)[0].upper(); c=c if c.isalpha() else '0–9'; _az.setdefault(c,[]).append(t)
_aid=lambda c:'letter-'+('num' if c=='0–9' else c.lower())
fact_page('a-z','A–Z of Knoxville history',f'An alphabetical index of all {len(T)} KnoxLore stories about Knoxville and East Tennessee history, people, places, mysteries and folklore.',
 f'All {len(T)} stories, in alphabetical order. “The” and “A” are ignored at the start of a title.',
 '<nav class="jumpbar" aria-label="Jump to a letter">'+''.join(f'<a href="#{_aid(c)}">{c}</a>' for c in _az)+'</nav>'
 +''.join(f'<section class="section az" id="{_aid(c)}"><h2>{c}</h2><ul class="az-list">'+''.join(f'<li><a href="/stories/{t["slug"]}/">{E(t["title"])}</a>'+(f' <span>{E(t["year"])}</span>' if t['year'] else '')+'</li>' for t in ts)+'</ul></section>' for c,ts in _az.items()),meta='A–Z Index of Knoxville History')

# --- Hub --------------------------------------------------------------------
faq=[
('How old is Knoxville?','James White settled here in 1786, and the town was laid out and named in 1791. That makes the city older than the state of Tennessee, which was admitted in 1796.',[('james-white','James White and the founding'),('capital','Tennessee’s first capital')]),
('Who is Knoxville named after?','Henry Knox, the Revolutionary War artillery officer who was secretary of war in 1791. Governor William Blount chose the name. Knox never lived here.',[('blount','Blount Mansion')]),
('What is Knoxville known for?','The University of Tennessee, the Sunsphere and the 1982 World’s Fair, a deep history in country music, the headquarters of the Tennessee Valley Authority, and its position as the largest city near the Great Smoky Mountains.',[('worlds-fair','The 1982 World’s Fair'),('neyland-stadium','Neyland Stadium'),('tva','The TVA')]),
('What are Knoxville’s nicknames?','“Marble City” goes back to the 1880s and the pink Tennessee marble quarried nearby. “Scruffy little city” began as an insult in the Wall Street Journal before the World’s Fair, and was adopted with pride.',[('marble','The marble industry')]),
('Was Knoxville ever the capital of Tennessee?','Yes. It was the capital of the Southwest Territory from its founding, and the first capital of the state in 1796.',[('capital','Knoxville as capital'),('constitutional-convention-1796','The 1796 convention')]),
('How many people live in Knoxville?','The 2020 census counted 190,740 people in the city and 478,971 in Knox County.',[]),
('What is the hottest it has ever been in Knoxville?','105°F, on June 30 and July 1, 2012. The coldest temperature on record is −24°F, on January 21, 1985.',[]),
('Does it snow in Knoxville at Christmas?',f'Rarely. Measurable snow has fallen on Christmas Day {len(_xs)} times since 1884, most recently in {_xs[-1][0][:4]}.',[]),
('What is the Sunsphere?','A 266-foot tower topped with a gold glass sphere, built as the theme structure of the 1982 World’s Fair.',[('sunsphere','The Sunsphere')]),
('Is Oak Ridge part of Knoxville?','No. Oak Ridge is a separate city to the west, built in secret from 1942 for the Manhattan Project.',[('oak-ridge','Oak Ridge')]),
('Are there tunnels under Knoxville?','There are real buried storefronts under the 100 block of Gay Street, left when the street was raised. The stories of a citywide tunnel network are not supported by the evidence.',[('gay-street','Underground Gay Street'),('tunnels','The tunnel stories')]),
('What is the most haunted place in Knoxville?','The Bijou Theatre has the best-known ghost stories. KnoxLore reports them as stories, alongside what the building’s records show.',[('bijou','The Bijou Theatre'),('baker-peters','The Baker-Peters house')]),
]
_pagefor={'How many people live in Knoxville?':'population','What is the hottest it has ever been in Knoxville?':'weather-records','Does it snow in Knoxville at Christmas?':'white-christmas'}
_fb=''
for q,a,links in faq:
 more=[story(k,l) for k,l in links]+([f'<a href="/facts/{_pagefor[q]}/">See the full record</a>'] if q in _pagefor else [])
 _fb+=f'<div class="faq-item"><h3>{E(q)}</h3><p>{E(a)}</p>'+(f'<p class="faq-more">{" · ".join(more)}</p>' if more else '')+'</div>'
fact_page('','Knoxville facts','Quick, sourced answers about Knoxville, Tennessee: its age, name, population, weather records, mayors, historic places, earthquakes and famous people.',
 'Quick answers to common questions, and reference pages built from official records.',
 '<div class="experience-grid">'+''.join(link_card(f'/facts/{s}/',t,d,'See the facts') for s,t,d in fact_pages)+f'</div><section class="section"><h2>Common questions about Knoxville</h2><div class="faq">{_fb}</div></section>',
 None,meta='Knoxville Facts: History, Population, Weather and More',schema_extra=[{'@type':'FAQPage','mainEntity':[{'@type':'Question','name':q,'acceptedAnswer':{'@type':'Answer','text':a}} for q,a,_ in faq]}])
