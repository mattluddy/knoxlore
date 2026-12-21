"""Static SEO/performance audit of site/. Run after build.py. Prints a JSON summary; exits 1 on hard errors."""
import re,json,sys,pathlib,collections,html
S=pathlib.Path(__file__).resolve().parent.parent/'site'
pages=[p for p in S.rglob('index.html')]
titles=collections.defaultdict(list); descs=collections.defaultdict(list); issues=collections.defaultdict(list)
for p in pages:
    u='/'+str(p.relative_to(S).parent).replace('.','')+('/' if str(p.parent)!=str(S) else '')
    h=p.read_text(errors='ignore')
    t=re.search(r'<title>(.*?)</title>',h,re.S); d=re.search(r'<meta name="description" content="(.*?)"',h,re.S)
    c=re.search(r'<link rel="canonical" href="(.*?)"',h)
    if not t: issues['no_title'].append(u)
    else:
        titles[t.group(1)].append(u)
        if len(html.unescape(t.group(1)))>70: issues['title_over_70'].append(u)
    if not d: issues['no_description'].append(u)
    else:
        descs[d.group(1)].append(u)
        if len(html.unescape(d.group(1)))>170: issues['desc_over_170'].append(u)
        if len(d.group(1))<40: issues['desc_under_40'].append(u)
    if not c: issues['no_canonical'].append(u)
    if len(re.findall(r'<h1[ >]',h))!=1: issues['h1_count_not_1'].append(u)
    if 'property="og:title"' not in h: issues['no_og'].append(u)
    for m in re.finditer(r'<img\b[^>]*>',h):
        tag=m.group(0)
        if 'alt=' not in tag: issues['img_no_alt'].append(u); break
    for m in re.finditer(r'<img\b[^>]*>',h):
        if ' hidden' in m.group(0): continue
        if 'width=' not in m.group(0) or 'height=' not in m.group(0): issues['img_no_dimensions'].append(u); break
    imgs=re.findall(r'<img\b[^>]*>',h)
    if len(imgs)>1 and not any('loading="lazy"' in i for i in imgs[1:]): issues['no_lazy_below_fold'].append(u)
dup_t={k:v for k,v in titles.items() if len(v)>1}; dup_d={k:v for k,v in descs.items() if len(v)>1}
sm=(S/'sitemap.xml'); smurls=set(re.findall(r'<loc>https?://[^/]+(/[^<]*)</loc>',sm.read_text())) if sm.exists() else set()
pg=set('/'+str(p.relative_to(S).parent).replace('.','')+('/' if str(p.parent)!=str(S) else '') for p in pages)
big=sorted(((f.stat().st_size,str(f.relative_to(S))) for f in (S/'assets').rglob('*') if f.suffix in('.webp','.jpg','.png','.jpeg')),reverse=True)[:8]
out={'pages':len(pages),'sitemap_exists':sm.exists(),'sitemap_urls':len(smurls),'pages_missing_from_sitemap':len(pg-smurls) if sm.exists() else None,
 'duplicate_titles':len(dup_t),'duplicate_descriptions':len(dup_d),'dup_title_examples':list(dup_t.items())[:3],'dup_desc_examples':[(k[:60],v[:3]) for k,v in list(dup_d.items())[:3]],
 'issue_counts':{k:len(v) for k,v in issues.items()},'issue_examples':{k:v[:3] for k,v in issues.items()},
 'largest_images_kb':[(round(s/1024),n) for s,n in big]}
print(json.dumps(out,indent=1)); sys.exit(1 if issues.get('no_title') or issues.get('no_description') else 0)
