(()=>{
'use strict';
const $=s=>document.querySelector(s), $$=s=>Array.from(document.querySelectorAll(s));
const read=(k,f)=>{try{const v=JSON.parse(localStorage.getItem(k));return Array.isArray(v)?v:f}catch{return f}};
const write=(k,v)=>{try{localStorage.setItem(k,JSON.stringify(v));return true}catch{return false}};
let saved=new Set(read('knoxlore-saved',[])), completed=new Set(read('knoxlore-read',[]));
const q=$('#query'),c=$('#confidence'),s=$('#category'),sort=$('#sort'),era=$('#era'),depth=$('#depth'),full=$('#fulltext'),unread=$('#unread-only'),photo=$('#has-photo'),cards=$$('[data-story]'),count=$('#count'), original=cards.slice();
let index=null, loading=null;
const PAGE=48; let limit=Math.max(PAGE,(history.state&&history.state.knoxLimit)||PAGE), more=null;
if(cards.length>PAGE){more=document.createElement('div');more.className='show-more';more.innerHTML='<p></p><button type="button" class="btn">Show more stories</button>';cards[0].parentElement.after(more);more.querySelector('button').addEventListener('click',()=>{const from=limit;limit+=PAGE;history.replaceState({...history.state,knoxLimit:limit},'');filter();const next=$$('[data-story]').filter(x=>!x.hidden)[from];next?.querySelector('h3 a')?.focus({preventScroll:true})})}
function paginate(total){if(!more)return;let i=0;for(const card of $$('[data-story]'))card.classList.toggle('paged-out',!card.hidden&&++i>limit);more.hidden=total<=limit;more.querySelector('p').textContent='Showing '+Math.min(limit,total)+' of '+total}
const normalize=x=>String(x).toLowerCase().normalize('NFKD').replace(/[\u0300-\u036f]/g,'').replace(/[’']/g,'');
function year(card){const m=(card.dataset.year||'').match(/^\d{4}/);return m?+m[0]:null}
function filter(){
 let n=0;const words=normalize(q?.value||'').trim().split(/\s+/).filter(Boolean);
 for(const card of cards){
  const y=year(card),len=+card.dataset.length,e=era?.value;
  const hay=normalize(card.textContent+(full?.checked&&index?' '+(index[card.dataset.slug]||''):''));
  const show=words.every(w=>hay.includes(w))&&(!c?.value||card.dataset.confidence===c.value)&&(!s?.value||card.dataset.category===s.value)&&(!e||(e==='unknown'?y===null:y!==null&&(e.startsWith('d')?y>=+e.slice(1)&&y<+e.slice(1)+10:y>=+e&&y<+e+100)))&&(!depth?.value||(depth.value==='feature'?len>=500:depth.value==='article'?len>0&&len<500:!len))&&(!unread?.checked||!completed.has(card.dataset.slug))&&(!photo?.checked||card.dataset.photo==='1');
  if(show&&words.length){const t=normalize(card.querySelector('h3')?.textContent||''),tw=t.split(/[^a-z0-9]+/);let sc=0;for(const w of words){if(t.includes(w))sc+=10;if(tw.includes(w))sc+=3;if(t.startsWith(w))sc+=2;if(!t.includes(w)&&normalize(card.textContent).includes(w))sc+=4;else if(!t.includes(w))sc+=1}card.dataset.score=String(sc)}else delete card.dataset.score;
  card.hidden=!show;n+=Number(show);
  card.dataset.readItem=String(completed.has(card.dataset.slug))
 }
 if(count)count.textContent=n+' '+(n===1?'story':'stories')+' found'+(full?.checked&&!index?' · article text loading or unavailable':'');
 if($('#no-results'))$('#no-results').hidden=Boolean(n);
 if(sort&&cards.length){const list=original.slice();switch(sort.value){case'alpha':list.sort((a,b)=>a.querySelector('h3').textContent.localeCompare(b.querySelector('h3').textContent));break;case'old':list.sort((a,b)=>(year(a)??9999)-(year(b)??9999));break;case'new':list.sort((a,b)=>(year(b)??-1)-(year(a)??-1));break;case'long':list.sort((a,b)=>+b.dataset.length-+a.dataset.length);break;case'latest':list.sort((a,b)=>+b.dataset.n-+a.dataset.n);break;default:if(words.length)list.sort((a,b)=>(+b.dataset.score||0)-(+a.dataset.score||0))}for(const card of list)card.parentElement.appendChild(card)}
 paginate(n)
}
function remember(){const u=new URL(location.href);const put=(k,v,d='')=>v&&v!==d?u.searchParams.set(k,v):u.searchParams.delete(k);put('q',q?.value.trim());put('category',s?.value);put('era',era?.value);put('sort',sort?.value,'default');put('evidence',c?.value);put('fulltext',full?.checked?'1':'');history.replaceState({...history.state,knoxLimit:limit},'',u)}
async function update(){limit=PAGE;remember();await apply()}
async function apply(){if(full?.checked&&!index){if(!loading){loading=fetch('/assets/search-index-v11.json').then(r=>{if(!r.ok)throw Error();return r.json()}).then(data=>index=data).catch(()=>null)}filter();await loading}filter()}
const params=new URLSearchParams(location.search);
if(q&&params.has('q'))q.value=params.get('q');
if(full&&params.get('fulltext')==='1')full.checked=true;
if(c&&[...c.options].some(x=>x.value===params.get('evidence')))c.value=params.get('evidence');
if(s&&[...s.options].some(x=>x.value===params.get('category')))s.value=params.get('category');
if(era&&[...era.options].some(x=>x.value===params.get('era')))era.value=params.get('era');
if(sort&&[...sort.options].some(x=>x.value===params.get('sort')))sort.value=params.get('sort');
[q,c,s,sort,era,depth,full,unread,photo].filter(Boolean).forEach(e=>e.addEventListener('input',update));
$('#reset')?.addEventListener('click',()=>{[q,c,s,era,depth].filter(Boolean).forEach(e=>e.value='');[full,unread,photo].filter(Boolean).forEach(e=>e.checked=false);if(sort)sort.value='default';limit=PAGE;remember();filter();q?.focus()});
if(cards.length)apply();
// Browsers restore form fields after Back, sometimes after the first filter pass: filter again.
addEventListener('pageshow',()=>setTimeout(()=>{
 if(cards.length)apply();
 for(const x of $$('#photo-search,#photo-group,#photo-license'))if(x.value){x.dispatchEvent(new Event('input',{bubbles:true}));x.dispatchEvent(new Event('change',{bubbles:true}))}
}));
function renderSaved(){for(const btn of $$('[data-save]')){const on=saved.has(btn.dataset.save);btn.textContent=on?'Remove saved story':'Save story';btn.setAttribute('aria-pressed',String(on))}$$('[data-saved-item]').forEach(el=>el.hidden=!saved.has(el.dataset.savedItem));if($('#saved-empty'))$('#saved-empty').hidden=!!saved.size;if($('#savedCount'))$('#savedCount').textContent=saved.size?'('+saved.size+')':''}
function renderRead(){
 $$('[data-read]').forEach(btn=>{const on=completed.has(btn.dataset.read);btn.textContent=on?'Marked read · undo':'Mark as read';btn.setAttribute('aria-pressed',String(on))});
 $$('[data-read-list]').forEach(el=>el.hidden=!completed.has(el.dataset.readList));
 if($('#read-count'))$('#read-count').textContent=completed.size;
 if($('#read-progress'))$('#read-progress').value=completed.size;
 if($('#read-empty'))$('#read-empty').hidden=!!completed.size;
 if(cards.length)filter();
}
document.addEventListener('click',e=>{const sv=e.target.closest('[data-save]'),rd=e.target.closest('[data-read]');if(sv){const id=sv.dataset.save;saved.has(id)?saved.delete(id):saved.add(id);write('knoxlore-saved',[...saved]);renderSaved()}else if(rd){const id=rd.dataset.read;completed.has(id)?completed.delete(id):completed.add(id);write('knoxlore-read',[...completed]);renderRead()}});
document.addEventListener('knox:rendered',()=>{renderSaved();renderRead()});
renderSaved();renderRead();
if(navigator.share&&matchMedia('(pointer:coarse)').matches)$$('.share-btn').forEach(b=>b.textContent='Share');
$$('.share-btn').forEach(btn=>btn.addEventListener('click',async()=>{if(navigator.share&&matchMedia('(pointer:coarse)').matches){try{await navigator.share({title:document.title,url:location.href.split('#')[0]});return}catch(e){if(e.name==='AbortError')return}}try{await navigator.clipboard.writeText(location.href.split('#')[0]);btn.textContent='Link copied'}catch{btn.textContent='Copy the address from your browser'}}));
const body=$('[data-story-body]');
if(body){const bar=document.createElement('div');bar.className='reading-progress';bar.setAttribute('aria-hidden','true');document.body.append(bar);let scheduled=false;const update=()=>{const rect=body.getBoundingClientRect(),viewport=window.innerHeight;const pct=Math.min(100,Math.max(0,(viewport*.7-rect.top)/Math.max(1,rect.height)*100));bar.style.width=pct+'%';scheduled=false};addEventListener('scroll',()=>{if(!scheduled){scheduled=true;requestAnimationFrame(update)}},{passive:true});update()}
const form=$('#tipform');
if(form){
 const status=$('#formstatus'),params=new URLSearchParams(location.search),type=$('#type'),subject=$('#topic'),pageField=$('#page-field'),pageInput=$('#aboutpage');
 const say=(msg,kind)=>{status.textContent=msg;status.dataset.kind=kind||'';if(kind)status.focus()};
 if([...type.options].some(o=>o.value===params.get('type')))type.value=params.get('type');
 const story=params.get('story');
 if(story&&/^[a-z0-9-]{1,80}$/.test(story)){pageField.hidden=false;pageInput.value='https://knoxlore.com/stories/'+story+'/';fetch('/assets/quick-index.json').then(r=>r.json()).then(q=>{const hit=q.find(x=>x[0]===story);if(hit&&!subject.value)subject.value=hit[1]}).catch(()=>{})}
 const values=()=>[...new FormData(form)].filter(([k,v])=>k!=='_gotcha'&&v.trim());
 $('#draftdl').addEventListener('click',()=>{const rows=values();if(!rows.some(([k])=>k!=='Type')){say('There is nothing to save yet.','error');return}const url=URL.createObjectURL(new Blob([rows.map(([k,v])=>k+': '+v).join('\n\n')],{type:'text/plain'})),a=document.createElement('a');a.href=url;a.download='knoxlore-message.txt';a.click();setTimeout(()=>URL.revokeObjectURL(url),1000);say('A copy was saved to your device. It has not been sent.','note')});
 let busy=false;
 form.addEventListener('submit',async e=>{e.preventDefault();if(busy)return;busy=true;
  const btn=form.querySelector('[data-mode=send]'),label=btn.textContent;btn.setAttribute('aria-disabled','true');btn.textContent='Sending…';say('');
  let message='Your message was not sent. Check your connection and try again, or save a copy to your device.';
  try{
   const r=await fetch(form.dataset.endpoint,{method:'POST',body:new FormData(form),headers:{Accept:'application/json'}});
   const out=await r.json().catch(()=>({}));
   if(r.ok&&out.ok===true){form.reset();pageField.hidden=true;say('Thank you. Your message is on its way to the editor. Nothing is published without review.','ok');return}
   if(out.message)message=out.message+' Your text is still here.';
   say(message,'error');
  }catch{say(message,'error')}
  finally{busy=false;btn.removeAttribute('aria-disabled');btn.textContent=label}
 });
}
const otd=$('[data-onthisday]');
if(otd)fetch('/assets/almanac.json').then(r=>r.json()).then(rows=>{const d=new Date(),md=String(d.getMonth()+1).padStart(2,'0')+'-'+String(d.getDate()).padStart(2,'0'),on=rows.filter(r=>r[0]===md),pick=on.length?on[d.getFullYear()%on.length]:rows.find(r=>r[0]>md)||rows[0];if(!pick)return;
const p=otd.querySelector('p'),t=document.createElement('time'),l=document.createElement('a'),when=new Date(2024,+pick[0].slice(0,2)-1,+pick[0].slice(3)).toLocaleDateString('en-US',{month:'long',day:'numeric'});t.textContent=when+', '+pick[1];l.href='/stories/'+pick[3]+'/';l.textContent=pick[2];p.replaceChildren(t,' ',l);otd.dataset.when=on.length?'today':'next'}).catch(()=>{});
function fallback(img){
  if(!img.dataset.retried&&img.dataset.original&&img.dataset.original!==img.getAttribute('src')){
    img.dataset.retried='true';img.src=img.dataset.original;return;
  }
  if(img.dataset.failed)return;img.dataset.failed='true';
  const preview=img.closest('.photo-preview');
  if(preview){preview.classList.add('photo-missing');img.hidden=true;return;}
  const p=document.createElement('div');p.className='image-failed';p.textContent='Original image could not load. '+(img.alt||'See the source record.');
  img.hidden=true;img.insertAdjacentElement('afterend',p);
}
$$('img[data-original]').forEach(img=>{img.addEventListener('error',()=>fallback(img));if(img.complete&&img.naturalWidth===0)fallback(img)});
const menus=$$('.nav-menu');
menus.forEach(menu=>menu.addEventListener('toggle',()=>{if(menu.open)menus.filter(m=>m!==menu).forEach(m=>m.open=false)}));
document.addEventListener('click',e=>menus.filter(m=>m.open&&!m.contains(e.target)).forEach(m=>m.open=false));
document.addEventListener('keydown',e=>{if(e.key==='Escape')menus.filter(m=>m.open).forEach(m=>{m.open=false;m.querySelector('summary').focus()})});

const choose=$('#choose-story'),interest=$('#story-interest'),output=$('#discovery-result');
if(choose&&interest&&output){let previous='';choose.addEventListener('click',()=>{let candidates=$$('[data-discovery-item]').filter(x=>(!interest.value||x.dataset.discoveryItem===interest.value)&&(!$('#discover-unread')?.checked||!completed.has(x.dataset.slug)));if(candidates.length>1)candidates=candidates.filter(x=>x.dataset.slug!==previous);output.replaceChildren();if(!candidates.length){output.textContent='No unread stories match. Try another subject or include stories already read.';return}const item=candidates[Math.floor(Math.random()*candidates.length)];previous=item.dataset.slug;output.append(item.firstElementChild.cloneNode(true));output.querySelector('h3 a')?.focus()})}
})();
(()=>{
 // Full-size image viewer for photos linked with data-lightbox. Without JS (or with a modifier key) the link opens the original file.
 if(typeof HTMLDialogElement!=='function')return;
 document.addEventListener('click',e=>{
  const a=e.target.closest&&e.target.closest('a[data-lightbox]');
  if(!a||e.defaultPrevented||e.button!==0||e.metaKey||e.ctrlKey||e.shiftKey||e.altKey)return;
  e.preventDefault();
  const thumb=a.querySelector('img'),d=document.createElement('dialog');d.className='lightbox';d.setAttribute('aria-label','Full-size image');
  const img=document.createElement('img');img.alt=thumb?thumb.alt:'';
  const status=document.createElement('p');status.className='lightbox-status';status.textContent='Loading full-size image…';
  const bar=document.createElement('div');bar.className='lightbox-bar';
  const open=document.createElement('a');open.href=a.href;open.textContent='Open original file ↗';open.target='_blank';open.rel='noopener';
  const close=document.createElement('button');close.type='button';close.className='lightbox-close';close.textContent='Close';
  bar.append(open,close);d.append(status,bar);document.body.append(d);
  img.onload=()=>{status.replaceWith(img)};
  img.onerror=()=>{if(thumb&&img.src!==thumb.currentSrc){img.src=thumb.currentSrc}else{status.textContent='The full-size image could not be loaded.'}};
  img.src=a.href;
  close.onclick=()=>d.close();
  d.addEventListener('click',ev=>{if(ev.target===d)d.close()});
  d.addEventListener('close',()=>{d.remove();a.focus()});
  d.showModal();close.focus();
 });
})();
(()=>{
 'use strict';
 const $=(s,r=document)=>r.querySelector(s), $$=(s,r=document)=>Array.from(r.querySelectorAll(s));
 const list=k=>{try{const v=JSON.parse(localStorage.getItem(k));return Array.isArray(v)?v.filter(x=>typeof x==='string'):[]}catch{return[]}};
 const store=(k,v)=>{try{localStorage.setItem(k,JSON.stringify(v))}catch{}};
 const el=(tag,cls,text)=>{const n=document.createElement(tag);if(cls)n.className=cls;if(text!=null)n.textContent=text;return n};
 const norm=x=>String(x).toLowerCase().normalize('NFKD').replace(/[\u0300-\u036f]/g,'').replace(/[\u2019']/g,'');
 let data=null;
 const load=()=>data||(data=fetch('/assets/quick-index.json').then(r=>{if(!r.ok)throw Error(r.status);return r.json()}).then(rows=>rows.map(([slug,title,section,year,evidence,minutes,image,summary,names])=>({slug,title,section,year,evidence,minutes,image,summary,names:names?names.split('|'):[],nt:norm(title),all:norm([title,section,year,summary,names||''].join(' '))}))).catch(e=>{data=null;throw e}));
 const href=x=>'/stories/'+x.slug+'/';
 const thumb=x=>{const t=el('span','thumb');if(x.image){const i=el('img');i.src=x.image;i.alt='';i.loading='lazy';i.onerror=()=>{i.remove();t.textContent=x.year||'KL'};t.append(i)}else t.textContent=x.year||'KL';return t};
 function row(x){const a=el('a','result');a.href=href(x);const body=el('span','result-body');body.append(el('strong','',x.title),el('small','',[x.section,x.year,x.minutes+' min'].filter(Boolean).join(' \u00b7 ')),el('span','result-summary',x.summary));a.append(thumb(x),body);return a}

 /* Site search: header button, "/" or Ctrl/Cmd+K. Without JavaScript the button is a plain link to the archive. */
 let dialog=null;
 function score(x,words){
  let n=0;const title=x.nt.split(/[^a-z0-9]+/),q=words.join(' ');
  for(const raw of words){let w=raw;if(!x.all.includes(w)){w=raw.length>4&&raw.endsWith('s')?raw.slice(0,-1):'';if(!w||!x.all.includes(w))return 0}
   n+=x.nt.startsWith(w)?12:title.includes(w)?10:x.nt.includes(w)?6:1}
  if(words.length>1&&x.nt.startsWith(q))n+=15;
  if(x.names.includes(q))n+=60;else if(q.length>2&&x.names.some(m=>m.startsWith(q)))n+=20;
  return n}
 /* Words inside the articles, fetched only when titles and summaries find little. */
 let terms=null;
 const loadTerms=()=>terms||(terms=fetch('/assets/terms.json').then(r=>{if(!r.ok)throw Error(r.status);return r.json()}).catch(e=>{terms=null;throw e}));
 async function inside(rows,words,skip){
  const t=await loadTerms(),sum=new Map();let used=0;
  for(const w of words){const v=t[w]||t[w.replace(/s$/,'')];if(!v)continue;used++;for(let i=0;i<v.length;i+=2){const c=sum.get(v[i])||[0,0];c[0]++;c[1]+=v[i+1];sum.set(v[i],c)}}
  return [...sum].filter(([i,c])=>c[0]===used&&(used>1||c[1]>1||words.length===1)&&!skip.has(rows[i].slug)).sort((a,b)=>b[1][1]-a[1][1]).slice(0,6).map(([i])=>rows[i])}
 /* Typo tolerance: used only when nothing matches, against words that appear in story titles. */
 function distance(a,b,max){if(Math.abs(a.length-b.length)>max)return max+1;let two=null,prev=Array.from({length:b.length+1},(_,i)=>i);for(let i=1;i<=a.length;i++){const cur=[i];let best=i;for(let j=1;j<=b.length;j++){let v=Math.min(prev[j]+1,cur[j-1]+1,prev[j-1]+(a[i-1]===b[j-1]?0:1));if(two&&j>1&&a[i-1]===b[j-2]&&a[i-2]===b[j-1])v=Math.min(v,two[j-2]+1);cur[j]=v;best=Math.min(best,v)}if(best>max)return max+1;two=prev;prev=cur}return prev[b.length]}
 let vocab=null;
 const tokens=t=>t.split(/[^a-z0-9]+/);
 function correct(rows,words){
  if(words.length>8)return words;
  if(!vocab){vocab=new Map();rows.forEach(x=>{const inTitle=new Set(tokens(x.nt));tokens(x.all).forEach(w=>{if(w)vocab.set(w,(vocab.get(w)||0)+(inTitle.has(w)?5:1))})})}
  return words.map(w=>{
   if(w.length<4||w.length>30||/\d/.test(w)||vocab.has(w))return w;
   const max=w.length>7?2:1;let pick=w,d=max+1,count=0;
   for(const [v,c] of vocab){if(v.length<4||(w.length<7&&v[0]!==w[0]))continue;const n=distance(w,v,max),rank=c+(v.slice(-1)===w.slice(-1)?1e6:0);if(n<d||(n===d&&rank>count)){pick=v;d=n;count=rank}}
   return d<=max?pick:w})
 }
 function build(){
  dialog=el('dialog','search-dialog');dialog.setAttribute('aria-label','Search KnoxLore');
  dialog.innerHTML='<form role="search" action="/archive/"><label class="sr-only" for="site-q">Search stories</label><input id="site-q" name="q" type="search" maxlength="100" autocomplete="off" placeholder="Search people, places, streets, years\u2026"><button type="button" class="search-close">Close</button></form><p class="search-status" role="status"></p><div class="search-results"></div><div class="search-foot"><button type="button" class="search-random">Surprise me</button><a href="/archive/">Advanced filters</a><span class="search-keys">\u2191\u2193 to move \u00b7 Enter to open \u00b7 Esc to close</span></div>';
  document.body.append(dialog);
  const input=$('#site-q',dialog),out=$('.search-results',dialog),status=$('.search-status',dialog);
  let corrected='';
  dialog.querySelector('form').addEventListener('submit',e=>{if(!corrected)return;e.preventDefault();location.href=corrected});
  let turn=0;
  async function run(){
   const mine=++turn;corrected='';
   let rows;try{rows=await load()}catch{status.textContent='Search could not load. Press Enter to search the archive instead.';return}
   if(mine!==turn)return;const words=norm(input.value).trim().split(/\s+/).filter(Boolean);out.replaceChildren();
   if(!words.length){status.textContent='Popular searches';const chips=el('div','chips');for(const t of ['Gay Street','World\u2019s Fair','Oak Ridge','Smokies','ghost','Market Square','Civil War','railroad']){const b=el('button','chip',t);b.type='button';b.onclick=()=>{input.value=t;run();input.focus()};chips.append(b)}out.append(chips);return}
   const find=ws=>rows.map(x=>[score(x,ws),x]).filter(h=>h[0]).sort((a,b)=>b[0]-a[0]||a[1].title.localeCompare(b[1].title));
   let hits=find(words),shown=input.value.trim(),fixed='';
   if(!hits.length&&!(await loadTerms().then(t=>words.every(w=>t[w]||t[w.replace(/s$/,'')]),()=>false))){const guess=correct(rows,words);if(guess.join(' ')!==words.join(' ')){const again=find(guess);if(again.length){hits=again;shown=fixed=guess.join(' ')}}}
   const total=hits.length+(hits.length===1?' story':' stories');
   status.textContent=fixed?total+' for \u201c'+fixed+'\u201d (nothing matched \u201c'+input.value.trim()+'\u201d)':hits.length?total:'No titles or summaries match.';
   hits.slice(0,12).forEach(h=>out.append(row(h[1])));
   if(!fixed&&hits.length<4&&words.some(w=>w.length>2)){const slot=el('div');out.append(slot);inside(rows,words,new Set(hits.map(h=>h[1].slug))).then(more=>{if(mine!==turn||!more.length)return;if(!hits.length)status.textContent=more.length+(more.length===1?' story mentions it':' stories mention it');slot.append(el('p','search-inside','Mentioned inside'));more.forEach(x=>slot.append(row(x)))}).catch(()=>{})}
   const all=el('a','search-all',hits.length>12?'See all results in the archive \u2192':'Search the full article text in the archive \u2192');all.href='/archive/?q='+encodeURIComponent(shown)+(hits.length>12?'':'&fulltext=1');if(fixed)corrected=all.href;out.append(all);out.scrollTop=0
  }
  input.addEventListener('input',run);
  dialog.addEventListener('keydown',e=>{if(e.key==='Escape'){e.preventDefault();dialog.close();return}if(e.key!=='ArrowDown'&&e.key!=='ArrowUp')return;const items=$$('.result,.search-all',out);if(!items.length)return;e.preventDefault();const i=items.indexOf(document.activeElement)+(e.key==='ArrowDown'?1:-1);if(i<0)input.focus();else items[Math.min(i,items.length-1)].focus()});
  $('.search-close',dialog).onclick=()=>dialog.close();
  $('.search-random',dialog).onclick=async()=>{const rows=await load();location.href=href(rows[Math.floor(Math.random()*rows.length)])};
  dialog.addEventListener('click',e=>{if(e.target===dialog)dialog.close()});
  dialog.run=run
 }
 function open(){if(!dialog)build();if(!dialog.open){dialog.showModal();dialog.run()}const i=$('#site-q',dialog);i.focus();i.select()}
 /* Not-found page: suggest stories whose titles or summaries match words in the mistyped address. */
 const lost=$('#nf-suggest');
 if(lost)load().then(rows=>{let path=location.pathname;try{path=decodeURIComponent(path)}catch{}
  const skip=['stories','story','index','html','page','knoxville','the','and','for','about','contact','privacy','policy','blog','feed','tag','category','news','post','admin','login','constructor','proto'];
  const words=correct(rows,tokens(norm(path)).filter(w=>w.length>2&&!skip.includes(w)).slice(0,8)).filter(w=>!skip.includes(w));
  if(!words.length)return;
  const hits=rows.map(x=>{let n=0,found=0;const have=new Set(tokens(x.all));for(const w of words)if(have.has(w)){found++;n+=score(x,[w])}return[found*100+n,found,x]}).filter(h=>h[1]>=Math.ceil(words.length/2)).sort((a,b)=>b[0]-a[0]).slice(0,4);
  if(!hits.length)return;const out=$('.search-results',lost);hits.forEach(h=>out.append(row(h[2])));lost.hidden=false}).catch(()=>{});
 if(typeof HTMLDialogElement==='function'){
  $$('[data-search-open]').forEach(a=>{a.setAttribute('role','button');a.setAttribute('aria-haspopup','dialog');a.addEventListener('click',e=>{if(e.metaKey||e.ctrlKey||e.shiftKey)return;e.preventDefault();open()});a.addEventListener('keydown',e=>{if(e.key===' '){e.preventDefault();open()}})});
  document.addEventListener('keydown',e=>{const typing=/^(INPUT|TEXTAREA|SELECT)$/.test(e.target.tagName)||e.target.isContentEditable;if((e.key.toLowerCase()==='k'&&(e.metaKey||e.ctrlKey))||(e.key==='/'&&!typing&&!e.metaKey&&!e.ctrlKey&&!e.altKey)){if(document.querySelector('dialog[open]:not(.search-dialog)'))return;e.preventDefault();open()}})
 }

 /* Saved stories and reading history are drawn from the compact index. */
 const savedBox=$('#saved-list'),historyBox=$('#history-list');
 if(savedBox||historyBox){
  const fill=(box,keys,attr,label,rows)=>{if(!box)return;const by=new Map(rows.map(x=>[x.slug,x]));box.replaceChildren(...keys.filter(k=>by.has(k)).map(k=>{const wrap=el('div','library-item');wrap.dataset[attr]=k;const b=el('button','btn alt',label);b.type='button';b.dataset[attr==='savedItem'?'save':'read']=k;wrap.append(row(by.get(k)),b);return wrap}))};
  load().then(rows=>{fill(savedBox,list('knoxlore-saved').reverse(),'savedItem','Remove story',rows);fill(historyBox,list('knoxlore-read').reverse(),'readList','Undo read status',rows);document.dispatchEvent(new Event('knox:rendered'));$$('#saved-list [data-save]').forEach(b=>b.textContent='Remove story');$$('#history-list [data-read]').forEach(b=>b.textContent='Undo read status')}).catch(()=>{if(savedBox)savedBox.textContent='Your list could not load. Please refresh the page.'})
 }

 /* Recently viewed stories, kept only in this browser. */
 const story=$('[data-story-page]');
 if(story){const k=story.dataset.storyPage;store('knoxlore-recent',[k,...list('knoxlore-recent').filter(x=>x!==k)].slice(0,8))}
 const recent=$('#recent');
 if(recent){const keys=list('knoxlore-recent').slice(0,4);if(keys.length)load().then(rows=>{const by=new Map(rows.map(x=>[x.slug,x]));const items=keys.filter(k=>by.has(k)).map(k=>row(by.get(k)));if(!items.length)return;$('.recent-list',recent).replaceChildren(...items);recent.hidden=false}).catch(()=>{});$('#recent-clear')?.addEventListener('click',()=>{store('knoxlore-recent',[]);recent.hidden=true})}

 /* Article text size. */
 const sizer=$('.textsize');
 if(sizer){const sizes=[1.06,1.2,1.34,1.5];let i=1;try{const v=+localStorage.getItem('knoxlore-textsize');if(localStorage.getItem('knoxlore-textsize')!==null&&sizes[v])i=v}catch{}
  const apply=()=>{if(i===1)document.documentElement.style.removeProperty('--story-size');else document.documentElement.style.setProperty('--story-size',sizes[i]+'rem');$$('button',sizer).forEach(b=>b.disabled=+b.dataset.textsize<0?i===0:i===sizes.length-1)};
  sizer.hidden=false;apply();
  $$('button',sizer).forEach(b=>b.addEventListener('click',()=>{i=Math.min(sizes.length-1,Math.max(0,i+Number(b.dataset.textsize)));try{localStorage.setItem('knoxlore-textsize',String(i))}catch{}apply()}))
 }

 /* Mark the section being read in the table of contents. */
 const toc=$$('.article-side .toc a');
 if(toc.length&&'IntersectionObserver' in window){const heads=toc.map(a=>document.getElementById(a.hash.slice(1))).filter(Boolean);let queued=false;const mark=()=>{queued=false;let current=null;for(const h of heads)if(h.getBoundingClientRect().top<innerHeight*.35)current=h;toc.forEach(a=>a.hash==='#'+current?.id?a.setAttribute('aria-current','location'):a.removeAttribute('aria-current'))};addEventListener('scroll',()=>{if(!queued){queued=true;requestAnimationFrame(mark)}},{passive:true});mark()}

 /* Long card and photo lists without filters of their own load in steps. */
 for(const box of $$('.grid,.photo-archive')){
  if($('[data-story]',box)||box.id)continue;
  const items=Array.from(box.children);if(items.length<=30)continue;
  let limit=24;const more=el('div','show-more'),count=el('p'),btn=el('button','btn','Show more');btn.type='button';more.append(count,btn);box.after(more);
  const paint=()=>{let n=0;for(const x of items)x.classList.toggle('paged-out',!x.hidden&&++n>limit);count.textContent='Showing '+Math.min(limit,n)+' of '+n;more.hidden=n<=limit};
  btn.onclick=()=>{limit+=24;paint()};
  if(box.matches('.photo-archive')){const again=()=>setTimeout(()=>{limit=24;paint()});$$('#photo-search,#photo-group,#photo-license').forEach(c=>{c.addEventListener('input',again);c.addEventListener('change',again)});$('#photo-reset')?.addEventListener('click',again)}
  const reveal=()=>{const t=location.hash&&document.getElementById(decodeURIComponent(location.hash.slice(1)));if(t&&box.contains(t)){limit=items.length;paint();t.scrollIntoView()}};
  paint();reveal();addEventListener('hashchange',reveal)
 }

 /* Back to top on long pages. */
 const top=el('button','to-top','\u2191');top.type='button';top.setAttribute('aria-label','Back to top');top.hidden=true;document.body.append(top);
 top.onclick=()=>{scrollTo({top:0,behavior:matchMedia('(prefers-reduced-motion: reduce)').matches?'auto':'smooth'});$('.brand')?.focus({preventScroll:true})};
 addEventListener('scroll',()=>{top.hidden=scrollY<innerHeight*1.5},{passive:true});
})();
(()=>{
 'use strict';
 // Keep the contents box collapsed where it sits above the story, open where it sits beside it.
 const toc=document.querySelector('.article-side .toc');
 if(toc){const wide=matchMedia('(min-width:1021px)');const sync=()=>{toc.open=wide.matches};sync();wide.addEventListener('change',sync);toc.addEventListener('click',e=>{if(!wide.matches&&e.target.closest('a'))toc.open=false})}
 // Highlight the decade currently on screen in the timeline.
 const bar=document.querySelector('.jumpbar');
 if(bar){const links=Array.from(bar.querySelectorAll('a')),groups=links.map(a=>document.getElementById(a.hash.slice(1)));let queued=false,last=null;
  const mark=()=>{queued=false;let i=0;groups.forEach((g,n)=>{if(g&&g.getBoundingClientRect().top<140)i=n});if(links[i]===last)return;last?.removeAttribute('aria-current');last=links[i];last.setAttribute('aria-current','true');bar.scrollTo({left:last.offsetLeft-bar.clientWidth/2+last.offsetWidth/2})};
  addEventListener('scroll',()=>{if(!queued){queued=true;requestAnimationFrame(mark)}},{passive:true});mark()}
})();
(()=>{
 'use strict';
 // Light / dark switch in the footer. Follows the device until the reader chooses.
 const btn=document.querySelector('.theme-toggle');if(!btn)return;
 const root=document.documentElement;
 const paint=()=>{const dark=root.dataset.theme==='dark';btn.textContent=dark?'Use light colors':'Use dark colors';btn.setAttribute('aria-pressed',String(dark))};
 btn.hidden=false;paint();
 btn.addEventListener('click',()=>{const next=root.dataset.theme==='dark'?'light':'dark';if(next==='dark')root.dataset.theme='dark';else delete root.dataset.theme;try{localStorage.setItem('knoxlore-theme',next)}catch{}paint()});
})();
