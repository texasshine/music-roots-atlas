import json
from pathlib import Path
w=json.loads(Path('world.json').read_text())
dates=json.loads(Path('chronology.json').read_text())
rows={r['id']:r for r in w['records']}
def edge(a,b,kind,claim,evidence=None):
    evidence=evidence or b
    return dict(id=f'{a}--{b}',source=a,target=b,kind=kind,claim=claim,sources=rows[evidence]['sources'],basis='Atlas source; specific relationship stated in historical account')
edges=[
edge('pipa','clay','design history','Images document a change in how the pipa was held; not a separate ancestry claim.'),
edge('oud','lute','design history','The European lute developed in relation to the Arab oud; the later images distinguish their forms.'),
edge('pipa','oud','comparison','Both histories concern plucked lutes; this is not evidence that either descended from the other.','pipa'),
edge('fussen','venlute','migration','Bavarian lute-making families carried their craft south to northern Italy.'),
edge('lute','fussen','craft history','The later Füssen guild documents specialized lute making in a European instrument tradition.'),
edge('poll','muller','design history','A written keyboard claim precedes a surviving harpsichord example; no direct maker lineage is established.'),
edge('muller','cristofori','mechanical contrast','The piano used hammers where a harpsichord used plucking. This is a contrast between keyboard mechanisms, not direct workshop descent.'),
edge('cristofori','giustini','repertoire','Giustini specified a hammer keyboard in his 1732 sonatas.'),
edge('muller','bachkeys','repertoire','The later concerto documents a prominent solo use for the harpsichord.'),
edge('cremona','amatiplayed','surviving object','A violin made by Andrea Amati around 1559 was recorded at the Met in 2010.'),
edge('oboe1601','reed','design history','French makers modified the earlier shawm to create an oboe design.'),
edge('reed','oboe1890','design history','French oboe making later incorporated keywork refinements.'),
edge('ophicleide','tubapatent','mechanical contrast','These bass brass instruments used different mechanisms for pitch. The evidence does not establish a direct maker lineage.'),
edge('banjo','plantation','migration','Caribbean banjo accounts precede documented North American plantation banjos; the specific route is schematic.'),
edge('plantation','260844','recorded use','A 1912 commercial banjo recording demonstrates a later context for the instrument.'),
edge('laie','133091','recorded use','The 1913 recording documents steel guitar. It does not prove a particular teaching route.'),
edge('laie','moe','testimony','A historian records testimony about Tau Moe playing Hawaiian guitar in Kolkata; no direct personal lineage from Kekuku is asserted.'),
edge('jazz','chicago','migration','King Oliver recruited Louis Armstrong from New Orleans to Chicago in 1922.'),
edge('chicago','hot','recorded use','Armstrong went on to record the Hot Five and Hot Seven sessions in Chicago.'),
edge('bahia','rio','migration','UNESCO describes migrants carrying samba traditions from Bahia to Rio. The later date is recognition, not migration date.'),
edge('northTabla','northSitar','contemporaneous','The Met describes overlapping development of tabla technique and sitar in northern India.'),
edge('northSitar','northSarod','contemporaneous','The Met describes development during the same broad era, not a direct line of descent.'),
edge('oud','oudnow','living tradition','The later UNESCO listing documents continued oud making and playing; it does not date the origin.'),
edge('edison','209656','mechanical contrast','The early disc recording illustrates a different recording medium from Edison’s cylinder.'),
edge('15050','15111','recorded use','The same duo recorded both pieces six days apart.'),
edge('15111','15113','recorded use','Two takes from the same session supply performance comparison.')
]
# Both endpoints retain their original evidence; the edge carries its own source citation.
makers=[
('muller','Hans Müller','Harpsichord','Leipzig','Thin-walled construction; compare regional keyboard designs.'),
('cremona','Andrea Amati','Violin','Cremona','Early Cremonese violin making. The surviving ca. 1559 example uses spruce, maple and ebony.'),
('fussen','Füssen lute makers','Lute','Füssen','Organized lute-making craft and guild.'),
('venlute','Bavarian lute makers in Italy','Lute','Venice','Trade supplied hardwoods including ebony and rosewood.'),
('cristofori','Bartolomeo Cristofori','Piano','Florence','Hammer mechanism; surviving 1720 piano uses cypress, boxwood, paint, leather and fir.'),
('denner','Johann Christoph Denner (attributed)','Clarinet','German region','Early two-key clarinet design; attribution is not absolute priority.'),
('tubapatent','Wilhelm Wieprecht and Johann Moritz','Tuba','Prussia','Valved bass design, documented patent application.'),
('saxpatent','Adolphe Sax','Saxophone','France','Patent evidence for saxophone design.'),
('boehm','Theobald Boehm','Flute','Europe','Bore, key mechanism and tone-hole changes.'),
('oudnow','Oud makers and players','Oud','Syria and Iran','Wooden bowl built from strips; fretless neck.'),
('mbira','Mbira/Sansi makers and players','Mbira','Malawi and Zimbabwe','Flexible metal keys mounted on wood.')
]
m=[dict(record=i,maker=n,instrument=ins,place=p,description=desc,sources=rows[i]['sources']) for i,n,ins,p,desc in makers]
m[1]['sources']+= [{'label':'Met: surviving Amati violin','url':'https://blog.metmuseum.org/guitarheroes/violin-ca-1559/'}]
m[4]['sources']+= [{'label':'Met: Grand Piano materials','url':'https://archived.metmuseum.org/art/online-features/metkids/explore/501788/Bartolomeo-Cristofori-Grand-Piano'}]
# Each media item is either an existing local archive clip or a source-page reference.
# No external media files are fetched or embedded.
media=[]
performers={'117558':'Zélie de Lussan','209656':'Victor Dance Orchestra','126684':'Arthur Pryor’s Band','126696':'Arthur Pryor’s Band','127835':'Roy Butin and W. Eugene Page','128743':'Pietro Frosini','260844':'Fred Van Eps and orchestra','133091':'Walter Kolomoku and Hawaiian Quintette','133016':'Arthur Pryor / Victor Military Band','11913':'Pale K. Lua and David K. Kaili','275361':'Victor Military Band / Edward T. King','15050':'Helen Louise and Frank Ferera','15111':'Helen Louise and Frank Ferera','15113':'Helen Louise and Frank Ferera','132887':'Walter B. Rogers (conductor)'}
for p in sorted(Path('clips').glob('*.mp3')):
    i=p.stem;r=rows[i]
    media.append(dict(id='archive-'+i,record=i,title=r['title'],kind='A',represented_year=dates[i],represented=r['date'],recorded=r['date'].split(' · ')[-1],performer=performers[i],instrument='See original session description',note=r['summary'],source=r['sources'][0],access='local',rights='Existing National Jukebox excerpt in supplied project; source record retains rights details.'))
