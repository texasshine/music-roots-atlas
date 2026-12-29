from pathlib import Path as P
import json,base64,re,aiatlas
e=P('engine')
def data(b,m):return 'data:'+m+';base64,'+base64.b64encode(b).decode()
w=json.loads(P('world.json').read_text())
aiatlas.validate(w)
from evidence_gate import validate_bundle
validate_bundle(w)
from instrument_index import enrich
enrich(w['records'],json.loads(P('evidence-metadata.json').read_text())['records'])
audio={x.stem:data(x.read_bytes(),'audio/mpeg') for x in sorted(P('clips').glob('*.mp3'))}
h=(e/'index.html').read_text().replace('{{TITLE}}',w['title']).replace('{{DESCRIPTION}}',w['description'])
css=(e/'atlas.css').read_text()+''' audio{width:100%;height:36px;margin:7px 0} .listen{color:#85e8cf;font:600 11px system-ui;letter-spacing:1px;margin-top:12px} #jump{color:#90efcf;border:1px solid #385963;padding:9px;border-radius:12px;margin-top:8px;width:100%;font-size:13px} @media(max-width:720px){main #card{max-height:39dvh}}'''
for a in ['1.ttf','3.ttf']:css=css.replace(a,data((e/a).read_bytes(),'font/ttf'))
h=re.sub('<link rel="icon".*','<style>'+css+'</style>',h).replace('src="mark.svg"','src="'+data(P('lyre.svg').read_bytes(),'image/svg+xml')+'"')
css2="""#hint{display:none}#routes{position:absolute;bottom:12px;left:50%;transform:translateX(-50%);border:1px solid #548e86;border-radius:28px;background:#082027f5;color:#95f6d6;padding:11px 18px;font-size:14px;font-weight:650;white-space:nowrap;box-shadow:0 5px 20px #0006}#jump{display:block;text-align:left;font-size:14px;margin:12px 0}#jump small{display:block;color:#b9c9d9;margin-bottom:5px}#jump:hover,#routes:hover{background:#184147}.copy audio{display:block}.meta{flex-wrap:wrap}.copy p{overflow-wrap:anywhere}#card .copy{display:block}#card .copy p{display:block;overflow:visible}#card .tag{overflow-wrap:anywhere}#countries{font-size:12px}@media(max-width:760px){#routes{bottom:6px;padding:7px 12px;font-size:12px}#card .copy{padding:11px 15px}#card .copy h1{font-size:22px}#card .copy p{margin-top:8px;font-size:14px}#card .meta{font-size:12px}#card .actions{margin-top:8px}}"""
h=h.replace('</style>',css2+'</style>').replace('<div id="hint">','<button id="routes">♫ &nbsp; Follow the sound</button><div id="hint">')
h=h.replace('</style>',P('layout.css').read_text()+P('discovery.css').read_text()+'</style>').replace('<footer>',"""<footer id="chrono"><button id="play" aria-label="Play timeline"><i data-lucide="play"></i></button><div id="stamp"><button id="year" title="Show through 2026"></button><span id="total"></span></div><div id="ruler"><input id="axis" type="range" min="0" max="40000" value="40000" aria-label="Show records through year" aria-describedby="abouttime"><div id="ticks"><span>3700 BCE</span><span>1 CE</span><span>1500</span><span>1900</span><span>2026</span></div></div></footer><div id="oldtime" hidden><span id="abouttime">Uneven time scale. Dates are evidence anchors. Ranges may use an approximate year within the interval. Use arrow keys for single years.</span>""").replace('</footer>\n<dialog','</div>\n<dialog').replace('id="play" title','id="oldplay" title')
import math
wave=''.join(f'<rect x="{i*4}" y="{10-v}" width="4" height="{v*2}"/>' for i in range(160) for v in [round(1+abs(math.sin(.24*i)*math.cos(.055*i))*6+abs(math.sin(i*1.92))*3)])
mask=data(('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 20" preserveAspectRatio="none">'+wave+'</svg>').encode(),'image/svg+xml')
h=h.replace('</style>','html{--wave:url('+mask+')}</style>').replace('</head>','<link rel="icon" href="'+data(P('lyre.svg').read_bytes(),'image/svg+xml')+'"></head>').replace('#060e19','#1c101a').replace('<button id="files">','<button id="listen"><i data-lucide="headphones"></i>Listen</button><button id="files">').replace('>Records</button>','>Archive</button>').replace('AiAtlas home','Music Roots Atlas home')
for name in ['icons'  ,'d3','terrain','globe','atlas']:
 j=(e/(name+'.js')).read_text()
 if name=='terrain':j=j.replace('el*.51+7','el*.86+34').replace('el*.59+18','el*.75+38').replace('w*.52','w*.70').replace('w*.88+5','w*.96+8').replace('im.src=file','im.src='+json.dumps(data((e/'terrain.jpg').read_bytes(),'image/jpeg')))
 if name=='terrain':
  j=j.replace('sea?4+el*.28:el*.34','sea?25+w*.43:el*1.06+48').replace('sea?w*.70:el*.86+34','sea?12+w*.20:el*.68+26').replace('sea?w*.96+8:el*.75+38','sea?25+w*.49:el*.35+24').replace('rim*.48','rim*.88').replace('rim*1.13','rim*.40').replace('+rim;b','+rim*.60;b')
 if name=='atlas':
  j=re.sub(r'\[world,land,borders\]=await .*',lambda m:'[world,land,borders]='+json.dumps([w]+[json.loads((e/(a+'.json')).read_text()) for a in ['land','borders']]),j)
  j=j.replace("function show(){","const clips="+json.dumps(audio)+"\n"+P('trail.js').read_text()+"\nfunction show(){\n $('card').querySelector('audio')?.pause()").replace(' el.scrollTop=0',' el.scrollTop=0').replace(" $('related').onclick=()=>browse(activeRows.filter(x=>x!==r&&(x.layer===r.layer||x.tags.some(t=>r.tags.includes(t)))))"," panel(r,el)").replace("selected=rows.find(r=>r.id===location.hash.slice(1))","selected=rows.find(r=>r.id===location.hash.slice(1))||rows.find(r=>r.id==='bahia');$('routes').onclick=journeys").replace("fmt(activeRows.length-visible.length)+' unmapped'","'15 clips · 13 stories'").replace("rows.filter(r=>!layer||r.layer===layer)","rows.filter(r=>!layer||r.layer===layer)").replace("r.title,r.layer,r.summary","r.title,r.layer,r.summary").replace("esc(r.title)+'</strong>","(clips[r.id]?'♫ ':'')+esc(r.title)+'</strong>").replace("rows=[","rows=[")
  j=j.replace("rows.map(r=>r.layer)","rows.map(r=>r.layer)").replace("list.filter(r=>r.key.includes(query))","list.filter(r=>r.key.normalize('NFD').replace(/[\\u0300-\\u036f]/g,'').includes(query.normalize('NFD').replace(/[\\u0300-\\u036f]/g,'')))").replace("value=""","value=""")
  j=j.replace("Natural Earth and WebGL Earth terrain","<a href=\"https://github.com/theglobaljukebox/cantometrics\">Global Jukebox</a> · <a href=\"https://creativecommons.org/licenses/by/4.0/\">CC BY 4.0</a> · <a href=\"https://data.labs.loc.gov/jukebox/\">National Jukebox</a> · Natural Earth and WebGL Earth terrain")
  for x in e.glob('*.txt'):j=j.replace('href="'+x.name+'"','href="'+data(x.read_bytes(),'text/plain')+'"')
  j=j.replace("||rows.find(r=>r.id==='bahia')","").replace("layer='';period=-1;","layer='';period=-1;until=2026;").replace("period=-1;layer='';","period=-1;layer='';until=2026;").replace("layer=labels[","until=2026;layer=labels[").replace('icons();resize();refresh(true)','icons();resize();timeline()').replace('init().catch', 'const dates='+P('chronology.json').read_text()+';\n'+P('layout.js').read_text()+'\nconst discovery='+P('discovery.json').read_text()+';\n'+P('discovery.js').read_text()+'\ninit().catch').replace("esc(world.description)","esc(world.description)+' The year slider is cumulative with extra space for recent centuries. Ranges enter at a representative year. Catalogue dates can differ from recording dates. Use arrow keys for one-year steps or tap the year to return to 2026.'")
  j=j.replace("layer=labels[","collection=null;layer=labels[").replace("stop();layer='';period=-1;","stop();collection=null;layer='';period=-1;").replace("stop();layer='';period=-1;until=2026;refresh();browse","stop();collection=null;layer='';period=-1;until=2026;refresh();browse").replace("r.layer+' · '+r.precision","r.layer+' · '+r.status+' · '+r.precision").replace("Natural Earth and WebGL Earth terrain",'<a href="https://www.geonames.org/">GeoNames</a> · Natural Earth and WebGL Earth terrain')
  j=j.replace('const families=','const conceptLinks='+P('concept-links.json').read_text()+';\nconst indexTerms='+P('catalogue.json').read_text()+';\nconst families=',1)
 if name=='globe':
  j=j.replace('for(const r of visible)if(r.path)lines','if(!guided)for(const r of visible)if(r.path)lines').replace('let bins=new Map()', 'drawDiscoveryRoutes(lines)\n let bins=new Map()')
  j=j.replace('if(active){', '''if(!selected&&!fast&&zoom<2){
  const names={bahia:'Bahia',jazz:'New Orleans',highlife:'Ghana',moe:'Kolkata',ur:'Ur',laie:'Lāʻie',berlin:'Berlin',pan:'Trinidad',bts:'Seoul region',tonga:'Tonga',techno:'Detroit',fado:'Lisbon',gamelan:'Java'}
  const boxes=[]
  for(const id of Object.keys(names)){
   const m=visible.find(a=>a.id===id)
   if(!m||ca*(cl*m.vx+sl*m.vy)+sa*m.vz<.28)continue
   const [x,y]=ortho(m.point),lx=x,ly=y-13,len=names[id].length*3.7+6
   if(lx-len<10||lx+len>W-49||ly<20||ly>H-15||(lx-len<106&&ly<104)||boxes.some(([a,b,c])=>Math.abs(a-lx)<len+c&&Math.abs(b-ly)<26))continue
   boxes.push([lx,ly,len]);text(names[id],lx,ly,'#f4fbff',slim?11:13)
   if(boxes.length>=(slim?4:8))break
  }
 }
 if(active){''').replace("bts:'Seoul region'","bts:'South Korea'").replace("gamelan:'Java'","gamelan:'Indonesia'")
  j=j.replace('lon=-64;lat=27','lon=-24;lat=20').replace('r===selected?3:1.3','r===selected?3:1.5').replace('#79e5ca90','#f9b568cc').replace('slim?.83:1','slim?1.18:1.15').replace('slim?.413:.423','slim?.433:.428')
  j=j.replace('if(r.path)lines','if(r.path)lines')
  j=j.replace('n>85?10:2.9+Math.log(n)*.91','n>85?7:2.5+Math.log(n)*.65').replace('!fast&&n>5','!fast&&n>20')
  colors={'4fc3fc':'ffb564','2282b5':'ff9f67','114173':'542133','97c6de':'f1bc75','91b2cc':'e6b575','b2ced4':'fbc782','7fbbdc':'f9d09c','c4d9df':'ffdaa1','98c9db':'ffcf81','9cdbf1':'fdd797','59f4ce':'fff1c9','4fffda':'ffbb55','19e6b6':'d88156','83ffda':'ffe499','69f1c6':'ffbd69','0e705c88':'32111e','106053':'361222','0f4d51':'762739','8afddd':'ffcca1','90ffda':'ffcf88','f4fbff':'fff1cf','06111a':'200d18','111c29':'30111f','ffbe63':'fff3d7','2c271f':'a23135','f9b568cc':'ffb3a3'}
  for a,b in colors.items():j=j.replace('#'+a,'#'+b)
  j=j.replace('2.3+Math.log(n)*.86','2.9+Math.log(n)*.91').replace('if(!fast){let halo','if(!fast&&n>5){let halo').replace('if(zoom<1.2){','if(zoom<1.2){for(let d of [4,7,10])circle(X,Y,R+d,null,"#e6ae6b40",.65);')
 h=h.replace('<script src="'+name+'.js"></script>','<script>'+j.replace('</script>','<\\/script>')+'</script>')
