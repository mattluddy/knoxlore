// Story map (/map/). The list in the page works without this script; the script adds the map, filters and distances.
(()=>{
'use strict';
const $=s=>document.querySelector(s);
const list=$('#placelist'),status=$('#mapstatus'),find=$('#mapfind'),cat=$('#mapcat'),cond=$('#mapstatusfilter'),near=$('#nearme'),box=$('#map');
if(!list)return;
const rows=new Map([...list.children].map(li=>[li.dataset.place,li]));
const COLORS={'History':'#315744','Places':'#5b6537','People':'#33607a','Lost Knoxville':'#965c2e','Mysteries':'#6b4a78','Haunted Knox':'#8a2f3c','Legends & Folklore':'#8a6a1f'};
const still=matchMedia('(prefers-reduced-motion: reduce)').matches;
let map=null,group=null,places=[],here=null,tilesFailed=false,showAll=false;const marks=new Map();
// The unfiltered list starts short; searching, choosing a subject or pressing the button shows everything that matches.
const FIRST=30,more=document.createElement('button');more.type='button';more.className='btn alt place-more';more.hidden=true;list.after(more);
more.addEventListener('click',()=>{showAll=true;update(false)});
const fold=s=>s.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g,'').replace(/[’']/g,'');
const miles=(a,b,c,d)=>{const r=Math.PI/180,h=Math.sin((c-a)*r/2)**2+Math.cos(a*r)*Math.cos(c*r)*Math.sin((d-b)*r/2)**2;return 7917.6*Math.asin(Math.sqrt(h))};
function popup(p){
 const div=document.createElement('div'),a=document.createElement('a'),s=document.createElement('p');
 a.href='/stories/'+p[0]+'/';a.textContent=p[1];s.textContent=p[2]+(p[6]==='gone'?' · site only':'');div.className='map-popup';div.append(a,s);
 if(p[8]!=='Documented'){const e=document.createElement('p');e.textContent=p[8];div.append(e)}
 return div;
}
function update(fit){
 const words=fold(find.value).split(/\s+/).filter(Boolean);let n=0;
 const shown=places.filter(p=>(!cat.value||p[5]===cat.value)&&(!cond.value||p[6]===cond.value)&&words.every(w=>fold(p[1]+' '+p[2]+' '+p[7]).includes(w)));
 const keep=new Set(shown.map(p=>p[0]));
 for(const [k,li] of rows){li.hidden=!keep.has(k);n+=keep.has(k)}
 const cap=!showAll&&!words.length&&!cat.value&&!cond.value&&n>FIRST;
 if(cap){let i=0;for(const li of list.children)if(!li.hidden&&++i>FIRST)li.hidden=true}
 more.hidden=!cap;more.textContent='Show all '+n+' places';
 if(map){group.clearLayers();shown.forEach(p=>marks.get(p[0]).addTo(group));if(fit&&shown.length)map.fitBounds(L.latLngBounds(shown.map(p=>[p[3],p[4]])).pad(.12),{maxZoom:15,animate:!still})}
 $('#mapempty').hidden=n>0;
 status.textContent=n+(n===1?' place':' places')+' shown.'+(tilesFailed?' Some of the background map could not load.':'');
}
function focusHash(){
 const k=decodeURIComponent(location.hash.slice(1)),p=places.find(x=>x[0]===k);if(!p||!map)return;
 if(!group.hasLayer(marks.get(k))){find.value='';cat.value='';cond.value='';update(false)}
 map.setView([p[3],p[4]],16,{animate:!still});marks.get(k).openPopup();box.scrollIntoView({block:'center',behavior:'instant'});
}
fetch('/assets/places.json').then(r=>{if(!r.ok)throw Error();return r.json()}).then(data=>{
 places=data;
 if(window.L){
  map=L.map(box,{scrollWheelZoom:false}).setView([35.965,-83.92],13);
  L.tileLayer('https://tile.openstreetmap.org/{z}/{x}/{y}.png',{maxZoom:19,attribution:'&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap contributors</a>'}).on('tileerror',()=>{if(!tilesFailed){tilesFailed=true;status.textContent+=' Some of the background map could not load.'}}).addTo(map);
  map.on('focus click',()=>map.scrollWheelZoom.enable());map.on('blur',()=>map.scrollWheelZoom.disable());
  group=L.featureGroup().addTo(map);
  for(const p of places){const c=COLORS[p[5]]||'#315744',gone=p[6]==='gone';marks.set(p[0],L.circleMarker([p[3],p[4]],{radius:8,color:gone?c:'#fff',weight:gone?3:1.5,fillColor:gone?'#fff':c,fillOpacity:gone?.85:1}).bindPopup(()=>popup(p)).bindTooltip(p[1]))}
  update(false);
  // Open on the city, where most of the places are; the rest are a zoom away.
  const city=places.filter(p=>miles(35.965,-83.92,p[3],p[4])<4);if(city.length)map.fitBounds(L.latLngBounds(city.map(p=>[p[3],p[4]])),{animate:false});
  focusHash();addEventListener('hashchange',focusHash);
 }else{box.hidden=true;update(false)}
}).catch(()=>{box.hidden=true;status.textContent='The map could not load. Every place is in the list below.'});
find.addEventListener('input',()=>update(true));cat.addEventListener('change',()=>update(true));cond.addEventListener('change',()=>update(true));
if('geolocation' in navigator){near.hidden=false;near.addEventListener('click',()=>{
 status.textContent='Asking your browser for your location. It is used on this device only.';
 navigator.geolocation.getCurrentPosition(pos=>{
  const {latitude:a,longitude:b}=pos.coords,d=places.map(p=>[miles(a,b,p[3],p[4]),p[0]]).sort((x,y)=>x[0]-y[0]);
  for(const [m,k] of d){const li=rows.get(k);li.querySelector('[data-distance]').textContent=m<10?m.toFixed(1)+' mi':Math.round(m)+' mi';list.append(li)}
  if(map){if(here)here.remove();here=L.circleMarker([a,b],{radius:7,color:'#fff',weight:3,fillColor:'#1f6fd1',fillOpacity:1}).bindTooltip('You are here').addTo(map);if(d[0]&&d[0][0]<40)map.setView([a,b],14,{animate:!still})}
  update(false);status.textContent='Sorted by distance. Your location was not sent to KnoxLore.';
 },()=>{status.textContent='Your location is not available, so the list stays in alphabetical order.'},{timeout:10000,maximumAge:60000});
})}
})();
