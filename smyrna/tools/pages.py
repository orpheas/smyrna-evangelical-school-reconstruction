"""The illustrated pages of A-01 and B-08 in reading order, for the Manuscripts view.

status: here = picture on this site; link = picture on another site;
archive = photograph known, not online; none = no known photograph;
lost = leaf already missing before 1922 (lost_a01.csv), never counted as a page.
"""
import csv, re
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / 'data'
BOOKS = ('Genesis', 'Exodus', 'Leviticus', 'Numbers', 'Deuteronomy', 'Joshua', 'Judges', 'Ruth')


def rows(name):
    with open(DATA / (name + '.csv'), encoding='utf-8-sig', newline='') as f:
        return list(csv.DictReader(f))


def illustrations(text):
    found = set()
    for a, b in re.findall(r'(\d+)(?:-(\d+))?', text):
        found.update(range(int(a), int(b or a) + 1))
    return found


def octateuch():
    coverage, index = rows('coverage_a01'), rows('princeton_index')
    folios = [r['folio'] for r in coverage]
    prints, scenes, placed = {f: [] for f in folios}, {f: [] for f in folios}, {}
    for book in BOOKS:
        for r in rows(book.lower() + '_scenes'):
            # The scenes no photograph shows stand on the lost leaves, added below.
            if r['basis'] == 'none':
                continue
            scenes[r['folio']].append({k: r[k] for k in ('passage', 'subject', 'basis')})
            for n in filter(None, r['photographs'].split('; ')):
                if n not in placed:
                    placed[n] = r['folio']
                    prints[r['folio']].append(n)
    matched = {}
    for r in rows('index_matches'):
        n = r['handle'].split('/')[-1]
        matched.setdefault(r['index_folio'], []).append(n)
        if n not in placed:
            placed[n] = r['index_folio']
            prints[r['index_folio']].append(n)
    pages, moved = [], {}
    for r in coverage:
        f = r['folio']
        # Hesseling's list and Ouspensky's table sometimes differ about the page.
        # The picture is shown once, on Ouspensky's page.
        if not prints[f] and not scenes[f] and matched.get(f):
            moved[f] = sorted({placed[n] for n in matched[f]})
            continue
        links = [{'label': 'Hesseling’s 1909 plate', 'url': x['url']} for x in index if x['folio'] == f]
        if not links and not prints[f]:
            wanted = illustrations(r['hesseling']) or ({13} if f == '10v' else set())
            links = [{'label': 'Hesseling’s 1909 plate', 'url': x['url']} for x in index if illustrations(x['illustrations']) & wanted]
        links += [{'label': 'Vienna negative', 'url': x['record']} for x in rows('vienna') if x['folio'] == f]
        sheets = [x for x in rows('courtauld') if x['folio'] == f]
        links += [{'label': 'Courtauld print' + (' %d' % n if len(sheets) > 1 else ''), 'url': x['url']} for n, x in enumerate(sheets, 1)]
        own = [x for x in sheets if x['file']]
        prints[f] = prints[f] + [x['file'] for x in own]
        pages.append({'page': f, 'book': r['book'], 'scenes': scenes[f] or [{'passage': '', 'subject': r['subject'], 'basis': 'print' if prints[f] else 'plate'}],
                      'prints': prints[f], 'links': links, 'status': 'here' if prints[f] else 'link' if links else 'none', 'also': ''})
        for x in own:
            if x['extra_scene']:
                passage, subject = x['extra_scene'].split(' ', 1)
                pages[-1]['scenes'] = pages[-1]['scenes'] + [{'passage': passage, 'subject': subject, 'basis': 'plate'}]
    by = {p['page']: p for p in pages}
    for f, homes in moved.items():
        for h in homes:
            by[h]['also'] = '; '.join(filter(None, [by[h]['also'], f]))
    for r in rows('lost_a01'):
        at = max(i for i, p in enumerate(pages) if p['status'] != 'lost' and int(p['page'][:-1]) <= int(r['after']))
        pictures = r['subjects'].split('; ') if r['pictures'] != '0' else ['Text only, without a picture']
        pages.insert(at + 1, {'page': 'lost-' + r['after'], 'book': r['passage'].split()[-1] if r['after'] == '2' else r['passage'].split()[0],
                              'scenes': [{'passage': '', 'subject': s[0].upper() + s[1:], 'basis': ''} for s in pictures], 'prints': [],
                              'links': [{'label': 'Vat. gr. 747, f. ' + r['vat747'], 'url': 'https://digi.vatlib.it/view/MSS_Vat.gr.747/%04d' % int(r['viewer'])}],
                              'status': 'lost', 'also': r['passage']})
    return pages


def physiologus():
    plates = {r['page']: r for r in rows('b08_plates')}
    weitzmann = {n for r in rows('weitzmann') if r['shelfmark'] == 'B-08' for n in range(int(r['first_page']), int(r['last_page']) + 1)}
    bernabo = {}
    for r in rows('bernabo_b08'):
        bernabo.setdefault(r['page'], r)
    milan = {r['page']: r for r in rows('milan_b08')}
    kosmas = {r['page']: r for r in rows('kosmas_b08')}
    stones = {r['page']: r for r in rows('stones_b08')}
    pages = []
    for r in sorted(rows('b08_miniatures'), key=lambda r: int(r['page'])):
        p = r['page']
        links = [{'label': 'Photograph at Princeton', 'url': x['url']} for x in rows('millet') if x['page'] == p and not x['copy_of_plate'] and not x['note'].startswith('Not B-08')]
        links += [{'label': 'Plate in Peers 2000', 'url': x['url']} for x in rows('peers_b08') if x['page'] == p]
        b = bernabo.get(p)
        pages.append({'page': p, 'book': r['section'], 'scenes': [{'passage': r['chapter'], 'subject': r['subject'], 'basis': ''}],
                      'prints': [plates[p]['image']] if p in plates else [], 'links': links,
                      'status': 'here' if p in plates else 'link' if links else 'archive' if b else 'none',
                      'also': '; '.join(filter(None, ['Bernabò 1998, fig. ' + b['figure'], b['vienna_negative'] and 'Vienna ' + b['vienna_negative']])) if b else '',
                      'weitzmann': bool(b) and int(p) in weitzmann, 'milan': milan.get(p), 'kosmas': kosmas.get(p), 'stone': stones.get(p)})
    return pages


def pages():
    return {'octateuch': octateuch(), 'physiologus': physiologus()}


if __name__ == '__main__':
    from collections import Counter
    P = pages()
    for k, v in P.items():
        print(k, len(v), dict(Counter(p['status'] for p in v)))
        for b in dict.fromkeys(p['book'] for p in v):
            print('  ', b, dict(Counter(p['status'] for p in v if p['book'] == b)))
    print({p['page']: p['also'] for p in P['octateuch'] if p['also']})
