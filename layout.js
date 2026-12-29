const families=['Strings','Winds','Brass & lip reeds','Percussion','Keyboards','Electronic']
let collection=null
function directory(start='',allowed=null){
 const all=rows.filter(r=>(families.includes(r.layer)||r.layer==='Museum objects')&&(!allowed||allowed.has(r.id)))
 modal('Instruments','<button class="quiet" id="az">A–Z catalogue · dates & connections →</button><div id="families"></div><input class="input" id="iname" type="search" placeholder="Try harpsichord, lute, trumpet…" aria-label="Instrument name"><select id="evidence" aria-label="Evidence type"><option>All evidence</option><option>History & design</option><option>Objects</option><option>Performances</option><option>Depictions and documents</option><option>Accessories, reproductions and toys</option></select><button class="primary" id="mapList"></button><div id="iline"></div>')
 let f='',result=[],limit=40
 $('az').onclick=()=>catalogue($('iname').value)
 $('iname').value=start
 if(allowed){$('iname').readOnly=true;$('iname').title='Selected catalogue concept. Open A–Z to change.'}
 $('families').innerHTML=['All',...families].map(v=>'<button class="quiet">'+v+'</button>').join('')
 const normalize=v=>v.normalize('NFD').replace(/[\u0300-\u036f]/g,'').toLowerCase()
 function draw(){
  const q=normalize($('iname').value.trim()),k=$('evidence').selectedIndex,exact=q&&all.some(r=>namesOf(r).some(n=>fold(n)===q))
  result=all.filter(r=>{
   const kind=r.objectKind==='Depiction or document'?4:r.objectKind?5:r.status==='Object date'?2:['Performance record','Recorded','Musical use'].includes(r.status)?3:1
   const multi=r.status==='Performance record'
   return (!k||kind===k)&&(!f||r.layer===f||(multi&&r.instruments.some(i=>i.layer===f)))&&(!q||(exact?namesOf(r).some(t=>normalize(t)===q):normalize(r.title+' '+namesOf(r).join(' ')).split(/[^a-z0-9]+/).some((_,i,a)=>a.slice(i).join(' ').startsWith(q))))
  })
  for(let b of $('families').children)b.setAttribute('aria-pressed',b.textContent===(f||'All'))
  $('mapList').textContent='Map '+fmt(result.length)+' records →';$('mapList').disabled=!result.length
  $('iline').innerHTML=result.slice(0,limit).map((r,i)=>'<button class="row" data-num="'+i+'"><span><small>'+esc(r.date+' · '+evidenceLabel(r))+'</small><strong>'+esc(r.title)+'</strong><small>'+esc(namesOf(r).join(', ')+' · '+r.sources[0].label)+'</small></span></button>').join('')+(result.length>limit?'<button class="quiet" id="further">More records</button>':'')
  if($('further'))$('further').onclick=()=>{limit+=50;draw()}
 }
 function mapIt(i){
  dialog.close();hideCard();layer='';period=-1;until=2026;collection=new Set(result)
  refresh();if(i!=null)pick(result[i]);else if(result.length)center(result[0],1)
 }
 $('families').onclick=e=>{if(e.target.tagName==='BUTTON'){f=e.target.textContent==='All'?'':e.target.textContent;limit=40;draw()}}
 $('iname').oninput=$('evidence').onchange=()=>{limit=40;draw()}
 $('mapList').onclick=()=>mapIt(null)
 $('iline').onclick=e=>{let b=e.target.closest('[data-num]');if(b)mapIt(+b.dataset.num)}
 draw()
}
const stage=$('stage'),card=$('card'),axis=$('axis'),vertical=matchMedia('(max-width: 760px) and (orientation:portrait)')
// Historical numbering has no year zero. Convert before measuring elapsed time.
const yearIndex=y=>y<0?y+1:y
const fromIndex=i=>i<=0?i-1:i
const elapsedYears=(a,b)=>Math.abs(yearIndex(a)-yearIndex(b))
const anchors=[-3700,1,1500,1900,2026], labelYear=y=>y<0?-y+' BCE':String(y)
let until=2026, opened=!!location.hash, homeLon=-24
const valueYear=v=>{let k=Math.min(3,Math.floor(v/10000));return fromIndex(Math.round(yearIndex(anchors[k])+(yearIndex(anchors[k+1])-yearIndex(anchors[k]))*(v-k*10000)/10000))}
function yearValue(y){
 let k=0;while(k<3&&y>anchors[k+1])k++
 return k*10000+Math.round(10000*(yearIndex(y)-yearIndex(anchors[k]))/(yearIndex(anchors[k+1])-yearIndex(anchors[k])))
}
function hideCard(){
 opened=false;card.querySelector('audio')?.pause();card.hidden=true;selected=null
 history.replaceState(null,'',location.pathname+location.search);resize()
}
const originalPick=pick,originalShow=show
pick=(r,fly=true)=>{stop();opened=true;originalPick(r,fly);resize()}
show=()=>{
 card.hidden=!opened||!selected
 if(card.hidden){card.querySelector('audio')?.pause();render();return}
 originalShow()
 if(families.includes(selected.layer)){
  const n=namesOf(selected)[0]
  const jump=$('jump')
  if(jump&&!tour)jump.remove()
  card.querySelector('.copy p').insertAdjacentHTML('afterend','<button id="trace" class="quiet">Trace '+esc(n)+' →</button>')
  const key=fold(n), assignments=conceptLinks.assignments[key]
  const concept=assignments?.[selected.id]
  const allowed=concept?new Set(Object.keys(assignments).filter(id=>assignments[id]===concept)):null
  $('trace').onclick=()=>assignments&&!concept?catalogue(n):directory(n,allowed)
  $('related').onclick=$('trace').onclick
 }
 card.querySelector('.sideNav').insertAdjacentHTML('beforeend','<button class="square" id="dismiss" aria-label="Close information">✕</button>')
 $('dismiss').onclick=hideCard
 card.insertAdjacentHTML('afterbegin','<button id="grip" aria-label="Resize information panel" title="Drag to resize or use arrow keys"></button>')
 const grip=$('grip')
 const length=()=>vertical.matches?card.offsetHeight:card.offsetWidth
 function adjust(n){
  let mobile=vertical.matches
  stage.style.setProperty(mobile?'--sheet':'--panel',clamp(n,mobile?112:245,(mobile?stage.clientHeight:stage.clientWidth)*.64)+'px')
 }
 grip.onpointerdown=e=>{
  grip.setPointerCapture(e.pointerId)
  let y=e.clientY,x=e.clientX,s=length()
  grip.onpointermove=m=>adjust(s+(vertical.matches?y-m.clientY:m.clientX-x))
 }
 grip.onlostpointercapture=()=>grip.onpointermove=null
 grip.onkeydown=e=>{if(e.key.startsWith('Arrow')){e.preventDefault();adjust(length()+(['ArrowUp','ArrowRight'].includes(e.key)?24:-24))}}
}
function readout(){
 $('year').textContent=labelYear(until)
 $("year").classList.toggle('bce',until<0)
 $('total').textContent=visible.length+' mapped'
 axis.value=yearValue(until);axis.setAttribute('aria-valuetext',labelYear(until))
 axis.style.setProperty('--pos',axis.value/400+'%')
}
refresh=(focus=false)=>{
 activeRows=rows.filter(r=>((!collection||collection.has(r))&&(!layer||r.layer===layer))&&(period<0||r.periods.includes(period))&&dates[r.id]<=until)
 visible=activeRows.filter(r=>r.p)
 if(!activeRows.includes(selected)){selected=null;if(opened)hideCard()}
 if(focus&&selected)center(selected,1)
 $('ft').textContent=collection||layer||period>=0?'Filtered':'Filters'
 $('clear').hidden=!collection&&!layer&&period<0
 readout();show()
}
function seek(y){
 until=y;period=-1;refresh()
}
function timeline(){
 $('map').insertAdjacentHTML('beforeend','<button id="instruments">Instruments</button>')
 $('instruments').onclick=()=>directory()

 $("listen").onclick=()=>{stop();collection=null;until=2026;period=-1;layer='';refresh();browse(rows.filter(r=>clips[r.id]));document.querySelector('.topbar h2').textContent='Listen · Archive recordings'}
 if(!selected){opened=false;homePosition()}
 $('expand').onclick=()=>{if(opened)hideCard();else if(activeRows.length)pick(activeRows[0]);else layers()}
 $('globe').onclick=()=>{hideCard();homePosition()}
 $('home').onclick=()=>{stop();collection=null;hideCard();layer='';homePosition();seek(2026)}
 $('clear').onclick=()=>{stop();collection=null;layer='';seek(2026)}
 $('year').onclick=()=>{stop();seek(2026)}
 axis.oninput=()=>{stop();seek(valueYear(+axis.value))}
 axis.onkeydown=e=>{
  let d={ArrowLeft:-1,ArrowRight:1,ArrowUp:1,ArrowDown:-1}[e.key]
  if(d){e.preventDefault();stop();let n=fromIndex(yearIndex(until)+d);seek(clamp(n,-3700,2026))}
 }
 $('play').onclick=()=>{
  if(clock)return stop()
  let years=[...new Set(rows.filter(r=>(!collection||collection.has(r))&&(!layer||r.layer===layer)).map(r=>dates[r.id]))].sort((a,b)=>a-b)
  let i=years.findIndex(y=>y>until);if(i<0)i=0
  function tick(){if(i>=years.length){seek(2026);stop();return}seek(years[i++])}
  $('play').innerHTML=icon('pause');$('play').ariaLabel='Pause timeline';icons()
  tick();clock=setInterval(tick,520)
 }
 $('routes').innerHTML='♫ &nbsp; Explore'
 $('routes').ariaLabel='Explore · Follow the sound'
 $('routes').onclick=journeys
 $('expand').innerHTML=icon('info');$('expand').title='Information';$('expand').ariaLabel='Information'
 document.addEventListener('keydown',e=>{if(e.key==='Escape'&&!dialog.open&&opened)hideCard()})
 icons();refresh(true)
 $("files").textContent="A–Z";$("files").onclick=()=>catalogue();if(wantIndex)catalogue()
}

