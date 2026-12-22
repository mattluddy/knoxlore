// This Day (/today/) and the quiz (/quiz/). Both pages are complete without it.
(()=>{
'use strict';
const $=s=>document.querySelector(s),el=(t,c,x)=>{const e=document.createElement(t);if(c)e.className=c;if(x!=null)e.textContent=x;return e};
const link=(k,t)=>{const a=el('a','',t);a.href='/stories/'+k+'/';return a};
const M=['January','February','March','April','May','June','July','August','September','October','November','December'];
const today=$('#today');
if(today){
 const lines=[...document.querySelectorAll('.almanac li')].map(li=>({md:li.id.slice(1,6),li}));
 const now=new Date(),year=now.getFullYear(),pad=n=>String(n).padStart(2,'0'),md=d=>pad(d.getMonth()+1)+'-'+pad(d.getDate());
 const h=location.hash.match(/^#(\d\d)-(\d\d)$/);let day=h&&+h[1]>=1&&+h[1]<=12?new Date(2024,+h[1]-1,+h[2]):new Date(2024,now.getMonth(),now.getDate());
 const input=$('#anniversarydate'),list=$('#today-list'),title=$('#today-title');
 const show=(user)=>{
  const key=md(day),hits=lines.filter(l=>l.md===key),name=M[day.getMonth()]+' '+day.getDate();
  title.textContent=(key===md(now)?'Today, ':'')+name;list.replaceChildren();
  for(const {li} of hits){const p=li.querySelector('p').cloneNode(true);p.className='today-entry';list.append(p)}
  if(!hits.length&&lines.length){
   const next=lines.find(l=>l.md>key)||lines[0],p=el('p','today-none','Nothing in the archive is dated '+name+' yet. '),b=el('button','linkbtn','Go to '+M[+next.md.slice(0,2)-1]+' '+(+next.md.slice(3)));
   b.type='button';b.onclick=()=>{day=new Date(2024,+next.md.slice(0,2)-1,+next.md.slice(3));show(true)};p.append(b);list.append(p)}
  input.value=year+'-'+(key==='02-29'&&new Date(year,1,29).getMonth()!==1?'02-28':key);
  if(user)history.replaceState(null,'','#'+key)};
 const step=n=>{day=new Date(2024,day.getMonth(),day.getDate()+n);if(day.getFullYear()!==2024)day.setFullYear(2024);show(true)};
 $('#day-prev').onclick=()=>step(-1);$('#day-next').onclick=()=>step(1);
 input.addEventListener('change',()=>{const p=input.value.split('-');if(p.length===3){day=new Date(2024,+p[1]-1,+p[2]);show(true)}});
 $('#day-copy').onclick=async e=>{const b=e.currentTarget;try{await navigator.clipboard.writeText(location.origin+'/today/#'+md(day));b.textContent='Link copied'}catch{b.textContent='Copy failed'}setTimeout(()=>b.textContent='Copy link to this day',2000)};
 today.hidden=false;show(false);
}
const quiz=$('#quiz');
if(quiz)fetch('/assets/quiz.json').then(r=>{if(!r.ok)throw Error();return r.json()}).then(bank=>{
 const shuffle=a=>{for(let i=a.length-1;i>0;i--){const j=Math.floor(Math.random()*(i+1));[a[i],a[j]]=[a[j],a[i]]}return a};
 const KEY='knoxlore-quiz';let best=0,seen=[];try{const s=JSON.parse(localStorage.getItem(KEY)||'{}');best=+s.best||0;seen=Array.isArray(s.seen)?s.seen:[]}catch{}
 const save=()=>{try{localStorage.setItem(KEY,JSON.stringify({best,seen}))}catch{}};
 let round=[],at=0,score=0,missed=[];
 const start=()=>{let fresh=bank.filter(q=>!seen.includes(q[0]));if(fresh.length<10){seen=[];fresh=[...bank]}round=shuffle([...fresh]).slice(0,10);at=score=0;missed=[];ask(true)};
 const ask=first=>{
  const [q,opts,ans,k,t,x]=round[at];quiz.replaceChildren();
  const count=el('p','quiz-count','Question '+(at+1)+' of '+round.length),h=el('h2','',q);h.tabIndex=-1;const box=el('div','quiz-options'),out=el('div','quiz-feedback');out.setAttribute('role','status');
  opts.forEach((o,i)=>{const b=el('button','quiz-option',o);b.type='button';b.onclick=()=>{
   const right=i===ans;score+=right;if(!right)missed.push([k,t]);seen.push(q);save();
   [...box.children].forEach((c,j)=>{c.disabled=true;if(j===ans)c.classList.add('right');else if(j===i)c.classList.add('wrong')});
   const p=el('p');p.append(el('strong','',right?'Right. ':'It was '+opts[ans]+'. '),x+' ',link(k,t));const n=el('button','btn',at+1<round.length?'Next question':'See your score');n.type='button';n.onclick=()=>{at++;at<round.length?ask():end()};out.append(p,n);n.focus({preventScroll:true})};box.append(b)});
  quiz.append(count,h,box,out);if(!first)h.focus({preventScroll:true})};
 const end=()=>{best=Math.max(best,score);save();quiz.replaceChildren();const h=el('h2','',score+' out of '+round.length);h.tabIndex=-1;quiz.append(h,el('p','',score===round.length?'A perfect round.':'Your best round on this device is '+best+'.'));
  if(missed.length){quiz.append(el('h3','','Read up on the ones you missed'));const u=el('ul');missed.forEach(([k,t])=>{const li=el('li');li.append(link(k,t));u.append(li)});quiz.append(u)}
  const b=el('button','btn','Play another ten');b.type='button';b.onclick=start;quiz.append(b);h.focus({preventScroll:true})};
 quiz.hidden=false;$('#quiz-static').hidden=true;start();
}).catch(()=>{});
})();
