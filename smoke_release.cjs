const fs=require('fs'),vm=require('vm'),assert=require('assert');
const html=fs.readFileSync('index.html','utf8');
const scripts=[...html.matchAll(/<script>([\s\S]*?)<\/script>/g)].map(x=>x[1]);
const noop=()=>{};
for(const [clientWidth,clientHeight] of [[390,844],[844,390],[1366,800]]){
 const elements={};
 const ctx=new Proxy({createImageData:(w,h)=>({data:new Uint8ClampedArray(w*h*4)}),measureText:()=>({width:64}),createRadialGradient:()=>({addColorStop:noop})},{get:(o,k)=>o[k]||noop});
 function element(id=''){
  let str='',text='',val='';
  const e={
   id,clientWidth,clientHeight,offsetHeight:200,offsetWidth:250,getContext:()=>ctx,style:{setProperty:noop},classList:{remove:noop,toggle:noop,add:noop},value:'',children:[],dataset:{},hidden:false,open:false,focus:noop,addEventListener:noop,setAttribute:noop,close(){this.open=false},showModal(){this.open=true},pause:noop,remove:noop,
   get innerHTML(){return str},set innerHTML(s){str=String(s);parse(str)},get textContent(){return text},set textContent(s){text=String(s)},
   querySelector(q){if(q==='audio')return null;return element(q)},querySelectorAll(){return []},
   insertAdjacentHTML(_,s){parse(s);str+=s}
  };return e;
 }
 function parse(h){for(const m of h.matchAll(/\bid="([^"]+)"/g)){elements[m[1]]=element(m[1])};}
 parse(html.split('<script>')[0]);
 const el=id=>elements[id]??(elements[id]=element(id));
 const c=vm.createContext({window:{addEventListener:noop},console,assert,document:{getElementById:el,createElement:element,querySelectorAll:()=>[],querySelector:()=>element(),addEventListener:noop},devicePixelRatio:1,matchMedia:()=>({matches:true}),ResizeObserver:class{observe(){}},Image:class{},requestAnimationFrame:noop,clearTimeout:noop,setTimeout:noop,clearInterval:noop,setInterval:noop,location:{hash:'',pathname:'/',search:''},history:{replaceState:noop},lucide:{createIcons:noop},performance:{now:()=>0}});
 // D3, terrain and actual bundled globe/controller (skip only icon renderer).
 for(let i=1;i<scripts.length;i++)vm.runInContext(scripts[i],c,{filename:'bundle-'+i});
 vm.runInContext(`
 assert.equal(rows.length,5351);
 assert.equal(visible.length,5351);
 assert.equal(tours.length,18);assert(tours.every(t=>t.ids.every(id=>record(id))));
 assert.equal(discovery.relationships.length,26);
 assert.equal(discovery.makers.length,11);
 assert.equal(discovery.media.length,28);
 draw();assert(regions.length>0);
 beginWalk(tours.findIndex(w=>w.title==='From New Orleans to Chicago'));
 assert.equal(selected.id,'jazz');assert.equal(visible.length,1);assert.equal(until,1895);
 openStop(1);assert.equal(visible.length,2);assert.equal(selected.id,'chicago');assert.equal(until,1922);
 let count=0;drawDiscoveryRoutes(()=>count++);assert.equal(count,1);
 openStop(2);assert.equal(visible.length,3);assert.equal(selected.id,'hot');
 resetFocus();assert.equal(visible.length,5351);assert(!guided);
 beginWalk(tours.findIndex(w=>w.title==='The pipa and the oud'));openStop(4);
 count=0;drawDiscoveryRoutes(()=>count++);assert.equal(count,0);
 resetFocus();
 radio();assert($('radioCount').textContent.includes('28 entries'));
 for(const [k,n] of [['A',15],['B',2],['C',3],['D',8]]){
  $('radioClass').value=k;$('radioClass').onchange();assert($('radioCount').textContent.startsWith(n+' entries'));
 }
 $('radioClass').value='All';$('radioClass').onchange();
 $('radioSearch').value='Christofori';$('radioSearch').oninput();assert($('radioCount').textContent.startsWith('0 entries'));
 $('radioSearch').value='Cristofori';$('radioSearch').oninput();assert($('radioCount').textContent.startsWith('2 entries'));
 compareListening();$('compareA').value=0;$('compareB').value=1;$('compareA').onchange();
 assert($('compareResult').innerHTML.includes('Represented:'));
 assert.equal(rows.filter(r=>timeEvidence(r)==='Depictions and documents').length,10);
 assert.equal(rows.filter(r=>timeEvidence(r)==='Accessories, reproductions and toys').length,6);
 assert.equal(rows.filter(r=>r.instruments).length,1173);
 assert.equal(namesOf(record('song605')).join(','),'Banjo');
 assert.equal(namesOf(record('song232'))[0],'Mbira');
 assert(namesOf(record('song3605')).includes('Balafon'));
 directory('Balafon');assert($('iline').innerHTML.includes('Song for a Rich Man'));
 directory('Mbira');assert($('iline').innerHTML.includes('Mbira'));
 directory('Accordion');$('evidence').selectedIndex=4;$('evidence').onchange();
 assert($('iline').innerHTML.includes('daguerreotype'));
 $('evidence').selectedIndex=2;$('evidence').onchange();assert(!$('iline').innerHTML.includes('daguerreotype'));
 catalogue('Tar');
 const conceptRows=(key,path)=>dictionary.find(x=>x.key===key&&x.path===path).records;
 assert(conceptRows('marimba','Xylophones').some(r=>r.id==='song3221'));
 assert(conceptRows('rabab','Lutes').some(r=>r.id==='met500716'));
 assert(!dictionary.some(x=>x.key==='piano'&&x.records.some(r=>['song232','met501621','met501772','met504291'].includes(r.id))));
 assert(!dictionary.some(x=>x.records.some(r=>r.id==='met504211')));
 assert.equal(conceptRows('tar','Drums').length,5);
 assert.equal(conceptRows('tar','Lutes').length,4);
 assert(conceptRows('tar','Lutes').every(x=>x.layer==='Strings'));
 assert(conceptRows('tar','Drums').every(x=>x.layer==='Percussion'));
 assert.equal(conceptRows('rabab','Fiddles')[0].id,'met500578');
 assert.equal(conceptRows('dulcimer','Zithers').length,0);
 assert.equal(conceptRows('duduk','Flutes').length,2);
 assert.equal(conceptRows('duduk','Oboes')[0].id,'duduk');
 assert(!dictionary.some(x=>x.ambiguous&&x.records.some(r=>!conceptLinks.assignments[x.key][r.id])));
 assert.equal(elapsedYears(-1,1),1);
 assert.equal(elapsedYears(-10,1),10);
 for(let y=-3700;y<=2026;y++)if(y)assert.equal(valueYear(yearValue(y)),y);
 assert.equal(rows.filter(r=>timeEvidence(r)==='Catalogue years').length,135);
 simultaneous();$('sameYear').value='1950';$('sameSpan').value='250';$('sameType').value='Catalogue years';$('sameYear').oninput();$('sameMap').onclick();
 assert.equal(visible.length,135);assert(visible.every(r=>r.status==='Catalog year'));resetFocus();
 simultaneous();$('sameYear').value='1750';$('sameSpan').value='25';$('sameType').value='All';$('sameYear').oninput();
 assert($('sameStatus').textContent.includes('records around 1750'));$('sameMap').onclick();
 assert(visible.length>0&&visible.every(r=>Math.abs(dates[r.id]-1750)<=25));resetFocus();
 makers();$('makersMap').onclick();assert.equal(visible.length,11);resetFocus();
 connections('cristofori');assert($('edgeList').innerHTML.includes('hammer keyboard'));
 openRecord('cremona');assert.equal(selected.id,'cremona');
 draw();
 `,c);
 console.log('PASS simulated controller + canvas '+clientWidth+'x'+clientHeight);
}
