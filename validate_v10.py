#!/usr/bin/env python3
"""Offline build acceptance checks. Does not claim external URL availability."""
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlparse, unquote
from collections import Counter
import csv, json, re, xml.etree.ElementTree as ET
ROOT=Path(__file__).resolve().parent; SITE=ROOT/'site'; ED=ROOT/'editorial'
errors=[]; links=0
class Doc(HTMLParser):
 def __init__(self):
  super().__init__(convert_charrefs=True);self.ids=[];self.refs=[];self.cards=[];self.photo_rows=[];self.canon=[]
 def handle_starttag(self,tag,attrs):
  a=dict(attrs)
  if 'id' in a:self.ids.append(a['id'])
  for k in ('href','src'):
   if k in a and a[k]: self.refs.append(a[k])
  if a.get('rel')=='canonical': self.canon.append(a.get('href'))
  if 'data-story' in a:self.cards.append(a)
  if 'data-photo-group' in a:self.photo_rows.append(a)
docs={}
for f in SITE.rglob('*.html'):
 d=Doc();d.feed(f.read_text());docs[f.resolve()]=d
 for k,v in Counter(d.ids).items():
  if v>1:errors.append(f'{f}: duplicate id {k}')
 if len(d.canon)!=1:errors.append(f'{f}: invalid canonical')
def canonical_path(f):
 return '/'+str(f.relative_to(SITE)).removesuffix('index.html')
expected={canonical_path(f) for f in docs}
sitemap=ET.parse(SITE/'sitemap.xml')
urls=[urlparse(x.text).path for x in sitemap.iter() if x.tag.endswith('loc')]
if set(urls)!=expected or len(urls)!=len(expected):errors.append(f'Sitemap discrepancy: {set(urls)^expected}')
for f,d in docs.items():
 for ref in d.refs:
  u=urlparse(ref)
  if u.scheme or u.netloc:continue
  if not u.path:target=f
  elif u.path.startswith('/'):target=SITE/unquote(u.path.lstrip('/'))
  else:target=f.parent/unquote(u.path)
  if target.is_dir():target=target/'index.html'
  target=target.resolve()
  links+=1
  if not target.is_file():errors.append(f'{f.relative_to(SITE)} missing {ref}')
  elif u.fragment and target in docs and unquote(u.fragment) not in docs[target].ids:errors.append(f'{f.relative_to(SITE)} missing anchor {ref}')
topics=list(csv.DictReader((ED/'topics.tsv').open(),delimiter='|'));by={t['slug']:t for t in topics}
if len(topics)!=len(by):errors.append('duplicate topic slug')
bodies={s:(ED/'articles'/f'{s}.txt').read_text() if (ED/'articles'/f'{s}.txt').exists() else '' for s in by}
lengths={s:len(b.split()) for s,b in bodies.items()}
for t in topics:
 if not t['sources'] or any(not urlparse(u).netloc for u in t['sources'].split(';')):errors.append('invalid source '+t['slug'])
 if (SITE/'stories'/t['slug']/'index.html').resolve() not in docs:errors.append('missing story '+t['slug'])
index=json.loads((SITE/'assets'/'search-index-v10.json').read_text())
if index!=bodies:errors.append('search index does not match article text')
archive=docs[(SITE/'archive'/'index.html').resolve()]
if set(c['data-slug'] for c in archive.cards)!=set(by):errors.append('missing archive cards')
for c in archive.cards:
 if int(c['data-length'])!=lengths[c['data-slug']]:errors.append('wrong article length '+c['data-slug'])
gallery=docs[(SITE/'gallery'/'index.html').resolve()]
images=json.loads((ED/'images.json').read_text())
if len(gallery.photo_rows)!=len(images)+4:errors.append('gallery image count discrepancy')
for r in gallery.photo_rows:
 if r.get('data-photo-license') not in ('pd','cc','other'):errors.append('missing gallery license filter')
# New image filenames, captions and related topics must be unique and credited.
photo_rows=list(csv.reader((ED/'new-photos-v10.tsv').open(),delimiter='|'))
if len(set(r[1].replace(' ','_').lower() for r in photo_rows))!=len(photo_rows):errors.append('duplicate new image filenames')
for k,f,caption,credit,size,slug,group in photo_rows:
 if slug not in by or k not in images or not caption or not credit or not group:errors.append('invalid photo '+k)
 if images[k]!=[f,caption,credit,int(size)]:errors.append('image metadata mismatch '+k)
video=[]
for p in sorted(ED.glob('v*-video-hooks.tsv')):
 video.extend(csv.reader(p.open(),delimiter='|'))
if len({r[0] for r in video})!=len(video):errors.append('duplicate video topic')
for r in video:
 if len(r)!=4 or r[0] not in by or not all(r):errors.append('invalid video row '+str(r))
for d in range(1900,2030,10):
 matches=[t for t in topics if re.match(r'^\d{4}',t['year']) and d<=int(t['year'][:4])<d+10]
 if bool(matches)!=((SITE/'decades'/f'{d}s'/'index.html').resolve() in docs):errors.append(f'incorrect decade coverage {d}')
summary={'catalog_topics':len(topics),'developed_articles':sum(bool(x) for x in lengths.values()),'long_form_500_words':sum(x>=500 for x in lengths.values()),'article_body_words':sum(lengths.values()),'credited_visuals':len(gallery.photo_rows),'new_visuals':len(photo_rows),'video_concepts':len(video),'html_pages':len(docs),'internal_references_checked':links,'decade_pages':sum(1 for f in docs if f.parent.parent==SITE/'decades'),'errors':errors,'external_source_and_image_delivery':'not tested by this offline validator','browser_rendering':'not tested: Chromium launcher exists but browser executable unavailable'}
print(json.dumps(summary,indent=2))
if errors:raise SystemExit(1)
