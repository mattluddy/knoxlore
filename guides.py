"""Curated editorial connections with complete topic coverage."""
reading_guides=[]
for title,slug,desc,keys in csv.reader((ED/'reading-guides.tsv').open(),delimiter='|'):
 reading_guides.append((title,slug,desc,keys.split()))
guide_for={k:(title,slug,desc,keys) for title,slug,desc,keys in reading_guides for k in keys}
assert set(guide_for)==set(by)
assert sum(len(g[3]) for g in reading_guides)==len(T)
def guide_url(slug): return '/guides/'+slug+'/'
def editorial_connections(k,rel):
 title,slug,desc,keys=guide_for[k]
 # Use nearby entries in the editorial reading sequence, then other guides
 # identified by the original story-specific grouping if necessary.
 i=keys.index(k)
 nearby=keys[max(0,i-2):i]+keys[i+1:i+3]
 combined=list(dict.fromkeys(nearby+[r['slug'] for r in rel]+[x for x in keys if x!=k]))
 picks=[by[x] for x in combined[:4]]
 return '<section class="story-context" aria-labelledby="context-title"><div class="sectionhead"><div><p class="eyebrow">The bigger picture</p><h2 id="context-title">'+E(title)+'</h2></div><a href="'+guide_url(slug)+'">Full reading guide ↗</a></div><p>'+E(desc)+'</p><div class="context-links">'+''.join(f'<article><h3><a href="/stories/{r["slug"]}/">{E(r["title"])}</a></h3><p>{E(r["summary"])}</p>{badge(r)}</article>' for r in picks)+'</div></section>'
def guide_list(gs):
 return '<div class="guide-grid">'+''.join(f'<article class="guide-tile"><h3><a href="{guide_url(slug)}">{E(title)}</a></h3><p>{E(desc)}</p><a class="guide-open" href="{guide_url(slug)}">Read {len(keys)} connected stories →</a></article>' for title,slug,desc,keys in gs)+'</div>'
def render_guides():
 body='<div class="shell"><div class="pagehead"><h1>Historical reading guides</h1><p>Follow connected stories through Knoxville and East Tennessee. These editorial guides bring together all '+str(len(T))+' entries by subject, crossing the archive’s categories and decades.</p></div>'+guide_list(reading_guides)+'</div>'
 page('/guides/','Knoxville historical reading guides','Curated reading guides connecting every story in the Knoxville and East Tennessee archive.',body)
 for title,slug,desc,keys in reading_guides:
  ts=[by[k] for k in keys]
  others=[g for g in reading_guides if g[1]!=slug and any(by[k]['section'] in {t['section'] for t in ts} for k in g[3])][:3]
  rich='<div class="shell"><div class="crumb"><a href="/guides/">Reading guides</a> / '+E(title)+'</div><div class="pagehead"><p class="eyebrow">Historical reading guide · '+str(len(ts))+' stories</p><h1>'+E(title)+'</h1><p>'+E(desc)+'</p></div><section class="section"><h2>Follow the story</h2><div class="guide-sequence">'+''.join(f'<article class="guide-entry"><div class="guide-entry-main"><p class="eyebrow">{E(t["section"])}'+(f' · {E(t["year"])}' if t['year'] else '')+f'</p><h3><a href="/stories/{t["slug"]}/">{E(t["title"])}</a></h3><p>{E(t["summary"])}</p>{badge(t)} <a class="guide-open" href="/stories/{t["slug"]}/">Read the article →</a></div>'+photo(t['slug'],href='/stories/'+t['slug']+'/')+'</article>' for t in ts)+'</div></section><section class="section"><h2>Related reading guides</h2>'+guide_list(others)+'</section></div>'
  page(guide_url(slug),title+' — historical reading guide',desc,rich)
category_context={
 'History':('From Indigenous homelands and territorial government to industry, civil rights and the World’s Fair, Knoxville’s history is shaped by connections with the wider region. Founding dates identify political milestones, not the beginning of human history here.',['founding-statehood','difficult-history','industry','fairs']),
 'Mysteries':('Some mysteries are questions about a missing building or an old record; others involve unresolved deaths or missing people. Use the evidence labels and official source links to distinguish archival uncertainty from current investigative information.',['case-records','hidden-city','folklore']),
 'Haunted Knox':('The architecture, people and actual history of a place often explain how a haunting story emerged. Read the historical evidence separately from claims of supernatural activity. A place associated with a legend may still be private property.',['folklore','hidden-city']),
 'Lost Knoxville':('Knoxville’s past survives in old maps, photographs, business records and recollections. Compare dated views of the streets with the accounts of demolished buildings, changing venues and infrastructure. A proposed demolition is not proof a structure has disappeared.',['downtown-buildings','hidden-city','nostalgia','live-music']),
 'Legends & Folklore':('Appalachian oral traditions are part of a living culture. Stories about creatures, curses and unexplained events can change across communities and generations; their cultural importance does not require literal confirmation.',['folklore','hidden-city','city-events']),
 'People':('Artists, educators, entrepreneurs, political figures and activists offer different ways to understand the community. Read biographies alongside the institutions and places that shaped their lives, and distinguish personal recollections from verifiable records.',['creative-knoxville','difficult-history','recorded-music','sports']),
 'Places':('The city’s buildings, neighborhoods, parks and streets carry traces of successive generations. A historic designation does not automatically guarantee access; the history can often be understood through public records and photographs.',['neighborhood-design','public-landscapes','historic-architecture','civic-institutions'])
}
def category_intro(cat):
 desc,keys=category_context[cat]
 return '<p>'+E(desc)+'</p><div class="topic-guide-links">'+''.join(f'<a href="{guide_url(g[1])}">{E(g[0])} →</a>' for g in reading_guides if g[1] in keys)+'</div>'
