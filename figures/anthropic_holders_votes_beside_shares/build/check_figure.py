"""Check the card against its record.

    python3 -I -B build/check_figure.py [ELEMENTS] [FIGURE]

Fails unless: every row of record/ownership_rows.tsv is, cell for cell, the row fact of record/facts.tsv found in the page;
every string of record/strings.tsv is drawn once, word for word, resting on the same facts,
and no other string is drawn; every number in a string stands in the words of the facts it rests on or is the printed
page of one; every quotation in a string stands in those words; each "Page" string names the printed page of its fact;
the holder rows are those of record/ownership_rows.tsv less the two sub-rows and the group row, one row a holder,
each with the row's own cell of shares offered; ranked top to bottom by the table's "% of Total Voting Power After the Offering" (numbers, then "*", then the dash),
ties by the share count after the offering; each holder's share cell and votes cell is the row's own cell ("less than
1%" for "*", as the * note reads); a bar stands only beside a cell printing a percent, its length that number times
BAR_PX_PER_POINT (within 1 px); no refused word is drawn (outside quotations for pronouns); no date, page, class or
number is broken across lines; every line but the source line is set at 64 px type or more; the page is 3000 by 3000;
between two strings set one above the other there is a clear row of pixels.
Last line "check_figure: PASS" or "check_figure: FAIL".
"""
import argparse
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common  # noqa: E402
from draw import BAR_PX_PER_POINT  # noqa: E402
from fold import norm  # noqa: E402

REFUSED = [r'\beconomic\w*', r'\bprofit\w*', r'\bvoted by\b', r'\b80\s?%', r'\bpledg\w*', r'\bdedicat\w*', r'\bdonat\w*',
           r'\bintend\w*', r'\bintent\w*', r'\bplans? to\b', r'\bwants? to\b', r'\bin order to\b', r'\bso that\b',
           r'\bscheme\w*', r'\bdesigned to\b', r'\bmotive\w*', r'\bto keep control\b', r'\bpurpose\w*', r'\bgives? away\b']
PRONOUNS = r'\b(he|him|his|himself|she|her|hers|herself|they|them|their|theirs|themselves)\b'
GLUE = [r'(?:November|September) \d{1,2}, \d{4}', r'Page \d+', r'Form \S+', r'Class [A-Z]\b', r'\d[\d,.]*%', r'less than 1%']
READ, FOOT = 64, 30
NOT_HOLDERS = ('Shares subject to voting proxies', 'Total')


def box(e):
    return [int(v) for v in e['box'].split(',')]


def ranked_rows(entry):
    rows = common.read_tsv(os.path.join(entry, 'record/ownership_rows.tsv'))
    hold = [r for r in rows if r['name_as_printed'] not in NOT_HOLDERS and not r['name_as_printed'].startswith('All executive officers')]
    num = lambda s: int(s.replace(',', '')) if s not in ('—', '') else 0  # noqa: E731

    def key(r):
        v = r['after_votes_pct']
        tier = 0 if v.endswith('%') else (1 if v == '*' else 2)
        return (tier, -(float(v.rstrip('%')) if tier == 0 else 0),
                -(num(r['after_A_shares']) + num(r['after_F_shares']) + num(r['after_T_shares'])), int(r['row_no']))
    return sorted(hold, key=key)


def plain(text):
    return ' '.join(text.split('"')[0::2])


