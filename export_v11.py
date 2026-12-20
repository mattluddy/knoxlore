"""Export the KnoxLore release tables from the current generator and catalog."""
import csv,datetime,pathlib,runpy,json
ROOT=pathlib.Path(__file__).resolve().parent
ED=ROOT/'editorial'
g=runpy.run_path(str(ROOT/'build.py'))
T=g['T'];by=g['by'];length=g['length'];image_data=g['image_data'];photo_related=g['photo_related'];photo_group=g['photo_group']
photos=g['all_photos']
def save(name,header,rows):
 with (ED/name).open('w',newline='',encoding='utf-8') as f:
  w=csv.writer(f);w.writerow(header);w.writerows(rows)
guides=g['guide_for']
revisions=dict(csv.reader((ED/'v11-revisions.tsv').open(),delimiter='|'))
def status(t):
 return revisions.get(t['slug'],'Not classified')
save('KnoxLore-v11-Master-Topics.csv',['slug','section','confidence','anchor year','title','summary','sources','article words','depth','credited visual records','v11 revision','reading guide','story URL'],
 ((t['slug'],t['section'],t['confidence'],t['year'],t['title'],t['summary'],t['sources'],length(t),'deep dive' if length(t)>=500 else 'article' if length(t) else 'research note',sum(photo_related(k)==t['slug'] for k in photos),status(t),guides[t['slug']][0],'https://knoxlore.com/stories/'+t['slug']+'/') for t in T))
save('KnoxLore-v11-Photo-Credits.csv',['key','caption','credit_and_license','source_record','image_url','related_slug','collection'],
 ((k,image_data(k)[1],image_data(k)[2],image_data(k)[3],image_data(k)[0],photo_related(k),photo_group(k)) for k in photos))
video=[]
for version in [6,7,8,10]:
 for row in csv.reader((ED/f'v{version}-video-hooks.tsv').open(),delimiter='|'):
  if row:video.append([*row,version])
save('KnoxLore-v11-Video-Queue.csv',['slug','title','suggested hook','visual plan','audience question','story URL','research sources','confidence','release','status'],
 ((slug,by[slug]['title'],hook,visual,question,'https://knoxlore.com/stories/'+slug+'/',by[slug]['sources'],by[slug]['confidence'],version,'Draft — independently verify narration, image/music rights, source dates and location access') for slug,hook,visual,question,version in video))
# Rotate across editorial subjects rather than exhausting a single group.
series=[
 ('Knoxville nostalgia',['longs-drugstore','kay-ice-cream','east-towne-mall','miller-department-store','weigels','whittle-springs','louis-drive-in','giffin-pool','barleys','regas-restaurant','chandlers-deli','dugout-doug','west-town-mall']),
 ('Archive discoveries',['oak-ridge-housing','oak-ridge-ed-westcott','dandridge','kress-building','old-city-hall','belcaro','north-hills','ayres-hall','perkins-hall','church-street-methodist','st-johns-lutheran','custom-house','coal-creek-museum']),
 ('Music, places & regional stories',['gordons-town-house','wdvx','pat-summitt','little-river-railroad','ella-gurus','annies-lucilles','morristown','townsend','knoxville-giants','little-greenbrier-school','clinton-twelve','big-ears','suttree-landing'])]
hooks={r[0]:r for r in video}
start=datetime.date(2026,12,21);schedule=[]
for week in range(13):
 for day,(name,keys) in zip((0,2,4),series):
  slug=keys[week];r=hooks[slug];date=start+datetime.timedelta(days=week*7+day)
  schedule.append((date.isoformat(),name,'Short/reel + site article',by[slug]['title'],r[1],r[2],'https://knoxlore.com/stories/'+slug+'/',by[slug]['confidence'],'Verify final claims, footage rights, access, captions and on-screen sources'))
save('KnoxLore-v11-Expansion-Calendar.csv',['date','series','channel','assignment','hook','visual plan','story URL','evidence','editorial gate'],schedule)
print('Exports:',len(T),'topics;',len(photos),'visual records;',len(video),'video concepts;',len(schedule),'planned assignments')
