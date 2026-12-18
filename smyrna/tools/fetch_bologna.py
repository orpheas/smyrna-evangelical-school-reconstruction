"""Rebuild the Octateuch register from the University of Bologna public DSpace API.
Run with Python 3.10+ and an empty cache folder. No third-party packages required.
The export contains metadata, not reproductions. All source spellings are retained.
"""
import argparse, csv, html, json, re, time, urllib.request
from pathlib import Path
from collections import Counter

SITE = 'https://historica.unibo.it'
BASE = 'Greek Evangelical School of Smyrna, Octateuch (destroyed in 1922)'
QUERY = SITE + '/server/api/discover/search/objects?query=Smyrna%20Octateuch'
def page(n, cache):
    path = cache / ('search'+(str(n) if n else ''))
    if path.exists():
        return json.loads(path.read_bytes())['_embedded']['searchResult']
    url=QUERY+(f'&page={n}' if n else '')+'&size=100'
    print('Fetching',url)
    with urllib.request.urlopen(url,timeout=90) as f:
        data=f.read()
    obj=json.loads(data)['_embedded']['searchResult']
    path.write_bytes(data)
    time.sleep(1)
    return obj

def row(item):
    def field(key):
        return ' | '.join(v['value'] for v in item['metadata'].get(key,[]))
    name,uid = item['name'],item['uuid']
    if not (name==BASE or name.startswith(BASE+': ')):
        return None
    description=html.unescape(re.sub('<[^>]+>','',field('dc.description'))).strip()
    ref=name[len(BASE):].lstrip(': ')
    scene=' — '.join(v for v in (ref,description) if v) or '[No scene given]'
    return dict(scene=scene,url=SITE+'/entities/publication/'+uid,verified_by='record',
                reference=ref,description=description,title=name,uuid=uid,handle=item['handle'],
                iconclass=field('glam.subject.iconclass'),source=field('dc.source'),
                collection=field('dc.relation.fonds'),artist=field('dc.contributor.author'),
                contributor=field('dc.contributor.contributor'),license=field('dc.rights.license'),
                metadata_url=SITE+'/server/api/core/items/'+uid,
                iiif_manifest=(SITE+'/server/iiif/'+uid+'/manifest' if field('dspace.iiif.enabled')=='true' else ''))
def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--cache',type=Path,default=Path('bologna-cache'))
    parser.add_argument('--out',type=Path,default=Path('.'))
    args=parser.parse_args()
    args.cache.mkdir(parents=True,exist_ok=True)
    args.out.mkdir(parents=True,exist_ok=True)
    first=page(0,args.cache)
    items=[]
    for n in range(first['page']['totalPages']):
        pg=first if n==0 else page(n,args.cache)
        assert pg['page']['number']==n
        items.extend(v['_embedded']['indexableObject'] for v in pg['_embedded']['objects'])
    assert len(items)==first['page']['totalElements']==len({i['uuid'] for i in items}), 'Pagination or duplication error'
    rows=[r for i in items if (r:=row(i))]
    if not rows:
        raise ValueError('No items with expected collection title')
    print('Found',len(rows),'matching records out of',len(items))
    print('Descriptions',sum(bool(r['description']) for r in rows),'Iconclass',sum(bool(r['iconclass']) for r in rows))
    print(Counter(r['reference'].split(' ')[0] for r in rows))
    for filename,columns in [('bologna.csv',['scene','url','verified_by']),('bologna_details.csv',list(rows[0]))]:
        with (args.out/filename).open('w',encoding='utf-8',newline='') as f:
            writer=csv.DictWriter(f,fieldnames=columns,extrasaction='ignore')
            writer.writeheader()
            writer.writerows(rows)
if __name__=='__main__':
    main()
