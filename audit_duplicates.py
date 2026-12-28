"""Expose every collision from aiatlas.validate for accession-level review."""
import csv
from evidence_gate import load

def review():
    meta = load('evidence-metadata')['records']
    seen = {}
    with open('audit/collisions007.csv','w',newline='',encoding='utf-8-sig') as stream:
        writer = csv.writer(stream)
        writer.writerow(['first','next','title','date','first_source','next_source','disposition'])
        for row in load('world')['records']:
            key = (row['title'].casefold(),row['date'],str(row['point']))
            current = row['id']
            first = seen.setdefault(key,current)
            if first == current:
                continue
            a,b = meta[first],meta[current]
            museum = a['source_type']==b['source_type']=='met-object'
            field = 'accession' if museum else 'source_id'
            distinct = museum and a[field] and b[field] and a[field]!=b[field]
            writer.writerow([first,current,row['title'],row['date'],a.get(field),b.get(field),
                             'retain distinct accessions' if distinct else 'review recording identity'])

if __name__=='__main__':
    review()
