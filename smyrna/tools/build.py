from check import read,root,validate
import base64,json
from pages import pages
validate()
data={n:read(n) for n in ('inventory','bologna','plates','profiles','links','leads','epigrams','catalogue','review','verse_pages','plate_citations','withdrawn','joshua','mounts','vienna','hesseling','strzygowski','princeton_index','index_matches','millet','liste','a04_menologion','rahlfs','witnesses','demus_b08','coverage_a01','texts','gifts','library_history','gorgias','b08_leaves','lost_b08','b08_miniatures','b08_plates','vienna_cards','peers_b08','bernabo_b08','redin_b08','redin_texts','courtauld')}
data['scenes']=[dict(r,book=b) for b in ('Genesis','Exodus','Leviticus','Numbers','Deuteronomy','Joshua','Judges','Ruth') for r in read(b.lower()+'_scenes')]
data['pages']=pages()
data['images']={f.stem:'data:image/jpeg;base64,'+base64.b64encode(f.read_bytes()).decode() for f in sorted((root/'images').glob('*.jpg'))}
(root/'Smyrna.html').write_text((root/'tools'/'template.html').read_text(encoding='utf-8').replace('/*PAYLOAD*/',json.dumps(data,ensure_ascii=False).replace('<','\\u003c')),encoding='utf8')
