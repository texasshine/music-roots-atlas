"""Exercise release consistency checks without writing any project data."""
from unittest.mock import patch
import evidence_gate as gate
from contextlib import contextmanager

world=gate.load('world')
cache={}
load=gate.load
def cached(name):
    if name not in cache:
        cache[name]=load(name)
    return cache[name]

def reject(row,key,value,reason):
    original=row[key]
    try:
        row[key]=value
        try:
            gate.validate_bundle(world)
        except ValueError as err:
            if reason not in str(err):
                raise
            print('PASS rejected',reason)
        else:
            raise AssertionError('Accepted '+reason)
    finally:
        row[key]=original

with patch.object(gate,'load',cached):
    gate.validate_bundle(world)
    reject(cached('evidence-metadata')['records']['met503176']['museum_credits'][0],'role','Maker','Museum credit mismatch')
    entries=cached('evidence-metadata')['records']
    reject(entries['song605']['recognized_instruments'][0],'name','Strings','Instrument index mismatch')
    reject(entries['song232']['recognized_instruments'][0],'layer','Keyboards','Instrument index mismatch')
    reject(entries['song4355'],'streaming_review','unverified','Streaming status mismatch')
    reject(cached('discovery')['media'][0],'record','song30185','Restricted recording in player')
    reject(entries['song2826']['geography'],'catalogue_point',[15.64,38.11],'Catalogue point mismatch')
    reject(entries['met308943'],'source_culture','Peru','Attribution qualifier missing')
    reject(next(x for x in world['records'] if x['id']=='song605'),'summary','Kentucky','Session conflict missing')
    reject(entries['song3095']['recording'],'audio_id','PENDING','Invalid audio reference')
    reject(entries['song3605']['recording'],'archive','T1636.4','Recording display mismatch')
    reject(entries['song2648']['recording'],'duration','0:01:46','Invalid duration')
    reject(entries['song755'],'source_id','8005','Recording identity mismatch')
    reject(entries['song755'],'source_url','https://example.org','Recording citation mismatch')
    reject(cached('chronology'),'ur',0,'Invalid anchor')
    reject(cached('interop')['entities'][0],'display_name','stale','Regenerate manifest')
    reject(cached('discovery')['relationships'][0],'target','missing','Invalid endpoints')
    reject(cached('discovery')['media'][0],'recorded','1900','Listening evidence mismatch')
    reject(cached('discovery')['media'][0],'kind','X','Listening evidence mismatch')
    reject(next(i for i in cached('evidence-metadata')['media'] if i['access']=='local'),'existing_local_sha256','0'*64,'Changed clip')
    concepts=cached('catalogue-identities')['concepts']
    reject(concepts[0],'id',concepts[1]['id'],'Duplicate concept ID')
    reject(concepts[0],'preferred_name','wrong','Catalogue labels out of sync')
    reject(cached('concept-links')['assignments']['tar'],'met501069','m3933','Invalid concept assignment')
    gate.validate_bundle(world)
    print('PASS original data restored')
