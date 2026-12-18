"""Extract plate pointers from cached DBBE records. Requires Beautiful Soup 4.
Usage: python tools/citations.py ../cache > review.csv
Compare output before replacing data/plate_citations.csv.
"""
import csv,sys,re,hashlib
from pathlib import Path
from bs4 import BeautifulSoup
from check import read,index
out=csv.writer(sys.stdout)
out.writerow(['occurrence','weitzmann_bernabo_plate','source'])
hashes=index(read('references'),'url')
for e in read('epigrams'):
 if e['diktyon']!='34031':continue
 data=(Path(sys.argv[1])/(e['occurrence']+'.html')).read_bytes()
 assert hashlib.sha256(data).hexdigest()==hashes[e['url']]['sha256']
 for r in BeautifulSoup(data,'html.parser').select('tr'):
  t=r.get_text(' ',strip=True)
  match=re.search(r'(?:1999: plate |The Byzantine Octateuchs, Princeton:\s*\(image: plate )(\d+)',t)
  if match:
   out.writerow([e['occurrence'],match.group(1),e['url']])
   break
