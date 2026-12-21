(()=>{
'use strict';
const $=s=>document.querySelector(s), $$=s=>Array.from(document.querySelectorAll(s));
const read=(k,f)=>{try{const v=JSON.parse(localStorage.getItem(k));return Array.isArray(v)?v:f}catch{return f}};
const write=(k,v)=>{try{localStorage.setItem(k,JSON.stringify(v));return true}catch{return false}};
let saved=new Set(read('knoxlore-saved',[])), completed=new Set(read('knoxlore-read',[]));
const q=$('#query'),c=$('#confidence'),s=$('#category'),sort=$('#sort'),era=$('#era'),depth=$('#depth'),full=$('#fulltext'),unread=$('#unread-only'),photo=$('#has-photo'),cards=$$('[data-story]'),count=$('#count'), original=cards.slice();
let index=null, loading=null;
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
 if(sort&&cards.length){const list=original.slice();switch(sort.value){case'alpha':list.sort((a,b)=>a.querySelector('h3').textContent.localeCompare(b.querySelector('h3').textContent));break;case'old':list.sort((a,b)=>(year(a)??9999)-(year(b)??9999));break;case'new':list.sort((a,b)=>(year(b)??-1)-(year(a)??-1));break;case'long':list.sort((a,b)=>+b.dataset.length-+a.dataset.length);break;case'latest':list.reverse();break;default:if(words.length)list.sort((a,b)=>(+b.dataset.score||0)-(+a.dataset.score||0))}for(const card of list)card.parentElement.appendChild(card)}
}
async function update(){if(full?.checked&&!index){if(!loading){loading=fetch('/assets/search-index-v11.json').then(r=>{if(!r.ok)throw Error();return r.json()}).then(data=>index=data).catch(()=>null)}filter();await loading}filter()}
const params=new URLSearchParams(location.search);
if(q&&params.has('q'))q.value=params.get('q');
if(s&&[...s.options].some(x=>x.value===params.get('category')))s.value=params.get('category');
if(era&&[...era.options].some(x=>x.value===params.get('era')))era.value=params.get('era');
if(sort&&[...sort.options].some(x=>x.value===params.get('sort')))sort.value=params.get('sort');
[q,c,s,sort,era,depth,full,unread,photo].filter(Boolean).forEach(e=>e.addEventListener('input',update));
$('#reset')?.addEventListener('click',()=>{[q,c,s,era,depth].filter(Boolean).forEach(e=>e.value='');[full,unread,photo].filter(Boolean).forEach(e=>e.checked=false);if(sort)sort.value='default';filter();q?.focus()});
if(cards.length)filter();
function renderSaved(){for(const btn of $$('[data-save]')){const on=saved.has(btn.dataset.save);btn.textContent=on?'Remove saved story':'Save story';btn.setAttribute('aria-pressed',String(on))}$$('[data-saved-item]').forEach(el=>el.hidden=!saved.has(el.dataset.savedItem));if($('#saved-empty'))$('#saved-empty').hidden=!!saved.size;if($('#savedCount'))$('#savedCount').textContent=saved.size?'('+saved.size+')':''}
function renderRead(){
 $$('[data-read]').forEach(btn=>{const on=completed.has(btn.dataset.read);btn.textContent=on?'Marked read · undo':'Mark as read';btn.setAttribute('aria-pressed',String(on))});
 $$('[data-read-list]').forEach(el=>el.hidden=!completed.has(el.dataset.readList));
 if($('#read-count'))$('#read-count').textContent=completed.size;
 if($('#read-progress'))$('#read-progress').value=completed.size;
 if($('#read-empty'))$('#read-empty').hidden=!!completed.size;
 if(cards.length)filter();
}
$$('[data-save]').forEach(btn=>btn.addEventListener('click',()=>{const id=btn.dataset.save;saved.has(id)?saved.delete(id):saved.add(id);write('knoxlore-saved',[...saved]);renderSaved()}));
$$('[data-read]').forEach(btn=>btn.addEventListener('click',()=>{const id=btn.dataset.read;completed.has(id)?completed.delete(id):completed.add(id);write('knoxlore-read',[...completed]);renderRead()}));
renderSaved();renderRead();
$$('.share-btn').forEach(btn=>btn.addEventListener('click',async()=>{try{await navigator.clipboard.writeText(location.href.split('#')[0]);btn.textContent='Link copied'}catch{btn.textContent='Copy the address from your browser'}}));
const body=$('[data-story-body]');
if(body){const bar=document.createElement('div');bar.className='reading-progress';bar.setAttribute('aria-hidden','true');document.body.append(bar);let scheduled=false;const update=()=>{const rect=body.getBoundingClientRect(),viewport=window.innerHeight;const pct=Math.min(100,Math.max(0,(viewport*.7-rect.top)/Math.max(1,rect.height)*100));bar.style.width=pct+'%';scheduled=false};addEventListener('scroll',()=>{if(!scheduled){scheduled=true;requestAnimationFrame(update)}},{passive:true});update()}
const form=$('#tipform');
if(form){
 const draft=()=>{const out=Array.from(new FormData(form).entries()).filter(([k])=>k!=='_gotcha').map(([k,v])=>k+': '+v).join('\n\n');const url=URL.createObjectURL(new Blob([out],{type:'text/plain'}));const a=document.createElement('a');a.href=url;a.download='knoxlore-tip-draft.txt';a.click();setTimeout(()=>URL.revokeObjectURL(url),1000);$('#formstatus').textContent='Your draft was downloaded to your device. Nothing was sent or stored by KnoxLore.'};
 const ep=form.dataset.endpoint;
 form.addEventListener('submit',async e=>{e.preventDefault();
  if(!ep){draft();return}
  const status=$('#formstatus'),btn=form.querySelector('[data-mode=send]');
  if(form.querySelector('[name=_gotcha]')?.value){status.textContent='Thank you.';return}
  if(btn)btn.disabled=true;status.textContent='Sending...';
  try{const r=await fetch(ep,{method:'POST',body:new FormData(form),headers:{Accept:'application/json'}});if(!r.ok)throw Error();form.reset();status.textContent='Thank you. Your message was sent to the KnoxLore editor. Nothing is published without review.'}
  catch{status.textContent='Sorry, that could not be sent. Please try again later, or download a draft and keep it.'}
  finally{if(btn)btn.disabled=false}
 });
 $('#draftdl')?.addEventListener('click',()=>{if(form.reportValidity())draft()});
}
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
