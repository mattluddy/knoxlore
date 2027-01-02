# County timelines: one page for each East Tennessee county, built from the stories set there.
# A story is filed under the county that its pin, title, summary and text point to most strongly.
# Each line is a sentence taken from the story itself that states the story's own filed year,
# so a date appears here only when the story gives it. Stories with no such sentence stay out.
# Run by build.py with exec(), like regions.py and decades.py; it also runs alone for a check:
#   python3 counties.py   prints how many dated stories each county gets.
import re as _re, csv as _csv, pathlib as _pl, collections as _col

# The 33 counties of the East Tennessee grand division, with towns and places that put a story in each.
# Towns that straddle a line (Oak Ridge, Kingsport, Rugby) go with the county that holds most of them.
COUNTIES={
 'Anderson':'Oak Ridge|Clinton|Norris|Oliver Springs|Lake City|Rocky Top|Briceville|Fraterville|Coal Creek|Scarboro|Robertsville|Y-12|K-25|X-10|Andersonville',
 'Bledsoe':'Pikeville',
 'Blount':'Maryville|Alcoa|Townsend|Friendsville|Cades Cove|Tuckaleechee|Walland|Calderwood|Louisville, Tennessee',
 'Bradley':'Cleveland, Tennessee|Cleveland|Red Clay|Charleston, Tennessee',
 'Campbell':'LaFollette|La Follette|Jacksboro|Caryville|Jellico|Cove Lake',
 'Carter':'Elizabethton|Roan Mountain|Sycamore Shoals|Hampton, Tennessee',
 'Claiborne':'Tazewell|Harrogate|New Tazewell|Cumberland Gap',
 'Cocke':'Newport|Cosby|Del Rio|Parrottsville|Hartford, Tennessee',
 'Cumberland':'Crossville|Pleasant Hill|Crab Orchard',
 'Grainger':'Rutledge|Bean Station|Blaine, Tennessee',
 'Greene':'Greeneville|Tusculum|Mosheim|Chuckey',
 'Hamblen':'Morristown|Russellville|Whitesburg',
 'Hamilton':'Chattanooga|Soddy|Signal Mountain|Lookout Mountain|Missionary Ridge|Collegedale|East Ridge|Red Bank|Walden|Moccasin Bend|Ooltewah',
 'Hancock':'Sneedville|Vardy|Melungeon',
 'Hawkins':'Rogersville|Church Hill|Surgoinsville|Bulls Gap|Mooresburg',
 'Jefferson':'Dandridge|Jefferson City|New Market|White Pine|Strawberry Plains|Carson-Newman',
 'Johnson':'Mountain City|Shady Valley|Laurel Bloomery',
 'Knox':'Knoxville|Farragut|Powell(?! Valley| River)|Karns|Corryton|Bearden|Henley Street|Kingston Pike|Fountain City|Gay Street|Market Square|Fort Sanders|Old City|University of Tennessee|Mascot',
 'Loudon':'Loudon|Lenoir City|Greenback|Philadelphia, Tennessee',
 'Marion':'Jasper|South Pittsburg|Kimball|Whitwell|Hales Bar|Nickajack',
 'McMinn':'Athens|Tennessee Wesleyan|Etowah|Englewood|Niota',
 'Meigs':'Decatur, Tennessee|Ten Mile|Hiwassee Island|Hiwassee Refuge|Hiwassee Wildlife Refuge',
 'Monroe':'Madisonville|Sweetwater|Tellico Plains|Vonore|Fort Loudoun|Coker Creek|Tellico Blockhouse',
 'Morgan':'Wartburg|Sunbright|Deer Lodge|Brushy Mountain|Petros|Oakdale|Frozen Head|Rugby',
 'Polk':'Ducktown|Copperhill|Copper Basin',
 'Rhea':'Dayton, Tennessee|Spring City|Rhea Springs|Evensville',
 'Roane':'Kingston(?! Pike)|Harriman|Rockwood|Cardiff',
 'Scott':'Huntsville, Tennessee|Oneida, Tennessee|Winfield',
 'Sevier':'Sevierville|Gatlinburg|Pigeon Forge|Pittman Center|Elkmont|Wears Valley|Dollywood|Sugarlands',
 'Sullivan':'Kingsport|Bristol|Bluff City|Blountville|Piney Flats|Long Island of the Holston|Holston Ordnance',
 'Unicoi':'Erwin|Flag Pond',
 'Union':'Maynardville|Loyston|Sharps Chapel|Luttrell',
 'Washington':'Jonesborough|Johnson City|Telford|Embreeville|Gray, Tennessee|Gray Fossil Site|Boones Creek',
}
# Neighbors outside East Tennessee. A story that points mostly to one of these gets no county timeline.
OUTSIDE={
 'Fentress':'Allardt|Jamestown, Tennessee',
 'Grundy':'Monteagle|Tracy City|Coalmont|Beersheba Springs|Altamont|Palmer, Tennessee',
 'Sequatchie':'Dunlap',
 'Franklin':'Sewanee|Winchester, Tennessee',
 'Van Buren':'Spencer, Tennessee',
 'White':'Sparta, Tennessee',
 'Putnam':'Cookeville',
 'Overton':'Livingston, Tennessee',
 'Swain':'Bryson City|Fontana|Hazel Creek|Proctor',
 'Haywood':'Cataloochee|Waynesville',
}
# Words that look like a town but name something else here.
_NOT_TOWN=r'Clinton Pike|Clinton Highway|Grover Cleveland|President Cleveland|Bill Clinton|DeWitt Clinton|Hillary Clinton|Athens of the South|Athens, Greece|Athens, Georgia|Athens, Ohio|Athens, Alabama|Fort Loudoun Dam|Fort Loudoun Lake'
# A few stories the scoring files in the wrong place, or leaves out, set by hand.
COUNTY_OVERRIDES={
 'kenneth-hertel':'Knox','alvin-nielsen':'Knox','lester-mcclain':'Knox','earl-terrell':'Knox','airplane-filling-station':'Knox',
 'airship-over-knoxville-1910':'Knox','john-t-wilder-house-knoxville':'Knox','agee-blacksmith-house-clinton-pike':'Knox',
 'henry-henegar-charleston':'Bradley','salem-church-washington-college':'Washington','crockett-birthplace-helene':'Greene',
 # Region-wide stories belong to no one county.
 'tva':None,'cumberland-creature':None,'legal-moonshine-east-tennessee':None,'frontier-congregations':None,'from-parlor-to-funeral-home':None,'john-muir-cumberland-walk-1867':None,
}

