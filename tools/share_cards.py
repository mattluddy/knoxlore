"""Make a 1200x630 share card for each story that has no photograph of its own.
Run after build.py when titles change: python3 tools/share_cards.py
Only new or changed titles are drawn. Needs Node with Playwright, and Pillow."""
import json,hashlib,pathlib,subprocess,sys,base64,io
from PIL import Image
R=pathlib.Path(__file__).resolve().parent.parent; OUT=R/'site/assets/cards'; OUT.mkdir(exist_ok=True)
VERSION='1'
own={k for f in ('images.json','local-images.json') for k in json.load(open(R/'editorial'/f))}
rows=[l.split('|') for l in (R/'editorial/topics.tsv').read_text().split('\n')[1:] if l.count('|')>=6]
want={r[0]:dict(k=r[0],section=r[1],year=r[3],title=r[4]) for r in rows if r[0] not in own}
man=R/'editorial/share-cards.json'; old=json.loads(man.read_text()) if man.exists() else {}
sig=lambda t:hashlib.sha1('|'.join([VERSION,t['section'],t['year'],t['title']]).encode()).hexdigest()[:10]
todo=[t for k,t in want.items() if old.get(k)!=sig(t) or not (OUT/(k+'.png')).exists()]
for f in OUT.glob('*.png'):
 if f.stem not in want: f.unlink()
if todo:
 js='''const {chromium}=require('playwright');let s='';process.stdin.on('data',d=>s+=d).on('end',async()=>{const {html,todo}=JSON.parse(s);
const b=await chromium.launch(),p=await b.newPage({viewport:{width:1200,height:630}});await p.setContent(html);await p.evaluate(()=>document.fonts.ready);
for(const t of todo){await p.evaluate(t=>{const q=x=>document.querySelector(x);q('.k').textContent=t.section+(t.year?'  \\u00b7  '+t.year:'');const h=q('h1');h.textContent=t.title;let z=104;h.style.fontSize=z+'px';while(z>54&&(h.offsetHeight>350||h.scrollWidth>h.clientWidth)){z-=4;h.style.fontSize=z+'px'}},t);
process.stdout.write(t.k+' '+(await p.screenshot()).toString('base64')+'\\n')}await b.close()})'''
 font=base64.b64encode((R/'site/assets/fonts/caslon-display.woff2').read_bytes()).decode()
 html='<style>@font-face{font-family:C;src:url(data:font/woff2;base64,'+font+')}*{margin:0;box-sizing:border-box}body{width:1200px;height:630px;background:#13261f;color:#f7f3ea;padding:64px 72px;display:flex;flex-direction:column;font-family:C}.k{font:700 23px/1.2 Inter,Arial,sans-serif;letter-spacing:.09em;text-transform:uppercase;color:#d3a562;border-top:3px solid #d3a562;padding-top:22px;white-space:pre}h1{font-weight:400;line-height:1.03;letter-spacing:-.012em;margin:30px 0 auto;text-wrap:balance}.b{font-size:46px;line-height:1}.b i{font-style:normal;color:#d3a562}</style><p class=k></p><h1>x</h1><p class=b>Knox<i>Lore</i></p>'
 r=subprocess.run(['node','-e',js],input=json.dumps(dict(html=html,todo=todo)),capture_output=True,text=True)
 if r.returncode: sys.exit(r.stderr)
 for line in r.stdout.strip().split('\n'):
  k,d=line.split(' ',1); Image.open(io.BytesIO(base64.b64decode(d))).convert('RGB').quantize(16,dither=Image.Dither.NONE).save(OUT/(k+'.png'),optimize=True)
man.write_text(json.dumps({k:sig(t) for k,t in sorted(want.items())},indent=0))
print('share cards:',len(want),'drawn:',len(todo),'total KB:',sum(f.stat().st_size for f in OUT.glob('*.png'))//1024)
