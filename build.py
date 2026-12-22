import csv, html, json, re, pathlib, collections, datetime, hashlib, math
from urllib.parse import quote
from urllib.parse import urlparse
from xml.sax.saxutils import escape as xml
ROOT=pathlib.Path(__file__).parent; SITE=ROOT/'site'; ED=ROOT/'editorial'
T=list(csv.DictReader((ED/'topics.tsv').open(),delimiter='|')); by={t['slug']:t for t in T}
cats=['History','Mysteries','Haunted Knox','Lost Knoxville','Legends & Folklore','People','Places']
paths=dict(zip(cats,['history','mysteries','haunted-knox','lost-knoxville','legends-folklore','people','places']))
D='https://knoxlore.com'; urls=[]; E=html.escape
images={
'gay-street':('Gay-street-knoxville-1900s-tn4.jpg','3/37','Gay Street in the early 1900s','Public domain · Library of Congress'),
'market':('Old-market-house-knoxville-1919.jpg','0/03','Knoxville Market House, 1919','Public domain · anonymous historic photograph'),
'worlds-fair':('Sunsphere_02.jpg','f/f9','The Sunsphere, Knoxville','CC0 · Gary Lee Todd'),
'sunsphere':('Sunsphere_View_of_Knoxville_Area.jpg','3/34','The view from the Sunsphere','CC0 · Gary Lee Todd')}
more_images=json.loads((ED/'images.json').read_text())
local_images=json.loads((ED/'local-images.json').read_text()) if (ED/'local-images.json').exists() else {}
local_by_path={r['path']:r for r in local_images.values()}
image_meta=json.loads((ED/'image-meta.json').read_text()) if (ED/'image-meta.json').exists() else {}
def auto_size(fname,size):
  w=(image_meta.get(fname.replace(' ','_')) or {}).get('w') or 0
  size = 960 if (not size and w>1100) else size
  if size:
   size=next((n for n in (250,330,500,960,1280,1920,3840) if n>=size),3840)
   if w and size>=w:return 0
  return size
new_photos={r[0]:{'slug':r[5],'group':r[6]} for filename in ['new-photos-v5.tsv','new-photos-v7.tsv','new-photos-v10.tsv'] for r in csv.reader((ED/filename).open(),delimiter='|')}
old_rel={'map1886':'map1871','courthouse-current':'courthouse-spirit','market1889':'market','market1941':'market','market2022':'market','gaybridge2010':'gay-bridge','blount2019':'blount'}
def photo_related(k): return new_photos.get(k,{}).get('slug',old_rel.get(k,k))
def photo_kind(k):
 if photo_group_override:=new_photos.get(k,{}).get('group'):
  if photo_group_override=='Maps & illustrations':return 'Map or illustration'
 return 'Architectural drawing' if k=='blount' else 'Map or illustration' if k in ['norris-dam-design','norris-plan','railroad-yard-map','cades-cove-plan','fort-loudoun-map','map1871','map1886','staubs','gay-bridge','bijou','courthouse-spirit','hugh-white','courthouse-engraving'] else 'Photograph'
def photo_group(k):
 if k in new_photos:return new_photos[k]['group']
 if photo_kind(k)!='Photograph':return 'Maps & illustrations'
 if k in ['worlds-fair','sunsphere','courthouse-current','market2022','gaybridge2010','blount2019']:return 'Later documentary views'
 if k in ['market','market1889','market1941']:return 'Market Square & everyday life'
 if k in ['streetcars','gay-street','great-fire']:return 'Downtown streets'
 if k=='fort-sanders':return 'Civil War & city views'
 if k=='conservation-fair':return 'Fairs & entertainment'
 return 'Historic landmarks & institutions'
def image_data(k):
 if k in local_images:
  r=local_images[k];a=more_images[k][1] if k in more_images else images[k][2]
  legacy_credit=more_images[k][2] if k in more_images else images[k][3]
  creator=r['artist'] or legacy_credit.split('·',1)[-1].strip()
  return r['path'],a,r['license']+' · '+creator,r['source']
 if k in more_images:
  f,a,l,size=more_images[k]; size=auto_size(f,size); h=hashlib.md5(f.replace(' ','_').encode()).hexdigest()
  name=quote(f.replace(' ','_')); p=h[0]+'/'+h[:2]
  base='https://upload.wikimedia.org/wikipedia/commons/'
  url=base+('thumb/' if size else '')+p+'/'+name+('/'+str(size)+'px-'+name if size else '')
  return url,a,l,'https://commons.wikimedia.org/wiki/File:'+name
 if k in images:
  f,p,a,l=images[k]; sz=auto_size(f,0); return (f'https://upload.wikimedia.org/wikipedia/commons/thumb/{p}/{f}/{sz}px-{f}' if sz else f'https://upload.wikimedia.org/wikipedia/commons/{p}/{f}'),a,l,f'https://commons.wikimedia.org/wiki/File:{f}'
 return None
def original_url(url):
 if url in local_by_path:return local_by_path[url]['remote']
 return re.sub(r'/thumb/([^/]+/[^/]+/[^/]+)/[^/]+$',r'/\1',url)
def image_dimensions(url):
 r=local_by_path.get(url)
 return f' width="{r["width"]}" height="{r["height"]}"' if r else ''
def license_details(k,credit):
 r=local_images.get(k,{})
 lic=re.search(r'CC (BY(?:-SA)?) ([0-9.]+)',credit)
 url=r.get('license_url') or ('https://creativecommons.org/licenses/'+lic.group(1).lower()+'/'+lic.group(2)+'/') if lic else r.get('license_url') or ('https://creativecommons.org/publicdomain/zero/1.0/' if 'CC0' in credit else '')
 return (f' · <a href="{E(url,quote=True)}">License</a>' if url else '')+(' · Resized/WebP copy' if r else '')
def credit_record(k):
 url,title,credit,source=image_data(k)
 return f'<li class="credit-record" id="photo-{E(k,quote=True)}"><strong>{E(title)}</strong><span>{E(credit)}{license_details(k,credit)}</span><a href="{E(source,quote=True)}">Original source record ↗</a> · <a href="{E(url,quote=True)}">View image</a></li>'
def photo(k,card=False,anchor=False,href=None):
 d=image_data(k)
 if not d:return ''
 url,a,l,link=d
 license_link=license_details(k,l)
 attr=f' id="photo-{E(k,quote=True)}"' if anchor else ''
 img=f'<img src="{url}" data-original="{original_url(url)}" alt="{E(a,quote=True)}"{image_dimensions(url)} loading="lazy" decoding="async">'
 if card:
  return f'<figure class="photo photo-preview"><a class="photo-link" href="{E(href or "/stories/"+k+"/",quote=True)}" tabindex="-1" aria-hidden="true">{img}</a><a class="photo-info" href="/sources/#photo-{E(k,quote=True)}" aria-label="Image credit: {E(a,quote=True)}" title="Image credit">i</a></figure>'
 wrap=f'<a class="photo-link" href="{E(href,quote=True)}" tabindex="-1" aria-hidden="true">{img}</a>' if href else f'<a class="photo-link photo-full" href="{E(original_url(url),quote=True)}" data-lightbox aria-label="View full-size image: {E(a,quote=True)}">{img}</a>'
 return f'<figure class="photo"{attr}>{wrap}<figcaption>{E(a)} — <a href="{link}">{E(l)}</a>{license_link}</figcaption></figure>' 
def length(t):
 f=ED/'articles'/f'{t["slug"]}.txt'
 return len(f.read_text().split()) if f.exists() else 0
