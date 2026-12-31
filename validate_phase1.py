"""Phase 1 release checks: local archival images, credit anchors, share cards and HTML metadata."""
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlparse
import json,collections,re
ROOT=Path(__file__).resolve().parent; SITE=ROOT/'site'; ED=ROOT/'editorial'
images=json.loads((ED/'local-images.json').read_text());errors=[];stats=collections.Counter()
class Doc(HTMLParser):
 def __init__(self):super().__init__();self.meta={};self.imgs=[];self.links=[];self.ids=[];self.h1=0
 def handle_starttag(self,t,attrs):
  a=dict(attrs)
  if t=='meta':self.meta[a.get('property') or a.get('name')]=a.get('content')
  if t=='img':self.imgs.append(a)
  if t=='a':self.links.append(a)
  if 'id' in a:self.ids.append(a['id'])
  if t=='h1':self.h1+=1
for key,r in images.items():
 p=SITE/r['path'].lstrip('/')
 if not p.is_file() or p.stat().st_size!=r['bytes']:errors.append(f'Incorrect image {key}')
 if not p.read_bytes().startswith(b'RIFF') or p.read_bytes()[8:12]!=b'WEBP':errors.append(f'Invalid WebP {key}')
 if not (r['source'] or r.get('illustration')) or not r['license'] or (r['license'].startswith('CC BY') and (not r['artist'] or not r['license_url'])):errors.append(f'Invalid credit {key}')
for f in SITE.rglob('*.html'):
 if f.name=='404.html': continue  # not-found page: noindex, no canonical/og:url by design (checked in validate_v11)
 d=Doc();d.feed(f.read_text());stats['pages']+=1
 if d.h1!=1:errors.append(f'{f.relative_to(SITE)}: {d.h1} H1 elements')
 for k in ('description','og:title','og:description','og:url','og:type','og:image','og:image:alt','og:image:width','og:image:height','twitter:card','twitter:image'):
  if not d.meta.get(k):errors.append(f'{f.relative_to(SITE)} missing {k}')
 for k in ('og:image','twitter:image'):
  u=urlparse(d.meta.get(k,''))
  if u.netloc!='knoxlore.com' or not (SITE/u.path.lstrip('/')).is_file():errors.append(f'{f.relative_to(SITE)} invalid {k}')
 for a in d.imgs:
  stats['image_elements']+=1
  if not a.get('alt'):errors.append(f'{f.relative_to(SITE)} missing alt')
  if a.get('src','').startswith('/assets/photos/'):
   if not a.get('width') or not a.get('height'):errors.append(f'{f.relative_to(SITE)} no image dimensions')
   stats['locally_served_image_elements']+=1
  elif 'wikimedia' in a.get('src',''):errors.append(f'{f.relative_to(SITE)} hotlinked archive image')
 for target in ['https://nolmg.com/','https://knoxbeat.com/']:
  if not any(a.get('href')==target for a in d.links):errors.append(f'{f.relative_to(SITE)} missing {target}')
source=Doc();source.feed((SITE/'sources/index.html').read_text())
assert set('photo-'+k for k in images)<=set(source.ids)
audit=json.load(open(ED/'source-audit-phase1.json'));conf=json.load(open(ED/'source-audit-confirmed.json'))
before=json.loads((ED/'KnoxLore-v11-QA.json').read_text())
report=dict(stats,local_images=len(images),local_image_bytes=sum(r['bytes'] for r in images.values()),source_urls_checked=len(audit['results']),initial_head_statuses=dict(collections.Counter(str(x['status']) for x in audit['results'])),targeted_get_checks=len(conf),targeted_get_statuses=dict(collections.Counter(str(x['status']) for x in conf)),article_body_words=before.get('article_body_words'),deep_dives=before.get('long_form_500_words'),additional_expansions=13,errors=errors,scope='Static HTML, image metadata and file integrity; not a full WCAG or Lighthouse certification.')
print(json.dumps(report,indent=2))
if errors:raise SystemExit(1)