_STANDALONE='T' not in globals()
if _STANDALONE:
 ROOT=_pl.Path(__file__).resolve().parent; ED=ROOT/'editorial'
 T=list(_csv.DictReader((ED/'topics.tsv').open(),delimiter='|')); by={t['slug']:t for t in T}

# County names that are safe to count alone in a title, with no word County after them.
_BARE=['Hamblen','Grainger','Rhea','McMinn','Bledsoe','Roane','Unicoi','Sequatchie','Fentress','Grundy']
def _cslug(c): return c.lower().replace(' ','-')+'-county'
_PLACES={r[0]:r[3] for r in (l.split('|') for l in (ED/'places.tsv').read_text().split('\n')[1:] if l.count('|')>=4)}
_CRX={c:(_re.compile(r'\b'+c+r' Count(?:y|ies)\b'),_re.compile(r'\b(?:'+ws+r')\b')) for c,ws in {**COUNTIES,**OUTSIDE}.items()}

def _score(text,w,town_w=1.0):
 text=_re.sub(_NOT_TOWN,'',text); s=_col.Counter()
 for c,(crx,trx) in _CRX.items():
  n=len(crx.findall(text))*2
  for m in trx.findall(text): n+=(0.3 if m=='Knoxville' else 1)*town_w
  if n: s[c]+=n*w
 return s

def story_county(t):
 k=t['slug']
 if k in COUNTY_OVERRIDES: return COUNTY_OVERRIDES[k]
 f=ED/'articles'/(k+'.txt'); text=f.read_text() if f.exists() else ''
 s=_score(text,1)
 s.update(_score(t['title'],6)); s.update(_score(t['summary'],3))
 for c in _BARE:
  if _re.search(r'\b'+c+r'\b',t['title']+' '+t['slug'].replace('-',' ').title()): s[c]+=6
 if k in _PLACES: s.update(_score(_PLACES[k].replace('Knoxville','Knoxville Knoxville Knoxville'),6))
 # Knoxville in a title counts in full.
 if _re.search(r'\bKnoxville\b',t['title']): s['Knox']+=4
 top=s.most_common(2)
 if not top or top[0][1]<3: return None
 if len(top)>1 and top[0][1]<1.5*top[1][1]: return None
 return top[0][0] if top[0][0] in COUNTIES else None

