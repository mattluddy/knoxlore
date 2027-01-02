import unicodedata,collections,csv, html, json, re, pathlib, collections, datetime, hashlib, math
from urllib.parse import quote
from urllib.parse import urlparse
from xml.sax.saxutils import escape as xml
ROOT=pathlib.Path(__file__).parent; SITE=ROOT/'site'; ED=ROOT/'editorial'
T=list(csv.DictReader((ED/'topics.tsv').open(),delimiter='|')); by={t['slug']:t for t in T}
# Optional search-result titles, slug|title (59 characters or fewer). Stories not listed use their own title.
seo_titles=dict(l.split('|',1) for l in (ED/'seo-titles.tsv').read_text().splitlines() if '|' in l)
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
local_by_path={r['path']:r for r in local_images.values() if not r.get('reuse_of')}
REUSED={k for k,r in local_images.items() if r.get('reuse_of')}  # a story's lead photo that repeats an archive image; listed once in the gallery and museum
image_meta=json.loads((ED/'image-meta.json').read_text()) if (ED/'image-meta.json').exists() else {}
import thumbs
from typography import curl,curl_html
small=thumbs.make(local_images.values())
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
  return r['path'],a,r['license']+' · '+creator,r['source'] or '/sources/#photo-'+k  # a drawing has no outside source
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
 if url in local_by_path:
  r=local_by_path[url];return (r.get('full') or {}).get('path') or url
 return re.sub(r'/thumb/([^/]+/[^/]+/[^/]+)/[^/]+$',r'/\1',url)
def image_dimensions(url):
 r=local_by_path.get(url)
 return f' width="{r["width"]}" height="{r["height"]}"' if r else ''
def license_details(k,credit):
 r=local_images.get(k,{})
 lic=re.search(r'CC (BY(?:-SA)?) ([0-9.]+)',credit)
 url=r.get('license_url') or ('https://creativecommons.org/licenses/'+lic.group(1).lower()+'/'+lic.group(2)+'/') if lic else r.get('license_url') or ('https://creativecommons.org/publicdomain/zero/1.0/' if 'CC0' in credit else '')
 return (f' · <a href="{E(url,quote=True)}">License</a>' if url else '')+(' · Resized/WebP copy' if r and not r.get('illustration') else '')
def credit_record(k):
 url,title,credit,source=image_data(k)
 return f'<li class="credit-record" id="photo-{E(k,quote=True)}"><strong>{E(title)}</strong><span>{E(credit)}{license_details(k,credit)}</span>{"" if local_images.get(k,{}).get("illustration") else f'<a href="{E(source,quote=True)}">Original source record ↗</a> · '}<a href="{E(url,quote=True)}">View image</a></li>'
def srcset(url,sizes):
 r=local_by_path.get(url)
 return f' srcset="{small[url]} 480w, {url} {r["width"]}w" sizes="{sizes}"' if r and url in small else ''
def photo(k,card=False,anchor=False,href=None,sizes=None):
 d=image_data(k)
 if not d:return ''
 url,a,l,link=d
 license_link=license_details(k,l)
 attr=f' id="photo-{E(k,quote=True)}"' if anchor else ''
 img=f'<img src="{url}" data-original="{original_url(url)}" alt="{E(a,quote=True)}"{srcset(url,sizes or ('(max-width:650px) 92vw, 360px' if card else '(max-width:760px) 92vw, 740px'))}{image_dimensions(url)} loading="lazy" decoding="async">'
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
def ver(name): return hashlib.md5((SITE/'assets'/name).read_bytes()).hexdigest()[:8]
THEME_JS='document.documentElement.classList.add("js");try{var t=localStorage.getItem("knoxlore-theme");if(t==="dark"||(!t&&matchMedia("(prefers-color-scheme: dark)").matches))document.documentElement.dataset.theme="dark"}catch(e){}'
PAGE_META={r[0]:(r[1],r[2]) for r in (l.split('|') for l in (ED/'page-meta.tsv').read_text().split('\n') if l)}
def page_schema(path,title,desc,canon,body):
 """Collection pages say what they are, where they sit, and which stories they link to, in page order."""
 parts=[x for x in path.split('/') if x]
 crumbs=[('Home','/')]+([({'guides':'Reading guides','decades':'Decades','lists':'Lists','timelines':'County timelines'}.get(parts[0],title),'/'+parts[0]+'/')] if len(parts)>1 else [])+[(title,path)]
 main=re.findall(r'<a href="/stories/([a-z0-9-]+)/"',body); seen=[]
 for k in main:
  if k in by and k not in seen: seen.append(k)
 node={'@type':'CollectionPage' if len(seen)>=3 else 'WebPage','@id':canon,'name':title,'description':desc,'url':canon,'inLanguage':'en-US','isPartOf':{'@id':D+'/#website'},'publisher':{'@id':D+'/#org'}}
 if len(seen)>=3: node['mainEntity']={'@type':'ItemList','itemListElement':[{'@type':'ListItem','position':i,'url':D+'/stories/'+k+'/','name':by[k]['title']} for i,k in enumerate(seen[:30],1)]}
 graph=[node]
 if parts: graph.append({'@type':'BreadcrumbList','itemListElement':[{'@type':'ListItem','position':i,'name':n,'item':D+u} for i,(n,u) in enumerate(crumbs,1)]})
 return {'@context':'https://schema.org','@graph':graph}
