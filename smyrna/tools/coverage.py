"""Build data/coverage_a01.csv: which surviving photographs cover each page of the Octateuch (A-01).

One row per folio side that has a miniature in Ouspensky's 1907 concordance or in any photograph.
Sources: Ouspensky 1907 (scene list), Hesseling 1909 via the Princeton Index (illustration numbers),
the Bologna prints (Zeri), Buberl's Vienna negatives, Strzygowski's 1899 plates, and single prints
(Princeton Millet, Zeri inventory). Matching is by folio side, so a page with several scenes counts
as covered when any photograph shows it; the counts columns show where scenes may be missing.

Usage: python -X utf8 tools/coverage.py [--check]
"""
import csv, io, re, sys
from pathlib import Path

DATA = Path(__file__).resolve().parent.parent / 'data'
OUT = DATA / 'coverage_a01.csv'
BOOKS = ['Genesis', 'Exodus', 'Leviticus', 'Numbers', 'Deuteronomy', 'Joshua', 'Judges', 'Ruth']
FIELDS = ['folio', 'book', 'ouspensky', 'ouspensky_scenes', 'hesseling', 'hesseling_count', 'subject',
          'bologna_prints', 'mounts', 'vienna', 'strzygowski', 'other', 'status', 'unphotographed', 'note']

# Subjects of pages whose pictures differ from the Index's record after a01_placements.csv.
SUBJECT = {
    '11r': 'Adam: in Garden of Eden; Four Rivers of Paradise (Genesis 2:8-14)',
    '11v': '',
    '30r': 'Isaac promised; Abraham circumcising (Genesis 17:15-27)',
    '30v': 'Abraham entertaining the Angels (Genesis 18:2-10)',
    '48r': 'Shechemites circumcised and killed; Jacob at Altar; Death of Rachel (Genesis 34-35)',
}


def read(n):
    with open(DATA / f'{n}.csv', encoding='utf-8-sig', newline='') as f:
        return list(csv.DictReader(f))


def key(s):
    m = re.match(r'\s*(\d+)\s*([rv])\s*$', s or '')
    return (int(m[1]), m[2]) if m else None


def label(k):
    return f'{k[0]}{k[1]}'


def nums(s):
    out = []
    for p in re.split(r'[,;]\s*', s or ''):
        m = re.match(r'\s*(\d+)\s*-\s*(\d+)', p)
        if m:
            out += map(str, range(int(m[1]), int(m[2]) + 1))
        elif re.match(r'\s*\d+[a-z]?', p):
            out.append(re.match(r'\s*(\d+[a-z]?)', p)[1])  # Hesseling has a 41a
    return out


