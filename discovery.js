/* Music Roots 2: independent discovery layer, loaded after the original layout. */
const classification={A:'A · Archival recording',B:'B · Historical reconstruction',C:'C · Surviving period instrument',D:'D · Modern / living tradition'};
const relationshipLabels={'migration':'Documented movement','design history':'Design history','comparison':'Comparison only','craft history':'Craft history','mechanical contrast':'Mechanism comparison','repertoire':'Repertoire','surviving object':'Surviving object','recorded use':'Recorded use','testimony':'Reported testimony','contemporaneous':'Overlapping development','living tradition':'Living tradition'};
const record=id=>rows.find(r=>r.id===id);
const link=s=>'<a href="'+esc(s.url)+'" target="_blank" rel="noopener noreferrer">'+esc(s.label)+' ↗</a>';
const shortYear=y=>y<0?Math.abs(y)+' BCE':y+' CE';
const audioFor=id=>discovery.media.filter(x=>x.record===id||(id==='amatiplayed'&&x.id==='amati-performance'));
const edgeFor=id=>discovery.relationships.filter(e=>e.source===id||e.target===id);
const edgeOther=(e,id)=>record(e.source===id?e.target:e.source);
let guided=null,guideToken=0,focusMode='',radioFilter='All',radioScope='All';
let sameBase=1750,sameSpan=25,sameType='All';
const extraWalks=[
 {title:'Keyboard revolution',kind:'Mechanisms & repertoire',ids:['poll','muller','cristofori','bachkeys','giustini']},
 {title:'Makers across the Alps',kind:'Documented craft migration',ids:['lute','fussen','venlute']},
 {title:'From Amati to the museum',kind:'Surviving instrument',ids:['cremona','amatiplayed']},
 {title:'The oboe takes shape',kind:'Design history',ids:['oboe1601','reed','oboe1890']},
 {title:'Rhythm and melody in northern India',kind:'Comparison through time',ids:['northTabla','northSitar','northSarod']}
];
const tours=[...walks,...extraWalks];
function stopGuide(){
 guideToken++;guided=null;tour=null;focusMode='';
 const b=$('modeBadge');if(b)b.hidden=true;
}
function mode(label){
 focusMode=label;const b=$('modeBadge');if(!b)return;
 b.hidden=!label;b.querySelector('span').textContent=label;
}
function resetFocus(){
 stop();stopGuide();collection=null;layer='';period=-1;until=2026;hideCard();refresh();homePosition();
}
function openRecord(id){
 const r=record(id);if(!r)return;
 stop();stopGuide();collection=null;layer='';period=-1;until=2026;refresh();pick(r);
}
function mapSubset(list,label,focus=null,maxYear=2026){
 stop();stopGuide();dialog.close();hideCard();layer='';period=-1;until=maxYear;collection=new Set(list);mode(label);refresh();
 if(focus)pick(focus);else if(list[0]?.p)center(list[0],1);
}
function flyFrom(a,b){
 if(matchMedia('(prefers-reduced-motion: reduce)').matches)return;
 const token=++guideToken, start=performance.now(),dl=((b[0]-a[0]+540)%360)-180;
 function tick(now){
  if(token!==guideToken)return;
  const t=Math.min(1,(now-start)/780),u=t*t*(3-2*t);
  lon=a[0]+dl*u;lat=a[1]+(b[1]-a[1])*u;moving();
  if(t<1)requestAnimationFrame(tick);
 }
 requestAnimationFrame(tick);
}
function openStop(i){
 if(!guided)return;
 const g=guided,w=g.walk; i=clamp(i,0,w.ids.length-1);
 const r=record(w.ids[i]);if(!r)return;
 const from=[lon,lat];g.i=i;tour=w;stop();dialog.close();
 // Reveal visited stops only. The chronograph follows the latest visited
 // evidence date even when a comparison journey intentionally goes backward.
 collection=new Set(w.ids.slice(0,i+1).map(record));layer='';period=-1;
 until=Math.max(...w.ids.slice(0,i+1).map(id=>dates[id]));
 mode('Journey · '+(i+1)+'/'+w.ids.length);
 refresh();pick(r);flyFrom(from,[lon,lat]);
}
function beginWalk(i){
 const walk=tours[i];if(!walk)return;
 stopGuide();guided={walk,i:0};openStop(0);
}
function drawDiscoveryRoutes(lines){
 if(!guided)return;
 const ids=guided.walk.ids.slice(0,guided.i+1);
 // Only explicitly documented movement is drawn; comparisons never become routes.
 for(const e of discovery.relationships){
  if(e.kind!=='migration'||!ids.includes(e.source)||!ids.includes(e.target))continue;
  const a=record(e.source),b=record(e.target);if(a?.p&&b?.p)lines({type:'LineString',coordinates:[a.p,b.p]},'#ffdc9b',3);
 }
}
journeys=()=>{
 modal('Discover Music Roots','<div class="discovery-intro"><p>Explore the world freely or follow a focused historical journey.</p><div class="discover-grid"><button id="freeExplore" class="primary">Explore globe</button><button id="radioOpen" class="quiet">Time Travel Radio</button><button id="sameOpen" class="quiet">Simultaneous history</button><button id="makersOpen" class="quiet">The makers</button><button id="graphOpen" class="quiet">Historical connections</button></div></div><h3>Follow the sound</h3><p>Journeys follow selected evidence. Routes show documented geographic links schematically; comparison journeys draw no migration line.</p>'+tours.map((w,i)=>'<button data-walk="'+i+'" class="row"><span><strong>'+esc(w.title)+'</strong><small>'+esc(w.kind)+' · '+w.ids.length+' stops</small></span></button>').join(''));
 $('freeExplore').onclick=()=>{dialog.close();resetFocus()};$('radioOpen').onclick=()=>radio();$('sameOpen').onclick=()=>simultaneous();$('makersOpen').onclick=makers;$('graphOpen').onclick=connections;
 document.querySelectorAll('[data-walk]').forEach(b=>b.onclick=()=>beginWalk(+b.dataset.walk));
};
function mediaDetails(m,withAudio=true){
 const notes='<div class="evidence-tag">'+esc(classification[m.kind])+'</div><p class="media-meta"><strong>Represented:</strong> '+esc(m.represented)+'<br><strong>Recorded / published:</strong> '+esc(m.recorded)+'<br><strong>Performer / credit:</strong> '+esc(m.performer)+'<br><strong>Instrument:</strong> '+esc(m.instrument)+'</p><p>'+esc(m.note)+'</p>';
 const access=m.access==='local'&&withAudio&&clips[m.record]?'<audio aria-label="Existing archival excerpt" controls preload="none" src="'+clips[m.record]+'"></audio><small>Existing 20-second archival excerpt (00:08–00:28).</small>':'<p class="source-only">Open the institution’s source page for the recording or documentary. Playback is not hosted in the atlas.</p>';
 return notes+access+'<p>'+link(m.source)+'</p><small>'+esc(m.rights)+'</small>';
}
function radio(start=''){
 modal('Time Travel Radio','<p>Explore recordings by the era represented, not by the date a modern performance was made. Source references open at their institutions; no new music is embedded.</p><div class="radio-inputs"><input id="radioSearch" class="input" type="search" aria-label="Search listening entries" placeholder="Instrument, artist, place…"><select id="radioClass" aria-label="Audio evidence">'+['All',...Object.keys(classification)].map(k=>'<option value="'+k+'">'+esc(k==='All'?'All evidence':classification[k])+'</option>').join('')+'</select><select id="radioEra" aria-label="Chronograph scope"><option>All</option><option>Through chronograph year</option><option>Within 100 years of chronograph</option></select></div><p id="radioCount" aria-live="polite"></p><button id="radioMap" class="primary">Map matching listening entries</button><button id="radioCompare" class="quiet context-button">Compare two listening entries</button><div id="radioList"></div>');
 $('radioSearch').value=start;$('radioClass').value=radioFilter;$('radioEra').value=radioScope;
 let found=[];
 function draw(){
  radioFilter=$('radioClass').value;radioScope=$('radioEra').value;
  const q=fold($('radioSearch').value);
  found=discovery.media.filter(m=>(radioFilter==='All'||m.kind===radioFilter)&&(radioScope==='All'||(radioScope==='Through chronograph year'?m.represented_year<=until:Math.abs(m.represented_year-until)<=100))&&fold([m.title,m.performer,m.instrument,m.represented,record(m.record).date,record(m.record).tags.join(' ')].join(' ')).includes(q)).sort((a,b)=>a.represented_year-b.represented_year);
  $('radioCount').textContent=found.length+' entries · '+found.filter(x=>x.access==='local').length+' existing clips · '+found.filter(x=>x.access==='source').length+' institution links';
  $('radioMap').disabled=!found.length;
  $('radioList').innerHTML=found.map((m,i)=>'<details class="discovery-detail"><summary><small>'+esc(classification[m.kind])+' · '+shortYear(m.represented_year)+'</small><strong>'+esc(m.title)+'</strong><small>'+esc(m.access==='local'?'Play existing archival clip':'Institution source page')+'</small></summary><div data-media="'+i+'"></div></details>').join('')||'<p>No matching evidence. Try a wider time range or another classification.</p>';
  for(const d of $('radioList').querySelectorAll('details'))d.ontoggle=()=>{
   if(!d.open){d.querySelector('audio')?.pause();return;}
   const box=d.lastElementChild,m=found[+box.dataset.media];if(!box.innerHTML)box.innerHTML=mediaDetails(m)+'<button class="quiet radio-locate">Locate historical context</button>';
   box.querySelector('.radio-locate').onclick=()=>openRecord(m.record);
   const a=box.querySelector('audio');if(a)a.onplay=()=>{document.querySelectorAll('audio').forEach(x=>{if(x!==a)x.pause()});stop()};
  };
 }
 $('radioSearch').oninput=$('radioClass').onchange=$('radioEra').onchange=draw;
 $('radioCompare').onclick=()=>compareListening();
 $('radioMap').onclick=()=>mapSubset([...new Set(found.map(m=>record(m.record)))],'Listening evidence');
 draw();
}