LIST_LABELS={'grid':'Stories','timeline':'Events','guide-grid':'Reading guides','experience-grid':'Experiences'}
def fill_heading_gap(body):
 """Accessibility: if a page goes from its h1 straight to h3 card titles, add a visually hidden h2 before the list so heading levels do not skip."""
 i1=body.find('</h1>')
 if i1<0: return body
 m=re.search(r'<h([23])[ >]',body[i1:])
 if not m or m.group(1)!='3': return body
 h3=i1+m.start()
 best=None
 for c in re.finditer(r'<div[^>]*class="(grid|timeline|guide-grid|experience-grid)"[^>]*>',body[i1:h3]): best=c
 if not best: return body
 at=i1+best.start()
 return body[:at]+'<h2 class="sr-only">'+LIST_LABELS[best.group(1)]+'</h2>'+body[at:]
def page(path,title,desc,body,extra='',schema=None,meta_title=None):
 canon=D+path; urls.append(canon)
 body=fill_heading_gap(body)
 story_key=path.split('/')[2] if path.startswith('/stories/') else None
 image_key=story_key if story_key in local_images else next((k for k in local_images if story_key and photo_related(k)==story_key),None)
 if not image_key:
  _m=re.search(r'/assets/photos/([^"\'/]+)\.webp',body)
  if _m:image_key=next((k for k,v in local_images.items() if v.get('path')=='/assets/photos/'+_m.group(1)+'.webp'),None)
 share=local_images.get(image_key) if image_key else None
 shareimg=D+share['path'] if share else D+'/assets/share-card.jpg'
 sharealt=image_data(image_key)[1] if share else 'KnoxLore: Knoxville history, legends and mysteries'
 share_tags=f'<meta property="og:image" content="{E(shareimg,quote=True)}"><meta property="og:image:alt" content="{E(sharealt,quote=True)}"><meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{E(title,quote=True)}"><meta name="twitter:description" content="{E(desc,quote=True)}"><meta name="twitter:image" content="{E(shareimg,quote=True)}"><meta name="twitter:image:alt" content="{E(sharealt,quote=True)}">'
 share_tags+=(f'<meta property="og:image:width" content="{share["width"]}"><meta property="og:image:height" content="{share["height"]}"><meta property="og:image:type" content="image/webp">' if share else '<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:image:type" content="image/jpeg">')
 if schema and schema.get('@type')=='Article':
  if image_key:schema['image']=[shareimg]
  schema['description']=desc
  schema['publisher']['url']=D
  schema['url']=canon

 def navlink(p,label):
  return f'<a href="{p}"'+(' aria-current="page"' if path==p else '')+f'>{E(label)}</a>'
 topics=''.join(navlink('/'+p+'/',c) for c,p in paths.items())
 experiences=''.join(navlink('/'+p+'/',label) for p,label in [('explore','All experiences'),('facts','Knoxville facts'),('guides','Reading guides'),('decades','Decades'),('collections','Collections'),('map','Historic map'),('timeline','Timeline'),('then-now','Then & Now'),('walks','Walking tours'),('east-tennessee','East Tennessee'),('lists','Reading lists'),('today','On this day'),('latest','New stories')])
 nav=navlink('/archive/','Browse stories')+'<details class="nav-menu"><summary>Topics</summary><div class="nav-panel">'+topics+'</div></details><details class="nav-menu"><summary>Explore</summary><div class="nav-panel">'+experiences+'</div></details>'+navlink('/gallery/','Photos')+navlink('/saved/','Saved')+'<a class="search-open" href="/archive/" data-search-open><svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.8-3.8"/></svg><span>Search</span></a>'
 def _clip(x,n):
  x=' '.join(str(x).split())
  return x if len(x)<=n else x[:n-1].rsplit(' ',1)[0].rstrip(' ,;:-–—')+'…'
 meta_title=(meta_title or (title if len(title)+11<=70 else _clip(title,59)))+' | KnoxLore'
 meta_desc=_clip(desc,160)
 js=json.dumps(schema or {'@context':'https://schema.org','@type':'WebPage','name':title,'description':desc,'url':canon},ensure_ascii=False).replace('<','\\u003c')
 out=f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>{E(meta_title)}</title><meta name="description" content="{E(meta_desc,quote=True)}"><link rel="canonical" href="{canon}"><meta name="theme-color" content="#13261f"><script>try{{var t=localStorage.getItem("knoxlore-theme");if(t==="dark"||(!t&&matchMedia("(prefers-color-scheme: dark)").matches))document.documentElement.dataset.theme="dark"}}catch(e){{}}</script><link rel="apple-touch-icon" href="/assets/apple-touch-icon.png"><link rel="manifest" href="/manifest.webmanifest"><link rel="alternate" type="application/rss+xml" title="KnoxLore: new stories" href="/feed.xml"><meta property="og:title" content="{E(title,quote=True)}"><meta property="og:description" content="{E(meta_desc,quote=True)}"><meta property="og:url" content="{canon}"><meta property="og:site_name" content="KnoxLore"><meta property="og:type" content="{'article' if story_key else 'website'}"><meta property="og:locale" content="en_US">{share_tags}<link rel="stylesheet" href="/assets/style-v11.css?v=facts1"><link rel="icon" href="/assets/favicon.svg" type="image/svg+xml"><script type="application/ld+json">{js}</script>{extra}</head><body><a class="skip" href="#main">Skip to content</a><header><div class="shell"><div class="mast"><a class="brand" href="/">Knox<span>Lore</span><small>Knoxville, Tennessee</small></a><nav class="primary-nav" aria-label="Main navigation">{nav}</nav></div></div></header><main id="main">{body}</main><footer><div class="shell footgrid"><div class="footbrand"><strong>KnoxLore</strong><p>Knoxville's history, legends, and mysteries. Independent editorial project. Respect private property.</p><p class="footnetwork">A project of <a href="https://nolmg.com/">NOL Media Group</a><br>Also explore <a href="https://knoxbeat.com/">KnoxBeat.com</a></p></div><nav class="footnav" aria-label="Stories"><h2>Stories</h2><a href="/history/">History</a><a href="/lost-knoxville/">Lost Knoxville</a><a href="/people/">People</a><a href="/places/">Places</a><a href="/mysteries/">Mysteries</a></nav><nav class="footnav" aria-label="Explore"><h2>Explore</h2><a href="/archive/">Search archive</a><a href="/map/">Map</a><a href="/timeline/">Timeline</a><a href="/decades/">Decades</a><a href="/gallery/">Photos</a><a href="/lists/">Reading lists</a><a href="/facts/">Knoxville facts</a><a href="/facts/a-z/">A–Z index</a></nav><nav class="footnav" aria-label="About"><h2>About</h2><a href="/about/">About &amp; methodology</a><a href="/sources/">Sources &amp; credits</a><a href="/submit/">Submit a tip</a><a href="/saved/">Saved stories</a><button type="button" class="theme-toggle" hidden></button></nav></div></footer><script src="/assets/app-v11.js?v=facts1" defer></script><script src="/assets/explore-v10.js?v=facts1" defer></script></body></html>'''
 dest=SITE/path.strip('/')/'index.html';dest.parent.mkdir(parents=True,exist_ok=True);dest.write_text(out)
def badge(t):
 cl={'Documented':'documented','Disputed':'disputed','Legend/Unverified':'legend'}[t['confidence']]
 return f'<span class="badge {cl}">{E(t["confidence"])}</span>'
