const walks=[
 ['Samba travels to Rio','Migration','bahia rio'],
 ['Hawaiian guitar abroad','Records & testimony','laie 133091 11913 15050 15111 15113 moe'],
 ['From New Orleans to Chicago','Musicians on the move','jazz chicago hot'],
 ['The banjo across the Atlantic world','History & listening','banjo plantation 260844'],
 ['Music before recordings','Compare evidence','meg ur akkad tune greece'],
 ['The pipa and the oud','Compare two lute histories','pipa clay oud lute oudnow'],
 ['One voice, many voices','Compare techniques','kh aka georgia iso veda'],
 ['Stage to record','Compare performance settings','elche opera pansori 117558'],
 ['Dance across the Americas','Compare rhythms','tango 260844 buena cuba vallenato merengue reggae'],
 ['From cylinders to discs','Recording technology','edison 209656 126684 126696 128743 275361 itunes'],
 ['Metal that sings','Compare instruments','pan mbira gamelan'],
 ['Clubs, parties and radio','Compare scenes','herc techno amapiano berlin'],
 ['Global pop','International circulation','bts burna bunny']
].map(([title,kind,ids])=>({title,kind,ids:ids.split(' ')}))
function choose(id){
 stop();layer='';period=-1;selected=rows.find(r=>r.id===id);refresh();pick(selected)
}
function journeys(){
 modal('Follow the sound','<p>Choose a story or compare sounds. A comparison does not imply shared ancestry. Lines connect places schematically.</p><button class="primary" id="listenAll">Listen · 15 archive clips</button>'+walks.map((w,i)=>'<button data-tour="'+i+'" class="row"><span><strong>'+w.title+'</strong><small>'+w.kind+' · '+w.ids.length+' stops</small></span></button>').join(''))
 $('listenAll').onclick=()=>{stop();layer='';period=-1;refresh();browse(rows.filter(r=>clips[r.id]))}
 document.querySelectorAll('[data-tour]').forEach(b=>b.onclick=()=>{tour=walks[+b.dataset.tour];choose(tour.ids[0])})
}
let tour=walks[0]
function panel(r,el){
 if(!tour?.ids.includes(r.id))tour=walks.find(w=>w.ids.includes(r.id))
 const nxt=tour?tour.ids[(tour.ids.indexOf(r.id)+1)%tour.ids.length]:null
 const match=rows.filter(o=>o!==r&&r.tags.some(t=>o.tags.includes(t)&&t!=='Audio'))
 const dest=rows.find(o=>o.id===nxt)||match.find(o=>o.date.split(' · ')[0]!==r.date.split(' · ')[0])||match[0]
 const clip=clips[r.id]
 el.querySelector('.meta').insertAdjacentHTML('afterend',clip?'<div class="listen">LIBRARY OF CONGRESS · 00:08–00:28</div><audio aria-label="Archive excerpt" controls preload="metadata" src="'+clip+'"></audio>':'')
 if(clip)el.querySelector('audio').onplay=()=>stop()
 if(dest){
 el.querySelector('p').insertAdjacentHTML('afterend','<button id="jump"><small>'+(tour?tour.kind+' · '+(tour.ids.indexOf(r.id)+1)+' / '+tour.ids.length:'Compare related evidence')+'</small>'+esc(dest.title)+' →</button>')
 $('jump').onclick=()=>choose(dest.id)
 }
 $('related').onclick=()=>{if(match.length){period=-1;layer='';refresh();browse(match)}else browse(activeRows.filter(o=>o!==r&&o.layer===r.layer))}
}
