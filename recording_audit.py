"""Rebuild recording provenance from the pinned Global Jukebox CSV."""
import csv, json, re, sys, hashlib
from pathlib import Path
from collections import defaultdict
from itertools import combinations

SOURCE='https://github.com/theglobaljukebox/cantometrics/blob/50f58b0689568e6bd993f4dd7a6a6d06f98bf314/cldf/songs.csv'
BLOB='ca7f7b76c3ccd8b05ae6d386e6ae877c43be7b01'
FIELDS=dict(title='Song',year='Year',genre='Genre',instruments='Instruments',community='Preferred_name',society_id='society_id',region='Region')
NOTES={
 '3605':'The catalogue identifies this as a continuation of entry 3606.',
 '3606':'The catalogue lists entry 3605 as the continuation.',
 '755':'Entry 8005 shares the archive reference 2C18.A1. The two entries have different durations.',
 '8005':'Entry 755 shares the archive reference 2C18.A1. The two entries have different durations.',
 '2700':'The catalogue flags a possible filing error. Entry 9222 shares the reference 4A65.B1.',
 '9222':'Entry 2700 shares the reference 4A65.B1. The catalogue flags possible filing errors in this group.',
 '2254':'Entry 9231 also cites T1493.4. The two descriptions differ on who sang.',
 '9231':'Entry 2254 also cites T1493.4. The two descriptions differ on who sang.',
 '30077':'Two machines captured different parts of this performance simultaneously, according to the catalogue.'
}

def details(x):
    a=x['Audio_file'].strip()
    kind=('pending' if a=='PENDING' else 'missing' if a.lower() in ('nan','') else
          'external embed' if '<iframe' in a else 'identifier' if re.fullmatch(r'[A-Za-z0-9_.-]+',a) else 'other')
    duration=x['Duration']
    return dict(archive=x['archivalsource_id'] or None,audio_kind=kind,
                audio_id=a if kind=='identifier' else None,duration_raw=duration or None,
                duration=duration if re.fullmatch(r'[0-9]+:[0-5][0-9]:[0-5][0-9]',duration) else None)

def save(name,data):
    Path(name+'.json').write_text(json.dumps(data,ensure_ascii=False,indent=1)+'\n',encoding='utf8')

def run(path):
    from evidence_gate import load
    raw=path.read_bytes()
    if hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()!=BLOB:
        raise ValueError('Unexpected catalogue version')
    with path.open(encoding='utf8',newline='') as f:
        src={x['song_id']:x for x in csv.DictReader(f)}
    w=load('world')
    meta=load('evidence-metadata')
    songs={}
    groups=defaultdict(list)
    refs=defaultdict(set)
    for row in w['records']:
        key=row['id']
        info=meta['records'][key]
        if info['source_type']!='global-jukebox-song':
            continue
        sid=info['source_id']
        x=src[sid]
        for field,col in FIELDS.items():
            if (info['source_'+field] or '').split()!=x[col].split():
                raise ValueError((sid,field))
        songs[sid]=x
        info['recording']=details(x)
        info['source_url']=SOURCE
        for citation in row['sources']:
            if 'theglobaljukebox/cantometrics/' in citation['url']:
                citation['url']=SOURCE
        groups[row['title'].casefold(),row['date'],str(row['point'])].append(sid)
        for part in x['archivalsource_id'].split(';'):
            if part.strip():
                refs[part.strip()].add(sid)
    pairs={tuple(sorted(pair)):'display' for group in groups.values() for pair in combinations(group,2)}
    for ref,ids in refs.items():
        for pair in combinations(sorted(ids),2):
            pairs[pair]=pairs.get(pair,'')+' archive'
    focus={sid for pair in pairs for sid in pair}
    for row in w['records']:
        sid=row['id'][4:]
        if not row['id'].startswith('song') or sid not in focus|NOTES.keys():
            continue
        x=songs[sid]
        base=row['summary'].split(' Catalogue entry ')[0]
        suffix=f' Catalogue entry {sid}.'
        if sid!='30077':
            suffix+=' Archive reference '+x['archivalsource_id']+'.'
        if details(x)['duration']:
            suffix+=' Listed duration '+x['Duration']+'.'
        generated=base+suffix+(' '+NOTES[sid] if sid in NOTES else '')
        if not row['summary'].startswith(generated):
            row['summary']=generated
    with open('audit/Recording-pairs-009.csv','w',newline='',encoding='utf-8-sig') as f:
        out=csv.writer(f)
        out.writerow('A B Trigger Title_A Title_B Reference_A Reference_B Duration_A Duration_B Performers_match Instruments_match Collector_match Notes_match Decision'.split())
        for (a,b),trigger in sorted(pairs.items()):
            x,y=songs[a],songs[b]
            result='retain separate catalogue entries'
            if {a,b}=={'3605','3606'}:result='linked continuation'
            elif {a,b}=={'458','459'}:result='shared collection reference, different tracks'
            elif 'archive' in trigger:result='compare source tracks before identifying performance'
            elif {a,b}=={'2686','9113'}:result='compare possible reissue, identical performer and song notes'
            out.writerow([a,b,trigger.strip(),*[v[k] for k in ('Song','archivalsource_id','Duration') for v in (x,y)],
                          *[('unknown' if v1 in ('','nan') or v2 in ('','nan') else v1==v2) for v1,v2 in [(x[k],y[k]) for k in ('Performers','Instruments','Recorded_by','Song_notes')]],result])
    save('world',w)
    save('evidence-metadata',meta)
    print(len(songs),len(pairs),len(focus),len(focus|NOTES.keys()))
if __name__=='__main__':
    run(Path(sys.argv[1]))
