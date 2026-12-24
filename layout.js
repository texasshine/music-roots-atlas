const stage=$('stage'),card=$('card'),axis=$('axis'),vertical=matchMedia('(max-width: 760px) and (orientation:portrait)')
const anchors=[-3700,1,1500,1900,2026], labelYear=y=>y<0?-y+' BCE':String(y)
let until=2026, opened=!!location.hash, homeLon=-24
const valueYear=v=>{let k=Math.min(3,Math.floor(v/10000));return Math.round(anchors[k]+(anchors[k+1]-anchors[k])*(v-k*10000)/10000)||1}
function yearValue(y){
 let k=0;while(k<3&&y>anchors[k+1])k++
 return k*10000+Math.round(10000*(y-anchors[k])/(anchors[k+1]-anchors[k]))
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
 activeRows=rows.filter(r=>(!layer||r.layer===layer)&&(period<0||r.periods.includes(period))&&dates[r.id]<=until)
 visible=activeRows.filter(r=>r.p)
 if(!activeRows.includes(selected)){selected=null;if(opened)hideCard()}
 if(focus&&selected)center(selected,1)
 $('ft').textContent=layer||period>=0?'Filtered':'Filters'
 $('clear').hidden=!layer&&period<0
 readout();show()
}
function seek(y){
 until=y;period=-1;refresh()
}
function timeline(){
 $("listen").onclick=()=>{stop();until=2026;period=-1;layer='';refresh();browse(rows.filter(r=>clips[r.id]));document.querySelector('.topbar h2').textContent='Listen · Archive recordings'}
 if(!selected){opened=false;homePosition()}
 $('expand').onclick=()=>{if(opened)hideCard();else if(activeRows.length)pick(activeRows[0]);else layers()}
 $('globe').onclick=()=>{hideCard();homePosition()}
 $('home').onclick=()=>{stop();hideCard();layer='';homePosition();seek(2026)}
 $('clear').onclick=()=>{stop();layer='';seek(2026)}
 $('year').onclick=()=>{stop();seek(2026)}
 axis.oninput=()=>{stop();seek(valueYear(+axis.value))}
 axis.onkeydown=e=>{
  let d={ArrowLeft:-1,ArrowRight:1,ArrowUp:1,ArrowDown:-1}[e.key]
  if(d){e.preventDefault();stop();let n=until+d;seek(clamp(n||d,-3700,2026))}
 }
 $('play').onclick=()=>{
  if(clock)return stop()
  let years=[...new Set(rows.filter(r=>!layer||r.layer===layer).map(r=>dates[r.id]))].sort((a,b)=>a-b)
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
}
