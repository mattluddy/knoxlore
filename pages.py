# Reference pages written by hand in editorial/pages/: the short history and the questions page. Executed by build.py.
def _page_links(p,path):
 out=[];i=0
 for m in re.finditer(r'\[\[([a-z0-9-]+)\|([^\]]+)\]\]',p):
  assert m[1] in by,f'{path}: unknown story {m[1]}'
  out+=[E(p[i:m.start()]),f'<a href="/stories/{m[1]}/">{E(m[2])}</a>'];i=m.end()
 return ''.join(out)+E(p[i:])
def _plain(p): return re.sub(r'\[\[[^|]+\|([^\]]+)\]\]',r'\1',p)
def _crumbs(name,path): return {'@type':'BreadcrumbList','itemListElement':[{'@type':'ListItem','position':1,'name':'Home','item':D+'/'},{'@type':'ListItem','position':2,'name':name,'item':D+path}]}
def _slug(h): return re.sub(r'[^a-z0-9]+','-',h.lower()).strip('-')
def short_history():
 text=(ED/'pages'/'short-history.txt').read_text().strip(); parts=[x.strip() for x in text.split('\n\n')]
 heads=[x[3:] for x in parts if x.startswith('## ')]; words=len(_plain(text).split())
 body=''.join(f'<h2 id="{_slug(x[3:])}">{E(x[3:])}</h2>' if x.startswith('## ') else f'<p>{_page_links(x,"short-history")}</p>' for x in parts)
 toc='<details class="toc" open><summary>On this page</summary><ol>'+''.join(f'<li><a href="#{_slug(h)}">{E(h)}</a></li>' for h in heads)+'</ol></details>'
 title='A short history of Knoxville'; desc='Knoxville from James White’s 1786 log house to the 1982 World’s Fair and after, in one sitting, with a link to the full story at every turn.'
 page('/short-history/',title,desc,f'''<div class="shell"><article class="article story"><div class="article-layout"><div class="article-head"><h1>{title}</h1><p class="intro">Two and a half centuries in about {round(words/200)} minutes. Every link opens a longer story with its sources.</p></div><div class="article-main"><div class="bodycopy">{body}</div><p class="small">This page condenses stories already in the archive. The sources are listed on each one. <a href="/questions/">Common questions about Knoxville</a> · <a href="/timeline/">Full timeline</a> · <a href="/submit/?type=Correction">Send a correction</a></p></div><aside class="article-side">{toc}</aside></div></article></div>''',schema={'@context':'https://schema.org','@graph':[{'@type':'Article','headline':title,'description':desc,'mainEntityOfPage':D+'/short-history/','author':{'@type':'Organization','@id':D+'/#org','name':'KnoxLore','url':D+'/about/'},'publisher':dict(ORG),'datePublished':'2026-12-22','dateModified':dates.get('page:short-history',{}).get('updated','2026-12-22'),'inLanguage':'en-US','isAccessibleForFree':True,'wordCount':words},_crumbs(title,'/short-history/')]})
def questions():
 out='';faq=[];n=0;heads=[]
 for block in (ED/'pages'/'questions.txt').read_text().strip().split('\n\n'):
  if block.startswith('## '):
   h=block[3:]; heads.append(h); out+=('</section>' if n else '')+f'<section class="section qa" id="{_slug(h)}"><h2>{E(h)}</h2>'; n+=1; continue
  q,a=block.split('\n',1); q=q[2:].strip(); i=a.index('[[') ; ans,links=a[:i].strip(),a[i:].strip()
  out+=f'<h3 id="{_slug(q)}">{E(q)}</h3><p>{E(ans)}</p><p class="qa-more">{_page_links(links,"questions")}</p>'
  faq.append({'@type':'Question','name':q,'acceptedAnswer':{'@type':'Answer','text':ans}})
 jump='<nav class="jumpbar" aria-label="On this page">'+''.join(f'<a href="#{_slug(h)}">{E(h)}</a>' for h in heads)+'</nav>'
 page('/questions/','Knoxville history: common questions answered','Why it is called Knoxville, what lies under Gay Street, whether Hank Williams died here, and other common questions, answered briefly from sourced stories.',f'<div class="shell"><div class="pagehead"><h1>Common questions about Knoxville</h1><p>{len(faq)} short answers, each linked to the story and sources behind it.</p></div>{jump}{out}</section><p class="small">Have one we missed? <a href="/submit/?type=Research%20request">Ask it here.</a></p></div>',schema={'@context':'https://schema.org','@graph':[{'@type':'FAQPage','mainEntity':faq},_crumbs('Common questions','/questions/')]})
short_history();questions()
