regions=[
 ('The Smokies and Townsend','A landscape shaped by logging, agriculture, leisure and conservation.',['elkmont','daisy-town','little-river-railroad','cades-cove','walker-sisters','george-masa','horace-kephart','sevier-county-origins']),
 ('Anderson County','Wartime development, displaced communities and the fight for equal education.',['clinton-twelve','oak-ridge','wheat','scarboro','norris','elza','robertsville','norris-dam','norris-freeway','norris-dam-park','burrville-clinton']),
 ('Blount County','Regional education, aviation and the mountain gateway.',['maryville-college','mcghee-tyson','alcoa-industry','charles-cansler']),
 ('Loudon and Monroe counties','The Little Tennessee River, Cherokee communities, trade and changing waterscapes.',['morganton','blairs-ferry','overhill-towns','fort-loudoun']),
 ('The Cumberland Plateau and Campbell County','Victorian communities, public recreation and regional legends.',['rugby','cove-lake-park','cumberland-creature']),
 ('Upper East Tennessee','Early government and the Watauga River landscape.',['watauga-association','carter-mansion','john-sevier']),
 ('Knoxville beyond downtown','The city’s neighborhoods, parks and former airfield.',['island-home','ijams','howell-nurseries','bearden-airfield','fountain-city','sequoyah-hills','marble-springs','neubert-springs','lakeshore-hospital-history'])
]
body='<div class="shell"><div class="pagehead"><h1>Beyond Knoxville</h1><p>Discover the connected histories of East Tennessee — from the Smokies to the historic towns of the Little Tennessee River.</p></div>'+''.join('<section class="section"><div class="sectionhead"><div><h2>'+E(title)+'</h2><p>'+E(desc)+'</p></div></div>'+grid([by[k] for k in keys],featured=True)+'</section>' for title,desc,keys in regions)+'</div>'
page('/east-tennessee/','East Tennessee history beyond Knoxville','Explore sourced regional history from the Smokies, Anderson County, Blount County and the Little Tennessee River.',body)
