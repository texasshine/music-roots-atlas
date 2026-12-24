"""AiAtlas 1.0. Python 3.10+. No libraries required for building."""
import argparse, json, html, re, math, shutil, tempfile, subprocess, sys
from pathlib import Path
from urllib.parse import urlparse
ROOT=Path(__file__).resolve().parent
ASSETS='1.ttf 3.ttf atlas.css atlas.js borders.json d3-license.txt d3.js dmsans.txt globe.js icons.js index.html land.json lucide-icons-license.txt mark.svg terrain-small.jpg terrain.jpg terrain.js'.split()
def need(test,msg):
 if not test:raise ValueError(msg)
def validate(w):
 need(set(w)=={'version','title','description','periods','records'} and w['version']==1,'Invalid world keys or version')
 text=lambda s:isinstance(s,str) and bool(s.strip())
 need(text(w['title']) and text(w['description']),'Missing title or scope')
 periods=w['periods']
 need(isinstance(periods,list) and 0<len(periods)<=120 and all(map(text,periods)) and len(set(periods))==len(periods),'Expected 1–120 distinct periods')
 seen=set();hits=set();warnings=[]
 need(isinstance(w['records'],list) and w['records'],'No records')
 def point(p):
  return isinstance(p,list) and len(p)==2 and all(type(n) in (int,float) and math.isfinite(n) and abs(n)<=limit for n,limit in zip(p,[180,90]))
 for i,r in enumerate(w['records']):
  fields='id title layer date precision status summary'.split()
  tag=f'Record {i+1}'
  need(set(r)-{'path'}==set(fields+['point','sources','tags','periods']) and all(text(r[k]) for k in fields),tag+' missing, extra or blank fields')
  k=r['id'];need(re.fullmatch('[A-Za-z0-9_-]+',k) and k not in seen,tag+' invalid or duplicate ID '+k);seen.add(k)
  need(r['point'] is None or point(r['point']),k+' invalid [longitude, latitude]')
  if 'path' in r:need(r['point'] and isinstance(r['path'],list) and len(r['path'])>=2 and all(map(point,r['path'])),k+' invalid path')
  need(isinstance(r['tags'],list) and all(map(text,r['tags'])),k+' invalid tags')
  need(isinstance(r['periods'],list) and all(type(n)==int and 0<=n<len(periods) for n in r['periods']),k+' invalid periods')
  need(isinstance(r['sources'],list) and r['sources'],k+' missing evidence')
  for s in r['sources']:
   need(set(s)=={'url','label'} and text(s['label']) and text(s['url']),k+' invalid citation')
   u=urlparse(s['url']);need(u.scheme=='https' and u.hostname and not u.username and not u.password,k+' use public HTTPS citations')
  key=(r['title'].casefold(),r['date'],str(r['point']))
  if key in hits:warnings.append(k+' possible duplicate')
  hits.add(key)
 for msg in warnings:print('Review:',msg)
 print(w['title'],len(seen),'records,',sum(r['point'] is not None for r in w['records']),'mapped')
def build(file,dest):
 w=json.loads(Path(file).read_text(encoding='utf8'));validate(w)
 dest=Path(dest);dest.mkdir(parents=True,exist_ok=False)
 for name in ASSETS:
  src=ROOT/'engine'/name
  need(not src.is_symlink(),'Symlink blocked')
  shutil.copyfile(src,dest/name)
 index=dest/'index.html'
 index.write_text(index.read_text().replace('{{TITLE}}',html.escape(w['title'])).replace('{{DESCRIPTION}}',html.escape(w['description'])),encoding='utf8')
 (dest/'world.json').write_text(json.dumps(w,ensure_ascii=False,separators=(',',':')),encoding='utf8')
def run(*args,cwd=None):
 subprocess.run(args,cwd=cwd,check=True)
def main():
 p=argparse.ArgumentParser();p.add_argument('action',choices=['check','build','serve','new','github','publish']);p.add_argument('world');p.add_argument('--out',default='dist');p.add_argument('--port',type=int,default=8000);p.add_argument('--repo');p.add_argument('--project');p.add_argument('--confirm');a=p.parse_args()
 f=Path(a.world).resolve()
 if a.action=='new':
  with f.open('x') as h:json.dump(dict(version=1,title=f.stem.title(),description='',periods=[],records=[]),h,indent=2)
  return
 if a.action=='check':return validate(json.loads(f.read_text()))
 if a.action=='build':return build(f,a.out)
 with tempfile.TemporaryDirectory() as tmp:
  base=Path(tmp);site=base/'site';build(f,site)
  if a.action=='serve':return run(sys.executable,'-m','http.server',str(a.port),'--bind','127.0.0.1',cwd=site)
  if a.action=='github':
   need(re.fullmatch(r'[a-zA-Z0-9-]+/[a-zA-Z0-9_-]+',a.repo or '') and a.confirm==a.repo,'Confirm the exact owner/repo')
   src=base/'source';src.mkdir();shutil.copyfile(f,src/'atlas.json');shutil.copyfile(ROOT/'aiatlas.py',src/'aiatlas.py')
   (src/'engine').mkdir()
   for n in ASSETS:shutil.copyfile(ROOT/'engine'/n,src/'engine'/n)
   (src/'README.md').write_text('# AiAtlas\n\nRun locally with `python3 aiatlas.py serve atlas.json`.\n')
   run('git','init','-b','main',cwd=src);run('git','add','.',cwd=src);run('git','commit','-m','Initialize AiAtlas world',cwd=src)
   run('gh','repo','create',a.repo,'--private','--source=.','--remote=origin','--push',cwd=src)
   run('gh','repo','view',a.repo,'--json','visibility,url',cwd=src)
  else:
   need(re.fullmatch('[a-z0-9][a-z0-9-]*',a.project or '') and a.confirm==a.project,'Confirm the exact public Pages project')
   run('wrangler','pages','deploy',str(site),'--project-name',a.project,'--branch','main',cwd=base)
if __name__=='__main__':
 try:main()
 except (ValueError,TypeError,KeyError,OSError,subprocess.CalledProcessError) as e:sys.exit(str(e))
