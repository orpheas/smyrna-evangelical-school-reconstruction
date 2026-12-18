"""Parse local Pinakes and DBBE pages. Requires beautifulsoup4. No web access."""
from pathlib import Path
import csv, sys, re, hashlib
from bs4 import BeautifulSoup
root,out=map(Path,sys.argv[1:3])
out.mkdir(exist_ok=True,parents=True)
base='https://pinakes.irht.cnrs.fr'
sources=[]
def get(file,url):
    b=(root/file).read_bytes()
    sources.append(dict(file=file,url=url,sha256=hashlib.sha256(b).hexdigest()))
    return BeautifulSoup(b.decode(),'html.parser')
def write(name,rows):
    with (out/(name+'.csv')).open('w',encoding='utf8',newline='') as f:
        writer=csv.DictWriter(f,fieldnames=rows[0]);writer.writeheader();writer.writerows(rows)
def crosswalk(doc):
    records={}
    for a in doc.select('a[href^="/notices/cote/"]'):
        id=a['href'].strip('/').split('/')[-1]
        assert id not in records
        records[id]=(a.get_text(strip=True),[' '.join(x.stripped_strings) for x in a.find_parent('tr').select('td')])
    return records
bib=base+'/notices/bibliographie/MGRF6BK3/'
fonds=base+'/notices/fonds/550/'
b=crosswalk(get('bib',bib))
f=crosswalk(get('fonds',fonds))
assert b and b.keys()==f.keys()
inventory=[]
for id,(label,row) in b.items():
    assert label==f[id][0] and row[1].startswith('Ευαγγελικ') and len(row)==8
    mark=label.split(' [')[0]
    assert re.fullmatch(r'[ABΓ]-\d+|S\.N\.',mark)
    assert bool(row[-1])==(mark!='S.N.')
    inventory.append(dict(diktyon=id,shelfmark=mark,pages=row[7],source_label=label,catalogue_number=f[id][1][1],source_note=f[id][1][2],pinakes=base+'/notices/cote/'+id+'/',page_source=bib,mark_source=fonds))
write('inventory',inventory)
mapping={r['diktyon']:r['shelfmark'] for r in inventory}
epigrams=[]
for number,key in [('16797','34031'),('16803','34075'),('16775','34138')]:
    source='https://www.dbbe.ugent.be/manuscripts/'+number
    doc=get('dbbe/'+number,source)
    txt=' '.join(doc.stripped_strings)
    assert 'Euaggelike Schole '+mapping[key] in txt and key in txt
    for a in doc.select('a[href^="/occurrences/"]'):
        occ=a['href'].split('/')[-1]
        if not occ.isdigit():continue
        pos=' '.join(a.parent.stripped_strings).split('['+occ+']')[0].strip()
        folio=pos.replace('(unsure)','').replace('f.','').strip()
        epigrams.append(dict(diktyon=key,occurrence=occ,folio=folio,location_note=pos,incipit=' '.join(a.select_one('.greek').stripped_strings),url='https://dbbe.ugent.be'+a['href'],source=source))
write('epigrams',epigrams)
write('source_hashes',sources)
print(len(inventory),'shelfmarks including S.N.',len(epigrams),'occurrence links')
