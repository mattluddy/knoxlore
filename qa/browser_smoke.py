import sys,json
from playwright.sync_api import sync_playwright
pages=["/","/archive/","/gallery/","/stories/kress-building/","/stories/gay-street/","/map/","/timeline/","/then-now/","/decades/","/guides/","/sources/"]
sizes={"mobile":(390,844),"tablet":(820,1180),"desktop":(1440,900)}
res=[]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox"])
    for n,(w,h) in sizes.items():
        ctx=b.new_context(viewport={"width":w,"height":h});pg=ctx.new_page()
        errs=[];pg.on("pageerror",lambda e:errs.append(str(e)))
        for u in pages:
            errs.clear()
            pg.goto("http://localhost:8000"+u,wait_until="load")
            pg.wait_for_timeout(300)
            r=pg.evaluate("""()=>{const d=document.documentElement;
              const imgs=[...document.images].filter(i=>i.src.startsWith(location.origin)&&i.complete&&i.naturalWidth==0).map(i=>i.src);
              const local=[...document.images].filter(i=>i.src.startsWith(location.origin)).length;
              return {overflow:d.scrollWidth>d.clientWidth+1,brokenLocal:imgs,local,h1:document.querySelectorAll('h1').length,footer:!!document.querySelector('footer a[href*=nolmg]')&&!!document.querySelector('footer a[href*=knoxbeat]')}}""")
            res.append((n,u,r,list(errs)))
        ctx.close()
    b.close()
bad=0
for n,u,r,e in res:
    flag=r["overflow"] or r["brokenLocal"] or e or r["h1"]!=1 or not r["footer"]
    bad+=bool(flag)
    if flag: print("ISSUE",n,u,r,e)
print("checked",len(res),"issues",bad)