function compareListening(){
 const tracks=[...discovery.media].sort((a,b)=>a.represented_year-b.represented_year);
 const options=tracks.map((m,i)=>'<option value="'+i+'">'+esc(shortYear(m.represented_year)+' · '+m.title+' · '+m.kind)+'</option>').join('');
 modal('Compare listening evidence','<p>Compare instruments, performance dates and the strength of the historical evidence. Similar sounds do not establish ancestry.</p><div class="radio-inputs"><label>First entry<select id="compareA">'+options+'</select></label><label>Second entry<select id="compareB">'+options+'</select></label></div><div id="compareResult"></div><button class="quiet context-button" id="backRadio">Back to Time Travel Radio</button>');
 $('compareB').value=Math.min(1,tracks.length-1);
 const draw=()=>{
  const a=tracks[+$('compareA').value],b=tracks[+$('compareB').value];
  $('compareResult').innerHTML=[a,b].map((m,i)=>'<article class="edge-card"><h3>'+esc(m.title)+'</h3>'+mediaDetails(m)+'<button class="quiet" data-compare-locate="'+m.record+'">Locate historical context</button></article>').join('');
  $('compareResult').querySelectorAll('[data-compare-locate]').forEach(x=>x.onclick=()=>openRecord(x.dataset.compareLocate));
  $('compareResult').querySelectorAll('audio').forEach(a=>a.onplay=()=>document.querySelectorAll('audio').forEach(x=>{if(x!==a)x.pause()}));
 };
 $('compareA').onchange=$('compareB').onchange=draw;$('backRadio').onclick=()=>radio();draw();
}