def page(path,title,desc,body,extra='',schema=None,meta_title=None):
 if path in PAGE_META: title,desc=PAGE_META[path][0] or title,PAGE_META[path][1] or desc
 canon=D+path
 # The saved list lives in the reader's browser, so search engines have nothing to index there.
 if path=='/saved/': extra+='<meta name="robots" content="noindex">'
 else: urls.append(canon)
 body=fill_heading_gap(body)
 story_key=path.split('/')[2] if path.startswith('/stories/') else None
 font_text='<link rel="preload" href="/assets/fonts/caslon-text.woff2" as="font" type="font/woff2" crossorigin>' if story_key else ''
 image_key=story_key if story_key in local_images else next((k for k in local_images if story_key and photo_related(k)==story_key),None)
 card=bool(story_key and not image_key and (SITE/'assets/cards'/(story_key+'.png')).exists())
 if not image_key and not card:
  _m=re.search(r'/assets/photos/([^"\'/]+)\.webp',body)
  if _m:image_key=next((k for k,v in local_images.items() if v.get('path')=='/assets/photos/'+_m.group(1)+'.webp'),None)
 share=local_images.get(image_key) if image_key else None
 shareimg=D+share['path'] if share else D+(f'/assets/cards/{story_key}.png' if card else '/assets/share-card.jpg')
 sharealt=image_data(image_key)[1] if share else title+' | KnoxLore' if card else 'KnoxLore: Knoxville history, legends and mysteries'
 share_tags=f'<meta property="og:image" content="{E(shareimg,quote=True)}"><meta property="og:image:alt" content="{E(sharealt,quote=True)}"><meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{E(title,quote=True)}"><meta name="twitter:description" content="{E(desc,quote=True)}"><meta name="twitter:image" content="{E(shareimg,quote=True)}"><meta name="twitter:image:alt" content="{E(sharealt,quote=True)}">'
 share_tags+=(f'<meta property="og:image:width" content="{share["width"]}"><meta property="og:image:height" content="{share["height"]}"><meta property="og:image:type" content="image/webp">' if share else '<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:image:type" content="image/'+('png' if card else 'jpeg')+'">')
 if schema and schema.get('@type')=='Article':
  if image_key:schema['image']=[shareimg]
  schema['description']=desc
  schema['url']=canon

 def navlink(p,label):
  return f'<a href="{p}"'+(' aria-current="page"' if path==p else '')+f'>{E(label)}</a>'
 topics=''.join(navlink('/'+p+'/',c) for c,p in paths.items())
 experiences=''.join(navlink('/'+p+'/',label) for p,label in [('explore','All experiences'),('short-history','A short history'),('questions','Common questions'),('facts','Knoxville facts'),('businesses','Local businesses'),('postcards','Vintage postcards'),('knoxville-1904','Knoxville in 1904'),('guides','Reading guides'),('decades','Decades'),('collections','Collections'),('map','Historic map'),('timeline','Timeline'),('timelines','County timelines'),('then-now','Then & Now'),('walks','Walking tours'),('east-tennessee','East Tennessee'),('lists','Reading lists'),('today','On this day'),('latest','New stories')])
 nav=navlink('/archive/','Browse stories')+'<details class="nav-menu"><summary>Topics</summary><div class="nav-panel">'+topics+'</div></details><details class="nav-menu"><summary>Explore</summary><div class="nav-panel">'+experiences+'</div></details>'+navlink('/gallery/','Photos')+navlink('/saved/','Saved')+'<a class="search-open" href="/archive/" data-search-open><svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.8-3.8"/></svg><span>Search</span></a>'
 def _clip(x,n):
  x=' '.join(str(x).split())
  return x if len(x)<=n else x[:n-1].rsplit(' ',1)[0].rstrip(' ,;:-–—')+'…'
 meta_title=(meta_title or (title if len(title)+11<=70 else _clip(title,59)))+' | KnoxLore'
 meta_desc=_clip(desc,160)
 if schema and schema.get('@type')=='Article' and 'breadcrumb' in schema:
  _bc=schema.pop('breadcrumb'); schema.pop('@context',None); schema={'@context':'https://schema.org','@graph':[schema,_bc]}
 js=json.dumps(schema or page_schema(path,title,desc,canon,body),ensure_ascii=False).replace('<','\\u003c')
 out=f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>{E(meta_title)}</title><meta name="description" content="{E(meta_desc,quote=True)}"><link rel="alternate" type="application/rss+xml" title="KnoxLore" href="/feed.xml"><link rel="canonical" href="{canon}"><meta name="theme-color" content="#13261f"><script>{THEME_JS}</script><link rel="apple-touch-icon" href="/assets/apple-touch-icon.png"><link rel="manifest" href="/manifest.webmanifest"><meta property="og:title" content="{E(title,quote=True)}"><meta property="og:description" content="{E(meta_desc,quote=True)}"><meta property="og:url" content="{canon}"><meta property="og:site_name" content="KnoxLore"><meta property="og:type" content="{'article' if story_key else 'website'}"><meta property="og:locale" content="en_US">{share_tags}<link rel="preload" href="/assets/fonts/caslon-display.woff2" as="font" type="font/woff2" crossorigin>{font_text}<link rel="stylesheet" href="/assets/style-v11.css?v={ver("style-v11.css")}"><link rel="icon" href="/assets/favicon.svg" type="image/svg+xml"><script type="application/ld+json">{js}</script>{extra}</head><body><a class="skip" href="#main">Skip to content</a><header><div class="shell"><div class="mast"><a class="brand" href="/">Knox<span>Lore</span><small>Knoxville, Tennessee</small></a><nav class="primary-nav" aria-label="Main navigation">{nav}</nav></div></div></header><main id="main">{body}</main><footer><div class="shell footgrid"><div class="footbrand"><strong>KnoxLore</strong><p>The history, legends and lost places of Knoxville and East Tennessee. Please respect private property.</p><p class="footnetwork">A project of <a href="https://nolmg.com/">NOL Media Group</a><br>Also explore <a href="https://knoxbeat.com/">KnoxBeat.com</a></p></div><nav class="footnav" aria-label="Stories"><h2>Stories</h2>{''.join(f'<a href="/{_p}/">{E(_c)}</a>' for _c,_p in paths.items())}</nav><nav class="footnav" aria-label="Explore"><h2>Explore</h2><a href="/archive/">Search the archive</a><a href="/map/">Map</a><a href="/timeline/">Timeline</a><a href="/timelines/">County timelines</a><a href="/decades/">Decades</a><a href="/gallery/">Photographs</a><a href="/guides/">Reading guides</a><a href="/short-history/">A short history</a><a href="/questions/">Common questions</a><a href="/businesses/">Businesses</a><a href="/facts/">Knoxville facts</a><a href="/facts/a-z/">A–Z index</a><a href="/saved/">Saved stories</a></nav><nav class="footnav" aria-label="About"><h2>KnoxLore</h2><a href="/about/">About</a><a href="/editorial-standards/">Editorial standards</a><a href="/sources/">Sources &amp; credits</a><a href="/submit/">Tell us something</a><a href="/contact/">Contact</a><a href="/privacy/">Privacy</a><a href="/terms/">Terms &amp; copyright</a></nav><div class="footbase"><button type="button" class="theme-toggle" hidden></button></div></div></footer><script src="/assets/app-v11.js?v={ver("app-v11.js")}" defer></script><script src="/assets/explore-v10.js?v={ver("explore-v10.js")}" defer></script></body></html>'''
 dest=SITE/path.strip('/')/'index.html';dest.parent.mkdir(parents=True,exist_ok=True);dest.write_text(curl_html(out))
def badge(t):
 cl={'Documented':'documented','Disputed':'disputed','Legend/Unverified':'legend'}[t['confidence']]
 return f'<span class="badge {cl}">{E(t["confidence"])}</span>'
_card_photo={}
def card_visual(t):
 """Picture strip for a story card: its lead photo, else the first archive photo linked to the story, else a nothing: the card is then set as type only."""
 k=t['slug']
 if not _card_photo:
  for x in [*images,*more_images]: _card_photo.setdefault(photo_related(x),x)
 key=k if image_data(k) else _card_photo.get(k)
 if key: return photo(key,True,href='/stories/'+k+'/')
 return ''
def card(t,featured=False,search=False):
 attr=f' data-story data-slug="{t["slug"]}" data-category="{E(t["section"],quote=True)}" data-confidence="{E(t["confidence"],quote=True)}" data-year="{E(t["year"],quote=True)}" data-length="{length(t)}" data-n="{T.index(t)}" data-photo="{int(bool(image_data(t["slug"]) or any(photo_related(x)==t["slug"] for x in more_images)))}"' if search else ''
 vis=card_visual(t)
 return f'<article class="card{"" if vis else " plain"}"{attr}>{vis}{badge(t) if t['confidence']!='Documented' else ''}<div class="eyebrow">{E(t["section"])}'+(f' · {E(t["year"])}' if t['year'] else '')+f'</div><h3><a href="/stories/{t["slug"]}/">{E(t["title"])}</a></h3><p>{E(t["summary"])}</p><div class="foot">'+(str(max(1,math.ceil(length(t)/200)))+' min read' if length(t) else 'Research note')+'</div></article>'
def grid(ts,**kw):return '<div class="grid">'+''.join(card(t,**kw) for t in ts)+'</div>'
def photos_first(ts,n=6):
 """Open a section with stories that have pictures; everything else keeps editorial order."""
 lead=[t for t in ts if card_visual(t)][:n]
 return lead+[t for t in ts if t not in lead]
def options(items):return ''.join(f'<option value="{E(i,quote=True)}">{E(i)}</option>' for i in items)
def filters(ts,category=True):
 return '<div class="searchbox"><div><label for="query">Search stories</label><input id="query" type="search" placeholder="Try marble, ghosts, Gay Street…"></div><div><label for="confidence">Evidence</label><select id="confidence"><option value="">All evidence labels</option>'+options(['Documented','Disputed','Legend/Unverified'])+'</select></div>'+('<div><label for="category">Section</label><select id="category"><option value="">All sections</option>'+options(cats)+'</select></div>' if category else '')+'</div><div class="filterbar"><p id="count" class="archive-count" aria-live="polite"></p><label for="era">Period</label><select id="era"><option value="">All periods</option><optgroup label="Centuries"><option value="1700">1700–1799</option><option value="1800">1800–1899</option><option value="1900">1900–1999</option><option value="2000">2000–2099</option></optgroup><optgroup label="Decades">'+''.join(f'<option value="d{d}">{d}s</option>' for d in range(1900,2030,10))+'</optgroup><option value="unknown">Undated</option></select><label for="sort">Sort</label><select id="sort"><option value="default">Editorial order</option><option value="latest">Recently added</option><option value="alpha">A–Z</option><option value="old">Oldest period</option><option value="new">Newest period</option><option value="long">Longest reads</option></select><button class="btn alt" id="reset" type="button">Clear filters</button></div><details class="more-filters"><summary>More filters</summary><div class="filter-extra"><label><input id="fulltext" type="checkbox"> Search article text too</label><label><input id="unread-only" type="checkbox"> Hide stories marked read</label><label><input id="has-photo" type="checkbox"> Has credited imagery</label><label for="depth">Story depth</label><select id="depth"><option value="">All lengths</option><option value="feature">Deep dives</option><option value="article">Short stories</option></select></div></details><p id="no-results" class="notice" hidden>No stories match. Try fewer search terms or clear filters.</p>'+grid(ts,search=True)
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
import update_dates
dates=update_dates.refresh()
def nice_date(iso): d=datetime.date.fromisoformat(iso); return f'{d:%B} {d.day}, {d.year}'
ORG={'@type':'Organization','@id':D+'/#org','name':'KnoxLore','url':D+'/','logo':{'@type':'ImageObject','url':D+'/assets/icon-512.png','width':512,'height':512},'email':'hello@knoxlore.com','parentOrganization':{'@type':'Organization','name':'NOL Media Group','url':'https://nolmg.com/'},'publishingPrinciples':D+'/editorial-standards/','correctionsPolicy':D+'/editorial-standards/#corrections'}
exec((ROOT/'guides.py').read_text(),globals())
hero_url,_,_,hero_link=image_data('map1871')
page('/archive/','Search the Knoxville history archive','Search Knoxville history, legends, people, places, and mysterious stories.',f'<div class="shell"><div class="pagehead"><h1>Explore the archive</h1><p>Search {len(T)} written stories and features. Filter by category, evidence or period, or <a href="/guides/">follow a historical reading guide</a>.</p></div>{filters(T)}</div>')
for cat,p in paths.items():
 ts=[t for t in T if t['section']==cat]
 page('/'+p+'/',f'{cat} in Knoxville',f'Explore sourced {cat.lower()} stories, places and historical records from Knoxville and East Tennessee.',f'<div class="shell"><div class="pagehead"><h1>{E(cat)}</h1><p>{len(ts)} stories from Knoxville and the surrounding region.</p>{category_intro(cat)}</div>{filters(photos_first(ts),False)}</div>')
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
# In-text links between stories: editorial/autolinks.tsv, first mention only, at most eight per story.
_AUTO=dict(l.split('|') for l in (ED/'autolinks.tsv').read_text().split('\n') if '|' in l)
assert all(v in by for v in _AUTO.values()),[v for v in _AUTO.values() if v not in by]
_AUTO_RE=re.compile(r"(?<![\w'’\"“-])("+'|'.join(re.escape(k).replace("'","['’]") for k in sorted(_AUTO,key=len,reverse=True))+r")(?![\w-]| (?:Lake|Dam|Reservoir|reservoir|magazine))")
def evidence_note(t):
 if t['confidence']=='Documented': return ''
 return f'<aside class="notice"><strong>{E(t["confidence"])}.</strong> {labels[t["confidence"]]} <a href="/editorial-standards/">About these labels</a></aside>'
def link_text(p,k,used):
 """Escape a paragraph and link the first mention of other stories. Titles in quotation marks are left alone."""
 out=[];i=0;here=0
 for m in _AUTO_RE.finditer(p):
  slug=_AUTO[m.group(1).replace('’',"'")]
  if slug==k or slug in used or len(used)>=8 or here>=2: continue
  if p[:m.start()].count('"')%2 or p[:m.start()].count('“')>p[:m.start()].count('”'): continue
  used.add(slug);here+=1
  out+=[E(p[i:m.start()]),f'<a href="/stories/{slug}/">{E(m.group(1))}</a>'];i=m.end()
 return ''.join(out)+E(p[i:])
source_status={}
if (ED/'source-audit-confirmed.json').exists():
 source_status={r['url']:r['status'] for r in json.loads((ED/'source-audit-confirmed.json').read_text())}
_order={}
for c in cats: _order[c]=sorted([x for x in T if x['section']==c],key=lambda x:(x['year'] or '9999',x['title']))
def pager(t):
 seq=_order[t['section']]; i=seq.index(t)
 def link(x,cls,label): return f'<a class="pager-{cls}" href="/stories/{x["slug"]}/"><span>{label}</span><strong>{E(x["title"])}</strong>'+(f'<em>{E(x["year"])}</em>' if x['year'] else '')+'</a>'
 return f'<nav class="pager" aria-label="More {E(t["section"])} stories by date">'+(link(seq[i-1],'prev','← Earlier in '+E(t['section'])) if i>0 else '<span></span>')+(link(seq[i+1],'next','Later in '+E(t['section'])+' →') if i+1<len(seq) else '')+'</nav>'
exec((ROOT/'storymap.py').read_text(),globals())
def _norm(x): return re.sub(r"[\u0300-\u036f'’]",'',unicodedata.normalize('NFKD',x.lower()))
def _similar():
 """Related stories by shared vocabulary (TF-IDF cosine), nudged by in-text mentions and closeness in time."""
 stop=set('knoxville tennessee east county city street said also first later years time history'.split())
 docs=[]
 for t in T:
  f=ED/'articles'/(t['slug']+'.txt'); body=_norm(f.read_text()) if f.exists() else ''
  c=collections.Counter(re.findall(r'[a-z]{4,}',(_norm(t['title']+' '+t['summary'])+' ')*3+body)); docs.append({w:n for w,n in c.items() if w not in stop})
 df=collections.Counter(w for d in docs for w in d); N=len(docs); post={}
 for i,d in enumerate(docs):
  v={w:(1+math.log(n))*math.log(N/df[w]) for w,n in d.items() if 1<df[w]<N*.25}
  z=math.sqrt(sum(x*x for x in v.values())) or 1
  for w,x in v.items(): post.setdefault(w,[]).append((i,x/z))
 score=[collections.Counter() for _ in T]
 for L in post.values():
  for a,(i,x) in enumerate(L):
   for j,y in L[a+1:]: score[i][j]+=x*y; score[j][i]+=x*y
 at={t['slug']:i for i,t in enumerate(T)}; year=lambda t:int(m.group()) if (m:=re.match(r'\d{4}',t['year'])) else None
 for i,t in enumerate(T):
  f=ED/'articles'/(t['slug']+'.txt')
  if not f.exists(): continue
  for s in {_AUTO[m.group(1).replace('’',"'")] for m in _AUTO_RE.finditer(f.read_text())}-{t['slug']}: score[i][at[s]]+=.06
 out={}
 for i,t in enumerate(T):
  a=year(t)
  def rank(j):
   b=year(T[j]); return score[i][j]*(1.12 if T[j]['section']==t['section'] else 1)*(1.1 if a and b and abs(a-b)<=25 else 1)
  # Memorials to recent victims are never offered as light further reading.
  out[t['slug']]=[T[j]['slug'] for j in sorted(score[i],key=rank,reverse=True) if t['section']=='Mysteries' or not T[j]['slug'].endswith('-case')][:12]
 return out
_near=_similar()
for t in T:
 k=t['slug']; f=ED/'articles'/f'{k}.txt'; text=f.read_text().strip() if f.exists() else ''
 _used=set();body=''.join(f'<h2>{E(p[3:])}</h2>' if p.startswith('## ') else f'<p>{link_text(p,k,_used)}</p>' for p in [q for q in (x.strip() for x in text.split('\n\n')) if q]) if text else '<p class="small">Research note · See the linked records for more detail.</p>'
 sources=''.join(source_item(u) for u in t['sources'].split(';'))
 matches=[by[x] for x in _near[k]]
 related_groups=[['gordons-town-house','dugout-doug','annies-lucilles','ella-gurus','pilot-light','big-ears','wdvx','laurel-theatre'],['longs-drugstore','weigels','louis-drive-in','kay-ice-cream','chandlers-deli','pizza-palace','regas-restaurant'],['sterchi-furniture','miller-department-store','kress-building','knoxville-department-stores','market-square-mall'],['tyson-park','lakeshore-park','victor-ashe-park','suttree-landing','knoxville-greenways','giffin-pool'],['eugenia-williams-house','belcaro','westwood','tyson-house'],['custom-house','old-city-hall','church-street-methodist','st-johns-cathedral','st-johns-lutheran','holy-ghost-church','first-christian-church'],['ayres-hall','south-college','hoskins-library','hodges-library','carousel-theatre','tennessee-volunteer-statue','ut-indian-mound','thompson-boling-arena'],['oak-ridge-housing','oak-ridge-ed-westcott','oak-ridge-grove-center','oak-ridge-jackson-square','oak-ridge-american-museum','oak-ridge-laboratory','oak-ridge'],['dandridge','douglas-dam','cherokee-dam','watts-bar-dam','tva','norris-dam'],['coal-creek-war','coal-creek-museum','oliver-springs','crossville-homesteads'],['townsend','cataloochee','mingus-mill','mountain-farm-museum','little-greenbrier-school','roaring-fork','newfound-gap','clingmans-dome','foothills-parkway'],['gatlinburg-spaceneedle','ober-gatlinburg','pigeon-forge-old-mill','dollywood-origins'],['cumberland-creature','marshal-carlos','snowball-riot','western-plaza-lore','white-mule','wildman'],['crooked-street','gallows','courthouse-spirit','signor-grimaldi','vagabondia','burnett'],['palmyra-plan','blount','capital','john-sevier'],['norris-dam','norris-freeway','norris-dam-park','cove-lake-park','norris','tva'],['clarence-brown','silent-film-knoxville','james-agee','brookside-mills'],['george-barber','barber-mcmurry','park-city','westwood'],['laura-cansler','charles-cansler','colored-high-school','knox-college','bob-booker','urb-renewal'],['brookside-mills','textiles','old-north','knoxville-general-hospital'],['roy-acuff','stick-mcghee','brownie-mcghee','everly-brothers','knoxville-sessions','wnox'],['candy-factory','petro-worlds-fair','worlds-fair','sunsphere','tennessee-amphitheater'],['john-sevier','marble-springs','sevier-county-origins','watauga-association','carter-mansion'],['horace-kephart','george-masa','elkmont','cades-cove'],['pizza-palace','rankin-restaurant','sw-cafeteria','knoxville-department-stores'],['elkmont','daisy-town','little-river-railroad','walker-sisters','cades-cove'],['morganton','overhill-towns','fort-loudoun','blairs-ferry','tva'],['jfg-coffee','white-lily-factory','knoxville-department-stores','sw-cafeteria','old-city'],['everly-brothers','knoxville-sessions','knoxville-symphony','wnox'],['caswell-baseball','early-knoxville-baseball'],['bearden-airfield','mcghee-tyson','bearden'],['island-home','ijams','howell-nurseries'],['clinton-twelve','sit-ins','theotis','knox-college'],['tennessee-amphitheater','worlds-fair','sunsphere'],['gay-street','tunnels','map1871','streetcars','courthouse-spirit','great-fire','white-mule'],['market','staubs','imperial-hotel','farragut-hotel','andrew-johnson','wnox'],['bijou','mabry-apparition','mabry-house','baker-peters','presbyterian-ghost','courthouse-spirit'],['gay-bridge','henley-bridge','fountain-city','streetcars'],['conservation-fair','appalachian-exposition','chilhowee','worlds-fair','sunsphere'],['theotis','sit-ins','knox-college','cal-johnson','riot','urb-renewal','beck'],['tva','norris','oak-ridge','wheat']]
 linked=next(([by[x] for x in g if x!=k] for g in related_groups if k in g),[])
 _close={x['slug'] for x in matches}
 _all=list(dict.fromkeys(x['slug'] for x in [m for m in linked if m['slug'] in _close]+matches))[:6]
 rel=[by[x] for x in _all[:3]];rel_more=[by[x] for x in _all[3:]]
 headings=[p[3:] for p in [q for q in (x.strip() for x in text.split('\n\n')) if q] if p.startswith('## ')]
 if headings:
  for i,h in enumerate(headings):body=body.replace('<h2>'+E(h)+'</h2>',f'<h2 id="section-{i}">'+E(h)+'</h2>',1)
 toc='<details class="toc" open><summary>In this story</summary><ol>'+''.join(f'<li><a href="#section-{i}">{E(h)}</a></li>' for i,h in enumerate(headings))+'</ol></details>' if len(headings)>1 else ''
 tools_html=f'<div class="article-tools"><span>{"" if text else "Research note · "}{max(1,math.ceil(length(t)/200))} min read</span><button class="btn alt save-btn" type="button" data-save="{k}" aria-pressed="false">Save story</button><button class="btn alt share-btn" type="button">Copy link</button><button class="btn alt mark-read" data-read="{k}" type="button" aria-pressed="false">Mark as read</button><span class="textsize" role="group" aria-label="Article text size"><button type="button" data-textsize="-1" aria-label="Smaller text">A−</button><button type="button" data-textsize="1" aria-label="Larger text">A+</button></span><a class="source-jump" href="#story-sources">Sources ↓</a></div>'

 extra_keys=[key for key in [*images,*more_images] if photo_related(key)==k and key!=k and not (key in local_images and local_images[key]['path']==local_images.get(k,{}).get('path'))]
 story_photos=('<section class="section"><div class="sectionhead"><h2>From the photo archive</h2><a href="/gallery/">All images ↗</a></div><div class="gallery-grid">'+''.join('<div class="gallery-item">'+photo(key)+'</div>' for key in extra_keys)+'</div></section>') if extra_keys else ''
 art=f'<div class="shell"><article class="article story" data-story-page="{k}" data-title="{E(t["title"],quote=True)}"><div class="article-layout"><div class="article-head"><div class="crumb"><a href="/">Home</a> / <a href="/{paths[t["section"]]}/">{E(t["section"])}</a></div><div class="eyebrow">{E(t["section"])}'+(f' · {E(t["year"])}' if t['year'] else '')+f'</div><h1>{E(t["title"])}</h1>{badge(t) if t['confidence']!='Documented' else ''}{tools_html}<p class="intro">{E(t["summary"])}</p>{photo(k).replace(' loading="lazy"',' fetchpriority="high"',1)}</div><div class="article-main">{evidence_note(t)}<div class="bodycopy" data-story-body>{body}</div>{editorial_connections(k,rel)}</div><aside class="article-side">{toc}<div class="sidecard"><h2>About this story</h2><dl><dt>Section</dt><dd><a href="/{paths[t["section"]]}/">{E(t["section"])}</a></dd>'+(f'<dt>Year</dt><dd>{E(t["year"])}</dd>' if t['year'] else '')+f'<dt>Evidence</dt><dd><a href="/editorial-standards/">{E(t["confidence"])}</a></dd><dt>Article length</dt><dd>{length(t):,} words</dd><dt>Sources</dt><dd>{len(t["sources"].split(";"))} linked</dd><dt>Updated</dt><dd><time datetime="{dates[k]["updated"]}">{nice_date(dates[k]["updated"])}</time></dd></dl></div><div class="sidecard"><h2>Keep reading</h2><ul>'+''.join(f'<li><a href="/stories/{r["slug"]}/">{E(r["title"])}</a></li>' for r in rel)+f'</ul></div>{nearby_card(k)}</aside></div>{pager(t)}{story_photos}<section class="section" id="story-sources"><h2>Sources &amp; further reading</h2><ul class="source-list">{sources}</ul><details class="cite"><summary>Cite this story</summary><p>“{E(t["title"])}.” KnoxLore. Updated {nice_date(dates[k]["updated"])}. {D}/stories/{k}/</p><p class="small">For schoolwork or publication, check the original sources above and cite those too.</p></details><p class="small">Something wrong or missing? <a href="/submit/?type=Correction&amp;story={k}">Send a correction.</a> <a href="/editorial-standards/">How we research and label stories</a></p></section><section class="section"><h2>More on this subject</h2>{grid(rel_more)}</section></article></div>'
 page('/stories/'+k+'/',t["title"],t["summary"],art,meta_title=seo_titles.get(k),schema={'@context':'https://schema.org','@type':'Article','headline':t['title'],'description':t['summary'],'mainEntityOfPage':D+'/stories/'+k+'/','author':{'@type':'Organization','@id':D+'/#org','name':'KnoxLore','url':D+'/about/'},'publisher':dict(ORG),'datePublished':dates[k]['published'],'dateModified':dates[k]['updated'],'articleSection':t['section'],'wordCount':length(t),'isAccessibleForFree':True,'inLanguage':'en-US','citation':t['sources'].split(';'),'breadcrumb':{'@type':'BreadcrumbList','itemListElement':[{'@type':'ListItem','position':1,'name':'Home','item':D+'/'},{'@type':'ListItem','position':2,'name':t['section'],'item':D+'/'+paths[t['section']]+'/'},{'@type':'ListItem','position':3,'name':t['title']}]}})
(SITE/'manifest.webmanifest').write_text(json.dumps({'name':'KnoxLore','short_name':'KnoxLore','description':'Knoxville history, legends and mysteries.','start_url':'/','display':'standalone','background_color':'#13261f','theme_color':'#13261f','icons':[{'src':f'/assets/icon-{n}.png','sizes':f'{n}x{n}','type':'image/png'} for n in (192,512)]},indent=1))
# Compact index behind the header search, saved/history lists and "recently read".
def _quick(t):
 k=t['slug']; vis=card_visual(t); m=re.search(r'<img src="([^"]+)"',vis)
 return [k,curl(t['title'])[0],t['section'],t['year'],t['confidence'],max(1,math.ceil(length(t)/200)),html.unescape(m.group(1)) if m else '',curl(t['summary'])[0]]
# Search names: the phrases that link to a story, plus editorial/search-aliases.tsv.
_names={}
for _p,_s in _AUTO.items(): _names.setdefault(_s,[]).append(_norm(_p))
for _l in (ED/'search-aliases.tsv').read_text().split('\n'):
 if '|' in _l:
  _s,_p=_l.split('|'); assert _s in by,_s; _names.setdefault(_s,[]).extend(_norm(x) for x in _p.split(';'))
# Words used inside articles, loaded only when titles and summaries give few results.
_terms={}
for _i,t in enumerate(T):
 _c=collections.Counter(re.findall(r'[a-z0-9]{3,}',_norm((ED/'articles'/(t['slug']+'.txt')).read_text())))
 for _w,_n in _c.items(): _terms.setdefault(_w,[]).append((_n,_i))
(SITE/'assets'/'terms.json').write_text(json.dumps({w:[x for n,i in sorted(v,key=lambda z:-z[0])[:12] for x in (i,n)] for w,v in sorted(_terms.items()) if len(v)<=90 and not (len(v)==1 and v[0][0]==1)},separators=(',',':')))
(SITE/'assets'/'quick-index.json').write_text(json.dumps([_quick(t)+['|'.join(dict.fromkeys(_names.get(t['slug'],[])))] for t in T],ensure_ascii=False,separators=(',',':')))
events=sorted([t for t in T if re.match(r'^\d{4}',t['year'])],key=lambda t:int(t['year'][:4]))
def _timeline():
 groups={}
 for t in events: groups.setdefault(int(t['year'][:4])//10*10,[]).append(t)
 jump='<nav class="jumpbar" aria-label="Jump to a decade">'+''.join(f'<a href="#d{d}">{d}s</a>' for d in groups)+'</nav>'
 def event(t): return f'<div class="event"><time>{E(t["year"])}</time><div><h3><a href="/stories/{t["slug"]}/">{E(t["title"])}</a>{" "+badge(t) if t["confidence"]!="Documented" else ""}</h3><p>{E(t["summary"])}</p></div></div>'
 def head(d,n): return f'<h2 id="h{d}">{d}s <small>{n} {"story" if n==1 else "stories"}</small></h2>'
 return jump+''.join(f'<section class="era-group" id="d{d}" aria-labelledby="h{d}" style="--n:{len(ts)}">'+head(d,len(ts))+'<div class="timeline">'+''.join(map(event,ts))+'</div></section>' for d,ts in groups.items())
page('/timeline/','Knoxville history timeline','Trace the history of Knoxville from the founding era through the 1982 World’s Fair and beyond.', '<div class="shell"><div class="pagehead"><h1>Knoxville through time</h1><p>Selected dates identify the era of the story, not necessarily a precise event date. Undated lore is omitted. For the rest of East Tennessee, see the <a href="/timelines/">county timelines</a>.</p></div>'+_timeline()+'</div>')
pins=[('james-white',35.9641,-83.9125),('blount',35.9615,-83.9166),('market',35.9657,-83.9199),('gay-street',35.9704,-83.9191),('sunsphere',35.9616,-83.9236),('bijou',35.9623,-83.9168),('tennessee-theatre',35.9644,-83.9189),('old-gray',35.9790,-83.9262),('national-cemetery',35.9800,-83.9248),('fort-dickerson',35.9477,-83.9138),('mabry-house',35.9734,-83.8987),('ramsey',35.957,-83.807),('westwood',35.9528,-83.9562),('southern-station',35.9726,-83.9233),('mcclung',35.9648,-83.9190),('kerns',35.9507,-83.9136),('beck',35.9686,-83.8989)]
pinlist=[{'title':by[k]['title'],'slug':k,'lat':lat,'lng':lng,'label':by[k]['confidence'],'category':by[k]['section']} for k,lat,lng in pins]
(SITE/'assets'/'pins-v3.json').write_text(json.dumps(pinlist))
map_page()
_fc=json.loads((ROOT/'editorial'/'form-config.json').read_text()) if (ROOT/'editorial'/'form-config.json').exists() else {}
_ep=_fc.get('endpoint','').strip()
if _ep and not (_ep.startswith('https://') or _ep.startswith('/api/')): raise SystemExit('form-config endpoint must start with https:// or /api/')
exec((ROOT/'trust.py').read_text(),globals())
exec((ROOT/'pages.py').read_text(),globals())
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
coll+='<section class="section"><h2>Special collections</h2><div class="experience-grid">'+''.join(f'<a class="explore-card" href="/{slug}/"><h3>{title}</h3><span>Explore collection ↗</span></a>' for slug,title in [('unsolved','Unsolved Knoxville'),('after-dark','Knoxville after dark'),('beneath','Beneath Knoxville'),('dark-history','Difficult history'),('forgotten-towns','Forgotten towns'),('never-was','Knoxville that never was'),('appalachian-lore','Appalachian lore'),('vintage','Vintage Knoxville'),('historic-homes','Historic homes'),('neighborhoods','Neighborhood histories'),('christmas','Christmas in Knoxville'),('sports-history','Knoxville sports history'),('movies','Knoxville at the movies'),('visitors','Famous visitors'),('east-tennessee','Beyond Knoxville')])+'</div></section>'
page('/collections/','Knoxville history reading collections','Explore themed Knoxville history collections, hauntings, lost places, industrial history and regional history.',coll+'</div>')
all_photos=[k for k in dict.fromkeys([*images,*more_images]) if k not in REUSED]
gallery='<div class="shell"><div class="pagehead"><p class="eyebrow">The visual archive</p><h1>Knoxville in photographs &amp; maps</h1><p>'+str(len(all_photos))+' credited images. Browse historical photographs, maps, portraits, later views and clearly labeled illustrations. Archival images link to a source record and reuse terms.</p></div><div class="searchbox"><div><label for="photo-search">Search captions, dates or creators</label><input id="photo-search" type="search" placeholder="Gay Street, 1941, Westcott…"></div><div><label for="photo-group">Collection</label><select id="photo-group"><option value="">All collections</option>'+options(sorted({photo_group(k) for k in all_photos}))+'</select></div><div><label for="photo-license">Reuse status</label><select id="photo-license"><option value="">All records</option><option value="pd">U.S. public domain or CC0</option><option value="cc">Creative Commons attribution</option><option value="other">Other or check source</option></select></div></div><div class="filterbar"><p id="photo-count" aria-live="polite">'+str(len(all_photos))+' images</p><button class="btn alt" id="photo-reset" type="button">Clear filters</button></div><section class="gallery-grid photo-archive">'
for k in [*reversed(new_photos),*[k for k in all_photos if k not in new_photos]]:
 group=photo_group(k); r=photo_related(k)
 license_text=image_data(k)[2].lower()
 reuse='pd' if ('public domain' in license_text or 'cc0' in license_text) else ('cc' if 'cc by' in license_text else 'other')
 gallery+=f'<article class="gallery-item" data-photo-license="{reuse}" data-photo-group="{E(group,quote=True)}"><p class="eyebrow">{E(group)}</p>'+photo(k)+(f'<a href="/stories/{r}/">Read the context ↗</a>' if r in by else '')+'</article>'
page('/gallery/','Knoxville historical photo and map archive','Explore historical Knoxville maps, photographs and archival images, with credits and source links.',gallery+'</section><p id="photo-empty" class="notice" hidden>No records match. Try adjusting the filters.</p><p class="small">Reuse is governed by the rights statement on each original record. Public-domain status is assessed under U.S. law; other jurisdictions may differ.</p></div>')
library_body='<div class="shell"><div class="pagehead"><h1>Your reading library</h1><p>Save stories and mark those you’ve read. Your selections stay on this browser only.</p></div><div class="library-progress"><strong><span id="read-count">0</span> of '+str(len(T))+' stories marked read</strong><progress id="read-progress" max="'+str(len(T))+'" value="0" aria-label="Reading progress"></progress><a href="/archive/">Keep exploring ↗</a></div><section class="section"><h2>Saved stories</h2><p id="saved-empty">No stories saved yet. <a href="/archive/">Explore the archive.</a></p><div class="grid" id="saved-list"></div><noscript><p>Saved stories need JavaScript.</p></noscript>'+'</section><section class="section"><h2>Reading history</h2><p id="read-empty">Mark stories as read from their article pages to see them here.</p><div class="grid" id="history-list"></div>'+'</section></div>'
page('/saved/','Your KnoxLore reading library','Save stories and keep your private reading history in this browser.',library_body)

exec((ROOT/'explore.py').read_text(),globals())
exec((ROOT/'home.py').read_text(),globals())
exec((ROOT/'lists.py').read_text(),globals())
exec((ROOT/'regions.py').read_text(),globals())
exec((ROOT/'counties.py').read_text(),globals())
exec((ROOT/'discovery.py').read_text(),globals())
exec((ROOT/'decades.py').read_text(),globals())
exec((ROOT/'facts.py').read_text(),globals())
exec((ROOT/'businesses.py').read_text(),globals())
exec((ROOT/'albums.py').read_text(),globals())
render_guides()
(SITE/'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join('<url><loc>'+xml(u)+'</loc>'+(f'<lastmod>{dates[_k]["updated"]}</lastmod>' if (_k:=u.split('/stories/')[-1].strip('/')) in dates and '/stories/' in u else '')+'</url>' for u in urls)+'</urlset>')
# RSS: the twenty most recently added or substantially updated stories.
from email.utils import format_datetime
from datetime import datetime,timezone
def _rfc(d): return format_datetime(datetime.fromisoformat(d).replace(hour=12,tzinfo=timezone.utc))
_feed=sorted(T,key=lambda t:(dates[t['slug']]['updated'],dates[t['slug']]['published'],t['slug']),reverse=True)[:20]
(SITE/'feed.xml').write_text('<?xml version="1.0" encoding="UTF-8"?><rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom"><channel><title>KnoxLore</title><link>'+D+'/</link><description>New and updated stories from Knoxville and East Tennessee history.</description><language>en-us</language><atom:link href="'+D+'/feed.xml" rel="self" type="application/rss+xml"/>'+''.join(f'<item><title>{xml(t["title"])}</title><link>{D}/stories/{t["slug"]}/</link><guid isPermaLink="true">{D}/stories/{t["slug"]}/</guid><pubDate>{_rfc(dates[t["slug"]]["updated"])}</pubDate><category>{xml(t["section"])}</category><description>{xml(t["summary"])}</description></item>' for t in _feed)+'</channel></rss>')
(SITE/'robots.txt').write_text('User-agent: *\nAllow: /\nSitemap: https://knoxlore.com/sitemap.xml\n')

# 404 page: Cloudflare Pages serves 404.html with a 404 status. Without it, unknown URLs return the homepage with 200.
_nf_body='<div class="shell"><div class="pagehead"><p class="eyebrow">Page not found</p><h1>This page isn\u2019t in the archive</h1><p>The address may be mistyped, or the page may have moved. Try searching the archive, or start from one of these.</p></div><p><a class="btn" href="/archive/">Search the archive</a> <a class="btn alt" href="/">Home</a> <a class="btn alt" href="/guides/">Reading guides</a></p><section class="section" id="nf-suggest" hidden><h2>Were you looking for one of these?</h2><div class="search-results"></div></section><section class="section"><h2>Or start with one of these</h2>'+grid([by[k] for k in ['great-fire','oak-ridge-ed-westcott','walker-sisters']],featured=True)+'</section></div>'
page('/__not-found/','Page not found','This page is not in the KnoxLore archive.',_nf_body)
urls.pop()
_nf=SITE/'__not-found'/'index.html'
_html=_nf.read_text()
_html=re.sub(r'<link rel="canonical" href="[^"]*">','<meta name="robots" content="noindex">',_html)
_html=re.sub(r'<meta property="og:url" content="[^"]*">','',_html).replace('https://knoxlore.com/__not-found/','https://knoxlore.com/')
(SITE/'404.html').write_text(_html);_nf.unlink();_nf.parent.rmdir()
(SITE/'_redirects').write_text('/stories /archive/ 301\n/stories/ /archive/ 301\n')
import base64
_sha=base64.b64encode(hashlib.sha256(THEME_JS.encode()).digest()).decode()
_csp=("default-src 'self'; script-src 'self' https://static.cloudflareinsights.com 'sha256-"+_sha+"'; style-src 'self' 'unsafe-inline'; "
 "img-src 'self' data: blob: https://upload.wikimedia.org https://thumb.wikimedia.org https://tile.openstreetmap.org https://tile.loc.gov https://cdn.loc.gov; "
 "connect-src 'self' https://cloudflareinsights.com; font-src 'self'; object-src 'none'; base-uri 'self'; form-action 'self'; frame-ancestors 'none'; upgrade-insecure-requests")
# static.cloudflareinsights.com is Cloudflare Web Analytics, switched on in the Cloudflare dashboard.
# Page HTML names CSS and JS by content hash (?v=), so those files can be cached for a year.
(SITE/'_headers').write_text(f'''/*
  Content-Security-Policy: {_csp}
  Strict-Transport-Security: max-age=31536000
  X-Content-Type-Options: nosniff
  X-Frame-Options: DENY
  Referrer-Policy: strict-origin-when-cross-origin
  Permissions-Policy: camera=(), microphone=(), payment=(), geolocation=(self)

/assets/*.css
  Cache-Control: public, max-age=31536000, immutable

/assets/fonts/*
  Cache-Control: public, max-age=31536000, immutable

/assets/photos/*
  Cache-Control: public, max-age=2592000
''')
(SITE/'assets'/'search-index-v11.json').write_text(json.dumps({t['slug']:(ED/'articles'/f'{t["slug"]}.txt').read_text() if (ED/'articles'/f'{t["slug"]}.txt').exists() else '' for t in T},ensure_ascii=False))
print(len(T),'stories',len(urls),'pages')