_ABBR=_re.compile(r'(?:\b(?:Dr|Mr|Mrs|Ms|St|Mt|Ft|Gen|Col|Capt|Lt|Sgt|Gov|Rev|Jr|Sr|Co|Inc|No|Vol|vs|Maj|Pres|Sen|Rep|Hon|Prof|Bros|Ave|[A-Z])\.)$')
def _sentences(text):
 out=[]
 for para in text.split('\n'):
  para=para.strip()
  if not para or para.startswith('#'): continue
  buf=''
  for piece in _re.split(r'(?<=[.!?])\s+',para):
   buf=(buf+' '+piece).strip()
   if _ABBR.search(buf): continue
   out.append(buf); buf=''
  if buf: out.append(buf)
 return out

_LEANS=_re.compile(r'(?:It|He|She|They|This|That|These|Those|His|Her|Its|Their|There|The nomination|The same|By then|Then)\b')
def _balanced(s):
 return s.count('(')==s.count(')') and s.count('“')==s.count('”') and s.count('"')%2==0

def story_line(t):
 """The story's filed year and the first plain sentence in it that states that year, or None."""
 m=_re.match(r'^(\d{4})(?![0-9s])',t['year'] or '')
 if not m: return None
 y=m.group(1); f=ED/'articles'/(t['slug']+'.txt')
 if not f.exists(): return None
 found=[]
 for s in _sentences(f.read_text()):
  if not _re.search(r'(?<![0-9])'+y+r'(?![0-9])',s): continue
  n=len(s.split())
  if n<4 or n>45 or not s[0].isupper() or s[-1] not in '.!?' or not _balanced(s): continue
  found.append(s)
 # Prefer a sentence that names its subject over one that opens with a pronoun.
 # A year used as a label ("the 1898 span", "his 2024 article") says less than one given as a date.
 label=_re.compile(y+r' (?!(?:and|to|or|the|a|an|in|on|at|by|as|for|from|when|with|was|were|had|after|before|until|that|he|she|they|it|its|his|her|their|but|is|are)\b)[a-z]')
 best=min(found,key=lambda s:(bool(label.search(s)),bool(_LEANS.match(s))),default=None)
 return (int(y),best) if best else None

county_lines={c:[] for c in COUNTIES}
county_filed=_col.Counter()
for _t in T:
 _c=story_county(_t)
 if not _c: continue
 county_filed[_c]+=1
 _l=story_line(_t)
 if _l: county_lines[_c].append((_l[0],_l[1],_t))
for _c in county_lines: county_lines[_c].sort(key=lambda x:(x[0],x[2]['title']))
TIMELINE_MIN=3   # fewer dated stories than this and a county gets no page

if _STANDALONE:
 for c in COUNTIES: print(f'{c:12} filed {county_filed[c]:4}  dated {len(county_lines[c]):4}')
 print('unfiled',len(T)-sum(county_filed.values()),'of',len(T))