_card_photo={}
def card_visual(t):
 """Picture strip for a story card: its lead photo, else the first archive photo linked to the story, else a section-tinted year plate."""
 k=t['slug']
 if not _card_photo:
  for x in [*images,*more_images]: _card_photo.setdefault(photo_related(x),x)
 key=k if image_data(k) else _card_photo.get(k)
 if key: return photo(key,True,href='/stories/'+k+'/')
 tone={'History':'history','Lost Knoxville':'lost','People':'people','Places':'places','Mysteries':'mysteries'}.get(t['section'],'history')
 h=int(hashlib.md5(k.encode()).hexdigest()[:6],16); pos=f'{h%100}% {(h>>8)%100}%'
 return f'<a class="yearplate tone-{tone}" href="/stories/{k}/" tabindex="-1" aria-hidden="true" style="background-position:0 0,{pos}">'+(f'<b>{E(t["year"])}</b>' if t['year'] else '')+'</a>'
def card(t,featured=False,search=False):
 attr=f' data-story data-slug="{t["slug"]}" data-category="{E(t["section"],quote=True)}" data-confidence="{E(t["confidence"],quote=True)}" data-year="{E(t["year"],quote=True)}" data-length="{length(t)}" data-photo="{int(bool(image_data(t["slug"]) or any(photo_related(x)==t["slug"] for x in more_images)))}"' if search else ''
 return f'<article class="card"{attr}>{card_visual(t)}{badge(t)}<div class="eyebrow">{E(t["section"])}'+(f' · {E(t["year"])}' if t['year'] else '')+f'</div><h3><a href="/stories/{t["slug"]}/">{E(t["title"])}</a></h3><p>{E(t["summary"])}</p><div class="foot">'+('Feature · '+str(max(2,math.ceil(length(t)/200)))+' min read' if length(t)>=500 else 'Story · '+str(max(1,math.ceil(length(t)/200)))+' min read' if length(t) else 'Research note')+' →</div></article>'
def grid(ts,**kw):return '<div class="grid">'+''.join(card(t,**kw) for t in ts)+'</div>'
def options(items):return ''.join(f'<option value="{E(i,quote=True)}">{E(i)}</option>' for i in items)
def filters(ts,category=True):
 return '<div class="searchbox"><div><label for="query">Search stories</label><input id="query" type="search" placeholder="Try marble, ghosts, Gay Street…"></div><div><label for="confidence">Evidence</label><select id="confidence"><option value="">All evidence labels</option>'+options(['Documented','Disputed','Legend/Unverified'])+'</select></div>'+('<div><label for="category">Section</label><select id="category"><option value="">All sections</option>'+options(cats)+'</select></div>' if category else '')+'</div><div class="filterbar"><p id="count" class="archive-count" aria-live="polite"></p><label for="era">Period</label><select id="era"><option value="">All periods</option><optgroup label="Centuries"><option value="1700">1700–1799</option><option value="1800">1800–1899</option><option value="1900">1900–1999</option><option value="2000">2000–2099</option></optgroup><optgroup label="Decades">'+''.join(f'<option value="d{d}">{d}s</option>' for d in range(1900,2030,10))+'</optgroup><option value="unknown">Undated</option></select><label for="sort">Sort</label><select id="sort"><option value="default">Editorial order</option><option value="latest">Recently added</option><option value="alpha">A–Z</option><option value="old">Oldest period</option><option value="new">Newest period</option><option value="long">Longest reads</option></select><button class="btn alt" id="reset" type="button">Clear filters</button></div><div class="filter-extra"><label><input id="fulltext" type="checkbox"> Search article text too</label><label><input id="unread-only" type="checkbox"> Hide stories marked read</label><label><input id="has-photo" type="checkbox"> Has credited imagery</label><label for="depth">Story depth</label><select id="depth"><option value="">All lengths</option><option value="feature">Deep dives</option><option value="article">Short stories</option></select></div><p id="no-results" class="notice" hidden>No stories match. Try fewer search terms or clear filters.</p>'+grid(ts,search=True)
def _local_photo(k):
 r=local_images.get(k); return r['path'] if r else None
def _bg_for(slugs):
 for k in slugs:
  if (ph:=_local_photo(k)): return f' style="--bg:url({ph})"'
 for k in slugs:
  if k in images or k in more_images: return f' style="--bg:url({image_data(k)[0]})"'
 return ''
def _decade_slugs(d):
 out=[]
 for t in T:
  m=re.match(r'^(\d{4})',t['year'] or '')
  if m and d<=int(m.group(1))<d+10: out.append(t['slug'])
 return out
catgrid='<div class="categorygrid">'+''.join(f'<a href="/{p}/"'+_bg_for([t['slug'] for t in T if t['section']==c]+['bijou'])+f'><strong>{E(c)}</strong><span>{sum(t["section"]==c for t in T)} stories</span><span class="arrow" aria-hidden="true">↗</span></a>' for c,p in paths.items())+'</div>'
exec((ROOT/'guides.py').read_text(),globals())
featured=[by[k] for k in ['kress-building','oak-ridge-housing','dandridge']]
hero_url,_,_,hero_link=image_data('map1871')
hero=f'''<section class="hero"><div class="shell hero-layout"><div class="hero-copy"><p class="eyebrow">An independent local history publication</p><h1>Every street<br>has a <em>story.</em></h1><p class="lede">Discover the hidden history, forgotten places and curious legends of Knoxville, Tennessee.</p><a class="hero-search" href="/archive/" data-search-open><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.8-3.8"/></svg>Search a street, person or place…</a><div class="actions"><a class="btn" href="/archive/">Explore {len(T)} stories <span aria-hidden="true">↗</span></a><a class="btn alt" href="/discovery/">Find my next story</a></div><div class="hero-meta"><span><b>{sum(length(t)>=500 for t in T)}</b> deep dives</span><span><b>{len(more_images)+len(images)}</b> credited visual records</span></div></div><div class="hero-art"><a class="photo-link photo-full" href="{original_url(hero_url)}" data-lightbox aria-label="View the full-size 1871 bird's-eye map of Knoxville"><img src="{hero_url}" srcset="/assets/photos/map1871-640.webp 640w, {hero_url} 960w" sizes="(max-width: 650px) calc(100vw - 50px), 50vw" data-original="{original_url(hero_url)}"{image_dimensions(hero_url)} alt="Bird's-eye illustration of Knoxville, Tennessee, in 1871" fetchpriority="high"></a><div class="map-caption"><span>Knoxville, 1871</span><a href="/sources/#photo-map1871" aria-label="Map image credit">Image credit</a></div></div></div></section>'''
home=hero+'<div class="shell"><section class="section" id="recent" hidden><div class="sectionhead"><h2>Pick up where you left off</h2><button class="linkbtn" type="button" id="recent-clear">Clear history</button></div><div class="recent-list"></div></section><section class="section" id="archive"><div class="sectionhead"><h2>Featured stories</h2><a href="/latest/">Latest stories ↗</a></div>'+grid(featured,featured=True)+'</section><section class="section"><div class="sectionhead"><h2>Explore by subject</h2><a href="/archive/">Browse all stories ↗</a></div>'+catgrid+'</section><section class="section featureband"><div><p class="eyebrow">Lost Knoxville</p><h2>The city beneath the city.</h2><p>Explore the documented history behind underground Gay Street and Knoxville’s changing streetscape.</p><a class="btn" href="/stories/gay-street/">Read the story ↗</a></div>'+photo('gay-street',True)+'</section><section class="section decade-home"><div class="sectionhead"><h2>Remember Knoxville by decade</h2><a href="/decades/">All decades ↗</a></div><div class="nostalgia-grid">'+''.join(f'<a href="/decades/{d}s/"'+_bg_for(_decade_slugs(d))+f'><span>{d}s</span><strong>{E(label)}</strong></a>' for d,label in [(1950,'Diners & drive-ins'),(1960,'Civil rights & changing streets'),(1970,'Malls & music'),(1980,'The World’s Fair'),(1990,'Radio & shops'),(2000,'Downtown revival')])+'</div></section><section class="section"><div class="sectionhead"><h2>Explore in a different way</h2><a href="/explore/">All experiences ↗</a></div><div class="experience-grid">'+''.join(f'<a class="explore-card" href="/{slug}/"><h3>{title}</h3><p>{desc}</p><span>Explore ↗</span></a>' for slug,title,desc in [('gallery','Photo archive','Browse original historic images and maps.'),('map','Historic map','Find landmarks and public places.'),('guides','Reading guides','Discover Knoxville through connected stories.')])+'</div></section><section class="section"><div class="sectionhead"><h2>Fact, folklore &amp; the unknown</h2><a href="/about/">Our standards ↗</a></div>'+grid([by[k] for k in ['gallows','bijou','white-mule']],featured=True)+'</section></div>'
page('/','Knoxville history, legends and mysteries','Explore Knoxville history, mysteries, haunted landmarks, folklore and lost places through a sourced local archive.',home,schema={'@context':'https://schema.org','@type':'WebSite','name':'KnoxLore','url':D,'description':"KnoxLore: Knoxville's history, legends, and mysteries."})
page('/archive/','Search the Knoxville history archive','Search Knoxville history, legends, people, places, and mysterious stories.',f'<div class="shell"><div class="pagehead"><p class="eyebrow">The research library</p><h1>Explore the archive</h1><p>Search {len(T)} written stories and features. Filter by category, evidence or period, or <a href="/guides/">follow a historical reading guide</a>.</p></div>{filters(T)}</div>')
for cat,p in paths.items():
 ts=[t for t in T if t['section']==cat]
 page('/'+p+'/',f'{cat} in Knoxville',f'Explore sourced {cat.lower()} stories, places and historical records from Knoxville and East Tennessee.',f'<div class="shell"><div class="pagehead"><div class="eyebrow">Explore the archive</div><h1>{E(cat)}</h1><p>{len(ts)} stories from Knoxville and the surrounding region.</p>{category_intro(cat)}</div>{filters(ts,False)}</div>')