def build():
    prin, ousp = read('princeton_index'), read('ouspensky')
    folio_of = {x['handle']: key(x['index_folio']) for x in read('index_matches')}
    # Prints that Ouspensky's quoted Smyrna captions or his concordance put on another page than
    # the Princeton Index record does (data/a01_placements.csv). Hesseling's number moves with them.
    placed = {x['handle']: x for x in read('a01_placements') if x['kind'] == 'moved'}
    moved_ill = {x['hesseling']: key(x['folio']) for x in placed.values()}
    for h, x in placed.items():
        folio_of[h] = key(x['folio'])
    mount_of = {x['handle']: x['mount'] for x in read('mounts')}
    rows = {}

    def row(k):
        return rows.setdefault(k, {'ousp': [], 'hes': [], 'subj': [], 'bol': 0, 'mounts': [], 'vie': [], 'str': [], 'oth': []})

    for x in ousp:
        if x['smyrna'].strip():
            row(key(x['smyrna']))['ousp'].append(int(x['number']))
    starts = {}
    for x in prin:
        k = key(x['folio'])
        r = row(k)
        for n in nums(x['illustrations']):
            row(moved_ill.get(n, k))['hes'].append(n)
        r['subj'].append(x['subject'])
        m = re.search(r'\((%s) \d' % '|'.join(BOOKS), x['subject'])
        if m:
            starts[m[1]] = min(starts.get(m[1], k), k)
    for x in read('bologna'):
        r = row(folio_of[x['handle']])
        r['bol'] += 1
        if mount_of.get(x['handle']):
            r['mounts'].append(mount_of[x['handle']])
    for x in read('vienna'):
        k = folio_of.get(x['handle']) or key(x['folio'])
        row(k)['vie'].append(x['onb_id'])
    for x in read('strzygowski'):
        row(key(x['folio']))['str'].append(x['plate'])
    for x in read('millet'):
        m = re.match(r'Not B-08: this is the Octateuch \(A-01\), f\. (\d+[rv])', x['note'])
        if m:
            row(key(m[1]))['oth'].append('Princeton Millet ' + x['record'])
    for x in read('zeri_inventory'):
        if x['handle'] in folio_of:
            row(folio_of[x['handle']])['oth'].append('Zeri inv. ' + x['zeri_inventory'])

    # Scenes Ouspensky lists with no Hesseling illustration on the same side. Where the other
    # side of the same leaf has Hesseling illustrations that Ouspensky does not list, the two
    # sources disagree only about recto and verso, so those scenes count as photographed.
    short = {k: max(0, len(r['ousp']) - len(set(r['hes']))) for k, r in rows.items()}
    spare = {k: max(0, len(set(r['hes'])) - len(r['ousp'])) for k, r in rows.items()}
    note = {k: '' for k in rows}
    for k in sorted(rows):
        other = (k[0], 'v' if k[1] == 'r' else 'r')
        moved = min(short[k], spare.get(other, 0))
        if moved:
            short[k] -= moved
            spare[other] -= moved
            note[k] = f'Hesseling places {moved} of these scenes on {label(other)}.'
            note[other] = f'Ouspensky lists this scene on {label(k)}.'

    # Pages checked against the prints (data/coverage_review.csv): most photographs show two or
    # more of Ouspensky's scenes in bands or panels of one picture.
    review = {x['folio']: x for x in read('coverage_review')}
    # Verdict 'subject': the pictures themselves were compared, and the note replaces the one that
    # only pairs numbers across the leaf.
    subject = {f for f, x in review.items() if x['verdict'] == 'subject'}
    seen = lambda r: r['hes'] or r['bol'] or r['vie'] or r['str'] or r['oth']
    # A page with no photograph of its own may still be checked: its scene is photographed on a
    # neighbouring page where the other source places it (verdict 'elsewhere').
    need = {label(k) for k, r in rows.items() if short[k] and (seen(r) or note[k])}
    assert need <= set(review) and all(x['verdict'] in ('elsewhere', 'subject') for f, x in review.items() if f not in need), 'review every short page'

    order = [starts[b] for b in BOOKS]
    out = []
    for k in sorted(rows):
        r = rows[k]
        book = BOOKS[max(i for i, s in enumerate(order) if s <= k)]
        photographed = r['hes'] or r['bol'] or r['vie'] or r['str'] or r['oth']
        if short[k] and label(k) in review and review[label(k)]['verdict'] == 'elsewhere':
            status, short[k] = 'Photographed on another page; checked', 0
        elif not photographed and not note[k]:
            status = 'No known photograph'
        elif short[k] and review[label(k)]['verdict'] in ('covered', 'subject'):
            status, short[k] = 'Photographed; checked', 0
        elif short[k] and review[label(k)]['verdict'] == 'possible gap':
            status, short[k] = 'Possible gap; checked', len(r['ousp']) - int(review[label(k)]['scenes_seen'])
        elif short[k]:
            status = 'Fewer photographs than scenes'
        elif not r['ousp'] and not note[k] and label(k) not in subject:
            status = 'Photographed; not in Ouspensky'
        else:
            status = 'Photographed'
        out.append({
            'folio': label(k), 'book': book,
            'ouspensky': ' '.join(map(str, r['ousp'])), 'ouspensky_scenes': str(len(r['ousp'])),
            'hesseling': ' '.join(sorted(set(r['hes']), key=lambda n: (int(re.match(r'\d+', n)[0]), n))), 'hesseling_count': str(len(set(r['hes']))),
            'subject': SUBJECT.get(label(k), '; '.join(dict.fromkeys(r['subj']))),
            'bologna_prints': str(r['bol']), 'mounts': ' '.join(sorted(r['mounts'], key=lambda m: (int(re.match(r'\d+', m)[0]), m))),
            'vienna': ' '.join(r['vie']), 'strzygowski': ' '.join(r['str']), 'other': '; '.join(r['oth']),
            'status': status, 'unphotographed': str(short[k]),
            'note': ' '.join(x for x in ('' if label(k) in subject else note[k], review[label(k)]['observation'] if label(k) in review else '') if x),
        })
    buf = io.StringIO()
    w = csv.DictWriter(buf, fieldnames=FIELDS, lineterminator='\r\n')
    w.writeheader()
    w.writerows(out)
    return buf.getvalue()


if __name__ == '__main__':
    text = build()
    if '--check' in sys.argv:
        sys.exit(0 if OUT.exists() and OUT.read_bytes() == text.encode('utf-8') else 'coverage_a01.csv is out of date')
    OUT.write_bytes(text.encode('utf-8'))
    from collections import Counter
    rows = list(csv.DictReader(io.StringIO(text)))
    print(len(rows), 'folio sides;', dict(Counter(r['status'] for r in rows)))
