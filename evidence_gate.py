"""Offline consistency checks for the Music Roots evidence bundle."""
import json, hashlib
from museum import label
from instrument_index import validate_index
from geography import check_location,DENIED
from pathlib import Path

def load(name):
    return json.loads(Path(name+'.json').read_text(encoding='utf-8'))

def require(value, reason):
    if not value:
        raise ValueError(reason)

def validate_bundle(world):
    rows = {row['id']:row for row in world['records']}
    years = load('chronology')
    meta = load('evidence-metadata')
    graph = load('discovery')
    export = load('interop')
    exported = {item['id']:item for item in export['entities']}
    require(len(exported)==len(export['entities'])==len(rows), 'Incorrect export size')
    require(rows.keys()==years.keys()==meta['records'].keys(), 'Record IDs differ')
    song_ids=set()
    for key, row in rows.items():
        year = years[key]
        validate_index(key,row,meta['records'][key],require)
        info = meta['records'][key]
        if info['source_type']=='met-object':
            credits = info['museum_credits']
            names = [s.strip() for s in (info['source_maker'] or '').split('|') if s.strip()]
            require(names == [c['name'] for c in credits], 'Museum names mismatch '+key)
            require('Maker or artist credit:' not in row['summary'], 'Generic credit '+key)
            if key in {'met316713','met316714','met316715','met316716'}:
                require(label(credits)=='Artist: Cupisnique artist(s).' and 'Cupisnique' in row['summary'], 'Museum credit mismatch '+key)
            else:
                require(label(credits) in row['summary'], 'Museum credit mismatch '+key)
        require(type(year) is int and year != 0 and info['anchor_year']==year, 'Invalid anchor '+key)
        require(info['id']==key and info['geography']['point']==row['point'], 'Metadata mismatch '+key)
        item = exported[graph['namespace']+':'+key]
        require(item['time']['anchor_year']==year and item['time']['display']==row['date']
                and item['display_name']==row['title'] and item['evidence']['sources']==row['sources']
                and item['evidence']['status']==row['status']
                and [item['geo']['longitude'],item['geo']['latitude']]==row['point'], 'Regenerate manifest for '+key)
        check_location(key,info,row,item['geo'],require)
        if info['source_type']=='global-jukebox-song':
            require(item['evidence'].get('streaming_review')==info.get('streaming_review'),'Export streaming mismatch '+key)
            from recording_audit import SOURCE, NOTES
            import re
            sid=info['source_id']
            require(key=='song'+sid and sid not in song_ids, 'Recording identity mismatch '+key)
            song_ids.add(sid)
            rec=info['recording']
            require(info['source_url']==SOURCE and any(s['url']==SOURCE and s['label'].endswith(' '+sid) for s in row['sources']), 'Recording citation mismatch '+key)
            require((rec['audio_kind']=='identifier')==(rec['audio_id'] is not None)
                    and (rec['audio_id'] is None or (rec['audio_id'].lower() not in ('pending','nan') and re.fullmatch(r'[A-Za-z0-9_.-]+',rec['audio_id']))), 'Invalid audio reference '+key)
            raw=rec['duration_raw'] or ''
            require(rec['duration']==(raw if re.fullmatch(r'[0-9]+:[0-5][0-9]:[0-5][0-9]',raw) else None),'Invalid duration '+key)
            if ' Catalogue entry ' in row['summary'] or sid in NOTES:
                require(' Catalogue entry '+sid+'.' in row['summary'] and NOTES.get(sid,'') in row['summary']
                        and (sid=='30077' or 'Archive reference '+str(rec['archive'])+'.' in row['summary'])
                        and (not rec['duration'] or 'Listed duration '+rec['duration']+'.' in row['summary']), 'Recording display mismatch '+key)
            require(str(year)==str(info['source_year']), 'Field year mismatch '+key)
            require('catalog year documents use' not in row['summary'].lower(), 'Overstated date '+key)
    require(not any(x['record'] in DENIED for x in graph['media']),'Restricted recording in player')
    for category in ('media','relationships','makers'):
        field = 'record' if category=='makers' else 'id'
        items = graph[category]
        ids = {x[field] for x in items}
        require(len(items)==len(ids)==len(meta[category]) and ids=={x[field] for x in meta[category]}, 'Reference mismatch '+category)
    edges = {x['id']:x for x in meta['relationships']}
    out = {x['id']:x for x in export['relationships']}
    require(len(out)==len(edges)==len(export['relationships']), 'Unexpected exported relationships')
    for link in graph['relationships']:
        key=link['id']
        ref=edges[key]
        prefix=graph['namespace']+':'
        require(all(link[end] in rows and link[end]==ref[end+'_record'] for end in ('source','target')), 'Invalid endpoints '+key)
        require(link['claim']==ref['claim'] and link['sources']==ref['sources'], 'Evidence mismatch '+key)
        require(out[prefix+key]==dict(id=prefix+key,source=prefix+link['source'],target=prefix+link['target'],type=link['kind'],assertion=link['claim'],sources=link['sources']), 'Stale relationship '+key)
    for item in graph['makers']+graph['media']:
        require(item['record'] in rows, 'Broken reference '+item['record'])
    kinds={'A':'historical recording','B':'scholarly reconstruction',
           'C':'modern recording on surviving historical instrument',
           'D':'modern documentation of living tradition'}
    refs={x['id']:x for x in meta['media']}
    for entry in graph['media']:
        key=entry['id']
        ref=refs[key]
        require(entry['record']==ref['record'] and entry['kind'] in kinds
                and kinds[entry['kind']]==ref['evidence_kind']
                and entry['recorded']==ref['recording_date_as_reported']
                and entry['represented_year']==ref['reference_year']
                and entry['source']['url']==ref['source_url']
                and entry['access']==ref['access']
                and entry['rights']==ref['rights_as_reported'], 'Listening evidence mismatch '+key)
        if entry['access']=='local':
            clip=Path('clips')/(entry['record']+'.mp3')
            require(clip.is_file() and hashlib.sha256(clip.read_bytes()).hexdigest()==ref['existing_local_sha256'], 'Changed clip '+key)
    concepts=load('catalogue-identities')['concepts']
    require(len({x['id'] for x in concepts})==len(concepts), 'Duplicate concept ID')
    require(all(x['preferred_name']==y[0] and x['source_type']==y[5] for x,y in zip(concepts,load('catalogue'))),'Catalogue labels out of sync')
    links=load('concept-links')
    import collections, unicodedata
    def fold(text):
        return ''.join(i for i in unicodedata.normalize('NFD',text) if not 768<=ord(i)<=879).lower().strip()
    names=collections.defaultdict(list)
    for name,_,_,_,ref,kind,_ in load('catalogue'):
        if kind not in ('Classification','Parts'):
            names[fold(name)].append(ref)
    require(links['candidates']=={n:v for n,v in names.items() if len(v)>1}, 'Refresh ambiguous names')
    for name, assignments in links['assignments'].items():
        for key, concept in assignments.items():
            require(key in rows and (concept is None or concept in links['candidates'][name]), 'Invalid concept assignment '+key)
            labels=[i['name'] for i in meta['records'][key].get('recognized_instruments',[])] or rows[key]['tags'][:1]
            require(name in map(fold,labels), 'Name mismatch '+key)
    for key,row in rows.items():
        if row['layer'] not in ('Strings','Percussion','Winds','Brass & lip reeds','Keyboards','Electronic'):
            continue
        terms=[i['name'] for i in meta['records'][key].get('recognized_instruments',[])] or row['tags'][:1]
        for name in map(fold,terms):
            if name in links['candidates']:
                require(key in links['assignments'].get(name,{}),'Missing ambiguity review '+key)
    clips={p.stem for p in Path('clips').glob('*.mp3')}
    require(clips=={x['record'] for x in graph['media'] if x['access']=='local'}, 'Unexpected or missing clips')
    require(len(load('catalogue'))==len(load('catalogue-identities')['concepts']), 'Catalogue size mismatch')

if __name__=='__main__':
    validate_bundle(load('world'))
    print('Evidence bundle passed')
