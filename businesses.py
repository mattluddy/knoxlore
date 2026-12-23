# Knoxville businesses, past and present: a hub over the business stories. Executed by build.py after facts.py.
# A row in _names needs a story that supports it. Slugs missing from the archive are a build error, not a silent gap.
_names=[ # slug, name, where it began, what became of it
 ('mountain-dew','Mountain Dew','Knoxville'),('dempster','Dempster Dumpster','Knoxville'),('pilot-company','Pilot','Gate City, Virginia; based in Knoxville'),
 ('regal-cinemas','Regal Cinemas','Knoxville'),('ruby-tuesday','Ruby Tuesday','Knoxville'),('clayton-homes','Clayton Homes','Knoxville'),
 ('hgtv-knoxville','HGTV','Knoxville'),('proffitts',"Proffitt's",'Maryville'),('goodys-family-clothing',"Goody's Family Clothing",'Athens; later based in Knoxville'),
 ('bush-brothers-beans','Bush’s Beans','Chestnut Hill, Jefferson County'),('mayfield-dairy','Mayfield','Athens'),('white-lily-factory','White Lily flour','Knoxville')]
_biz=[
 ('names','Companies the whole country knows','Big names that started in or around Knoxville, or were run from here.',['pilot-company','clayton-homes','regal-cinemas','ruby-tuesday','hgtv-knoxville','mountain-dew','dempster','bush-brothers-beans','mayfield-dairy','alcoa-industry']),
 ('food','Restaurants, diners and drive-ins','Lunch counters, burger stands and the places people still argue about.',['steamed-hoagies','littons-fountain-city','buddys-barbq','blue-circle-hamburgers','regas-restaurant','sw-cafeteria','longs-drugstore','pizza-palace','louis-drive-in','rankin-restaurant','chandlers-deli','kay-ice-cream','petro-worlds-fair','bicentennial-park','barleys']),
 ('made','Food and drink made here','Bakeries, dairies, coffee roasters, breweries and a flour mill.',['swans-bakery','lays-packing','kerns','jfg-coffee','white-lily-factory','charlies-pie-shop','candy-factory','weigels','ut-creamery','first-breweries','stokely-van-camp']),
 ('stores','Department stores, groceries and malls','Where Knoxville shopped, from Gay Street to the edge of town.',['mayo-seed-company','airplane-filling-station','knoxville-department-stores','miller-department-store','richs-store-of-tomorrow','kress-building','proffitts','goodys-family-clothing','sterchi-furniture','cas-walker','market','emory-place','west-town-mall','east-towne-mall','howell-nurseries','walnut-loo-laundry-greenlees','daugherty-furniture-building']),
 ('mills','Mills, factories and wholesalers','The plants that gave the city its jobs, its smoke and some of its neighborhoods.',['house-hasson-hardware','mcclung-company','standard-knitting-mill','fulton-sylphon','brookside-mills','textiles','iron-foundry','hiram-chamberlain','paper-box','lenoir-car-works','lenoir-cotton-mill','englewood-mills','harriman-hosiery-strike','vestal','eastman-aniline-explosion']),
 ('marble-trade','The marble trade','Quarries, finishing shops and carvers.',['marble','candoro-marble-building','albert-milani-eagles','tennessee-marble-national-gallery-grand-central','caves','hawkins-county-marble']),
 ('banks','Banks','Including the crash everyone remembers.',['butcher-bank-collapse','mechanics-bank-knoxville','knoxville-national-banks-1864-1913']),
 ('hotels','Hotels','Most are gone. A few of the buildings have found other work.',['kingston-pike-motor-courts','andrew-johnson','farragut-hotel','lamar-house','vendome','imperial-hotel','colonial-hotel','watauga-hotel','whittle-springs','chapman-highway-holiday-inn']),
 ('shows','Radio, records and nightlife','Stations, clubs and shops that sold music or made it.',['wnox','wdvx','dugout-doug','ella-gurus','hobos-on-the-strip','annies-lucilles','pilot-light','tennessee-theatre','queen-theatre']),
]
_missing=[k for _,_,_,ks in _biz for k in ks if k not in by]+[n[0] for n in _names if n[0] not in by]
assert not _missing,('businesses.py: no such story',_missing)
_total=len({k for _,_,_,ks in _biz for k in ks})
_jump='<nav class="biz-jump" aria-label="Kinds of business">'+''.join(f'<a href="#{i}">{E(h)}</a>' for i,h,_,_ in _biz)+'</nav>'
_tbl=table('National names with roots here',['Name','Began','Where'],[[story(k,n),E(by[k]['year']),E(w)] for k,n,w in sorted(_names,key=lambda r:by[r[0]]['year'])])
_secs=''.join(f'<section class="section" id="{i}"><h2>{E(h)}</h2><p class="section-note">{E(d)}</p><ul class="ways">'+''.join(f'<li><a href="/stories/{k}/"><strong>{E(by[k]["title"])}</strong><span>{E(by[k]["summary"])}</span></a></li>' for k in ks)+'</ul></section>' for i,h,d,ks in _biz)
_seen=list(dict.fromkeys(k for _,_,_,ks in _biz for k in ks))
page('/businesses/','Knoxville businesses, past and present',f'Histories of {_total} Knoxville-area businesses: Pilot, Regal, Ruby Tuesday, JFG, Kern’s, Miller’s, Standard Knitting Mill, lost restaurants, hotels, mills and more.',
 '<div class="shell facts"><div class="pagehead"><div class="crumb"><a href="/">Home</a> / Businesses</div><h1>Knoxville businesses, past and present</h1><p>A truck-stop empire, a Latin teacher’s hamburgers, a store that threw chickens. These are the stories of the companies people here worked for, shopped at and miss.</p>'+_jump+'</div>'+_secs+
 '<section class="section">'+_tbl+'<p class="small">The year is the one used in each story, usually the founding of the company or the start of the product.</p></section>'
 '<section class="section"><h2>What’s missing?</h2><p>Plenty. If you worked for a Knoxville company, kept its old photographs, or know who to ask, <a href="/submit/">tell us about it</a>. Listings are history, not advertising, and nobody pays to be here.</p></section></div>',
 schema={'@context':'https://schema.org','@graph':[{'@type':'CollectionPage','name':'Knoxville businesses, past and present','url':D+'/businesses/','inLanguage':'en-US','mainEntity':{'@type':'ItemList','numberOfItems':len(_seen),'itemListElement':[{'@type':'ListItem','position':i+1,'url':D+f'/stories/{k}/','name':by[k]['title']} for i,k in enumerate(_seen)]}},{'@type':'BreadcrumbList','itemListElement':[{'@type':'ListItem','position':1,'name':'Home','item':D+'/'},{'@type':'ListItem','position':2,'name':'Businesses','item':D+'/businesses/'}]}]},
 meta_title='Knoxville Businesses: Histories, Then and Now')