const fold=s=>s.normalize('NFD').replace(/[\u0300-\u036f]/g,'').toLowerCase().trim()
const namesOf=r=>r.instruments?r.instruments.map(i=>i.name):[r.tags[0]]
const evidenceLabel=r=>r.objectKind||r.status
const story=r=>!['Performance record','Catalog year','Object date'].includes(r.status)
const paths=[
 ['Oud','Lute','Pipa'],['Harpsichord','Piano'],['Tuba','Ophicleide','Trumpet'],['Tabla','Sitar','Sarod'],['Theremin','Synthesizer'],['Shamisen','Sanxian','Koto'],['Guitar','Steel guitar'],['Clarinet','Saxophone','Oboe','Flute'],['Violin','Viola','Cello','Double bass'],['Steelpan','Angklung','Marimba']
]
const wantIndex=location.hash==='#catalogue'
let dictionary
function catalogue(start=''){
 if(!dictionary){
  const datesByName=new Map()
  for(const r of rows.filter(r=>families.includes(r.layer)||r.layer==='Museum objects'&&!r.objectKind))for(const n of new Set(namesOf(r))){
   if(r.unresolvedTerm===n)continue
   const k=fold(n)
   if(!datesByName.has(k))datesByName.set(k,[])
   datesByName.get(k).push(r)
  }
  dictionary=indexTerms.map(([n,alt,f,path,id,type,codes])=>{
   const group=type==='Classification'||type==='Parts'?type:'Names'
   const key=fold(n)
   const ambiguous=Object.hasOwn(conceptLinks.candidates,key)
   const records=group==='Names'?(datesByName.get(key)||[]).filter(r=>!ambiguous||conceptLinks.assignments[key]?.[r.id]===id):[]
   const family=/idiophone|membranophone|percussion|mirliton/i.test(f)?'Percussion':/string|chordophone/i.test(f)?'Strings':/wind|aerophone/i.test(f)?'Winds':/brass/i.test(f)?'Brass':/keyboard/i.test(f)?'Keyboards':/electro/i.test(f)?'Electronic':'Other'
   const url=id.startsWith('https:')?id:'https://vocabulary.mimo-international.com/'+(id[0]==='m'?'InstrumentsKeywords':'HornbostelAndSachs')+'/en/page/'+id.slice(1)
   return {n,key,alt,f,path,codes,url,type,group,family,ambiguous,records,stories:records.filter(story),search:fold([n,...alt,...codes].join(' '))}
  })
 }
 modal('Instrument catalogue',`<div id="shelf"><input class="input" id="term" type="search" placeholder="Name, translation or class number" aria-label="Find an instrument">
 <div class="pair"><select aria-label="Catalogue" id="kind"><option>Names</option><option>Parts</option><option>Classification</option></select><select id="coverage" aria-label="Coverage"><option>All entries</option><option>Dated records</option><option>History & use</option><option>Needs dates</option></select>
 <select id="family" aria-label="Family"><option>All families</option><option>Strings</option><option>Winds</option><option>Brass</option><option>Percussion</option><option>Keyboards</option><option>Electronic</option><option>Other</option></select><select id="letter" aria-label="Initial"><option>A–Z</option>${Array.from('ABCDEFGHIJKLMNOPQRSTUVWXYZ',x=>'<option>'+x+'</option>').join('')}</select></div>
 <p id="catCount"></p><div id="entries"></div></div>`)
 $('term').value=start
 let limit=35,found=[]
 function draw(){
  const q=fold($('term').value),k=$('coverage').selectedIndex
  found=dictionary.filter(x=>x.group===$('kind').value&&(!k||(k===1?x.records.length:k===2?x.stories.length:!x.records.length))&&(!$('letter').selectedIndex||x.key.startsWith($('letter').value.toLowerCase()))&&(!$('family').selectedIndex||x.family===$('family').value)&&x.search.includes(q))
  if(q){const score=x=>x.key===q?0:x.alt.some(s=>fold(s)===q)?1:x.key.startsWith(q)?2:3;found.sort((a,b)=>score(a)-score(b))}
  const num=found.filter(x=>x.records.length).length
  $('catCount').textContent=fmt(found.length)+' entries'+($('kind').selectedIndex?' · Reference terms':' · '+fmt(num)+' with dated matches. Dates identify evidence. Names can overlap across traditions.')
  $('entries').innerHTML=found.slice(0,limit).map((x,i)=>`<details><summary>${esc(x.n)}<small>${esc([x.f,x.path].filter(Boolean).join(' · '))}</small>${x.records.length?'<small class="gold">'+esc(x.records[0].date)+' · '+fmt(x.records.length)+(x.records.length===1?' record':' records')+'</small>':''}</summary><div data-i="${i}"></div></details>`).join('')+(found.length>limit?'<button id="nextTerms" class="quiet">Show more</button>':'')
  if($('nextTerms'))$('nextTerms').onclick=()=>{limit+=40;draw()}
  for(const d of $('entries').querySelectorAll('details'))d.ontoggle=()=>{
   let box=d.lastElementChild,x=found[+box.dataset.i]
   if(!d.open||box.childElementCount||!x)return
   const pending=x.ambiguous?Object.entries(conceptLinks.assignments[x.key]||{}).filter(([,v])=>!v).map(([id])=>id):[]
   const a=x.records
   let samples=[...new Set([a[0],...x.stories.slice(0,3),a.find(r=>r.status==='Performance record'),a.at(-1)].filter(Boolean))].sort((a,b)=>dates[a.id]-dates[b.id])
   const manual=paths.find(p=>p.includes(x.n))
   const near=dictionary.filter(y=>y.n!==x.n&&y.records.length&&x.group==='Names'&&x.path&&x.path===y.path&&x.f===y.f).sort((b,c)=>c.stories.length-b.stories.length||c.records.length-b.records.length)
   const links=manual||near.slice(0,3).map(y=>y.n)
   const lead=near.find(y=>y.stories.length)
   const connected=a.find(r=>edgeFor(r.id).length)
   const context=(!x.stories.length&&lead)?'<p>In the same museum category · '+esc(x.path)+'</p><button class="row" data-id="'+lead.stories[0].id+'"><span><small>'+esc(lead.n+' · '+lead.stories[0].date)+'</small>'+esc(lead.stories[0].summary)+'</span></button>':''
   box.innerHTML=(a.length?'<button class="primary" data-go="'+esc(x.n)+'">Trace '+fmt(a.length)+(a.length===1?' record':' records')+' →</button>'+samples.map(r=>'<button class="row" data-id="'+esc(r.id)+'"><span><small>'+esc(evidenceLabel(r)+' · '+r.date)+'</small><strong>'+esc(r.title)+'</strong>'+esc(r.summary)+'</span></button>').join(''):x.group==='Names'?(x.ambiguous?'<p>Shared name. No dated record has been assigned to this meaning yet.</p>':'<p>No dated match yet.</p>'):'')+
    (pending.length?'<button class="quiet" data-unassigned="yes">Unclassified name matches · '+pending.length+'</button>':'')+
    context+(links.length?'<p>Compare instruments</p>'+links.filter(n=>n!==x.n).map(n=>'<button class="quiet" data-compare="'+esc(n)+'">'+esc(n)+'</button>').join(''):'')+
    (x.alt.length?'<p>Other labels · '+esc(x.alt.join(' · '))+'</p>':'')+(x.codes.length?'<p>'+esc(x.codes.join(' · '))+'</p>':'')+'<p><a target="_blank" rel="noopener noreferrer" href="'+esc(x.url)+'">'+({Supplement:'Wikipedia contributors',Atlas:'Atlas source',Classification:'Hornbostel–Sachs'}[x.type]||'MIMO')+' ↗</a></p>'
   if(connected)box.insertAdjacentHTML('beforeend','<button class="quiet" data-graph="'+esc(connected.id)+'">Sourced historical connections →</button>')
   box.onclick=e=>{
    const b=e.target.closest('button')?.dataset
    if(b?.unassigned)directory(x.n,new Set(pending))
    if(b?.graph)connections(b.graph)
    if(b?.go)directory(b.go,x.ambiguous?new Set(a.map(r=>r.id)):null)
    if(b?.compare)catalogue(b.compare)
    if(b?.id){dialog.close();hideCard();collection=null;layer='';period=-1;until=2026;refresh();pick(rows.find(r=>r.id===b.id))}
   }
  }
  if(start&&found[0]?.key===fold(start))$('entries').firstElementChild.open=true
 }
 for(let id of ['term','kind','letter','family','coverage'])$(id).oninput=()=>{start='';limit=35;if(id==='kind'){$('coverage').selectedIndex=0;$('coverage').disabled=!!$('kind').selectedIndex;$('family').selectedIndex=0;$('term').value='';$('letter').selectedIndex=0}draw()}
 draw()
}