else:
 def _tl_link(c): return f'/timelines/{_cslug(c)}/'
 _tl_live=[c for c in COUNTIES if len(county_lines[c])>=TIMELINE_MIN]
 _tl_short=[c for c in COUNTIES if c not in _tl_live]
 def _tl_event(y,sent,t):
  return f'<div class="event"><time>{y}</time><div><h3><a href="/stories/{t["slug"]}/">{E(t["title"])}</a></h3><p>{E(sent)}</p></div></div>'
 def _tl_span(ls): return f'{ls[0][0]} to {ls[-1][0]}' if ls[0][0]!=ls[-1][0] else str(ls[0][0])
 # Which East Tennessee page section holds most of a county's stories, for a "read more" link.
 _tl_region={}
 for _c in _tl_live:
  _ks={x[2]['slug'] for x in county_lines[_c]}
  _best=max(regions,key=lambda r:len(_ks&set(r[2])))
  if _ks&set(_best[2]): _tl_region[_c]=_best[0]
 for _i,_c in enumerate(_tl_live):
  ls=county_lines[_c]; name=f'{_c} County'
  groups={}
  for x in ls: groups.setdefault(x[0]//100*100,[]).append(x)
  jump=('<nav class="jumpbar" aria-label="Jump to a century">'+''.join(f'<a href="#c{cy}">{"Before 1700" if cy<1700 else str(cy)+"s"}</a>' for cy in groups)+'</nav>') if len(ls)>=25 and len(groups)>1 else ''
  events=''.join(f'<section class="section" id="c{cy}"><h2>{"Before 1700" if cy<1700 else str(cy)+"s"} <small>{len(xs)} {"date" if len(xs)==1 else "dates"}</small></h2><div class="timeline">'+''.join(_tl_event(*x) for x in xs)+'</div></section>' for cy,xs in groups.items())
  more=f' For the wider area, see <a href="/east-tennessee/#{_rid(_tl_region[_c])}">{E(_tl_region[_c])}</a> on the East Tennessee page.' if _c in _tl_region else ''
  if _c=='Knox': more=' For the city alone, the <a href="/timeline/">Knoxville timeline</a> and the <a href="/decades/">decade pages</a> go deeper.'
  intro=(f'<p>{len(ls)} dated {"story" if len(ls)==1 else "stories"} set in {name}, from {_tl_span(ls)}. '
         'Each line is a sentence from the story, giving the date the story is filed under. Follow the title to read the whole thing.'+more+'</p>')
  prev=f'<a href="{_tl_link(_tl_live[_i-1])}">← {E(_tl_live[_i-1])} County</a>' if _i else ''
  nxt=f'<a href="{_tl_link(_tl_live[_i+1])}">{E(_tl_live[_i+1])} County →</a>' if _i+1<len(_tl_live) else ''
  body=('<div class="shell"><div class="pagehead"><p class="eyebrow"><a href="/timelines/">County timelines</a></p>'
        f'<h1>{E(name)} timeline</h1>{intro}<p class="small">A story is filed under one date, which may be a founding, an opening, a disaster or a death. Stories with no date of their own are left off.</p></div>'
        +jump+events+f'<div class="decade-next">{prev}{nxt}</div></div>')
  page(_tl_link(_c),f'{name} history timeline',f'Key dates in {name}, Tennessee, from {_tl_span(ls)}, each linked to a sourced KnoxLore story.',body)
 _tl_cards=''.join(f'<a href="{_tl_link(c)}"><strong>{E(c)} County</strong><span>{len(county_lines[c])} dates, {_tl_span(county_lines[c])}</span><b class="arrow" aria-hidden="true">→</b></a>' for c in _tl_live)
 _tl_note=(f'<p class="small">{" and ".join(c+" County" for c in _tl_short)} {"has" if len(_tl_short)==1 else "have"} fewer than {TIMELINE_MIN} dated stories so far, so no timeline yet.</p>' if _tl_short else '')
 _tl_total=sum(len(county_lines[c]) for c in _tl_live)
 body=('<div class="shell"><div class="pagehead"><h1>County timelines</h1>'
       +(f'<p>East Tennessee has {len(COUNTIES)} counties, and each has a timeline here: its key dates in order, drawn from the stories set there, {_tl_total:,} dates in all. ' if not _tl_short else
         f'<p>East Tennessee has {len(COUNTIES)} counties. Here are {len(_tl_live)} of them, each with its key dates in order, {_tl_total:,} in all, drawn from the stories set there. ')+
       'Every line links to the story it comes from.</p></div>'
       f'<section class="section"><div class="categorygrid">{_tl_cards}</div>{_tl_note}'
       '<p class="small">Each story is filed under the county it is set in, and under one date that the story itself gives. A story about a place near a county line, or about a person who moved around, appears once. See also the <a href="/timeline/">Knoxville timeline</a> and <a href="/east-tennessee/">East Tennessee beyond Knoxville</a>.</p></section></div>')
 page('/timelines/','East Tennessee county timelines','Key dates for the counties of East Tennessee, each linked to a sourced KnoxLore story.',body)
