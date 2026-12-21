# Decade pages use a story's documented anchor date, not a claim the whole history
# occurred in that decade. Undated or uncertain anchors stay out of these pages.
decade_titles={
1900:('The turn of the century','A growing industrial city, new public institutions and busy downtown streets.'),
1910:('A city taking shape','Expositions, education, industrial work and the growth of neighborhoods.'),
1920:('Between the wars','Radio, theaters, campus landmarks and the construction of a modern commercial city.'),
1930:('The Depression and the New Deal','Public works, new landscapes, music and everyday life amid economic upheaval.'),
1940:('The wartime decade','Oak Ridge, TVA, wartime industry and the rebuilding of regional communities.'),
1950:('Midcentury Knoxville','Early television, roadside businesses, basketball and neighborhood life.'),
1960:('A decade of change','Civil rights, urban renewal, new roads and changing recreation and retail.'),
1970:('Changing streets and suburbs','Malls, the legacy of urban redevelopment and cultural institutions.'),
1980:("The World's Fair generation",'The 1982 fair, the changing Old City and an evolving downtown.'),
1990:('The Knoxville many remember','Malls, local media, a major snowstorm and independent music.'),
2000:('A new downtown era','Old buildings find new purposes while music and neighborhood life evolve.'),
2010:('Rediscovering the city','New parks and civic spaces, preservation and the loss of familiar businesses.'),
2020:('History still unfolding','Recent changes, preservation projects and ongoing local history.'),
}
decade_context={
1900:("Commercial and industrial life expanded around downtown as the city recovered from the great fires of the late nineteenth century. New institutions and residential development spread across the city, while public transportation made new connections possible. Read the city's neighborhoods alongside the businesses that employed their residents.", ['industry','neighborhood-design']),
1910:("Chilhowee Park became a setting for ambitious expositions, and the city saw important changes in public life during the decade of the First World War. The expanding archive also records women's access to the ballot and the racial violence of 1919. Those experiences are essential to understanding the period beyond its architecture.", ['fairs','difficult-history']),
1920:("The decade's theaters, hotels and new commercial spaces formed a cityscape in which recorded music and live entertainment found an audience. The university's expansion and changes in transportation helped connect the surrounding region to the downtown business district.", ['downtown-buildings','recorded-music']),
1930:("Economic hardship and the New Deal reshaped the valley. TVA projects brought planned settlements, electricity and new uses of land, while institutions such as libraries continued to develop. The period also left a remarkable cultural record through musicians, recordings and local artists.", ['tva-rivers','creative-knoxville']),
1940:("Wartime Oak Ridge was a newly constructed city with its own housing, shopping and industrial geography. Its history is inseparable from displaced communities and the people who came to work there. Other TVA projects linked the region to wartime power demands.", ['secret-city','tva-rivers']),
1950:("Radio and television, roadside restaurants and new recreational attractions created a distinctive midcentury landscape. The period also saw the development of new institutions and the ongoing struggle over the segregation of public life. Compare nostalgia with the documentary record.", ['recorded-music','nostalgia','difficult-history']),
1960:("The civil-rights movement challenged many of Knoxville's entrenched barriers. Downtown redevelopment altered the built environment, and the city continued expanding beyond its older limits. Local music and the development of recreational spaces provide other perspectives on the decade.", ['difficult-history','public-landscapes']),
1970:("Suburban shopping centers changed the geography of Knoxville retail, while downtown businesses underwent a period of transition. Cultural institutions and public venues continued to develop. The decade is best understood as an overlapping set of changes, not the disappearance of downtown in a single year.", ['nostalgia','sports']),
1980:("The 1982 World's Fair brought international attention to Knoxville and created landmarks that became part of the city's identity. The reuse of older buildings also helped reshape the Old City. The stories here connect a large public event to the ordinary places that residents remember.", ['fairs','live-music']),
1990:("Knoxville's contemporary music, broadcast and shopping histories intersect here. The Blizzard of 1993 remains a notable local event, while older buildings and venues continued to acquire new functions. These stories bring living memory into contact with dated sources.", ['city-events','live-music']),
2000:("Downtown reinvestment overlapped with the end of several longstanding industrial uses. The city's outdoor recreation landscape and the arts continued to grow. A photograph of a building from this period may document the transition between its original purpose and its contemporary use.", ['industry','live-music']),
2010:("New parks and public waterfront spaces gave residents ways to engage with formerly industrial or institutional landscapes. The decade also saw continued shifts in the city's commercial and entertainment traditions. Examine preserved buildings alongside the places that were lost.", ['public-landscapes','downtown-buildings']),
2020:("Recent history requires special attention to dates: businesses and buildings can change after a story is published. The archive preserves dated reporting and institutional records rather than treating a historical article as a guarantee of present conditions. Additions and corrections remain part of the ongoing project.", ['nostalgia','live-music'])
}
# Correct apostrophe in Python string; all items grouped by first four digits.
def anchor(t):
 m=re.match(r'^(\d{4})',t['year'] or '')
 return int(m.group(1)) if m else None
