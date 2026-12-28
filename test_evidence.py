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
