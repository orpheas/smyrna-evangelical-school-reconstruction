"""Collect unmodified IIIF previews for records with blank descriptions. Cache on disk."""
import csv, json, concurrent.futures, time, urllib.request as req,hashlib,sys
from pathlib import Path
root=Path(__file__).resolve().parents[1]
src=root/'data'
cache=root.parent/'cache'
cache.mkdir(exist_ok=True)
table=list(csv.DictReader((src/'bologna.csv').open(encoding='utf-8-sig',newline='')))
def read(url,dest):
 if dest.exists():return dest.read_bytes()
 with req.urlopen(url,timeout=32) as res: data=res.read()
 if dest.suffix=='.jpg':
  assert data.startswith(b'\xff\xd8') and data.endswith(b'\xff\xd9')
 else:json.loads(data)
 dest.write_bytes(data);time.sleep(.4);return data
def collect(r):
 n=r['handle'].split('/')[-1]
 try:
  assert r['license']=='http://creativecommons.org/licenses/by-nc/4.0/'
  a=json.loads(read(r['iiif_manifest'],cache/f'{n}.json'))
  assert a['label']==r['title']
  c=a['sequences'][0]['canvases']
  service=c[0]['images'][0]['resource']['service']['@id']
  assert service.startswith('https://historica.unibo.it/iiif-server/')
  url=service+'/full/800,/0/default.jpg'
  data=read(url,root/'images'/(r['uuid']+'.jpg'))
  print(n,len(c),len(data),flush=True)
  return [r['uuid'],url,hashlib.sha256(data).hexdigest()]
 except Exception as e:print(n,'error',repr(e),flush=True)
if __name__=='__main__':
 selected=[r for r in sorted(table,key=lambda r:r['handle']) if not r['description'] or r['handle'].split('/')[-1] in sys.argv[1:]]
 plates={r['uuid']:list(r.values()) for r in csv.DictReader((src/'plates.csv').open(encoding='utf-8-sig',newline=''))}
 with concurrent.futures.ThreadPoolExecutor(4) as ex:
  for row in ex.map(collect,selected):
   if row:plates[row[0]]=row
 with (src/'plates.csv').open('w',encoding='utf-8',newline='') as f:
  w=csv.writer(f);w.writerow(['uuid','image_url','sha256']);w.writerows(plates.values())
