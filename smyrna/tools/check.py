"""Audit the pilot and export a SQLite copy using the standard library."""
import csv,sqlite3,hashlib,collections,re,sys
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
    sequence=read('joshua')
    assert [int(r['position']) for r in sequence]==list(range(1,19))
    sources=index(read('joshua_sources'),'viewer')
    assert len(sources)==26 and all(len(r['sha256'])==64 for r in sources.values())
    assert {row[k+'_url'] for row in sequence for k in ('vat746','vat747')}==set(sources)
    assert collections.Counter(r['category'] for r in sequence)=={'Recheck':5,'Uncaptioned':7,'Gap':4,'Anchor':2}
    assert [r['strzygowski_row'] for r in sequence if r['category']=='Gap']==['28','29','30','32']
    assert [int(r['mount']) for r in sequence if r['mount']]==[293,294,*range(300,311)]
    assigned=index([r for r in sequence if r['handle']],'handle')
    assert {int(k.split('/')[-1]) for k in assigned}==set(range(74068,74082))
    for r in sequence:
        for ms in ('746','747'):
            k='vat'+ms
            witness=sources[r[k+'_url']]
            assert witness['manuscript']=='Vat. gr. '+ms and witness['folio']==r[k][:4]
        if r['category']=='Gap':
            assert not any(r[k] for k in ('mount','handle','smyrna_candidate','photo_url','plate_url'))
            assert r['assessment']=='Parallel only'
        else:
            x=photos[r['handle']]
            assert x['url']==r['photo_url'] and plates[x['uuid']]['image_url']==r['plate_url']
            assert (not x['description'])==(r['category']=='Uncaptioned' or r['handle'].endswith('/74072'))
            assert r['assessment'] in ('Strong','Probable')
            # Rows 25-27 follow Strzygowski's table, four leaves after Vat. gr. 747.
            # After the leaf lost between 228 and 229 the offset is three leaves,
            # anchored again by the DBBE verses on Smyrna 234r-v (747 231r-v).
            offset=4 if r['strzygowski_row'] in ('25','26','27') else 3
            leaf,rest=r['vat747'][:3],r['vat747'][3:]
            assert r['smyrna_candidate']==str(int(leaf)+offset)+rest,(r['handle'],r['smyrna_candidate'])
    assert [r['handle'][-5:] for r in sequence if r['category']=='Recheck']==[str(i) for i in range(74070,74075)]
    print(len(assigned),'Joshua photographs, 4 comparative gaps and',len(sources),'Vatican folio sides checked.')
    # Buberl's 1908 negatives in Vienna carry their own folio labels.
    vienna=index(read('vienna'),'onb_id')
    assert len(vienna)==44 and len(index(vienna.values(),'catalogue_folio'))==44
    for v in vienna.values():
        assert v['record'].endswith(v['onb_id']) and v['preview'].endswith(v['onb_id'])
        assert bool(v['handle'])==bool(v['note'])
        assert v['folio']==v['catalogue_folio'] or v['handle'],v['onb_id']
        if v['handle']:
            assert v['handle'] in photos
            if v['handle'] in assigned:
                assert assigned[v['handle']]['smyrna_candidate'].split()[0]==v['folio'],v['handle']
    print(len(vienna),'Vienna negatives,',sum(bool(v['handle']) for v in vienna.values()),'matched to Bologna photographs.')
    # Pencilled mount numbers, read from the archived previews.
    from order import side
    mounts=index(read('mounts'),'handle')
    assert all(h in photos and photos[h]['uuid'] in plates for h in mounts)
    def mkey(m):
        a=m.split('-'); n=a[0].replace('bis','.5').replace('a','.1').replace('b','.2')
        assert len(a)==1 or int(a[1])==int(a[0])+1,m
        return float(n)
    keys=sorted(map(mkey,(r['mount'] for r in mounts.values())))
    assert len(set(keys))==len(keys)==152
    covered={n for r in mounts.values() for n in range(int(mkey(r['mount'])),int(r['mount'].split('-')[-1].rstrip('abis'))+1)}
    assert sorted(set(range(144,311))-covered)==[211,286,287,290,291,295,296,297,298,299]
    for n in ('joshua','links','review','withdrawn'):
        for r in read(n):
            if r['mount']: assert r['mount'] in mounts[r['handle']]['mount'].split('-')+[mounts[r['handle']]['mount']],(n,r['handle'])
    anchors=sorted((mkey(mounts[v['handle']]['mount']),v['folio']) for v in vienna.values() if v['folio'] and v['handle'] in mounts)
    assert len(anchors)==21 and all(side(a[1])<side(b[1]) for a,b in zip(anchors,anchors[1:]))
    print(len(mounts),'mounted photographs; the',len(anchors),'Vienna folios among them run in mount order.')
    # Strzygowski's plates (1899) label Genesis and Numbers miniatures with folios.
    plates_1899=index(read('strzygowski'),'plate')
    assert all(r['handle'] in photos for r in plates_1899.values() if r['handle'])
    # Codex order: Bologna's unmounted Genesis records run in two blocks, then the mounts.
    genesis=[f'20.500.14008/{h}' for h in [73945,*range(73861,73945),*range(73805,73861)]]
    def okey(h):
        if h in mounts: return 1000+mkey(mounts[h]['mount'])
        if h in genesis: return genesis.index(h)+1
    folios=[(okey(v['handle']),v['folio'],'Vienna') for v in vienna.values() if v['folio'] and okey(v['handle'])]
    folios+=[(okey(r['handle']),r['folio'],'Strzygowski') for r in plates_1899.values() if r['handle']]
    folios.sort()
    assert len(folios)==48 and all(side(a[1])<side(b[1]) for a,b in zip(folios,folios[1:])),folios
    ranged=[h for h in list(mounts)+genesis if okey(h) not in {a[0] for a in folios}]
    print(len(folios),'Vienna and Strzygowski folios run in codex order; they bound',len(ranged),'more photographs.')
    # Hesseling 1909 illustration numbers, as cited with folios by Kominko 2013.
    hess=index(read('hesseling'),'illustration')
    for r in hess.values():
        if r['handle']:
            n=int(r['illustration'])
            if r['handle'] in mounts: assert mounts[r['handle']]['mount']==r['mount'] and n-int(r['mount']) in (0,1)
            else: assert not r['mount'] and n-okey(r['handle']) in (0,1)
            k=okey(r['handle'])
            if r['folio_as_cited'] and n!=167:
                lo=max((a for a in folios if a[0]<=k),default=None); hi=min((a for a in folios if a[0]>=k),default=None)
                assert (not lo or side(lo[1])<=side(r['folio_as_cited'])) and (not hi or side(r['folio_as_cited'])<=side(hi[1])),n
    f=[r['folio_as_cited'] for r in sorted(hess.values(),key=lambda r:int(r['illustration'])) if r['folio_as_cited'] and r['illustration']!='167']
    assert all(side(a)<=side(b) for a,b in zip(f,f[1:]))
    print(sum(bool(r['handle']) for r in hess.values()),'Hesseling illustrations matched to photographs; their cited folios fit, except the flies.')
    links=read('links')
    for x in links:
        for v in vienna.values():
            if v['handle']==x['handle'] and ep[x['occurrence']]['folio']:
                assert ep[x['occurrence']]['folio'].split()[0]==v['folio'],(x['handle'],x['occurrence'])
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
        assert r['scan'].endswith('#page='+r['pdf_page']) or '&pageno='+r['pdf_page']+'&' in r['scan']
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
    from order import side
    for occ,(lo,hi) in assess(links,ep)[1].items():
        for x in links:
            v=[v for v in vienna.values() if x['occurrence']==occ and v['handle']==x['handle'] and v['folio']]
            if v:
                assert side(lo[1])<side(v[0]['folio'])<side(hi[1]),(occ,v[0]['folio'])
                print('Verse',occ,'has no Ghent folio; Vienna places its photograph on',v[0]['folio'],'between',lo[1],'and',hi[1]+'.')
    pag=index(read('b08_pages'),'manuscript_page')
    assert set(map(int,pag))==set(range(149,195))-{155,186}
    assert pag['163']['corrected_page']=='161' and len(index(pag.values(),'corrected_page'))==44
    exodus=[v['folio'] for v in vienna.values() if v['handle'] and mounts.get(v['handle'],{}).get('mount') in ('176','177')]
    assert sorted(exodus)==['79r','80r'] and all(side('78v')<=side(f)<=side('81v') for f in exodus)  # Strzygowski p. 116: Exodus on 78v-81v
    millet=index(read('millet'),'record')
    assert len(millet)==29 and all(r['url'].endswith('/'+k) and r['image'].split('B8.')[1][:3].lstrip('0')==r['page'] for k,r in millet.items())
    corr={int(r['corrected_page']) for r in pag.values()}
    assert pag['163']['corrected_page']==millet['52260']['page'] and '26922' in millet['52260']['note'] and '26922' in ep
    assert {k for k,r in millet.items() if r['copy_of_plate']}=={'52244','52248'} and all(r['strzygowski_plate'] for r in millet.values() if r['copy_of_plate'])
    assert len({r['page'] for r in millet.values() if not r['strzygowski_plate']})==12
    print(len(millet),'Millet photographs of B-08;',len([r for r in millet.values() if int(r['page']) in corr]),'fall in the paginated quires.')
    # Princeton Index of Medieval Art: a folio for each of Hesseling's 334 illustrations.
    pix=read('princeton_index')
    hf={}
    for r in pix:
        for part in r['illustrations'].split(','):
            a,_,b=part.partition('-'); a=a.rstrip('a')
            for n in range(int(a),int(b or a)+1): hf.setdefault(n,r['folio'])
    assert len(pix)==257 and sum(int(r['images']) for r in pix)==332 and sorted(hf)==list(range(1,335)) and all(side(hf[n])<=side(hf[n+1]) for n in range(1,334))
    assert all(r['url'].endswith('='+r['system_number']) for r in pix)
    assert {r['folio'] for r in plates_1899.values() if r['folio']}<={r['folio'] for r in pix}
    assert {n for n,r in hess.items() if r['folio_as_cited'] and r['folio_as_cited']!=hf[int(n)]}=={'167','194'}
    leaf=lambda f:f.rstrip('rv')
    pairs=[(int(m),v['folio'],hf[int(m)]) for v in vienna.values() for m in [mounts.get(v['handle'],{}).get('mount','')] if v['folio'] and m.isdigit() and int(m)<=182 and m!='157']  # 157's folio comes from Hesseling
    assert {m for m,a,b in pairs if leaf(a)!=leaf(b)}=={147} and {m for m,a,b in pairs if a!=b}=={147,169,176}
    print(len(pix),'Princeton Index records place all 334 Hesseling illustrations;',sum(a==b for m,a,b in pairs),'of',len(pairs),'independent Vienna folios up to mount 182 match them exactly, 2 more by leaf.')
    # Each photograph matched by subject to the Index page that describes it.
    im=index(read('index_matches'),'handle')
    assert set(im)==set(photos) and all(r['index_folio'] in {p['folio'] for p in pix} for r in im.values())
    assert all(r['mount']==mounts.get(h,{}).get('mount','') for h,r in im.items())
    assert all(r['assessment']=='Match' for r in im.values())
    seq=sorted((okey(h),r['index_folio'],h[-5:]) for h,r in im.items() if okey(h))
    back={(a[2],b[2]) for a,b in zip(seq,seq[1:]) if side(b[1])<side(a[1])}
    assert back=={('73870','73871'),('73872','73873'),('73920','73921'),('73806','73807'),('74065','74066')},back  # Bologna's Genesis 1-2, 30r/30v, Bologna's 37v-38v, 226v/227r
    known={**{v['handle']:v['folio'] for v in vienna.values() if v['folio'] and v['handle']},**{r['handle']:r['folio'] for r in plates_1899.values() if r['handle']}}
    diff={h[-5:]:(f,im[h]['index_folio']) for h,f in known.items() if f!=im[h]['index_folio'] and not (f.endswith('b') and f[:-1]==leaf(im[h]['index_folio']))}
    assert sorted(im[h]['index_folio'] for h,f in known.items() if f.endswith('b'))==['48r','57v']  # Vienna's b marks neither side
    assert set(diff)=={'73921','74091','74098','74015','74062','74079','73960'},diff  # 74079 and 73960: the Index groups them with the next page (a01_placements.csv)
    unused=sorted({p['folio'] for p in pix if side(p['folio'])<=side('233r')}-{r['index_folio'] for r in im.values()},key=side)
    assert unused==['227v'],unused  # the missing mounts 286-287
    print(len(im),'photographs matched to Index pages; they run in codex order but for 5 reversals, and differ from',len(diff),'of',len(known),'Vienna and Strzygowski folios.')
    # Ouspensky 1907, pp. 182-189: Smyrna, Seraglio and Vatopedi folios for 394 subjects.
    usp=read('ouspensky')
    assert [int(r['number']) for r in usp]==list(range(1,395))
    uf=[r['smyrna'] for r in usp if r['smyrna']]
    assert len(uf)==362 and all(side(a)<=side(b) for a,b in zip(uf,uf[1:])) and uf[0]=='4r' and uf[-1]=='260r'
    assert all(r['seraglio']=='' for r in usp[334:]) and sum(r['seraglio']=='unfilled' for r in usp)==21
    pf={p['folio'] for p in pix}
    assert sorted(pf-set(uf),key=side)==['2r','79v','174v','224v','227r','240v']
    assert sorted(set(uf)-pf,key=side)==['10v','11r','13v','24v','65r','68r','69v','174r','219r','222v','226r','232v']
    # Where Vienna or Strzygowski and the Index disagree by a side, Ouspensky has a picture on only one of the two in three cases.
    verdict={k:[f for f in v if f in uf] for k,v in diff.items()}
    assert {k:v[0] for k,v in verdict.items() if len(v)==1}=={'74098':'79r','74015':'162v','74062':'224r'},verdict
    print(len(usp),'Ouspensky rows,',len(uf),'with a Smyrna folio; he lists pictures on',len(set(uf)),'pages and settles 3 of the',len(diff),'side conflicts.')
    # INTF Liste: the school's Gospel books with Gregory-Aland numbers. The fourth, G-28, has none.
    ra=index(read('rahlfs'),'shelfmark')
    assert {k:r['rahlfs_number'] for k,r in ra.items()}=={'A-01':'716','A-31':'717'} and all(k in cat for k in ra)
    assert 'October 1259' in cat['A-01']['note'] and '(1260)' not in cat['A-01']['note'] and 'manuscript 717' in cat['A-31']['note']
    assert all(r['url'].startswith('https://archive.org/details/RalphsVerzeichnis/page/n32') for r in ra.values())
    wit=read('witnesses')
    lc={r['shelfmark']:r['finding'] for r in wit if r['year']=='1950'}; z={r['shelfmark']:r['finding'] for r in wit if r['year']=='1992'}; assert 'no. 788' in z['A-37'] and 'nos. 311–317' in z['A-37'] and any(r['shelfmark']=='B-42' and 'browse/1854107' in r['finding'] and 'Patmos 310' in r['finding'] for r in wit) and 'md999593v843' in z['A-02'] and '5453' in z['A-02'] and 'handle/123456789/1250' in z['A-02'] and 'handle/123456789/179)' in z['A-03']; assert set(lc)=={'A-02','A-03'} and all(x in lc['A-03'] for x in ('p. 17 to p. 328','p. 329','f. 1r to f. 232v','f. 233r','p. 13')) and 'f. 237v' not in lc['A-03'] and all(x in lc['A-02'] for x in ('p. 735','f. 285r','pp. 102–127','1628'))
    assert len(wit)==93 and 'MSS_Barb.gr.15' in wit[17]['finding'] and [r['shelfmark'] for r in wit if r['year']=='1943']==['A-32','A-38','B-74'] and [r['shelfmark'] for r in wit if r['year']=='1975']==['B-51'] and all(r['shelfmark'] in cat and r['url'].startswith(('https://archive.org/details/','https://gallica.bnf.fr/ark:/12148/btv1b11004504z','https://pleias.library.upatras.gr/index.php/omiros/article/view/','https://pleias.library.upatras.gr/index.php/pandora/article/view/','https://digitallib.parliament.gr/main.asp?current=','https://hdl.handle.net/20.500.11749/DOI-36415','https://www.didaktorika.gr/eadd/handle/10442/14239','https://www.sismel.it/','https://digitallibrary.unicatt.it/veneranda/0b02da8280051be8','https://im-leimonos-digitmanus.theo.auth.gr/repo/documents/','https://books.google.com/books?id=vwfrAAAAMAAJ','http://books.e-heritage.ru/','https://elib.rgo.ru/handle/123456789/236333','http://www.vremennik.biz/opus/BB/58/53116','https://www.rfbr.ru/view_book/3188/','https://www.e-rara.ch/zut/download/pdf/31188756#page=','https://digital.staatsbibliothek-berlin.de/werkansicht?PPN=','https://web.archive.org/web/20131031105612/','https://web.archive.org/web/20240720001712/','https://www.loc.gov/item/00279','https://www.vostlit.info/Texts/Dokumenty/Turk/XIX/1880-1900/Solovjev_M/text1.htm','https://commons.wikimedia.org/wiki/File:Древности_Труды_Московского','https://www.icon-art.info/bibliogr_item.php?id=3281')) for r in wit)
    assert [r['year'] for r in wit]==sorted(r['year'] for r in wit) and 'NB 102.107' in wit[-13]['finding'] and [r['shelfmark'] for r in wit if r['year']=='1992']==['A-01','A-02','A-03','A-05','A-37'] and 29-4==25==(149-126+1)+(5-4) and 101<=126<149<=177 and 42-25==17 and '29 prints' in wit[-5]['finding'] and [r['shelfmark'] for r in wit if r['year'] in ('1900','1901','1980')]==['B-08']*3 and 'no. 19' in wit[48]['finding'] and 'κἀκεῖ παραπλήσιον' in wit[2]['finding'] and [r['shelfmark'] for r in wit if r['year']=='1898']==['A-01','B-08','B-08'] and '350 miniatures' in wit[58]['finding'] and [r['shelfmark'] for r in wit if r['year']=='1877']==['A-14','A-15','A-16','A-20','A-28','A-31','A-33','A-39','B-06','B-08','B-10','B-13','B-23','B-25','B-27','B-38','B-42','B-51','B-53','B-56','B-57','B-68','B-75','Γ-11','Γ-14','Γ-17','Γ-20'] and wit[-1]['shelfmark']=='B-08' and 'E 16 sup.' in wit[-1]['finding'] and all(any(r['shelfmark']==k and 'browse/'+v in r['finding'] for r in wit) for k,v in (('B-06','1784072'),('B-51','3173'),('B-51','3169'),('B-56','3154'),('B-56','3070'))) and [r['shelfmark'] for r in wit if r['year']=='1874']==['A-03','A-05','A-10','A-12','B-51','Γ-12'] and [r['shelfmark'] for r in wit if r['year']=='1875']==['B-42','Γ-07'] and [r['shelfmark'] for r in wit if r['year']=='1910']==['Γ-01'] and [r['shelfmark'] for r in wit if r['year']=='1876']==['A-01','A-10','A-01','B-42','B-49','B-08'] and [r['shelfmark'] for r in wit if 'Abb. 82' in r['source']]==['B-08'] and any('67' in r['page'].split('; ') and 'Geburt Christi' in r['hermeneia'] for r in read('demus_b08') if r['buberl']=='NB 102.071') and 'Theotokis (1772)' in cat['A-01']['note'] and 'Pococke' in cat['A-01']['note']
    # Owners' notes on A-01 fol. 261v: October 6768 falls in 1259 and in the third indiction; 6764 is 1255/6.
    st=[r for r in wit if r['year']=='1899']; assert [r['shelfmark'] for r in st]==['A-01','B-08'] and '2834 a' in st[1]['finding'] and all(x in st[0]['finding'] for x in ('ϛψξη΄','ϛψξδ΄','1259','1255/6')) and 6768-5509==1259 and 6768%15==3 and 6764-5509==1255
    assert [r['shelfmark'] for r in wit if r['year'] in ('1904','1915','1935')]==['A-01','B-08','B-08','A-01']
    # 1891: 42 photographs by Kondakov's expedition; Redin's two Society numbers fall in the gap 2828-2869.
    so=[r for r in wit if 'Solovyov' in r['source'] or r['year']=='1892']; assert [r['shelfmark'] for r in so]==['A-01','B-08','B-08'] and '254 leaves' in so[0]['finding'] and '(no. 391)' in so[2]['finding']
    ba=[r for r in wit if r['source'].startswith('N. P. Kondakov to')]; assert [r['shelfmark'] for r in ba]==['A-01','B-08'] and all('42 photographs' in r['finding'] for r in ba) and 2869-2828+1==42 and 774-752==2851-2829 and [int(r['palestine_society_photo']) for r in read('redin_b08') if r['palestine_society_photo']]==[2851,2850]
    # Ainalov 1895: the Society's no. 2512 shows Exodus 17:6, leaf 85v, and lies outside 2828-2869.
    ai=[r for r in wit if r['source'].startswith('D. V. Ainalov')]; assert [r['shelfmark'] for r in ai]==['A-01'] and 'no. 2512' in ai[0]['finding'] and not 2828<=2512<=2869 and [r for r in read('exodus_scenes') if '17:6' in r.values() and '85v' in r.values()]
    # Redin 1895 cites pp. 20 and 74, both in the Paris set; Redin 1904 prints pp. 156 and 157.
    re95=[r for r in wit if r['source'].startswith('E. K. Redin')]; assert [r['year'] for r in re95]==['1895','1904','1916'] and {('20','H. 755'),('74','H. 760')}<={(r['page'],r['paris_negative']) for r in read('bernabo_b08')} and {'156','157'}<={r['page'] for r in read('redin_b08')}
    # Smirnov's no. 2834 a, leaf 18v = p. 36, must fall between the Paris negatives of pp. 32 and 40, counted from 2829.
    ph={r['paris_negative']:int(r['page']) for r in read('bernabo_b08') if r['paris_negative']}; assert 18*2==36 and ph['H. 757']==32 and ph['H. 758']==40 and 757-752+2829==2834 and 36 not in ph.values()
    # Texts of B-42, B-51 and B-57 transcribed from the school's journal of 1876.
    import re
    tx=read('texts'); V=dict(zip('αβγδεϛζηθικλμνξοπϟρ',[*range(1,11),*range(20,101,10)]))
    num={r['part']:[sum(V[c] for c in m) for m in re.findall(r'^([α-ωϛϟ]+)΄\. ',r['text'],re.M)] for r in tx if r['shelfmark']=='B-51'}
    assert [sum(r['shelfmark']==k for r in tx) for k in ('B-42','B-51','B-57')]==[4,11,10] and len(tx)==34 and sum(r['shelfmark']=='B-51' and 'Athens 1399' in r['note'] for r in tx)==9 and sum('Kleinchroniken' in r['note'] and '7012' in r['note'] and 7020-5508==1512 for r in tx)==1
    # Seven texts from the Smyrna monthly Homeros, 1877. Gordios's verses follow the alphabet; 7 June was a Saturday in 1729 (Julian).
    import datetime,unicodedata
    om=[r for r in tx if '/omiros/' in r['url']]; pg={'36135/36115':(28,31),'36146/36126':(76,78),'36430/36410':(502,505)}
    assert [r['shelfmark'] for r in om]==['A-20','A-39','A-39','B-10','B-25','B-51','Γ-20'] and all(pg[r['url'].split('/view/')[1]][0]<=int(p)<=pg[r['url'].split('/view/')[1]][1] for r in om for p in r['page'].split('–'))
    assert ''.join(unicodedata.normalize('NFD',l)[0].upper() for l in om[1]['text'].split('\n\n')[1].split('\n'))=='ΑΒΓΔΕΖΗΘΙΚΛΜΝΞΟΠΡΣΤΥΦΧΨΩ' and (datetime.date(1729,6,7)+datetime.timedelta(11)).weekday()==5
    # Five texts from Smyrna newspapers. Scan n of a bound volume is current=base+n; issue dates are Julian.
    np=[r for r in tx if r['issue']]; assert [(r['shelfmark'],int(r['url'].split('current=')[1])-(10630085 if 'Ἀμάλθεια' in r['issue'] else 7369865)) for r in np]==[('A-03',20),('B-42',132),('B-42',132),('B-51',113),('Γ-07',156)] and all(r['page'] in '23' for r in np)
    # 1674+5508=7182; Holy Monday 1770 was 29 March (Easter 4 April, Julian); 21 November 1540 was a Sunday.
    d=(19*(1770%19)+15)%30; e=(2*(1770%4)+4*(1770%7)-d+34)%7; assert divmod(d+e+114,31)==(4,3) and 1674+5508==7182 and 'κθ΄. τῇ ἁγίᾳ καὶ μεγάλῃ δευτέρᾳ' in np[4]['text'] and (datetime.date(1540,11,21)+datetime.timedelta(10)).weekday()==6 and 'νοεμβρίου κα΄. ἡμέρᾳ Κυριακῇ' in np[3]['text'] and 6961-5508==1453 and 6968-5508==1460
    # A-28, from the 1877 catalogue. 26 April 1777 (Julian) was a Wednesday, one year, nine months and two days after 24 July 1775.
    me=[r for r in tx if 'katalogostnchei00biblgoog' in r['url']]; assert [(r['shelfmark'],r['page']) for r in me]==[('A-28','26')] and (datetime.date(1777,4,26)+datetime.timedelta(11)).weekday()==2 and 'ἔτους ἑνὸς, μηνῶν ἐννέα καὶ ἡμερῶν δύω' in me[0]['text'] and [r['shelfmark'] for r in wit if r['year'] in ('1858','1861','1872')]==['B-42','A-28','A-03'] and wit[0]['shelfmark']=='A-03' and 'same words that the 1877 catalogue quotes' in wit[0]['finding']
    assert 7097%15==2 and 7087%15==7 and any('ἰουνίῳ κϛ΄' in r['text'] for r in tx if r['part']=='Colophon')
    assert num['List 1']==[*range(1,6)] and num['List 2']==[*range(1,91)] and num['List 3']==[*range(1,40)] and num['List 4']==[n for n in range(1,113) if n not in (24,45,52,56,86)]
    assert all(r['shelfmark'] in cat and r['url']==('https://books.google.com/books?id=grQPAAAAYAAJ&pg=RA1-PA61' if r['part']=='Colophon' else 'https://archive.org/details/mouseionkaivivl00unkngoog/page/n%d'%(int(r['page'][:2])+16)) for r in tx if r not in om and r not in np and r not in me)
    # Gifts of 1875-78 (speech of August 1878): 23 books, matched to the 1877 catalogue.
    lh=read('library_history');assert [r['shelfmark'] for r in wit if r['year']=='1933']==['B-08'] and len(lh)==17 and [r['year'] for r in lh[-6:]]==['1890','1922','1923','1923','1926','1955'] and [i for i,r in enumerate(lh) if 'JASSS2886' in r['url']]==[12,14] and all(all(r.values()) for r in lh) and [r['year'][:4] for r in lh]==sorted(r['year'][:4] for r in lh) and sum('bsb11616549' in r['url'] for r in lh)==10
    gf=read('gifts')
    assert len(gf)==23 and [int(r['order']) for r in gf]==[*range(1,24)] and sum(bool(r['shelfmark']) for r in gf)==18
    assert all((r['shelfmark'] in cat and r['match']) or (not r['shelfmark'] and not r['match'] and r['note']) for r in gf)
    # Plato's Gorgias: Smyrna readings (1880) against Paris gr. 2953 (Bekker 1826) and Vat. gr. 933 (scans).
    assert hashlib.sha256((root/'images'/'panagios-taphos-130-f9v.jpg').read_bytes()).hexdigest()=='76396422326ce1a2f259b9550fb8e615d3c22546b14689e69afd69e3b207c993'
    assert hashlib.sha256((root/'images'/'gorgias-p054.jpg').read_bytes()).hexdigest()=='afe6324e6a94448c4d861a439ec214a6670aa6f2c4e539816e4207b204b6dcc0'
    go=read('gorgias'); g2=[r for r in go if r['part']=='second']
    assert len(go)==51 and [int(r['order']) for r in go]==[*range(1,len(go)+1)] and [r['place'][:4] for r in go]==sorted(r['place'][:4] for r in go)
    assert len(g2)==39 and sum(bool(r["vatican_933"]) for r in g2)==23 and all(r['paris_2953']=='same' and r['vatican_933'] in ('','same','same, corrected later') for r in g2) and all('487c'<=r['place'][:4] for r in g2) and all(r['place'][:4]<='487c' for r in go if r['part']=='first')
    assert [r['place'] for r in go if r['part']=='first' and r['paris_2953']=='same']==['470c']
    # Coverage of the Octateuch: tools/coverage.py derives coverage_a01.csv from the sources above.
    import subprocess
    assert subprocess.run([sys.executable,'-X','utf8',str(Path(__file__).with_name('coverage.py')),'--check']).returncode==0, 'run tools/coverage.py'
    pl=read('a01_placements')
    assert [r['mount'] for r in pl]==['']*9+['153','154','155','156','157','158','309'] and all(mounts.get(r['handle'],{}).get('mount','')==r['mount'] and r['handle'] in im for r in pl)
    assert [r['folio'] for r in pl if r['kind']=='moved']==['9v','11r','11r','24v','30r','30r','30v','30v','48r','65r','65r','68r','69v','232v'] and all(im[r['handle']]['index_folio']==r['folio'] for r in pl if r['kind']=='confirmed')
    assert all(v['folio']==r['folio'] for r in pl for v in vienna.values() if v['handle']==r['handle'])
    # Hesseling's own folio for each illustration (his Notice des peintures, read in snippet view): the
    # Princeton Index agrees except where one record groups illustrations from two pages.
    hn=read('hesseling_notice')
    def pfolio(n):
        for x in pix:
            for p in re.split(r'[,;]\s*',x['illustrations']):
                m=re.match(r'\s*(\d+)\s*-\s*(\d+)',p)
                if (m and n.isdigit() and int(m[1])<=int(n)<=int(m[2])) or p.strip()==n: return x['folio']
    assert len(hn)==152 and {r['illustration'] for r in hn if pfolio(r['illustration'])!=r['folio']}=={'15','41','154','155','157','158','272'}
    assert all(any(p['hesseling']==r['illustration'] and p['folio'][:-1]==r['folio'][:-1] for p in pl) for r in hn if r['illustration'] in ('15','41','154','155','157','158'))  # 272: 221r in his list, 222r in the Index and Ouspensky
    # Joshua compared scene by scene: every scene Ouspensky lists in Smyrna against the pictures themselves.
    js=read('joshua_scenes'); ou={r['number']:r for r in read('ouspensky')}
    assert [r['ouspensky'] for r in js]==[n for n in ou if 298<=int(n)<=345 and ou[n]['smyrna']] and all(r['folio']==ou[r['ouspensky']]['smyrna'] and r['seraglio']==ou[r['ouspensky']]['seraglio'] for r in js)
    assert [r['ouspensky'] for r in js if r['basis']=='none']==['323','324','325'] and all(bool(r['photographs'])==(r['basis']=='print') and bool(r['hesseling'])==(r['basis']!='none') for r in js)
    assert set(map(str,range(269,313)))-{n for r in js for n in r['hesseling'].split()}=={'285','306','307'}  # pictures Ouspensky's table does not number
    jp={h[-5:] for h,r in im.items() if side('220v')<=side(r['index_folio'])<=side('233r')}
    assert {h for r in js for h in r['photographs'].split('; ') if h}==jp and len(jp)==28
    # Genesis likewise. Two scenes have no Bologna print, only Hesseling's plate (seen as the Index's image).
    gs=read('genesis_scenes'); gen=[r for r in read('coverage_a01') if r['book']=='Genesis']
    assert [r['ouspensky'] for r in gs]==[n for n in ou if int(n)<=158 and ou[n]['smyrna']] and len(gs)==157 and all(r['folio']==ou[r['ouspensky']]['smyrna'] and r['seraglio']==ou[r['ouspensky']]['seraglio'] and r['hesseling'] for r in gs)
    assert [r['ouspensky'] for r in gs if r['basis']!='print']==['13','86'] and all(bool(r['photographs'])==(r['basis']=='print') for r in gs)
    assert {n for r in gen for n in r['hesseling'].split()}-{n for r in gs for n in r['hesseling'].split()}=={'1','18','52'}  # not numbered for Smyrna in Ouspensky's table
    gp={h[-5:] for h,r in im.items() if side(r['index_folio'])<=side('63v')}
    assert len(gp)==150 and gp-{h for r in gs for h in r['photographs'].split('; ') if h}=={'73945','73876','73911'}
    es=read('exodus_scenes'); exo=[r for r in read('coverage_a01') if r['book']=='Exodus']
    assert [r['ouspensky'] for r in es]==[str(n) for n in range(159,226)] and all(r['folio']==ou[r['ouspensky']]['smyrna'] and r['seraglio']==ou[r['ouspensky']]['seraglio'] and r['basis']=='print' and r['photographs'] for r in es)
    assert {n for r in exo for n in r['hesseling'].split()}=={n for r in es for n in r['hesseling'].split()}=={str(n) for n in range(152,209)}
    ep={h for r in es for h in r['photographs'].split('; ')}
    assert len(ep)==56 and ep=={h[-5:] for h,r in im.items() if side('64r')<=side(r['index_folio'])<=side('115v')}
    # Leviticus and Numbers. No. 232 is in the table, but Ouspensky's text says Smyrna lacks the picture.
    for name,a,b,h0,h1,first,last,prints in (('leviticus',226,239,209,219,'118v','141r',11),('numbers',240,277,220,252,'150r','182v',33)):
        ss=read(name+'_scenes'); bk=[r for r in read('coverage_a01') if r['book']==name.capitalize()]
        assert [r['ouspensky'] for r in ss]==[str(n) for n in range(a,b+1)] and all(r['folio']==ou[r['ouspensky']]['smyrna'] and r['seraglio']==ou[r['ouspensky']]['seraglio'] for r in ss)
        assert [r['ouspensky'] for r in ss if r['basis']!='print']==(['232'] if name=='leviticus' else []) and all(bool(r['photographs'])==(r['basis']=='print') for r in ss)
        assert {n for r in bk for n in r['hesseling'].split()}=={r['hesseling'] for r in ss if r['hesseling']}=={str(n) for n in range(h0,h1+1)}
        sp={r['photographs'] for r in ss if r['photographs']}
        assert len(sp)==prints and sp=={h[-5:] for h,r in im.items() if side(first)<=side(r['index_folio'])<=side(last)}
    # Deuteronomy: 20 scenes in 16 prints. Judges and Ruth: only Hesseling's plates, seen in the Index.
    ds=read('deuteronomy_scenes'); dp={r['photographs'] for r in ds}
    assert len(dp)==16 and dp=={h[-5:] for h,r in im.items() if side('190r')<=side(r['index_folio'])<=side('219v')} and all(r['basis']=='print' for r in ds)
    for name,a,b,h0,h1,extra in (('deuteronomy',278,297,253,268,set()),('judges',350,392,313,332,{'316','317','327'}),('ruth',393,394,333,334,set())):
        ss=read(name+'_scenes'); bk=[r for r in read('coverage_a01') if r['book']==name.capitalize()]
        assert [r['ouspensky'] for r in ss]==[n for n in ou if a<=int(n)<=b and ou[n]['smyrna']] and all(r['folio']==ou[r['ouspensky']]['smyrna'] and r['seraglio']==ou[r['ouspensky']]['seraglio'] for r in ss)
        assert name=='deuteronomy' or all(r['basis']=='plate' and not r['photographs'] for r in ss)
        used={n for r in ss for n in r['hesseling'].split()}; every={n for r in bk for n in r['hesseling'].split()}
        assert every=={str(n) for n in range(h0,h1+1)} and every-used==extra and used<=every
    # The whole Octateuch: every Smyrna number once, all but four with a picture that has been looked at.
    al=[r for b in 'genesis exodus leviticus numbers deuteronomy joshua judges ruth'.split() for r in read(b+'_scenes')]
    assert [r['ouspensky'] for r in al]==[n for n in ou if ou[n]['smyrna']] and len(al)==362
    assert [sum(r['basis']==k for r in al) for k in ('print','plate','none')]==[324,34,4]
    cov=read('coverage_a01')
    assert sum(int(r['ouspensky_scenes']) for r in cov)==362 and sum(int(r['hesseling_count']) for r in cov)==335 and sum(int(r['bologna_prints']) for r in cov)==294
    assert sum(int(r['unphotographed']) for r in cov)==3 and [r['folio'] for r in cov if r['status']=='No known photograph']==[] and [r['folio'] for r in cov if r['status']=='Photographed on another page; checked']==['10v'] and [r['folio'] for r in cov if r['status']=='Possible gap; checked']==['229r']
    # Pages of the Manuscripts view: every print once, every folio's verse on the page that shows it.
    from pages import pages
    P=pages(); tally=lambda v:[sum(p['status']==s for p in v) for s in ('here','link','archive','none')]
    # Weitzmann's set at Dumbarton Oaks: the counts given in the last two rows.
    wz=[r for r in read('weitzmann') if r['shelfmark']=='B-08']; wp={n for r in wz for n in range(int(r['first_page']),int(r['last_page'])+1)}
    pb={int(p['page']):p['status'] for p in P['physiologus']}; vb={int(n) for r in read('vienna_cards') if r['shelfmark']=='B-08' for n in re.findall(r'\d+',r['page'])}
    assert len(vb)==63 and len(vb&wp)==60 and len(wp-set(pb))==14 and sum(s=='archive' for s in pb.values())==31 and sum(pb.get(n)=='archive' for n in wp)==30 and sorted(n for n in wp if pb.get(n)=='none')==[13,15,17,23,62,79,92,101,104,179]
    assert not any(pb.get(int(r['first_page']))=='none' for r in wz if r['first_page']==r['last_page']) and [r['shelfmark'] for r in wit[-3:-1]]==['A-01','B-08']
    assert tally(P['octateuch'])==[252,13,0,0] and tally(P['physiologus'])==[36,21,31,60]
    pr=[n for p in P['octateuch'] for n in p['prints'] if n.isdigit()]; assert len(pr)==294 and set(pr)=={r['handle'].split('/')[-1] for r in read('bologna')}
    assert [(P['octateuch'][i-1]['page'],p['page'],p['book']) for i,p in enumerate(P['octateuch']) if p['status']=='lost']==[('2r','lost-2','Genesis'),('125v','lost-126','Leviticus'),('228v','lost-228','Joshua'),('238v','lost-238','Joshua'),('244v','lost-244','Judges')]
    assert {p['page']:p['also'] for p in P['octateuch'] if p['also'] and p['status']!='lost'}=={'79r':'79v','174r':'174v','224r':'224v','226r':'227r'}
    on={n:p['page'] for p in P['octateuch'] for n in p['prints']}; vf={e['occurrence']:e['folio'] for e in read('epigrams')}
    assert all(vf[l['occurrence']] in ('',on[l['handle'].split('/')[-1]]) for l in read('links'))
    leaf={}
    for r in cov: a=leaf.setdefault(r['folio'][:-1],[0,0]);a[0]+=int(r['ouspensky_scenes']);a[1]+=int(r['hesseling_count'])
    assert sum(max(0,h-o) for o,h in leaf.values())==13 and sum(r['status']=='Photographed; checked' for r in cov)==36 and not any(r['status']=='Fewer photographs than scenes' for r in cov)
    co=read('courtauld');by={p['page']:p for p in P['octateuch']}
    assert len(co)==len(index(co,'sheet'))==len({r['url'] for r in co})==93 and sum(r['origin']=='Vienna photograph' for r in co)==11 and all(r['folio'] in by and r['url'] in {l['url'] for l in by[r['folio']]['links']} for r in co)
    assert len([r for r in co if r['new_picture']])==17 and not any(by[r['folio']]['status']=='link' for r in co) and sum(all(not n.isdigit() for n in p['prints']) for p in P['octateuch'] if p['prints'])==12
    assert all(bool(r['file'])==bool(r['new_picture']) and (not r['file'] or r['file'] in by[r['folio']]['prints'] and hashlib.sha256((root/'images'/(r['file']+'.jpg')).read_bytes()).hexdigest()==r['sha256']) for r in co)
    print(len(co),'Courtauld sheets open online, 17 with pictures that Bologna lacks.')
    print(len(cov),'Octateuch pages in the coverage table;',sum(int(r['unphotographed']) for r in cov),'scenes at most lack a photograph.')
    # Demus, JOeB 25 (1976), pp. 239-243: every B-08 miniature with its Paris (H.) and Vienna (NB) negatives.
    dm=read('demus_b08')
    # Strzygowski, BZ 10 (1901), p. 219: first leaf order. Every bound page once; agrees with Demus but for three slips in Demus.
    lv=read('b08_leaves');at={int(r['leaf']):int(r['page_recto']) for r in lv if r['page_recto']}
    assert [int(r['leaf']) for r in lv]==list(range(1,103)) and {int(r['leaf']) for r in lv if r['lost']}==set(range(1,103))-set(at)=={2,5,16,61,66,74}
    assert sorted(x for p in at.values() for x in (p,p+1))==list(range(1,193)) and all(int(r['page_verso'])==int(r['page_recto'])+1 for r in lv if r['page_recto'])
    mn={int(r['page']) for r in read('b08_miniatures')};pl=read('b08_plates');n1=[int(x) for r in dm for a in re.sub(r'\(.*?\)|\d+v','',r['page']).split(';') for x in (range(int(a.split('–')[0]),int(a.split('–')[-1])+1) if a.strip() else ())]
    assert len(mn)==148 and mn-set(n1)=={16,78,83,25,26,35,36,185,186,187,188,189,191} and not set(n1)-mn  # three only in Strzygowski's 1901 table, ten (Book XI) only in Bernabò 1998
    assert len(pl)==36 and [r['page'] for r in pl if r['plate'].startswith('Redin')]==['156','157','167','176','177'] and all(int(r['page']) in mn and hashlib.sha256((root/'images'/(r['image']+'.jpg')).read_bytes()).hexdigest()==r['sha256'] for r in pl)
    vc=index(read('vienna_cards'),'negative');assert len(vc)==117 and [sum(r['shelfmark']==k for r in vc.values()) for k in ('A-01','B-08')]==[52,65]
    assert vc['NB 102.044']['page']=='7' and all(int(p) in mn for r in vc.values() if r['shelfmark']=='B-08' for p in r['page'].split('; '))
    assert {r['page'] for r in vc.values() if r['shelfmark']=='A-01'}-{{'299v':'229v','55r':'55v'}.get(v['catalogue_folio'],v['catalogue_folio']) for v in vienna.values()}=={'8v','10v','81v','83r','84r','107v','216v'}
    mi=read('milan_b08');nop={p['page']:p for p in P['physiologus'] if p['status']=='none' and p['book']=='Physiologus'} if isinstance(P,dict) else {};assert len(mi)==23 and len({r['page'] for r in mi})==23 and len(nop)==36 and {r['page'] for r in mi}<=set(nop) and [sum(r['match']==k for r in mi) for k in ('close','subject')]==[12,11] and all(p['milan'] for k,p in nop.items() if k in {r['page'] for r in mi}) and '(f. 10r; here p. 20)' in wit[-1]['finding'] and '51 chapters and 55 pictures' in wit[-1]['finding'] and {106,130}<={int(r['page']) for r in mi} and len(mi)-2==21 and [r['page'] for r in mi if r['sofia']]==['79','89'] and 'prints five more Sofia pages' in wit[-1]['finding']
    for r in mi: n=int(r['milan_folio'][:-1]);assert int(r['scan_image'])==10+2*n-(r['milan_folio'][-1]=='r') and r['url'].endswith('0b02da8280051be8')
    lb=read('lost_b08');assert [r['leaf'] for r in lb]==[r['leaf'] for r in lv if r['lost']] and all(all(r.values()) for r in lb) and all(r['url'].startswith('https://gallica.bnf.fr/ark:/12148/btv1b107240909/f') for r in lb)
    st=read('stones_b08');ns={p['page']:p for p in P['physiologus'] if p['status']=='none' and p['book']=='Book of stones'};assert len(st)==9 and set(ns)=={r['page'] for r in st} and all(ns[r['page']]['stone']==r and r['stone']==ns[r['page']]['scenes'][0]['passage'] and all(v for k,v in r.items() if not k.startswith('before_')) for r in st) and [r['page'] for r in st if r['before_url']]==['141'] and st[0]['before_greek'].startswith('Σάρδιον')
    ko=read('kosmas_b08');nk={p['page']:p for p in P['physiologus'] if p['status']=='none' and p['book']=='Christian Topography'};assert len(nk)==15 and set(nk)-{r['page'] for r in ko}=={'170'} and len(ko)==14 and all(nk[r['page']]['kosmas']==r for r in ko) and sum(r['match']=='close' for r in ko)==5 and sum(not r['sinai_url'] for r in ko)==4 and wit[68]['source'].startswith('E. O. Winstedt')
    assert len({r['image'] for r in ko})==12 and {f.stem for f in (root/'images').glob('kosmas-florence-*.jpg')}=={r['image'] for r in ko} and all(hashlib.sha256((root/'images'/(r['image']+'.jpg')).read_bytes()).hexdigest()==r['image_sha256'] for r in ko)
    for r in ko: assert r['florence_url'].startswith('https://tecabml.contentdm.oclc.org/digital/collection/plutei/id/14') and bool(r['sinai_image'])==bool(r['sinai_url']) and r['sinai_url'].endswith('?sp='+r['sinai_image'] if r['sinai_image'] else '')
    pe=read('peers_b08');assert [int(r['figure']) for r in pe]==list(range(1,23)) and len({r['page'] for r in pe})==22 and all(int(r['page']) in mn for r in pe)
    be=read('bernabo_b08');bp={int(r['page']) for r in be};assert [int(r['figure']) for r in be]==list(range(1,90)) and len(bp)==88 and bp<=mn
    # every page seen in another source is in Bernabò, and his negatives agree with the card index
    assert {int(r['page']) for r in pl+pe+[m for m in read('millet') if not m['note'].startswith('Not B-08')]}<=bp
    assert all(r['page'] in vc[x]['page'].split('; ') for r in be for x in r['vienna_negative'].split('; ') if x) and {p for r in vc.values() if r['shelfmark']=='B-08' for p in r['page'].split('; ')}<={str(p) for p in bp}
    rn=read('redin_b08');assert len({r['figure'] for r in rn})==len({r['page'] for r in rn})==10 and {r['page'] for r in rn}<={r['page'] for r in be if r['paris_negative']}  # all ten are in the Paris set
    rt=read('redin_texts');assert len({r['page'] for r in rt})==len(rt)==23 and all(int(r['page']) in mn and r['description'] for r in rt) and {int(r['page']) for r in rt}-bp=={160,169,170,173,174,175,182,183}
    assert all(int(l.rstrip('v'))*2-(l[-1]!='v')==int(r['page']) for r in rt for l in [r['smirnov_leaf']] if l and r['page'] not in ('182','183'))
    slips=set()
    for r in dm:
        fs=re.findall(r'(\d+)([rv])',r['original_folio']);got=[at[int(f)]+(s=='v') for f,s in fs if int(f) in at]
        if got and got!=[int(x) for x in re.findall(r'\b\d+\b(?!v)',r['page'])]:slips.add(r['original_folio'])
    assert slips=={'14v; 15v','22v; 24v','63r'},slips  # 1901 prints 15r, 23v and 63v
    hs=[x for r in dm for x in r['hautes_etudes'].split('; ') if x];nb=[x for r in dm for x in r['buberl'].split('; ') if x]
    assert sorted(hs)==['H. %d'%i for i in range(752,775)] and len(nb)==len(set(nb))==58 and [r['section'] for r in dm].count('Kosmas')==25
    assert all(x.startswith('NB 102.') and 43<=int(x[-3:])<=107 for x in nb if x!='NB 112.044')  # as printed; the run 102.043-107 has no 102.044
    assert millet['52247']['note'].startswith('Not B-08: this is the Octateuch (A-01), f. 8v') and '52247' in index(read('zeri_inventory'),'zeri_inventory')['4920']['note']
    mp={r['page'] for r in read('millet')}
    assert [r['hautes_etudes'] for r in dm if r['hautes_etudes'] and not mp&set(re.split(r'[;() ]+',r['page']))]==['H. 758','H. 765']  # no Princeton print
    print(len(nb),'Buberl and',len(hs),'Hautes Etudes negatives of B-08 in Demus’s table.')
    ga=index(read('liste'),'shelfmark')
    assert {k:r['ga_number'] for k,r in ga.items()}=={'Γ-01':'1257','Γ-02':'1258','Γ-05':'1259'}
    assert all(r['diktyon']==cat[k]['diktyon'] and r['url'].endswith('='+r['liste_doc_id']) and r['liste_shelfmark'].startswith("G' "+str(int(k[2:]))+' ') for k,r in ga.items())
    assert all('Gregory–Aland '+r['ga_number'] in cat[k]['note'] for k,r in ga.items()) and 'no Gregory–Aland number' in cat['Γ-28']['note']
    assert {k:(r['von_soden'],r['shelfmark_1908']) for k,r in ga.items()}=={'Γ-01':('ε 1104','Γ′ 2'),'Γ-02':('ε 1307','Γ′ 1'),'Γ-05':('','')}  # Gregory 1908, p. 353
    assert all(r['von_soden'] in cat[k]['note'] for k,r in ga.items() if r['von_soden'])
    print(len(ga),'Gospel books carry Gregory–Aland numbers in the INTF Liste.')
    # Ehrhard, Ueberlieferung III.1, pp. 160-163: the commemorations of A-04 (siglum N), September to December.
    men=read('a04_menologion')
    assert [int(r['order']) for r in men]==list(range(1,59)) and men[0]['day']=='1 Sept' and men[-1]['commemoration']=='Melania of Rome'
    assert sum(r['metaphrastic']!='no' for r in men)==16 and {r['ehrhard_page'] for r in men}=={'161','162','163'}
    assert all(r['url'].endswith('/page/n'+str(int(r['ehrhard_page'])+3)+'/mode/1up') for r in men) and '82 texts' in cat['A-04']['note']
    print(len(men),'commemorations reconstructed for A-04 from Ehrhard;',sum(r['metaphrastic']!='no' for r in men),'draw on the Metaphrast.')
    # Calanna 2013: Zeri inventory numbers of prints she reproduces. Inventory numbers run in print order, with the mount numbers.
    zi=index(read('zeri_inventory'),'zeri_inventory')
    assert all(r['mount']==mounts.get(r['handle'],{}).get('mount','') for r in zi.values() if r['handle'])
    ms=sorted((int(r['mount'].split('-')[0]),int(k)) for k,r in zi.items() if r['mount'])
    assert all(a[1]<b[1] and b[1]-a[1]<=b[0]-a[0] for a,b in zip(ms,ms[1:]))
    assert 4363<=dict((m,i) for m,i in ms)[212]<=4380  # booklet XIII cover
    assert all(r['handle'] in photos for r in zi.values() if r['handle'])
    assert len(index(read('plate_citations'),'occurrence'))==51
    pdf=root.parent/'Smyrna-1877.pdf'
    if pdf.exists():assert hashlib.sha256(pdf.read_bytes()).hexdigest()==read('references')[0]['sha256']
    print(len(cat),'printed entries,',len(reviews),'descriptions reviewed,',len({x['handle'] for x in links}),'linked photos')
    ts=read('text_survey'); assert len({r['handle'] for r in ts})==len(ts)==294 and {r['handle'] for r in ts}<={r['handle'] for r in read('bologna')} and [sum(r['amount']==k for r in ts) for k in ('passage','several lines','one or two lines','scraps')]==[7, 42, 135, 110] and all(r['amount'] in ('passage','several lines') if r['lines'] else r['amount'] in ('one or two lines','scraps') for r in ts) and all((int(r['lines'])>=10)==(r['amount']=='passage') for r in ts if r['lines'])
    rd=read('reading_a01'); assert [r['vat'] for r in rd]==['15r','15v','15v','15v','15r','16r','16r']+['16r']*7+['15v','15v','15r']+['16r']*2+['16v']*11+['17r','16v']+['17r']*3+['','16v','','17r']+['216v','217r','216v','217r','217r','217r','217r','217v','217v','217v','217v','217v','217v','218r']+['162r','162r','162r','162r','162r','162r','162r','162r','162r','165v','165v','165v','167v','167v'] and [r['place'] for r in rd]==['5r']*4+['between']*3+['5v']*7+['unplaced']*3+['before 6r']*8+['6r']*3+['6r to 6v']*2+['6v']*5+['unplaced 6']*4+['220v']+['220v to 221v']*11+['221v','222r']+['158r']*9+['161v']*3+['163v']*2 and all(r['text'].count('{')==r['text'].count('}') and r['text'].count('*')%2==0 for r in rd) and all(r['text'][0]+r['text'][-1]=='{}' for r in rd if r['place'] in ('between','unplaced','before 6r','6r to 6v','unplaced 6','220v to 221v'))
    lc=read('leipzig_comparison'); assert len(lc)==18 and [r['kind'] for r in lc].count('Bible')==9 and [r['folio'] for r in lc if 'different order' in r['result']]==['5r','9v'] and {r['handle'] for r in lc}<={r['handle'] for r in read('bologna')} and all(r['url'].startswith('https://books.google.com/books?id='+{'1':'6yBVAAAAcAAJ','2':'FiNVAAAAcAAJ'}[r['volume']]+'&pg=PA') and int(r['column'])-int(r['url'].rsplit('PA',1)[1]) in (0,1) for r in lc)
    va=read('vatican_comparison'); assert next(r for r in va if r['handle'].endswith('73837'))['note'].endswith('57v (746: f. 117v).'); vx=[r for r in va if r['book'] in ('Leviticus','Judges','Ruth')]; assert len(va)==57 and [(r['folio'],r['handle'][-5:]) for r in vx if not r['vat']]==[('120v','73995'),('141r','74004'),('239r','')] and [(r['folio'],r['vat'],r['viewer'],r['picture']) for r in read('vatican746')]==[('120v','268r','51','near'),('141r','304v','146','same'),('239r','468r','609','elsewhere')] and all((r['book'],r['passage'])==next((x['book'],x['passage']) for x in va if x['folio']==r['folio']) for r in read('vatican746')) and all(r['picture']==r['wording']==r['viewer']=='' for r in vx if not r['vat']) and {r['handle'] for r in vx if r['handle']}=={r['handle'] for r in ts if r['book']=='Leviticus' and r['amount']=='one or two lines'} and all((r['source']=='Bologna')==bool(r['handle']) and r['source'] in ('Bologna','Hesseling','Vienna') for r in va) and [sum(r['picture']==k and r['vat']!='' for r in va) for k in ('same','near','')]==[24,24,6] and (lambda k:k==sorted(k))([int(r['viewer']) for r in va if r['vat'] and r['book'] in ('Leviticus','Judges','Ruth')])
    # Leaves lost from A-01 (Lowden 1992, app. 1). Page offset to Vat. gr. 747 grows by a leaf at each; 747 lost one of its own before Smyrna 240.
    lo=read('lost_a01'); pn=lambda f:int(f[:-1])*2+(f[-1]=='v'); off={r['folio']:pn(r['vat'])-pn(r['folio']) for r in va if r['vat']}
    assert [r['after'] for r in lo]==['2','126','228','238','244'] and sum(int(r['pictures']) for r in lo)==10 and off['128r']-off['125v']==3 and off['233r']-off['228v']==2 and off['240v']==off['233r'] and off['247r']-off['244r']==2
    assert all(not ou[n]['smyrna'] for n in ('346','347','348','349','359',*map(str,range(370,390)))) and [n for r in lo for n in r['ouspensky'].split()]==['232','323','324','325','346','347','348','349','359'] and {'211',*map(str,range(295,300))}.isdisjoint({n for r in cov for n in r['mounts'].split()})
    vc=[r for r in va if r not in vx]; sv={r['handle']:r for r in ts}; assert len({r['handle'] for r in vc})==len(vc)==41 and {r['handle'] for r in ts if r['amount']=='several lines'}-{r['handle'] for r in vc}=={'20.500.14008/73945'} and all(sv[r['handle']]['folio']==r['folio'] and sv[r['handle']]['seen']=='larger copy' for r in vc) and [sum(r['picture']==k for r in vc) for k in ('same','near','')]==[18,18,5] and sum(r['wording']=='small' for r in vc)==3 and all(r['wording'] in ('same','small') for r in vc) and (lambda k:k==sorted(k))([int(r['viewer']) for r in sorted(vc,key=lambda r:(int(r['vat'][:-1]),r['vat'][-1]))])
    print('Checks passed.' ,len(inv),'records,',len(ep),'verses,',len(plates),'local photographs,',len(links),'links.')
def export():
    db=sqlite3.connect(root/'smyrna.sqlite')
    with db:
        db.execute('DROP VIEW IF EXISTS joshua_comparison')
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
        db.execute("""CREATE VIEW joshua_comparison AS SELECT j.*,b.reference AS bologna_passage,
                   b.description AS bologna_description, r.label AS previous_label
                   FROM joshua j LEFT JOIN bologna b USING(handle) LEFT JOIN review r USING(handle)
                   ORDER BY CAST(j.position AS INTEGER)""")
        assert db.execute('select count(*) from joshua_comparison').fetchone()[0]==18
        assert db.execute('select count(*) from historical_index where pinakes is null').fetchone()[0]==9
        assert db.execute('select count(*) from folio_index where status is not null').fetchone()[0]==len(read('links'))
    db.close()
if __name__=='__main__':validate();export()
