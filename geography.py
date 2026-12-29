"""009. Keep the evidence behind a map marker separate from cultural identity."""
DENIED={'song'+str(i) for i in (30187,30185,4367,4355,4356,4365,4361,4362,4363,4376,4375,4380,4381)}
BROOKLYN={'song2825','song2826'}
CAUTION='The museum catalogue marks part of its cultural or regional attribution as uncertain.'

def export_location(info):
    g=info['geography']
    return {k:g[k] for k in ('role','catalogue_locality','reported_session','session_status','attribution_uncertain') if k in g}

def check_location(key,info,row,geo,require):
    g=info['geography']
    require(row['precision']==g['precision']==geo['precision'] and geo.get('context')==export_location(info),'Location context mismatch '+key)
    if info['source_type']=='met-object':
        uncertain='?' in (info['source_culture'] or '')
        require(g['attribution_uncertain']==uncertain and (not uncertain or CAUTION in row['summary']),'Attribution qualifier missing '+key)
    if info['source_type']!='global-jukebox-song':
        return
    require(info['streaming_review']==('denied' if key in DENIED else 'unverified'),'Streaming status mismatch '+key)
    require(row['point']==[round(n,1) for n in g['catalogue_point']],'Catalogue point mismatch '+key)
    if key in BROOKLYN:
        require(row['point']==[-74.0,40.7] and 'Brooklyn' in row['precision'] and 'Reggio Calabria' in row['summary'],'Brooklyn context mismatch '+key)
    if key=='song605':
        require('disputed' in row['date'] and '1927' in row['summary'] and '1928' in row['summary'],'Session conflict missing')
    if g.get('reported_session'):
        require(g['reported_session'] in row['summary'],'Session place missing '+key)
    require('Raratonga' not in row['date']+row['summary'],'Place spelling mismatch '+key)
