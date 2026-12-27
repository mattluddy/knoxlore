# Story map: one sourced table (editorial/places.tsv) drives the map, the list and "Nearby" on story pages.
# places() is needed before story pages; map_page() is called later. Executed by build.py.
import io
def _load_places():
 f=ED/'places.tsv'
 if not f.exists(): return {}
 out={}
 for r in csv.DictReader(f.open(),delimiter='|'):
  if r['slug'] in by: out[r['slug']]=dict(r,lat=float(r['lat']),lng=float(r['lng']))
 # Stories that share a building share a point; fan them out about 15 metres so every pin can be tapped.
 same={}
 for p in out.values(): same.setdefault((p['lat'],p['lng']),[]).append(p)
 for (lat,lng),ps in same.items():
  if len(ps)>1:
   for i,p in enumerate(ps):
    t=2*math.pi*i/len(ps); p['lat']=round(lat+.00014*math.sin(t),6); p['lng']=round(lng+.00017*math.cos(t),6)
 return out
PLACES=_load_places()
def miles(a,b):
 p1,p2=math.radians(a['lat']),math.radians(b['lat']); dl=math.radians(b['lng']-a['lng'])
 h=math.sin((p2-p1)/2)**2+math.cos(p1)*math.cos(p2)*math.sin(dl/2)**2
 return 3958.8*2*math.asin(math.sqrt(h))
def _dist(m): return 'next door' if m<.05 else 'under a quarter mile' if m<.25 else f'{m:.1f} miles'.replace('1.0 miles','1 mile')
def nearby_card(k):
 """Up to four mapped stories within three miles, for the story sidebar."""
 if k not in PLACES: return ''
 me=PLACES[k]
 near=sorted(((miles(me,p),s) for s,p in PLACES.items() if s!=k),key=lambda x:x[0])
 near=[(m,s) for m,s in near if m<=3][:4]
 items=''.join(f'<li><a href="/stories/{s}/">{E(by[s]["title"])}</a> <span>{_dist(m)}</span></li>' for m,s in near)
 return '<div class="sidecard nearby"><h2>'+('Nearby' if near else 'Location')+'</h2>'+(f'<ul>{items}</ul>' if near else '')+f'<p><a href="/map/#{k}">{"Where it stood" if me["status"]=="gone" else "Find it"} on the map</a></p></div>'
def map_page():
 rows=sorted(PLACES.items(),key=lambda x:by[x[0]]['title'].lower())
 (SITE/'assets'/'places.json').write_text(json.dumps([[k,by[k]['title'],p['place'],p['lat'],p['lng'],by[k]['section'],p['status'],by[k]['year'],by[k]['confidence']] for k,p in rows],ensure_ascii=False,separators=(',',':')))
 sections=[c for c in cats if any(by[k]['section']==c for k,_ in rows)]
 items=''.join(f'<li id="{k}" data-place="{k}" data-section="{E(by[k]["section"],quote=True)}" data-status="{p["status"]}"><a href="/stories/{k}/">{E(by[k]["title"])}</a><span>{E(p["place"])}'+(' · site only' if p['status']=='gone' else '')+'</span><em data-distance></em></li>' for k,p in rows)
 body=f'''<div class="shell"><div class="pagehead"><h1>The story map</h1><p>{len(rows)} places in Knoxville, East Tennessee and the North Carolina side of the Smokies, each linked to its story. Filled dots are places you can still see. Rings mark sites where the building is gone.</p></div>
<div class="map-controls"><div><label for="mapfind">Find a place</label><input id="mapfind" type="search" autocomplete="off" placeholder="Gay Street, dam, cemetery"></div><div><label for="mapcat">Subject</label><select id="mapcat"><option value="">All subjects</option>{options(sections)}</select></div><div><label for="mapstatusfilter">Condition</label><select id="mapstatusfilter"><option value="">Standing or gone</option><option value="open">Still there</option><option value="gone">Gone</option></select></div><button class="btn alt" type="button" id="nearme" hidden>Sort by distance from me</button></div>
<div id="map" role="region" aria-label="Map of story locations. The same places are listed below."></div><p id="mapstatus" class="small" aria-live="polite">The list below has every place on the map.</p>
<p class="small">A pin is not permission to enter. Positions can be off by a block or more, so check hours and access before you go. Private homes, wild caves and crime scenes are left out on purpose.</p>
<section class="section"><div class="sectionhead"><h2>Every place on the map</h2></div><ul class="place-list" id="placelist">{items}</ul><p id="mapempty" class="notice" hidden>No places match. Clear the search or choose another subject.</p></section></div>'''
 page('/map/','Knoxville history map: landmarks, lost buildings and story locations',f'A map of {len(rows)} historic places in Knoxville, East Tennessee and the North Carolina side of the Smokies, from standing landmarks to buildings that are gone, each linked to a sourced story.',body,extra='<link rel="stylesheet" href="/assets/vendor/leaflet/leaflet.css"><script src="/assets/vendor/leaflet/leaflet.js" defer></script><script src="/assets/story-map.js?v='+ver('story-map.js')+'" defer></script>')
