# This Day almanac, quiz and feeds. Executed by explore.py. Data: editorial/anniversaries.tsv and editorial/quiz.tsv.
MONTHS=['January','February','March','April','May','June','July','August','September','October','November','December']
MLEN=[31,29,31,30,31,30,31,31,30,31,30,31]
_af=ED/'anniversaries.tsv'
if _af.exists():
 almanac=sorted({(r[0],int(r[1]),r[2],r[3]) for r in (l.split('|') for l in _af.read_text().split('\n') if l) if r[3] in by})
else: almanac=[(d,y,t,k) for d,y,t,k,u in anniversaries]
anniversaries=[(d,y,t,k,'') for d,y,t,k in almanac]
assert all(1<=int(d[:2])<=12 and 1<=int(d[3:])<=MLEN[int(d[:2])-1] for d,*_ in almanac)
def _day(d): return MONTHS[int(d[:2])-1]+' '+str(int(d[3:]))
(SITE/'assets'/'almanac.json').write_text(json.dumps([[d,y,t,k] for d,y,t,k in sorted(almanac,key=lambda a:(a[0],-length(by[a[3]])))],ensure_ascii=False,separators=(',',':')))
_days=len({d for d,*_ in almanac})
def _month(i):
 rows=[a for a in almanac if int(a[0][:2])==i+1]
 if not rows: return ''
 return f'<section class="era-group almanac-month" id="{MONTHS[i].lower()}" style="--n:{round(len(rows)*.75)}"><h2>{MONTHS[i]}</h2><ol class="almanac">'+''.join(f'<li id="d{d}-{n}"><time>{int(d[3:])}</time><p><span>{y}</span> {E(t)} <a href="/stories/{k}/">{E(by[k]["title"])}</a></p></li>' for n,(d,y,t,k) in enumerate(rows))+'</ol></section>'
_present=[i for i in range(12) if any(int(a[0][:2])==i+1 for a in almanac)]
page('/today/','This day in Knoxville history',f'What happened on this date in Knoxville and East Tennessee: {len(almanac)} dated events across {_days} days of the year, each linked to its sourced story.',
 f'''<div class="shell"><div class="pagehead"><h1>This day in Knoxville history</h1><p>{len(almanac)} dated events from the archive, covering {_days} days of the year. Every line comes from a sourced story.</p></div>
<section class="today-card" id="today" hidden aria-labelledby="today-title"><div class="today-nav"><button type="button" id="day-prev" aria-label="Previous day">←</button><h2 id="today-title" aria-live="polite"></h2><button type="button" id="day-next" aria-label="Next day">→</button></div><div id="today-list"></div><p class="today-tools"><label for="anniversarydate">Go to a date</label> <input type="date" id="anniversarydate"> <button class="btn alt" type="button" id="day-copy">Copy link to this day</button></p></section>
<p><a href="/knoxville-history.ics" download>Add these dates to your calendar</a> <span class="small">(.ics file for Google, Apple or Outlook)</span></p>
<nav class="jumpbar" aria-label="Months">'''+''.join(f'<a href="#{MONTHS[i].lower()}">{MONTHS[i]}</a>' for i in _present)+'</nav>'+''.join(_month(i) for i in range(12))+'</div>',extra=f'<script src="/assets/almanac.js?v={ver("almanac.js")}" defer></script>')
# Calendar file: yearly all-day events.
def _ics(x): return x.replace('\\','\\\\').replace(';','\\;').replace(',','\\,').replace('\n',' ')
def _fold(x):
 out=[];b=x.encode()
 while len(b)>73:
  n=73
  while b[n]&0xC0==0x80: n-=1
  out.append(b[:n].decode());b=b' '+b[n:]
 return '\r\n'.join(out+[b.decode()])
_ev=['BEGIN:VCALENDAR','VERSION:2.0','PRODID:-//KnoxLore//This Day in Knoxville History//EN','CALSCALE:GREGORIAN','X-WR-CALNAME:This Day in Knoxville History']
for n,(d,y,t,k) in enumerate(almanac):
 _start='2024'+d.replace('-','')
 _ev+=['BEGIN:VEVENT',f'UID:{d}-{y}-{k}@knoxlore.com','DTSTAMP:20261222T000000Z',f'DTSTART;VALUE=DATE:{_start}','RRULE:FREQ=YEARLY',f'SUMMARY:{y}: {_ics(t)}',f'DESCRIPTION:{D}/stories/{k}/',f'URL:{D}/stories/{k}/','TRANSP:TRANSPARENT','END:VEVENT']
(SITE/'knoxville-history.ics').write_bytes(('\r\n'.join(_fold(l) for l in _ev+['END:VCALENDAR'])+'\r\n').encode())
# Quiz
_qf=ED/'quiz.tsv'
if _qf.exists():
 questions=[(r[0],r[1:4],int(r[4]),r[5],r[6]) for r in (l.split('|') for l in _qf.read_text().split('\n') if l) if r[5] in by]
else: questions=[(q,o,a,k,'') for q,o,a,k in quiz]
(SITE/'assets'/'quiz.json').write_text(json.dumps([[q,o,a,k,by[k]['title'],x] for q,o,a,k,x in questions],ensure_ascii=False,separators=(',',':')))
page('/quiz/','Knoxville history quiz',f'Ten questions at a time from a bank of {len(questions)} on Knoxville and East Tennessee history. Every answer links to a sourced story.',
 f'''<div class="shell"><div class="pagehead"><h1>Knoxville history quiz</h1><p>Ten questions a round, drawn from {len(questions)}. Every answer links to the story behind it.</p></div><div id="quiz" class="quiz" hidden></div><section class="section" id="quiz-static"><h2>Questions and answers</h2><ol class="quiz-static">'''+''.join(f'<li><details><summary>{E(q)}</summary><p><strong>{E(o[a])}.</strong> {E(x)} <a href="/stories/{k}/">{E(by[k]["title"])}</a></p></details></li>' for q,o,a,k,x in questions)+f'</ol></section></div>',extra=f'<script src="/assets/almanac.js?v={ver("almanac.js")}" defer></script>')