labels={'Documented':'The central historical claim is supported by the linked sources. Unanswered questions and interpretations remain separate.','Disputed':'Sources support aspects of this subject, but the specific location, interpretation or account remains uncertain.','Legend/Unverified':'The existence of a story or tradition is not evidence that the purported supernatural event, creature or hidden feature is real.'}
source_titles=json.loads((ED/'source-titles.json').read_text()) if (ED/'source-titles.json').exists() else {}
def source_item(u):
 host=urlparse(u).netloc.replace('www.','');name=urlparse(u).path.strip('/').split('/')[-1]
 label=re.sub(r'[-_]+',' ',name).removesuffix('.pdf')[:95]
 if not label or re.fullmatch(r'[0-9a-f -]{16,}',label,re.I):label='Original record'
 if u.split('#')[0] in source_titles:
  dead=source_status.get(u.split('#')[0]) in (404,410)
  return f'<li><a href="{E(u,quote=True)}">{E(source_titles[u.split(chr(35))[0]])}</a>'+(' <span class="source-alert">Not reachable at last check</span>' if dead else '')+'</li>'
 dead=source_status.get(u.split('#')[0]) in (404,410)
 return f'<li><a href="{E(u,quote=True)}">{E(host)} — {E(label)}</a>'+ (' <span class="source-alert">Not reachable at last check</span>' if dead else '')+'</li>'
source_status={}
if (ED/'source-audit-confirmed.json').exists():
 source_status={r['url']:r['status'] for r in json.loads((ED/'source-audit-confirmed.json').read_text())}
_order={}
for c in cats: _order[c]=sorted([x for x in T if x['section']==c],key=lambda x:(x['year'] or '9999',x['title']))
def pager(t):
 seq=_order[t['section']]; i=seq.index(t)
 def link(x,cls,label): return f'<a class="pager-{cls}" href="/stories/{x["slug"]}/"><span>{label}</span><strong>{E(x["title"])}</strong>'+(f'<em>{E(x["year"])}</em>' if x['year'] else '')+'</a>'
 return f'<nav class="pager" aria-label="More {E(t["section"])} stories by date">'+(link(seq[i-1],'prev','← Earlier in '+E(t['section'])) if i>0 else '<span></span>')+(link(seq[i+1],'next','Later in '+E(t['section'])+' →') if i+1<len(seq) else '')+'</nav>'
seo_titles=dict(l.split('|',1) for l in (ED/'seo-titles.tsv').read_text().splitlines() if l)
updated=json.loads((ED/'updated.json').read_text())
FIRST_PUBLISHED='2026-12-20'; new_slugs=set((ED/'new-since-launch.txt').read_text().split())
# Contextual links: the first plain mention of a listed name in a story's text links to that name's own story.
autolinks=sorted((l.split('|') for l in (ED/'autolinks.tsv').read_text().splitlines() if l and not l.startswith('#')),key=lambda x:-len(x[0]))
_autoslug={E(a[0]):a[1] for a in autolinks}
assert not (_bad:=[s for s in _autoslug.values() if s not in by]),_bad
_AUTO_RULES={'place':('(?:'+'|'.join(f'(?<={w} )' for w in ['in','In','at','near','from','of','toward','outside','overlooking'])+')',r'(?! (?:Christian|High|Middle|Elementary))'),'fort':('',r'(?! (?:Lake|Dam|[Rr]eservoir))')}
def _autopat(a):
 pre,post=_AUTO_RULES[a[2]] if len(a)>2 else ('','')
 return pre+re.escape(E(a[0]))+post
_autore=re.compile(r"(?<![\w’'-])("+'|'.join(_autopat(a) for a in autolinks)+r")(?![\w-])")
def autolink(body,k,limit=8):
 used={k}; n=0
 def one(m):
  nonlocal n
  s=_autoslug[m.group(1)]
  if n>=limit or s in used: return m.group(0)
  used.add(s); n+=1
  return f'<a href="/stories/{s}/">{m.group(1)}</a>'
 return re.sub(r'<p>.*?</p>',lambda p:_autore.sub(one,p.group(0)),body,flags=re.S)