h=h.replace('</body>',''.join('<script type="text/plain">'+x.read_text()+'</script>' for x in e.glob('*.txt'))+'</body>')
h=re.sub('<meta name="description" content="[^"]*">','<meta name="description" content="Explore how music travels and changes across cultures, from ancient instruments to global pop. Follow 18 stories and 28 listening references.">\n<meta property="og:type" content="website">\n<meta property="og:title" content="Music Roots Atlas">\n<meta property="og:description" content="Explore how music travels and changes across cultures, from ancient instruments to global pop. Follow 18 stories and 28 listening references.">\n<meta property="og:url" content="https://texasshine.github.io/music-roots-atlas/">\n<meta property="og:image" content="https://texasshine.github.io/music-roots-atlas/music-roots.jpg">\n<meta property="og:image:type" content="image/jpeg">\n<meta property="og:image:width" content="1733">\n<meta property="og:image:height" content="908">\n<meta property="og:image:alt" content="Music Roots Atlas with an illuminated globe and traditional instruments">\n<meta name="twitter:card" content="summary_large_image">\n<meta name="twitter:title" content="Music Roots Atlas">\n<meta name="twitter:description" content="Explore how music travels and changes across cultures, from ancient instruments to global pop. Follow 18 stories and 28 listening references.">\n<meta name="twitter:image" content="https://texasshine.github.io/music-roots-atlas/music-roots.jpg">\n<meta name="twitter:image:alt" content="Music Roots Atlas with an illuminated globe and traditional instruments">',h,count=1)
P('index.html').write_text(h)
