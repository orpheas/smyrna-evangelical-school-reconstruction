"""Build the static site in docs/ from the self-contained catalogue."""
import base64
import json
from pathlib import Path
import shutil

from build_reading import comparison_page, joshua_page, leaf_6_page, numbers_page, reading_page
from check import root, validate


def build_site():
    validate()
    destination = root.parent / 'docs'
    image_dir = destination / 'images'
    image_dir.mkdir(parents=True, exist_ok=True)
    offline = (root / 'Smyrna.html').read_text(encoding='utf-8')
    prefix, data_and_script = offline.split('const d=', 1)
    data, end = json.JSONDecoder().raw_decode(data_and_script)
    for image_id, original in data['images'].items():
        source = root / 'images' / (image_id + '.jpg')
        assert original == 'data:image/jpeg;base64,' + base64.b64encode(source.read_bytes()).decode('ascii')
        shutil.copyfile(source, image_dir / source.name)
        data['images'][image_id] = 'images/' + source.name
    catalog = json.dumps(data, ensure_ascii=False, separators=(',', ':')).replace('<', '\\u003c')
    page = prefix + 'const d=' + catalog + data_and_script[end:]
    page = page.replace('<title>', '<meta name="description" content="Explore manuscripts of the Evangelical School of Smyrna through the 1877 catalogue, historical photographs and Greek verse."><title>', 1)
    downloads = '<p>Research materials &nbsp;·&nbsp; <a href="reading-leaf-5.html">Reading leaf 5 of the Octateuch</a>, <a href="reading-leaf-6.html">leaf 6</a>, <a href="reading-numbers.html">three pages of Numbers</a> and <a href="reading-joshua.html">Joshua 2 (trial)</a> &nbsp;·&nbsp; <a href="compare-747.html">The Smyrna Octateuch beside its Vatican relative</a> &nbsp;·&nbsp; <a href="field-notes/folio-224r.html">Two scenes on folio 224r</a> &nbsp;·&nbsp; <a href="field-notes/folio-anchors.html">Folio anchors in Genesis, Numbers and Joshua</a> &nbsp;·&nbsp; <a href="Smyrna-evidence.pdf">Illustrated evidence (PDF)</a> &nbsp;·&nbsp; <a href="Smyrna-1877.pdf">1877 catalogue (PDF)</a> &nbsp;·&nbsp; <a href="https://github.com/orpheas/smyrna-evangelical-school-reconstruction">Project on GitHub</a></p>'
    page = page.replace('</footer>', downloads + '</footer>', 1)
    (destination / 'index.html').write_text(page, encoding='utf-8')
    (destination / 'reading-leaf-5.html').write_text(reading_page(), encoding='utf-8')
    (destination / 'reading-leaf-6.html').write_text(leaf_6_page(), encoding='utf-8')
    (destination / 'reading-numbers.html').write_text(numbers_page(), encoding='utf-8')
    (destination / 'compare-747.html').write_text(comparison_page(), encoding='utf-8')
    (destination / 'reading-joshua.html').write_text(joshua_page(), encoding='utf-8')
    (destination / '.nojekyll').touch()
    for name in ('Smyrna-evidence.pdf', 'Smyrna-1877.pdf'):
        shutil.copyfile(root.parent / name, destination / name)
    print(f"Built {destination} with {len(data['images'])} images")


if __name__ == '__main__':
    build_site()
