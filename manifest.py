from pathlib import Path
import json
w=json.loads(Path('world.json').read_text())
d=json.loads(Path('chronology.json').read_text())
graph=json.loads(Path('discovery.json').read_text())
namespace=graph['namespace']
def key(i): return f'{namespace}:{i}'
entities=[dict(id=key(r['id']),atlas=namespace,display_name=r['title'],layer='music/'+r['layer'],geo=dict(crs='EPSG:4326',longitude=r['point'][0],latitude=r['point'][1],precision=r['precision']) if r['point'] else None,time=dict(anchor_year=d[r['id']],display=r['date'],semantics='evidence-anchor',calendar='historical BCE/CE; no year zero'),evidence=dict(status=r['status'],sources=r['sources'])) for r in w['records']]
from geography import export_location
metadata=json.load(open('evidence-metadata.json'))['records']
for row,item in zip(w['records'],entities):
    info=metadata[row['id']]
    if item['geo']:
        item['geo']['context']=export_location(info)
    if 'streaming_review' in info:
        item['evidence']['streaming_review']=info['streaming_review']
edges=[dict(id=key(x['id']),source=key(x['source']),target=key(x['target']),type=x['kind'],assertion=x['claim'],sources=x['sources']) for x in graph['relationships']]
manifest=dict(schema='aiatlas.interop/0.1',atlas=namespace,description='Experimental cross-atlas metadata. Temporal anchors are not object lifetimes or cultural-origin dates. No other world is yet integrated.',coordinate_system='WGS84 longitude/latitude',entities=entities,relationships=edges)
assert len({x['id'] for x in entities})==len(entities)
assert all(x['time']['anchor_year']!=0 for x in entities)
Path('interop.json').write_text(json.dumps(manifest,ensure_ascii=False,separators=(',',':')))
print(len(entities),'namespaced entities,',len(edges),'typed relationships')
