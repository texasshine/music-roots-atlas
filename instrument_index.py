"""Project explicit performance terms and museum evidence into the browser."""
def terms(info):
    return info.get('recognized_instruments',[])

def validate_index(key,row,info,require):
    if row['status']!='Performance record':
        return
    items=terms(info)
    require(items and all(i['name'].strip() and i['layer'].strip() for i in items),'Missing instrument terms '+key)
    expected=[items[0]['name']]+[v for i in items[1:] for v in (i['layer'],i['name'])]
    require(row['layer']==items[0]['layer'] and row['tags'][:-3]==expected,'Instrument index mismatch '+key)
    require(len({i['name'].casefold() for i in items})==len(items),'Duplicate terms '+key)

def enrich(rows,metadata):
    for row in rows:
        info=metadata[row['id']]
        if terms(info):
            row['instruments']=terms(info)
        if info.get('unresolved_label'):
            row['unresolvedTerm']=info['unresolved_label']
        if info['source_type']=='met-object' and info['evidence_subtype']!='museum catalogue object':
            row['objectKind']=info['evidence_subtype']