decade_items={d:sorted([t for t in T if anchor(t) is not None and d<=anchor(t)<d+10],key=lambda t:(anchor(t),t['title'])) for d in decade_titles}
decade_art={1900:'gay-street',1910:'v10-photo-002',1920:'kress-building',1930:'v10-photo-011',1940:'oak-ridge-housing',1950:'v10-photo-151',1960:'market-square-mall',1970:'v10-photo-019',1980:'worlds-fair',1990:'east-towne-mall',2000:'v10-photo-123',2010:'suttree-landing',2020:'v10-photo-124'}
def decade_visual(d):
 key=decade_art.get(d)
 if not image_data(key): 
  key=next((t['slug'] for t in decade_items[d] if image_data(t['slug'])),None)
 return key
def decade_link(d):
 return f'/decades/{d}s/'
tiles=[]
for d,(name,desc) in decade_titles.items():
 ts=decade_items[d]; key=decade_visual(d)
 if not ts:continue
 visual=photo(key,href=decade_link(d)) if key else ''
 tiles.append(f'<article class="decade-tile">{visual}<div class="decade-tile-copy"><span class="decade-year">{d}s</span><h2><a href="{decade_link(d)}">{E(name)}</a></h2><p>{E(desc)}</p><a class="decade-open" href="{decade_link(d)}">Explore {len(ts)} stories →</a></div></article>')
body='<div class="shell"><div class="decade-banner"><p class="eyebrow">Knoxville through time</p><h1>Find the Knoxville<br><em>you remember.</em></h1><p>Browse the archive by decade — from historic photographs and city landmarks to diners, malls, music venues and neighborhood memories.</p><a class="btn" href="/timeline/">See the full timeline ↗</a></div><div class="section"><p class="small">Stories appear in the decade of their catalogued anchor date, which may be an opening, construction, closure or other documented event. Photographs may show the same place in a later period; check each caption.</p><div class="decade-grid">'+''.join(tiles)+'</div></div><section class="section"><div class="sectionhead"><h2>Before 1900</h2><a href="/timeline/">All historical dates ↗</a></div>'+grid([by[k] for k in ['james-white','map1871','great-fire']],featured=True)+'</section></div>'
page('/decades/','Knoxville by decade','Explore Knoxville and East Tennessee history by decade, from the 1900s through recent years.',body)
active=[d for d in decade_titles if decade_items[d]]
for d in active:
 name,desc=decade_titles[d]; ts=decade_items[d]; pos=active.index(d)
 switch='<div class="decade-switch"><a href="/decades/">← All decades</a>'+''.join(f'<a href="{decade_link(n)}"'+(' aria-current="page"' if n==d else '')+f'>{n}s</a>' for n in active)+'</div>'
 key=decade_visual(d); illustration=photo(key) if key else ''
 previous=f'<a href="{decade_link(active[pos-1])}">← {active[pos-1]}s</a>' if pos else ''
 following=f'<a href="{decade_link(active[pos+1])}">{active[pos+1]}s →</a>' if pos+1<len(active) else ''
 content='<div class="shell">'+switch+f'<div class="decade-intro"><div><p class="eyebrow">{d}s · {len(ts)} entries</p><h1>{E(name)}</h1><p>{E(desc)}</p><p class="small">Anchor dates indicate a documented moment, not necessarily the complete lifespan of a place or institution.</p></div>{illustration}</div><section class="section era-context"><h2>Understanding the {d}s</h2><p>{E(decade_context[d][0])}</p>{guide_list([g for g in reading_guides if g[1] in decade_context[d][1]])}</section><section class="section"><div class="sectionhead"><h2>Stories from the {d}s</h2></div>{grid(ts,featured=True)}</section><div class="decade-next">{previous}{following}</div></div>'
 page(decade_link(d),f'Knoxville in the {d}s: {name}',desc,content)