for t in T:
 k=t['slug']; f=ED/'articles'/f'{k}.txt'; text=f.read_text().strip() if f.exists() else ''
 body=''.join(f'<h2>{E(p[3:])}</h2>' if p.startswith('## ') else f'<p>{E(p)}</p>' for p in [q for q in (x.strip() for x in text.split('\n\n')) if q]) if text else '<p class="small">Research note · See the linked records for more detail.</p>'
 body=autolink(body,k)
 sources=''.join(source_item(u) for u in t['sources'].split(';'))
 matches=[x for x in T if x['section']==t['section'] and x!=t]; matches.sort(key=lambda x: (not (ED/'articles'/f'{x["slug"]}.txt').exists(), abs(T.index(x)-T.index(t))))
 related_groups=[['gordons-town-house','dugout-doug','annies-lucilles','ella-gurus','pilot-light','big-ears','wdvx','laurel-theatre'],['longs-drugstore','weigels','louis-drive-in','kay-ice-cream','chandlers-deli','pizza-palace','regas-restaurant'],['sterchi-furniture','miller-department-store','kress-building','knoxville-department-stores','market-square-mall'],['tyson-park','lakeshore-park','victor-ashe-park','suttree-landing','knoxville-greenways','giffin-pool'],['eugenia-williams-house','belcaro','westwood','tyson-house'],['custom-house','old-city-hall','church-street-methodist','st-johns-cathedral','st-johns-lutheran','holy-ghost-church','first-christian-church'],['ayres-hall','south-college','hoskins-library','hodges-library','carousel-theatre','tennessee-volunteer-statue','ut-indian-mound','thompson-boling-arena'],['oak-ridge-housing','oak-ridge-ed-westcott','oak-ridge-grove-center','oak-ridge-jackson-square','oak-ridge-american-museum','oak-ridge-laboratory','oak-ridge'],['dandridge','douglas-dam','cherokee-dam','watts-bar-dam','tva','norris-dam'],['coal-creek-war','coal-creek-museum','oliver-springs','crossville-homesteads'],['townsend','cataloochee','mingus-mill','mountain-farm-museum','little-greenbrier-school','roaring-fork','newfound-gap','clingmans-dome','foothills-parkway'],['gatlinburg-spaceneedle','ober-gatlinburg','pigeon-forge-old-mill','dollywood-origins'],['cumberland-creature','marshal-carlos','snowball-riot','western-plaza-lore','white-mule','wildman'],['crooked-street','gallows','courthouse-spirit','signor-grimaldi','vagabondia','burnett'],['palmyra-plan','blount','capital','john-sevier'],['norris-dam','norris-freeway','norris-dam-park','cove-lake-park','norris','tva'],['clarence-brown','silent-film-knoxville','james-agee','brookside-mills'],['george-barber','barber-mcmurry','park-city','westwood'],['laura-cansler','charles-cansler','colored-high-school','knox-college','bob-booker','urb-renewal'],['brookside-mills','textiles','old-north','knoxville-general-hospital'],['roy-acuff','stick-mcghee','brownie-mcghee','everly-brothers','knoxville-sessions','wnox'],['candy-factory','petro-worlds-fair','worlds-fair','sunsphere','tennessee-amphitheater'],['john-sevier','marble-springs','sevier-county-origins','watauga-association','carter-mansion'],['horace-kephart','george-masa','elkmont','cades-cove'],['pizza-palace','rankin-restaurant','sw-cafeteria','knoxville-department-stores'],['elkmont','daisy-town','little-river-railroad','walker-sisters','cades-cove'],['morganton','overhill-towns','fort-loudoun','blairs-ferry','tva'],['jfg-coffee','white-lily-factory','knoxville-department-stores','sw-cafeteria','old-city'],['everly-brothers','knoxville-sessions','knoxville-symphony','wnox'],['caswell-baseball','early-knoxville-baseball'],['bearden-airfield','mcghee-tyson','bearden'],['island-home','ijams','howell-nurseries'],['clinton-twelve','sit-ins','theotis','knox-college'],['tennessee-amphitheater','worlds-fair','sunsphere'],['gay-street','tunnels','map1871','streetcars','courthouse-spirit','great-fire','white-mule'],['market','staubs','imperial-hotel','farragut-hotel','andrew-johnson','wnox'],['bijou','mabry-apparition','mabry-house','baker-peters','presbyterian-ghost','courthouse-spirit'],['gay-bridge','henley-bridge','fountain-city','streetcars'],['conservation-fair','appalachian-exposition','chilhowee','worlds-fair','sunsphere'],['theotis','sit-ins','knox-college','cal-johnson','riot','urb-renewal','beck'],['tva','norris','oak-ridge','wheat']]
 linked=next(([by[x] for x in g if x!=k] for g in related_groups if k in g),[])
 rel=list(dict.fromkeys(x['slug'] for x in linked+matches))[:3];rel=[by[x] for x in rel]
 headings=[p[3:] for p in [q for q in (x.strip() for x in text.split('\n\n')) if q] if p.startswith('## ')]
 if headings:
  for i,h in enumerate(headings):body=body.replace('<h2>'+E(h)+'</h2>',f'<h2 id="section-{i}">'+E(h)+'</h2>',1)
 toc='<details class="toc" open><summary>In this story</summary><ol>'+''.join(f'<li><a href="#section-{i}">{E(h)}</a></li>' for i,h in enumerate(headings))+'</ol></details>' if len(headings)>1 else ''
 tools_html=f'<div class="article-tools"><span>{("Deep dive" if length(t)>=500 else "Story" if text else "Research note")} · {max(1,math.ceil(length(t)/200))} min read</span><button class="btn alt save-btn" type="button" data-save="{k}" aria-pressed="false">Save story</button><button class="btn alt share-btn" type="button">Copy link</button><button class="btn alt mark-read" data-read="{k}" type="button" aria-pressed="false">Mark as read</button><span class="textsize" role="group" aria-label="Article text size" hidden><button type="button" data-textsize="-1" aria-label="Smaller text">A−</button><button type="button" data-textsize="1" aria-label="Larger text">A+</button></span><a class="source-jump" href="#story-sources">Sources ↓</a></div>'

 extra_keys=[key for key in [*images,*more_images] if photo_related(key)==k and key!=k]
 story_photos=('<section class="section"><div class="sectionhead"><h2>From the photo archive</h2><a href="/gallery/">All images ↗</a></div><div class="gallery-grid">'+''.join('<div class="gallery-item">'+photo(key)+'</div>' for key in extra_keys)+'</div></section>') if extra_keys else ''
 art=f'<div class="shell"><article class="article story" data-story-page="{k}" data-title="{E(t["title"],quote=True)}"><div class="article-layout"><div class="article-head"><div class="crumb"><a href="/">Home</a> / <a href="/{paths[t["section"]]}/">{E(t["section"])}</a></div><div class="eyebrow">{E(t["section"])}'+(f' · {E(t["year"])}' if t['year'] else '')+f'</div><h1>{E(t["title"])}</h1>{badge(t)}{tools_html}<p class="intro">{E(t["summary"])}</p>{photo(k).replace(' loading="lazy"',' fetchpriority="high"',1)}</div><div class="article-main"><aside class="notice"><strong>Evidence note:</strong> {labels[t["confidence"]]}</aside><div class="bodycopy" data-story-body>{body}</div>{editorial_connections(k,rel)}</div><aside class="article-side">{toc}<div class="sidecard"><h2>About this story</h2><dl><dt>Section</dt><dd><a href="/{paths[t["section"]]}/">{E(t["section"])}</a></dd>'+(f'<dt>Year</dt><dd>{E(t["year"])}</dd>' if t['year'] else '')+f'<dt>Evidence</dt><dd>{E(t["confidence"])}</dd><dt>Article length</dt><dd>{length(t):,} words</dd><dt>Sources</dt><dd>{len(t["sources"].split(";"))} linked</dd></dl></div><div class="sidecard"><h2>Keep reading</h2><ul>'+''.join(f'<li><a href="/stories/{r["slug"]}/">{E(r["title"])}</a></li>' for r in rel)+f'</ul></div></aside></div>{pager(t)}{story_photos}<section class="section" id="story-sources"><h2>Sources &amp; further reading</h2><ul class="source-list">{sources}</ul><p class="small">Sources researched December 2026. Follow original records for further detail. <a href="/submit/">Suggest a correction.</a></p></section><section class="section"><h2>Related stories</h2>{grid(rel)}</section></article></div>'
 page('/stories/'+k+'/',t["title"],t["summary"],art,meta_title=seo_titles.get(k),schema={'@context':'https://schema.org','@type':'Article','headline':t['title'],'description':t['summary'],'mainEntityOfPage':D+'/stories/'+k+'/','author':{'@type':'Organization','name':'KnoxLore'},'publisher':{'@type':'Organization','name':'KnoxLore'},'datePublished':updated[k] if k in new_slugs else FIRST_PUBLISHED,'dateModified':updated.get(k,FIRST_PUBLISHED),'inLanguage':'en-US','citation':t['sources'].split(';'),'breadcrumb':{'@type':'BreadcrumbList','itemListElement':[{'@type':'ListItem','position':1,'name':'Home','item':D+'/'},{'@type':'ListItem','position':2,'name':t['section'],'item':D+'/'+paths[t['section']]+'/'},{'@type':'ListItem','position':3,'name':t['title']}]}})
