from pathlib import Path as P
import json,base64,re,aiatlas
e=P('engine')
def data(b,m):return 'data:'+m+';base64,'+base64.b64encode(b).decode()
w=json.loads(P('world.json').read_text())
aiatlas.validate(w)
audio={x.stem:data(x.read_bytes(),'audio/mpeg') for x in P('clips').glob('*.mp3')}
h=(e/'index.html').read_text().replace('{{TITLE}}',w['title']).replace('{{DESCRIPTION}}',w['description'])
css=(e/'atlas.css').read_text()+''' audio{width:100%;height:36px;margin:7px 0} .listen{color:#85e8cf;font:600 11px system-ui;letter-spacing:1px;margin-top:12px} #jump{color:#90efcf;border:1px solid #385963;padding:9px;border-radius:12px;margin-top:8px;width:100%;font-size:13px} @media(max-width:720px){main #card{max-height:39dvh}}'''
for a in ['1.ttf','3.ttf']:css=css.replace(a,data((e/a).read_bytes(),'font/ttf'))
h=re.sub('<link rel="icon".*','<style>'+css+'</style>',h).replace('src="mark.svg"','src="'+data((e/'mark.svg').read_bytes(),'image/svg+xml')+'"')
css2="""#hint{display:none}#routes{position:absolute;bottom:12px;left:50%;transform:translateX(-50%);border:1px solid #548e86;border-radius:28px;background:#082027f5;color:#95f6d6;padding:11px 18px;font-size:14px;font-weight:650;white-space:nowrap;box-shadow:0 5px 20px #0006}#jump{display:block;text-align:left;font-size:14px;margin:12px 0}#jump small{display:block;color:#b9c9d9;margin-bottom:5px}#jump:hover,#routes:hover{background:#184147}.copy audio{display:block}.meta{flex-wrap:wrap}.copy p{overflow-wrap:anywhere}#card .copy{display:block}#card .copy p{display:block;overflow:visible}#card .tag{overflow-wrap:anywhere}#countries{font-size:12px}@media(max-width:760px){#routes{bottom:6px;padding:7px 12px;font-size:12px}#card .copy{padding:11px 15px}#card .copy h1{font-size:22px}#card .copy p{margin-top:8px;font-size:14px}#card .meta{font-size:12px}#card .actions{margin-top:8px}}"""
h=h.replace('</style>',css2+'</style>').replace('<div id="hint">','<button id="routes">♫ &nbsp; Follow the sound</button><div id="hint">')
for name in ['icons','d3','terrain','globe','atlas']:
 j=(e/(name+'.js')).read_text()
 if name=='terrain':j=j.replace('im.src=file','im.src='+json.dumps(data((e/'terrain.jpg').read_bytes(),'image/jpeg')))
 if name=='atlas':
  j=re.sub(r'\[world,land,borders\]=await .*',lambda m:'[world,land,borders]='+json.dumps([w]+[json.loads((e/(a+'.json')).read_text()) for a in ['land','borders']]),j)
  j=j.replace("function show(){","const clips="+json.dumps(audio)+"\n"+P('trail.js').read_text()+"\nfunction show(){\n $('card').querySelector('audio')?.pause()").replace(' el.scrollTop=0',' el.scrollTop=0').replace(" $('related').onclick=()=>browse(activeRows.filter(x=>x!==r&&(x.layer===r.layer||x.tags.some(t=>r.tags.includes(t)))))"," panel(r,el)").replace("selected=rows.find(r=>r.id===location.hash.slice(1))","selected=rows.find(r=>r.id===location.hash.slice(1))||rows.find(r=>r.id==='bahia');$('routes').onclick=journeys").replace("fmt(activeRows.length-visible.length)+' unmapped'","'15 clips · 13 stories'").replace("rows.filter(r=>!layer||r.layer===layer)","rows.filter(r=>!layer||r.layer===layer)").replace("r.title,r.layer,r.summary","r.title,r.layer,r.summary").replace("esc(r.title)+'</strong>","(clips[r.id]?'♫ ':'')+esc(r.title)+'</strong>").replace("rows=[","rows=[")
  j=j.replace("rows.map(r=>r.layer)","rows.map(r=>r.layer)").replace("list.filter(r=>r.key.includes(query))","list.filter(r=>r.key.normalize('NFD').replace(/[\\u0300-\\u036f]/g,'').includes(query.normalize('NFD').replace(/[\\u0300-\\u036f]/g,'')))").replace("value=""","value=""")
  j=j.replace("Natural Earth and WebGL Earth terrain","<a href=\"https://github.com/theglobaljukebox/cantometrics\">Global Jukebox</a> · <a href=\"https://creativecommons.org/licenses/by/4.0/\">CC BY 4.0</a> · <a href=\"https://data.labs.loc.gov/jukebox/\">National Jukebox</a> · Natural Earth and WebGL Earth terrain")
  for x in e.glob('*.txt'):j=j.replace('href="'+x.name+'"','href="'+data(x.read_bytes(),'text/plain')+'"')
 if name=='globe':j=j.replace('if(r.path)lines','if(r.path&&r===selected)lines')
 h=h.replace('<script src="'+name+'.js"></script>','<script>'+j.replace('</script>','<\\/script>')+'</script>')
h=h.replace('</body>',''.join('<script type="text/plain">'+x.read_text()+'</script>' for x in e.glob('*.txt'))+'</body>')
P('index.html').write_text(h)