function connections(id=null){
 const list=id?edgeFor(id):discovery.relationships;
 modal(id?'Historical connections · '+record(id).title:'Historical connections','<p>'+ (id?'Select connected evidence.':'Browse individually sourced links between records.')+' Comparison, testimony and design history are not claims of direct descent.</p>'+(id?'<div id="lineage"></div>':'')+'<button id="mapEdges" class="primary context-button">Map connected evidence</button><select id="edgeKind" aria-label="Relationship type"><option value="">All relationship types</option>'+[...new Set(list.map(x=>x.kind))].map(k=>'<option value="'+esc(k)+'">'+esc(relationshipLabels[k])+'</option>').join('')+'</select><div id="edgeList"></div>');
 let found=[];
 function draw(){
  found=list.filter(e=>!$('edgeKind').value||e.kind===$('edgeKind').value);
  if(id){
   const earlier=found.filter(e=>dates[edgeOther(e,id).id]<dates[id]),later=found.filter(e=>dates[edgeOther(e,id).id]>=dates[id]);
   const nodes=(arr)=>arr.map(e=>{const n=edgeOther(e,id);return '<button class="quiet node" data-open="'+n.id+'"><small>'+esc(shortYear(dates[n.id])+' · '+relationshipLabels[e.kind])+'</small>'+esc(n.title)+'</button>'}).join('');
   $('lineage').innerHTML='<div class="lineage-label">Earlier evidence</div><div class="lineage-nodes">'+(nodes(earlier)||'<small>No researched earlier connection</small>')+'</div><div class="lineage-spine"></div><div class="lineage-root">'+esc(record(id).title)+'<small>'+shortYear(dates[id])+'</small></div><div class="lineage-spine"></div><div class="lineage-label">Same date or later evidence</div><div class="lineage-nodes">'+(nodes(later)||'<small>No researched later connection</small>')+'</div><p class="lineage-note">Read the edge type below. Chronological order does not itself establish descent.</p>';
   $('lineage').querySelectorAll('[data-open]').forEach(b=>b.onclick=()=>connections(b.dataset.open));
  }
  $('mapEdges').disabled=!found.length;
  $('edgeList').innerHTML=found.map(e=>'<article class="edge-card"><small class="evidence-tag">'+esc(relationshipLabels[e.kind])+'</small><div class="edge-pair"><button class="quiet" data-open="'+e.source+'">'+esc(record(e.source).title)+'</button><span aria-hidden="true">'+(e.kind==='migration'?'→':'·')+'</span><button class="quiet" data-open="'+e.target+'">'+esc(record(e.target).title)+'</button></div><p>'+esc(e.claim)+'</p><small>'+e.sources.map(link).join(' · ')+'</small></article>').join('')||'<p>No researched connections for this record yet.</p>';
  $('edgeList').querySelectorAll('[data-open]').forEach(b=>b.onclick=()=>openRecord(b.dataset.open));
 }
 $('mapEdges').onclick=()=>mapSubset([...new Set(found.flatMap(e=>[record(e.source),record(e.target)]))],'Historical connections',id?record(id):null);
 $('edgeKind').onchange=draw;draw();
}
function timeEvidence(r){
 if(r.objectKind==='Depiction or document')return 'Depictions and documents'
 if(r.objectKind)return 'Accessories, reproductions and toys'
 if(r.status==='Object date')return 'Objects'
 if(r.status==='Catalog year')return 'Catalogue years'
 if(['Performance record','Recorded','Musical use'].includes(r.status))return 'Performances & recordings'
 return 'Historical accounts & design'
}
function simultaneous(){
 sameBase=until;
 modal('Simultaneous history','<p>Compare dated evidence worldwide near a selected year. The displayed year is an evidence anchor, not necessarily the beginning or end of a tradition.</p><div class="radio-inputs compare-inputs"><label>Year (negative = BCE)<input id="sameYear" class="input" type="number" min="-3700" max="2026" step="1"></label><label>Evidence window<select id="sameSpan"><option value="10">±10 years</option><option value="25">±25 years</option><option value="100">±100 years</option><option value="250">±250 years</option></select></label><label>Evidence type<select id="sameType"><option>All</option><option>Historical accounts & design</option><option>Objects</option><option>Depictions and documents</option><option>Accessories, reproductions and toys</option><option>Performances & recordings</option><option>Catalogue years</option></select></label></div><p id="sameStatus" aria-live="polite"></p><button id="sameMap" class="primary">Map this time window</button><div id="sameRows"></div>');
 $('sameYear').value=sameBase;$('sameSpan').value=sameSpan;$('sameType').value=sameType;
 let found=[];
 function quadrant(r){if(!r.p)return 'Unmapped';let [x,y]=r.p;if(x<-30)return y>=0?'Americas · north':'Americas · south';if(x>=-30&&x<60)return y>=30?'Europe / nearby western Asia':y>=0?'Africa / western Asia · north':'Africa / western Indian Ocean · south';return y>=0?'Asia / Pacific · north':'Indian Ocean / Pacific · south'}
 function draw(){
  const n=Number($('sameYear').value);
  if(!n||n<-3700||n>2026||!Number.isInteger(n)){$('sameStatus').textContent='Enter a valid year from 3700 BCE to 2026 CE (no year zero).';$('sameMap').disabled=true;$('sameRows').innerHTML='';return;}
  sameBase=n;sameSpan=+$('sameSpan').value;sameType=$('sameType').value;
  const eligible=r=>sameType==='All'||timeEvidence(r)===sameType;
  const distance=r=>elapsedYears(dates[r.id],n);
  found=rows.filter(r=>distance(r)<=sameSpan&&eligible(r)).sort((a,b)=>distance(a)-distance(b));
  const groups=new Map();for(const r of found){const k=quadrant(r);if(!groups.has(k))groups.set(k,[]);groups.get(k).push(r)}
  $('sameStatus').textContent=fmt(found.length)+' records around '+shortYear(n)+' · '+groups.size+' approximate geographic bands';
  $('sameMap').disabled=!found.length;
  $('sameRows').innerHTML=[...groups].map(([label,recs])=>'<section class="edge-card"><h3>'+esc(label)+' · '+recs.length+'</h3>'+recs.slice(0,6).map(r=>'<button class="row" data-open="'+r.id+'"><span><small>'+esc(r.date+' · '+r.status)+'</small><strong>'+esc(r.title)+'</strong></span></button>').join('')+(recs.length>6?'<small>Showing 6 closest anchors; Map includes all '+recs.length+'.</small>':'')+'</section>').join('')||'<p>No matching records. Widen the evidence window.</p>';
  $('sameRows').querySelectorAll('[data-open]').forEach(b=>b.onclick=()=>openRecord(b.dataset.open));
 }
 $('sameYear').oninput=$('sameSpan').onchange=$('sameType').onchange=draw;
 $('sameMap').onclick=()=>mapSubset(found,'Time window · '+shortYear(sameBase)+' ±'+sameSpan+'y',null,Math.min(2026,fromIndex(yearIndex(sameBase)+sameSpan)));
 draw();
}
function makers(){
 modal('The makers','<p>Explore instrument builders, workshops, mechanisms and materials with documented evidence.</p><button id="makersMap" class="primary">Map '+discovery.makers.length+' maker records</button><div id="makerList">'+discovery.makers.map(m=>'<article class="edge-card"><small>'+esc(shortYear(dates[m.record])+' · '+m.place+' · '+m.instrument)+'</small><h3>'+esc(m.maker)+'</h3><p>'+esc(m.description)+'</p><p>'+m.sources.map(link).join(' · ')+'</p><button class="quiet" data-open="'+m.record+'">Explore mapped evidence</button></article>').join('')+'</div>');
 $('makersMap').onclick=()=>mapSubset(discovery.makers.map(m=>record(m.record)),'Maker records');
 $('makerList').querySelectorAll('[data-open]').forEach(b=>b.onclick=()=>openRecord(b.dataset.open));
}
choose=id=>openRecord(id);
panel=(r,el)=>{
 const copy=el.querySelector('.copy'), anchor=copy.querySelector('p');
 let html='';
 if(guided){
  const g=guided,w=g.walk,i=w.ids.indexOf(r.id);
  if(i>=0){
   g.i=i;html+='<section class="guide-step"><small class="evidence-tag">'+esc(w.title)+' · '+(i+1)+' / '+w.ids.length+'</small><div class="route-progress" aria-hidden="true">'+w.ids.map((_,n)=>'<span class="'+(n<=i?'visited':'')+'"></span>').join('')+'</div><div class="guide-controls"><button class="quiet" id="guideBack" '+(i===0?'disabled':'')+'>Previous stop</button><button class="primary" id="guideNext" '+(i===w.ids.length-1?'disabled':'')+'>'+(i===w.ids.length-1?'Journey complete':'Next stop →')+'</button></div><button class="quiet" id="guideExit">Exit journey</button></section>';
  }
 }
 if(r.status==='Catalog year'||r.status==='Performance record'){
  html+='<p class="evidence-tag">The year comes from the catalogue. The map shows an approximate locality. Neither establishes where or when this music began.</p>'
 }
 const aud=audioFor(r.id),edges=edgeFor(r.id);
 if(aud.length)html+='<section class="listen-card"><small class="evidence-tag">Listening evidence</small>'+aud.map((m,i)=>'<details class="discovery-detail" '+(m.access==='local'?'open':'')+'><summary><strong>'+esc(m.title)+'</strong><small>'+esc(classification[m.kind])+'</small></summary>'+mediaDetails(m)+'</details>').join('')+'</section>';
 if(edges.length)html+='<button class="quiet context-button" id="edgeOpen">Historical connections · '+edges.length+' →</button>';
 if(html)anchor.insertAdjacentHTML('afterend',html);
 if($('guideBack'))$('guideBack').onclick=()=>openStop(guided.i-1);
 if($('guideNext'))$('guideNext').onclick=()=>openStop(guided.i+1);
 if($('guideExit'))$('guideExit').onclick=resetFocus;
 if($('edgeOpen'))$('edgeOpen').onclick=()=>connections(r.id);
 for(let a of el.querySelectorAll('audio'))a.onplay=()=>{document.querySelectorAll('audio').forEach(x=>{if(x!==a)x.pause()});stop()};
 const match=rows.filter(o=>o!==r&&r.tags.some(t=>o.tags.includes(t)&&t!=='Audio'));
 $('related').onclick=()=>browse(match.length?match:activeRows.filter(o=>o!==r&&o.layer===r.layer));
};
// Record details opened from any catalogue surface use explicit connections.
// A guided record selection also keeps the stop navigation synchronized.
const baseDiscoveryShow=show;
show=()=>{
 baseDiscoveryShow();
 if(guided&&selected&&$('guideNext')){
  mode('Journey · '+(guided.i+1)+'/'+guided.walk.ids.length);
  $('prev').onclick=()=>openStop(guided.i-1);
  $('next').onclick=()=>openStop(guided.i+1);
  $('prev').disabled=guided.i===0;
  $('next').disabled=guided.i===guided.walk.ids.length-1;
 }
};
const originalModal=modal;
modal=(title,body)=>{dialog.querySelectorAll('audio').forEach(a=>a.pause());originalModal(title,body)};
const baseTimeline=timeline;
timeline=()=>{
 baseTimeline();
 $('map').insertAdjacentHTML('beforeend','<div id="modeBadge" hidden><span></span><button id="exitMode" aria-label="Clear discovery filter">×</button></div>');
 $('exitMode').onclick=resetFocus;
 $('routes').textContent='Discover';$('routes').ariaLabel='Discover historical journeys and tools';
 $('routes').onclick=journeys;
 $('listen').onclick=()=>radio();
 $('listen').ariaLabel='Time Travel Radio';
 $('home').onclick=resetFocus;$('clear').onclick=resetFocus;
 // A change to ordinary filters exits curated routes; they are intentionally scoped.
 $('filter').addEventListener('click',()=>{if(focusMode){stopGuide();collection=null;refresh()}},true);
 $('instruments').addEventListener('click',()=>{if(focusMode){stopGuide();collection=null;refresh()}},true);
 $('files').addEventListener('click',()=>{if(focusMode){stopGuide();collection=null;refresh()}},true);
 $('axis').addEventListener('input',()=>{if(guided){stopGuide();collection=null}},true);
 $('axis').addEventListener('keydown',()=>{if(guided){stopGuide();collection=null}},true);
 $('year').addEventListener('click',()=>{if(guided){stopGuide();collection=null}},true);
 $('play').addEventListener('click',()=>{if(guided){stopGuide();collection=null}},true);
 can.addEventListener('pointerdown',()=>guideToken++);can.addEventListener('wheel',()=>guideToken++);
 dialog.addEventListener('close',()=>dialog.querySelectorAll('audio').forEach(a=>a.pause()));
};
