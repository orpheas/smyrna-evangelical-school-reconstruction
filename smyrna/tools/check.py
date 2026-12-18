"""Audit the pilot and export a SQLite copy using the standard library."""
import csv,sqlite3,hashlib,collections
from pathlib import Path
root=Path(__file__).resolve().parents[1]
def read(n):
    with (root/'data'/(n+'.csv')).open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
def index(rows,k):
    d={r[k]:r for r in rows}
    assert '' not in d and len(d)==len(rows),k
    return d
def validate():
    inv=index(read('inventory'),'diktyon')
    marks=index(inv.values(),'shelfmark')
    assert collections.Counter(m[0] for m in marks)=={'A':37,'B':69,'Γ':28,'S':1}
    assert [r['shelfmark'] for r in inv.values() if not r['pages']]==['S.N.']
    assert all(r['diktyon'] in inv for r in read('profiles'))
    ep=index(read('epigrams'),'occurrence')
    assert all(r['diktyon'] in inv for r in ep.values())
    photos=index(read('bologna'),'handle')
    uid=index(photos.values(),'uuid')
    assert len({r['url'] for r in photos.values()})==len(uid)==294
    plates=index(read('plates'),'uuid')
    for u,r in plates.items():
        assert u in uid and uid[u]['license']=='http://creativecommons.org/licenses/by-nc/4.0/'
        assert hashlib.sha256((root/'images'/(u+'.jpg')).read_bytes()).hexdigest()==r['sha256']
    links=read('links')
    assert len({(r['handle'],r['occurrence']) for r in links})==len(links)
    for r in links+read('leads'):
        assert photos[r['handle']]['uuid'] in plates
        if 'occurrence' in r: assert ep[r['occurrence']]['diktyon']=='34031'
    from order import assess
    cat=index(read('catalogue'),'shelfmark')
    expected=[f'{a}-{i:02}' for a,n in [('A',40),('B',75),('Γ',28)] for i in range(1,n+1)]
    assert list(cat)==expected
    for i,(k,r) in enumerate(cat.items(),1):
        assert int(r['position'])==i and r['title']
        assert r['diktyon']==marks.get(k,{}).get('diktyon','')
        assert r['scan'].endswith('#page='+r['pdf_page'])
        if r['diktyon']:assert marks[k]['pages'].split('-')[0]==r['start_page']
    assert len(set(cat)-set(marks))==9
    reviews=index(read('review'),'handle')
    assert set(reviews)=={k for k,r in photos.items() if not r['description']}
    assert all(photos[k]['uuid'] in plates for k in reviews)
    for x in links:
        if x['handle'] in reviews:assert x['mount']==reviews[x['handle']]['mount']
    assert set(index(read('verse_pages'),'occurrence'))=={k for k,r in ep.items() if r['diktyon']=='34138'}
    assert all(e['occurrence'] in ep for e in read('plate_citations'))
    assert not assess(links,ep)[0]
    assert len(assess(links+read('withdrawn'),ep)[0])==2
    assert {x['occurrence'] for x in links if not ep[x['occurrence']]['folio']}=={'26855'}
    pag=index(read('b08_pages'),'manuscript_page')
    assert set(map(int,pag))==set(range(149,195))-{155,186}
    assert pag['163']['corrected_page']=='161' and len(index(pag.values(),'corrected_page'))==44
    assert len(index(read('plate_citations'),'occurrence'))==51
    pdf=root.parent/'Smyrna-1877.pdf'
    if pdf.exists():assert hashlib.sha256(pdf.read_bytes()).hexdigest()==read('references')[0]['sha256']
    print(len(cat),'printed entries,',len(reviews),'descriptions reviewed,',len({x['handle'] for x in links}),'linked photos')
    print('Checks passed.' ,len(inv),'records,',len(ep),'verses,',len(plates),'local photographs,',len(links),'links.')
def export():
    db=sqlite3.connect(root/'smyrna.sqlite')
    with db:
        db.execute('DROP VIEW IF EXISTS folio_index')
        db.execute('DROP VIEW IF EXISTS historical_index')
        for f in (root/'data').glob('*.csv'):
            rows=read(f.stem); name=f.stem
            assert name.isidentifier() and all(k.isidentifier() for k in rows[0])
            db.execute(f'DROP TABLE IF EXISTS "{name}"')
            cols=','.join(f'"{c}" TEXT' for c in rows[0])
            db.execute(f'CREATE TABLE "{name}" ({cols})')
            db.executemany(f'INSERT INTO "{name}" VALUES ('+','.join('?'*len(rows[0]))+')',[tuple(r.values()) for r in rows])
        db.execute('''CREATE VIEW folio_index AS SELECT i.shelfmark,e.folio,e.occurrence,e.incipit,e.location_note,e.url as verse_url,l.status,l.label,l.observation,b.handle,b.url as photo_url FROM epigrams e JOIN inventory i USING(diktyon) LEFT JOIN links l USING(occurrence) LEFT JOIN bologna b USING(handle)''')
        db.execute('''CREATE VIEW historical_index AS SELECT c.*,i.pinakes,i.source_note FROM catalogue c LEFT JOIN inventory i USING(shelfmark) ORDER BY CAST(c.position AS INTEGER)''')
        assert db.execute('select count(*) from historical_index where pinakes is null').fetchone()[0]==9
        assert db.execute('select count(*) from folio_index where status is not null').fetchone()[0]==len(read('links'))
    db.close()
if __name__=='__main__':validate();export()