def ref(id,record,title,kind,year,era,recorded,performer,instrument,note,url,label,rights='Rights retained by the source and its contributors; source-page link only.'):
    media.append(dict(id=id,record=record,title=title,kind=kind,represented_year=year,represented=era,recorded=recorded,performer=performer,instrument=instrument,note=note,source=dict(url=url,label=label),access='source',rights=rights))
ref('ur-reconstruction','ur','Recreating the Gold Lyre of Ur','B',-2500,'3rd millennium BCE instrument','2021 source publication; recording dates vary','Andy Lowings and Lyre Ensemble collaborators','Playable replica of Gold Lyre of Ur','University project discusses recordings and experiments with reconstruction. The original repertoire and exact sound are not recoverable.','https://alumniandfriends.uchicago.edu/s/uchicago-review-story/a4X1U000000HjbuUAC/recreating-the-gold-lyre-of-ur','University of Chicago / Oriental Institute')
ref('orestes','greece','Recreating Euripides’ Orestes','B',-408,'408 BCE drama','2017 project; recording date not specified','Armand D’Angour and collaborating performers','Replica aulos and chorus','Scholarly reconstruction of fragmentary notation and period instrument. Not an original ancient recording.','https://torch.ox.ac.uk/article/recreating-the-music-of-an-ancient-greek-chorus-euripides-orestes','University of Oxford / TORCH')
ref('amati-performance','cremona','Andrea Amati violin, ca. 1559','C',1559,'16th-century surviving violin; c. 1708 repertoire','February 2010','Jörg-Michael Schwarz','Andrea Amati violin','Modern recording of a Nicola Cosimi prelude on the surviving instrument. Instrument and repertoire are from different dates.','https://blog.metmuseum.org/guitarheroes/violin-ca-1559/','Metropolitan Museum of Art')
ref('cristofori-performance','cristofori','Handel on Cristofori’s 1720 piano','C',1720,'Early 18th-century piano','2023 publication; session date not stated','Anthony Roth Costanzo and Bryan Wagorn','Surviving Cristofori piano, 1720','Museum recording of Handel on the surviving piano.','https://www.metmuseum.org/es/perspectives/cristofori-piano-lascia-chio-panga','Metropolitan Museum of Art')
ref('giustini-performance','giustini','Giustini on Cristofori’s 1720 piano','C',1732,'1732 repertoire; 1720 instrument','13 May 2013','Dongsok Shin','Surviving Cristofori piano','Giga from Sonata No. 6 in B-flat on the museum instrument.','https://www.metmuseum.org/es/perspectives/cristofori-grand-piano-art-explained','Metropolitan Museum of Art')
ref('oud-documentary','oudnow','Crafting and playing the oud','D',2022,'Living tradition; 2022 recognition','2019 copyright date; session date unknown','Iranian Cultural Heritage organization and Syria Trust for Development (credit)','Contemporary oud','Documentary about the living tradition, not a ninth-century reconstruction.','https://ich.unesco.org/en/video/62273','UNESCO ICH')
ref('qin-documentary','qin','Guqin and its music','D',2008,'Living tradition; 2008 recognition','Not stated','Not stated on source page','Guqin','Contemporary documentation; this does not reproduce the sound of ancient China.','https://ich.unesco.org/en/video/41491','UNESCO ICH')
ref('duduk-documentary','duduk','Duduk and its music','D',2008,'Living tradition; 2008 recognition','2010 copyright date; session date unknown','Gevorg Dabaghyan (source copyright credit)','Duduk','Documentation of Armenian instrument practice, not an ancient recording.','https://ich.unesco.org/en/video/41405','UNESCO ICH')
ref('gamelan-documentary','gamelan','Gamelan','D',2021,'Living tradition; 2021 recognition','2019 copyright date; session date unknown','Directorate of Heritage and Cultural Diplomacy, Indonesia (credit)','Gamelan ensemble','Modern documentation of an Indonesian ensemble tradition.','https://ich.unesco.org/en/video/59232','UNESCO ICH')
ref('mbira-documentary','mbira','Making and playing mbira/sansi','D',2020,'Living tradition; 2020 recognition','2017 copyright date; session date unknown','Itwale Photographics and Communication / Zimbabwe Ministry (credits)','Mbira and sansi','Contemporary making and playing documentary.','https://ich.unesco.org/en/video/53359','UNESCO ICH')
ref('pansori-documentary','pansori','Pansori epic chant','D',1601,'Tradition documented from 17th century','Not stated','Cultural Properties Administration, Republic of Korea (credit)','Voice and barrel drum','Living tradition; modern practice differs from historical performance.','https://ich.unesco.org/en/video/41628','UNESCO ICH')
ref('samba-documentary','bahia','Samba de roda of Bahia','D',1601,'Tradition documented from 17th century','2004 copyright date; session date unknown','IPHAN (credit)','Voice, dance and accompanying instruments','Modern documentation of the Brazilian tradition; not a 17th-century performance.','https://ich.unesco.org/en/video/41475','UNESCO ICH')
ref('morin-documentary','horsehead','Traditional music of the morin khuur','D',2008,'Living tradition; 2008 recognition','Not stated','Not stated on source page','Morin khuur','Modern tradition; horse-headed fiddle references precede this recording.','https://ich.unesco.org/en/video/41657','UNESCO ICH')
# Validate source and record identity before exporting.
assert len({e['id'] for e in edges})==len(edges)
assert all(e['source'] in rows and e['target'] in rows for e in edges)
assert all(x['record'] in rows for x in media+m)
assert all(x['source']['url'].startswith('https://') for x in media)
assert len(media)==len({x['id'] for x in media})
data=dict(schema='aiatlas.music.discovery/2',namespace='music-roots',date_convention='Signed CE/BCE sorting anchors; no year zero. Dates are evidence anchors, not invention or lifetime claims.',relationships=edges,makers=m,media=media)
Path('discovery.json').write_text(json.dumps(data,ensure_ascii=False,indent=2))
print(f'{len(edges)} sourced relationships; {len(m)} maker entries; {len(media)} listening entries')