def check(entry=common.ENTRY, elements=None, figure=None, out=print):
    from PIL import Image
    rec = common.load(entry)
    strings = {k: v for k, v in rec['strings'].items() if v['view'] in ('both', 'main')}
    els = common.read_tsv(elements or os.path.join(entry, 'elements.tsv'))
    bad, by = [], {}
    for e in els:
        if e['element_id'] in by:
            bad.append(f'{e["element_id"]}: drawn twice')
        by[e['element_id']] = e
    for sid, s in strings.items():
        e = by.get(sid)
        if not e:
            bad.append(f'{sid}: not drawn')
        elif (e['text'], e['rests_on']) != (s['text'], s['rests_on']):
            bad.append(f'{sid}: drawn "{e["text"]}", the record has "{s["text"]}"')
    texts = []
    for e in els:
        eid = e['element_id']
        facts, unknown = common.rows_of(rec, e['rests_on'])
        for u in unknown:
            bad.append(f'{eid}: rests on {u}, which is in no table')
        if not facts:
            bad.append(f'{eid}: rests on nothing')
        if e['kind'] == 'bar':
            m = re.fullmatch(r'(\d+(?:\.\d+)?)%', e['text'])
            b = box(e)
            if not m or abs((b[2] - b[0]) - float(m.group(1)) * BAR_PX_PER_POINT) > 1:
                bad.append(f'{eid}: its length is not its cell times the scale')
            if by.get(eid.replace('-bar', '-votes'), {}).get('text') != e['text']:
                bad.append(f'{eid}: the bar draws another value than its cell')
            continue
        texts.append(e)
        if eid not in strings:
            bad.append(f'{eid}: drawn, and not in the record')
        for n in sorted(common.numbers(e['text'])):
            if not common.number_in(n, facts):
                bad.append(f'{eid}: number {n} is in none of its facts')
        for q in common.quotes(e['text']):
            if not any(norm(q) in norm(f['words']) for f in facts):
                bad.append(f'{eid}: quotation not in its facts: "{q}"')
        if e['kind'] == 'page' and [e['text']] != ['Page ' + f['page'] for f in facts]:
            bad.append(f'{eid}: {e["text"]} is not the printed page of its fact')
        for rx in REFUSED:
            if re.search(rx, e['text'], re.I):
                bad.append(f'{eid}: refused words: {rx}')
        if re.search(PRONOUNS, plain(e['text']), re.I):
            bad.append(f'{eid}: a pronoun outside a quotation')
        for rx in GLUE:
            for m in re.finditer(rx, e['text']):
                if not any(m.group(0) in ln for ln in e['lines'].split(' / ')):
                    bad.append(f'{eid}: "{m.group(0)}" broken across lines')
        if float(e['size_px'] or 0) < (FOOT if e['kind'] == 'foot' else READ):
            bad.append(f'{eid}: set at {e["size_px"]} px')
    # the table record, against the row facts found in the page (record/facts.tsv, R- rows)
    cols = ['before_A_shares', 'before_A_pct', 'before_F_shares', 'before_F_pct', 'before_T_shares', 'before_T_pct',
            'before_votes_pct', 'A_offered', 'after_A_shares', 'after_A_pct', 'after_F_shares', 'after_F_pct',
            'after_T_shares', 'after_T_pct', 'after_votes_pct']
    for r in common.read_tsv(os.path.join(entry, 'record/ownership_rows.tsv')):
        f = rec['facts'].get(f'R-{int(r["row_no"]):02d}')
        cells = ' '.join([r['name_as_printed'], r['note_marks']] + [r[c] for c in cols])
        if not f or norm(cells) != norm(f['words']) or [k for k, x in r.items() if x == '' and k != 'note_marks']:
            bad.append(f'row {r["row_no"]}: the table record is not its row fact')
    # the holder rows, against the table
    want = ranked_rows(entry)
    got = sorted((i for i in by if re.fullmatch(r'h\d\d-name', i)), key=lambda i: box(by[i])[1])
    if [by[i]['text'] for i in got] != [r['name_as_printed'] for r in want]:
        bad.append('the holder rows are not the table\'s holders in the ranked order')
    for i, r in zip(got, want):
        h = i[:3]
        sh = by.get(h + '-shares', {}).get('text', '')
        cell = r['after_A_shares'] if r['after_A_shares'] != '—' else (
            r['after_F_shares'] + ' share, Class F' if r['after_F_shares'] != '—' else (
                r['after_T_shares'] + ' share, Class T' if r['after_T_shares'] != '—' else '—'))
        if sh != cell:
            bad.append(f'{h}: shares "{sh}" is not the row\'s cell "{cell}"')
        if by.get(h + '-offered', {}).get('text') != r['A_offered']:
            bad.append(f'{h}: offered is not the row\'s cell "{r["A_offered"]}"')
        v = by.get(h + '-votes', {}).get('text', '')
        if v != {'*': 'less than 1%'}.get(r['after_votes_pct'], r['after_votes_pct']):
            bad.append(f'{h}: votes "{v}" is not the row\'s cell "{r["after_votes_pct"]}"')
        if (h + '-bar' in by) != r['after_votes_pct'].endswith('%'):
            bad.append(f'{h}: a bar where the cell prints no number, or none where it does')
        if f'R-{int(r["row_no"]):02d}' not in by.get(h + '-name', {}).get('rests_on', '').split():
            bad.append(f'{h}: the name does not rest on its row')
    im = Image.open(figure or os.path.join(entry, 'figure.png')).convert('RGB')
    pairs = 0
    if im.size != (3000, 3000):
        bad.append(f'the page is {im.size}, not 3000 by 3000')
    else:
        px = im.load()
        light = lambda p: min(p) > 150  # noqa: E731  paper only, not ink, not a bar
        for a in texts:
            for b in texts:
                ba, bb = box(a), box(b)
                if a is b or not (ba[0] < bb[2] and bb[0] < ba[2]) or not 0 <= bb[1] - ba[3] <= 40:
                    continue
                pairs += 1
                x0, x1 = max(ba[0], bb[0]), min(ba[2], bb[2])
                if not any(all(light(px[x, y]) for x in range(x0, x1)) for y in range(max(0, ba[3] - 14), bb[1] + 14)):
                    bad.append(f'no clear row of pixels between {a["element_id"]} and {b["element_id"]}')
    for b in bad:
        out('PROBLEM ' + b)
    out(f'{len(texts)} strings and {len(els) - len(texts)} bars on {len(rec["facts"])} facts; {len(want)} holder rows; {pairs} stacked pairs with a clear row')
    out('check_figure: PASS' if not bad else 'check_figure: FAIL')
    return not bad


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('elements', nargs='?')
    ap.add_argument('figure', nargs='?')
    a = ap.parse_args()
    sys.exit(0 if check(elements=a.elements, figure=a.figure, ) else 1)