(SITE/'manifest.webmanifest').write_text(json.dumps({'name':'KnoxLore','short_name':'KnoxLore','description':'Knoxville history, legends and mysteries.','start_url':'/','display':'standalone','background_color':'#13261f','theme_color':'#13261f','icons':[{'src':f'/assets/icon-{n}.png','sizes':f'{n}x{n}','type':'image/png'} for n in (192,512)]},indent=1))
# Compact index behind the header search, saved/history lists and "recently read".
def _quick(t):
 k=t['slug']; vis=card_visual(t); m=re.search(r'<img src="([^"]+)"',vis)
 return [k,t['title'],t['section'],t['year'],t['confidence'],max(1,math.ceil(length(t)/200)),html.unescape(m.group(1)) if m else '',t['summary']]
(SITE/'assets'/'quick-index.json').write_text(json.dumps([_quick(t) for t in T],ensure_ascii=False,separators=(',',':')))
events=sorted([t for t in T if re.match(r'^\d{4}',t['year'])],key=lambda t:int(t['year'][:4]))
def _timeline():
 groups={}
 for t in events: groups.setdefault(int(t['year'][:4])//10*10,[]).append(t)
 jump='<nav class="jumpbar" aria-label="Jump to a decade">'+''.join(f'<a href="#d{d}">{d}s</a>' for d in groups)+'</nav>'
 def event(t): return f'<div class="event"><time>{E(t["year"])}</time> {badge(t)}<h3><a href="/stories/{t["slug"]}/">{E(t["title"])}</a></h3><p>{E(t["summary"])}</p></div>'
 def head(d,n): return f'<h2 id="h{d}">{d}s <small>{n} {"story" if n==1 else "stories"}</small></h2>'
 return jump+''.join(f'<section class="era-group" id="d{d}" aria-labelledby="h{d}">'+head(d,len(ts))+'<div class="timeline">'+''.join(map(event,ts))+'</div></section>' for d,ts in groups.items())
page('/timeline/','Knoxville history timeline','Trace the history of Knoxville from the founding era through the 1982 World’s Fair and beyond.', '<div class="shell"><div class="pagehead"><h1>Knoxville through time</h1><p>Selected dates identify the era of the story, not necessarily a precise event date. Undated lore is omitted.</p></div>'+_timeline()+'</div>')
pins=[('james-white',35.9641,-83.9125),('blount',35.9615,-83.9166),('market',35.9657,-83.9199),('gay-street',35.9704,-83.9191),('sunsphere',35.9616,-83.9236),('bijou',35.9623,-83.9168),('tennessee-theatre',35.9644,-83.9189),('old-gray',35.9790,-83.9262),('national-cemetery',35.9800,-83.9248),('fort-dickerson',35.9477,-83.9138),('mabry-house',35.9734,-83.8987),('ramsey',35.957,-83.807),('westwood',35.9528,-83.9562),('southern-station',35.9726,-83.9233),('mcclung',35.9648,-83.9190),('kerns',35.9507,-83.9136),('beck',35.9686,-83.8989)]
pinlist=[{'title':by[k]['title'],'slug':k,'lat':lat,'lng':lng,'label':by[k]['confidence'],'category':by[k]['section']} for k,lat,lng in pins]
(SITE/'assets'/'pins-v3.json').write_text(json.dumps(pinlist))
mapjs="""<script src="/assets/vendor/leaflet/leaflet.js" defer></script><script src="/assets/map-v4.js" defer></script>"""
(SITE/'assets'/'map-v4.js').write_text('if(window.L){const map=L.map(\'map\').setView([35.965,-83.92],13);L.tileLayer(\'https://tile.openstreetmap.org/{z}/{x}/{y}.png\',{maxZoom:19,attribution:\'&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap contributors</a>\'}).on(\'tileerror\',()=>{const s=document.querySelector(\'#mapstatus\');if(s&&!s.dataset.tile){s.dataset.tile=1;s.textContent=\'Some map tiles could not load; the location list below has every place.\'}}).addTo(map);fetch(\'/assets/pins-v3.json\').then(r=>r.json()).then(pins=>{let group=L.featureGroup().addTo(map);const select=document.querySelector(\'#mapcat\');function show(){group.clearLayers();for(const p of pins){if(select?.value&&p.category!==select.value)continue;const a=document.createElement(\'a\');a.href=\'/stories/\'+p.slug+\'/\';a.textContent=p.title;const div=document.createElement(\'div\');div.append(a,document.createElement(\'br\'),document.createTextNode(p.label));L.marker([p.lat,p.lng],{title:p.title}).bindPopup(div).addTo(group)}if(group.getLayers().length)map.fitBounds(group.getBounds().pad(.12),{maxZoom:15});document.querySelector(\'#mapstatus\').textContent=group.getLayers().length+\' approximate locations · Map tiles © OpenStreetMap contributors.\'}select?.addEventListener(\'change\',show);show()}).catch(()=>{document.querySelector(\'#mapstatus\').textContent=\'Map markers could not load; use the location list below.\'})}else{document.querySelector(\'#map\').hidden=true;document.querySelector(\'#mapstatus\').textContent=\'Interactive map could not load; use the location list below.\'}\n')
page('/map/','Historical Knoxville map','Explore approximate locations of Knoxville historic landmarks, museums, cemeteries and public places.', '<div class="shell"><div class="pagehead"><h1>Map of Knoxville lore</h1><p>Approximate landmark locations, not entry directions. Verify hours and access with site operators. No private residences, sensitive caves or crime scenes are mapped for exploration.</p></div><div class="map-controls"><label for="mapcat">Show locations by subject</label><select id="mapcat"><option value="">All map locations</option><option>History</option><option>Places</option><option>Haunted Knox</option><option>Lost Knoxville</option><option>People</option></select></div><div id="map" aria-label="Interactive map of public landmarks"></div><p id="mapstatus" class="small" aria-live="polite">Map tiles © OpenStreetMap contributors. If the interactive map is unavailable, use the list below.</p><section class="section"><h2>Locations on the map</h2>'+grid([by[k] for k,_,_ in pins])+'</section></div>',extra='<link rel="stylesheet" href="/assets/vendor/leaflet/leaflet.css">'+mapjs)
_fc=json.loads((ROOT/'editorial'/'form-config.json').read_text()) if (ROOT/'editorial'/'form-config.json').exists() else {}
_ep=_fc.get('endpoint','').strip()
if _ep and not (_ep.startswith('https://') or _ep.startswith('/api/')): raise SystemExit('form-config endpoint must start with https:// or /api/')
page('/submit/','Submit a Knoxville history story or tip','Prepare a historical story, correction, photograph lead or folklore account for KnoxLore.', '''<div class="shell"><div class="pagehead"><h1>Submit a story or tip</h1><p>Help preserve Knoxville's history, from family memories and photographs to the origins of a local legend.</p></div>'''+(('<div class="notice"><strong>How this works.</strong> '+E(_fc.get('how',''))+' '+E(_fc.get('retention',''))+' Do not include private personal data or send police tips here; contact the investigating agency directly for unresolved cases. You can also download a draft to your own device instead.</div>') if _ep else '<div class="notice"><strong>This launch uses a private draft form.</strong> It downloads a text file to your device. No submission inbox is connected yet, and nothing is transmitted. Do not include private personal data or send police tips here. Contact the investigating agency directly for unresolved cases.</div>')+f'''<form id="tipform" class="formgrid"'''+(f' data-endpoint="{E(_ep)}"' if _ep else '')+'''><div><label for="topic">Title or subject</label><input id="topic" name="Subject" required></div><div><label for="type">Type of lead</label><select id="type" name="Type"><option>Historical record</option><option>Personal memory</option><option>Folklore account</option><option>Correction</option><option>Photograph or map lead</option></select></div><div><label for="details">What do you know? Include approximate dates and distinguish first-hand memories from retellings.</label><textarea id="details" name="Details" rows="7" required></textarea></div><div><label for="evidence">Source links or archive references (optional)</label><textarea id="evidence" name="Sources" rows="3"></textarea></div>'''+(('<div><label for="contact">Your email, only if you want a reply (optional)</label><input id="contact" name="Reply email" type="email" autocomplete="email"></div><div class="trap" aria-hidden="true" style="position:absolute;left:-9999px"><label for="gotcha">Leave this empty</label><input id="gotcha" name="_gotcha" tabindex="-1" autocomplete="off"></div><div><label><input id="consent" type="checkbox" required style="display:inline;width:auto"> '+E(_fc.get('consent',''))+'</label></div><div><button class="btn" type="submit" data-mode="send">Send to KnoxLore</button> <button class="btn alt" type="button" id="draftdl">Download a draft instead</button></div>') if _ep else '<div><button class="btn" type="submit">Download tip draft</button></div>')+'''<p id="formstatus" role="status"></p></form></div>''')
page('/about/','About KnoxLore and Knoxville history research','Read KnoxLore editorial standards, evidence labels, corrections and folklore disclaimer.', '<div class="shell"><article class="article"><h1>About KnoxLore</h1><p class="intro">KnoxLore: Knoxville\'s history, legends, and mysteries.</p><p>An independent project about Knoxville and its East Tennessee surroundings. Our goal is to make local history easy to discover while treating folklore and unresolved questions responsibly.</p><h2>Evidence labels</h2>'+''.join(f'<h3>{E(k)}</h3><p>{E(v)}</p>' for k,v in labels.items())+'<h2>Research and corrections</h2><p>We prioritize archives, institutional histories, primary records and credible reporting. Individual links are attached to each story. Every catalogued topic now has a written profile. Article lengths vary with the available evidence; a source link is not proof of every claim that may circulate about a topic.</p><p>We do not invent quotations or dramatize real victims. We do not encourage trespass, unsafe exploring or amateur criminal investigations. The map is approximate, and the presence of a point does not imply public access.</p><p>All prose is original; entries vary in depth and may be revised as research progresses. Images are credited on the <a href="/sources/">sources page</a>. Folklore is presented as tradition, not confirmed fact.</p><p><a href="/submit/">Prepare a correction or story lead.</a></p></article></div>')
sources=[('Calvin M. McClung Historical Collection','https://www.knoxcountylibrary.org/calvin-m-mcclung-collection'),('McClung Digital Collection','https://www.knoxcountylibrary.org/resources/calvin-m-mcclung-digital-collection'),('East Tennessee Historical Society','https://www.easttnhistory.org/'),('Tennessee State Library and Archives','https://sos.tn.gov/tsla'),('Knoxville History Project','https://knoxvillehistoryproject.org/'),('Tennessee Encyclopedia','https://tennesseeencyclopedia.net/'),('Library of Congress Knoxville maps','https://www.loc.gov/item/sanborn08331_001/'),('National Register of Historic Places','https://www.nps.gov/subjects/nationalregister/index.htm'),('National Park Service Manhattan Project','https://www.nps.gov/mapr/about-oak-ridge.htm'),('Beck Cultural Exchange Center','https://www.beckcenter.net/')]
page('/sources/','Knoxville history archives, sources and image credits','Primary research collections, recommended Knoxville history sources and public domain or CC0 image credits.','<div class="shell"><article class="article"><h1>Sources &amp; credits</h1><p>Each article includes its own subject-specific sources. Start deeper research with these collections and institutions.</p><ul class="source-list">'+''.join(f'<li><a href="{u}">{E(n)}</a></li>' for n,u in sources)+'</ul><h2>Image credits</h2>'+'<ul class="credit-index">'+''.join(credit_record(k) for k in dict.fromkeys([*images,*more_images]))+'</ul>'+'<p>Map data © <a href="https://www.openstreetmap.org/copyright">OpenStreetMap contributors</a>. The interactive map uses Leaflet.</p><h2>Research register</h2><ul class="source-list">'+''.join(f'<li><a href="/stories/{t["slug"]}/">{E(t["title"])}</a> — {E(t["confidence"])}</li>' for t in T)+'</ul></article></div>')
collections_data=[
 ('Hidden downtown','Underground spaces, a courthouse mystery, vanished buildings and the street that changed elevation.',['gay-street','tunnels','courthouse-spirit','great-fire','market','staubs','streetcars']),
 ('Hauntings and folklore','Read the stories, then examine the historical evidence behind them.',['courthouse-spirit','bijou','mabry-apparition','white-mule','presbyterian-ghost','gallows','wampus']),
 ('Knoxville in the industrial age','Quarries, railroads, fire, river crossings and twentieth-century industry.',['marble','railroads','gay-bridge','henley-bridge','dempster','tva','norris']),
 ('Black Knoxville history','Education, art, entrepreneurship and the struggle for equal access.',['knox-college','cal-johnson','delaney','beck','sit-ins','theotis','urb-renewal']),
 ('The city that hosted the world','Two generations of major international and regional expositions.',['appalachian-exposition','conservation-fair','chilhowee','worlds-fair','sunsphere']),
 ('The secret city next door','The Manhattan Project and the communities affected by it.',['oak-ridge','wheat','scarboro'])]
coll='<div class="shell"><div class="pagehead"><h1>Story collections</h1><p>Follow a subject through related history, places and stories rather than reading one article in isolation. The <a href="/guides/">complete reading-guide directory</a> connects every topic in the archive.</p></div>'
for name,desc,slugs in collections_data:
 coll+='<section class="section"><h2>'+E(name)+'</h2><p>'+E(desc)+'</p>'+grid([by[k] for k in slugs],featured=True)+'</section>'
coll+='<section class="section"><h2>Special collections</h2><div class="experience-grid">'+''.join(f'<a class="explore-card" href="/{slug}/"><h3>{title}</h3><span>Explore collection ↗</span></a>' for slug,title in [('unsolved','Unsolved Knoxville'),('after-dark','Knoxville after dark'),('beneath','Beneath Knoxville'),('dark-history','Difficult history'),('forgotten-towns','Forgotten towns'),('never-was','Knoxville that never was'),('appalachian-lore','Appalachian lore'),('vintage','Vintage Knoxville'),('historic-homes','Historic homes'),('neighborhoods','Neighborhood histories'),('east-tennessee','Beyond Knoxville')])+'</div></section>'
page('/collections/','Knoxville history reading collections','Explore themed Knoxville history collections, hauntings, lost places, industrial history and regional history.',coll+'</div>')
all_photos=list(dict.fromkeys([*images,*more_images]))
gallery='<div class="shell"><div class="pagehead"><p class="eyebrow">The visual archive</p><h1>Knoxville in photographs &amp; maps</h1><p>'+str(len(all_photos))+' credited archival and documentary images. Browse historical photographs, illustrated maps, portraits and later views. Each caption links to a source record and reuse terms.</p></div><div class="searchbox"><div><label for="photo-search">Search captions, dates or creators</label><input id="photo-search" type="search" placeholder="Gay Street, 1941, Westcott…"></div><div><label for="photo-group">Collection</label><select id="photo-group"><option value="">All collections</option>'+options(sorted({photo_group(k) for k in all_photos}))+'</select></div><div><label for="photo-license">Reuse status</label><select id="photo-license"><option value="">All records</option><option value="pd">U.S. public domain or CC0</option><option value="cc">Creative Commons attribution</option><option value="other">Other or check source</option></select></div></div><div class="filterbar"><p id="photo-count" aria-live="polite">'+str(len(all_photos))+' images</p><button class="btn alt" id="photo-reset" type="button">Clear filters</button></div><section class="gallery-grid photo-archive">'
for k in [*reversed(new_photos),*[k for k in all_photos if k not in new_photos]]:
 group=photo_group(k); r=photo_related(k)
 license_text=image_data(k)[2].lower()
 reuse='pd' if ('public domain' in license_text or 'cc0' in license_text) else ('cc' if 'cc by' in license_text else 'other')
 gallery+=f'<article class="gallery-item" data-photo-license="{reuse}" data-photo-group="{E(group,quote=True)}"><p class="eyebrow">{E(group)}</p>'+photo(k)+(f'<a href="/stories/{r}/">Read the context ↗</a>' if r in by else '')+'</article>'
page('/gallery/','Knoxville historical photo and map archive','Explore historical Knoxville maps, photographs and archival images, with credits and source links.',gallery+'</section><p id="photo-empty" class="notice" hidden>No records match. Try adjusting the filters.</p><p class="small">Reuse is governed by the rights statement on each original record. Public-domain status is assessed under U.S. law; other jurisdictions may differ.</p></div>')
library_body='<div class="shell"><div class="pagehead"><h1>Your reading library</h1><p>Save stories and mark those you’ve read. Your selections stay on this browser only.</p></div><div class="library-progress"><strong><span id="read-count">0</span> of '+str(len(T))+' stories marked read</strong><progress id="read-progress" max="'+str(len(T))+'" value="0" aria-label="Reading progress"></progress><a href="/archive/">Keep exploring ↗</a></div><section class="section"><h2>Saved stories</h2><p id="saved-empty">No stories saved yet. <a href="/archive/">Explore the archive.</a></p><div class="grid" id="saved-list"></div><noscript><p>Saved stories need JavaScript.</p></noscript>'+'</section><section class="section"><h2>Reading history</h2><p id="read-empty">Mark stories as read from their article pages to see them here.</p><div class="grid" id="history-list"></div>'+'</section></div>'
page('/saved/','Your KnoxLore reading library','Save stories and keep your private reading history in this browser.',library_body)

exec((ROOT/'explore.py').read_text(),globals())
exec((ROOT/'lists.py').read_text(),globals())
exec((ROOT/'regions.py').read_text(),globals())
exec((ROOT/'discovery.py').read_text(),globals())
exec((ROOT/'decades.py').read_text(),globals())
exec((ROOT/'facts.py').read_text(),globals())
render_guides()
def _lastmod(u):
 p=u[len(D):].split('/')
 if p[1]=='stories': return updated.get(p[2],FIRST_PUBLISHED)
 return '2026-12-22' if p[1] in('','facts','latest','archive','timeline','guides') else None
(SITE/'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join('<url><loc>'+xml(u)+'</loc>'+(f'<lastmod>{m}</lastmod>' if (m:=_lastmod(u)) else '')+'</url>' for u in urls)+'</urlset>')
(SITE/'feed.xml').write_text('<?xml version="1.0" encoding="UTF-8"?><rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom"><channel><title>KnoxLore: new Knoxville stories</title><link>'+D+'/latest/</link><description>New and updated stories from the KnoxLore archive of Knoxville history.</description><language>en-us</language><atom:link href="'+D+'/feed.xml" rel="self" type="application/rss+xml"/>'+''.join(f'<item><title>{xml(t["title"])}</title><link>{D}/stories/{t["slug"]}/</link><guid isPermaLink="true">{D}/stories/{t["slug"]}/</guid><description>{xml(t["summary"])}</description><pubDate>{datetime.date.fromisoformat(updated.get(t["slug"],FIRST_PUBLISHED)).strftime("%a, %d %b %Y")} 12:00:00 GMT</pubDate></item>' for t in T[::-1][:40])+'</channel></rss>')
(SITE/'robots.txt').write_text('User-agent: *\nAllow: /\nSitemap: https://knoxlore.com/sitemap.xml\n')

# 404 page: Cloudflare Pages serves 404.html with a 404 status. Without it, unknown URLs return the homepage with 200.
_nf_body='<div class="shell"><div class="pagehead"><p class="eyebrow">Page not found</p><h1>This page isn\u2019t in the archive</h1><p>The address may be mistyped, or the page may have moved. Try searching the archive, or start from one of these.</p></div><p><a class="btn" href="/archive/">Search the archive</a> <a class="btn alt" href="/">Home</a> <a class="btn alt" href="/guides/">Reading guides</a></p><section class="section" id="nf-suggest" hidden><h2>Were you looking for one of these?</h2><div class="search-results"></div></section><section class="section"><h2>Featured stories</h2>'+grid(featured,featured=True)+'</section></div>'
page('/__not-found/','Page not found','This page is not in the KnoxLore archive.',_nf_body)
urls.pop()
_nf=SITE/'__not-found'/'index.html'
_html=_nf.read_text()
_html=re.sub(r'<link rel="canonical" href="[^"]*">','<meta name="robots" content="noindex">',_html)
_html=re.sub(r'<meta property="og:url" content="[^"]*">','',_html).replace('https://knoxlore.com/__not-found/','https://knoxlore.com/')
(SITE/'404.html').write_text(_html);_nf.unlink();_nf.parent.rmdir()
(SITE/'_redirects').write_text('/stories /archive/ 301\n/stories/ /archive/ 301\n')
(SITE/'_headers').write_text('''/*
  X-Content-Type-Options: nosniff
  Referrer-Policy: strict-origin-when-cross-origin
  Permissions-Policy: camera=(), microphone=(), geolocation=(self)

/assets/photos/*
  Cache-Control: public, max-age=604800
''')
(SITE/'assets'/'search-index-v11.json').write_text(json.dumps({t['slug']:(ED/'articles'/f'{t["slug"]}.txt').read_text() if (ED/'articles'/f'{t["slug"]}.txt').exists() else '' for t in T},ensure_ascii=False))
print(len(T),'stories',len(urls),'pages')
