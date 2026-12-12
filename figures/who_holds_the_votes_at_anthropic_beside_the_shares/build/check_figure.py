"""Check the card against its record.

    python3 -I -B build/check_figure.py [ELEMENTS] [FIGURE]

Fails unless: every string of record/strings.tsv is drawn once, word for word, resting on the same facts, and no other
string is drawn; every number in a string stands in the words of the facts it rests on or is the printed page of one;
every number after "Page" or "Pages" is the printed page of one of its facts; every quotation in a string stands in
those words; every highlight is the one the record names; every block of record/blocks.tsv is drawn once, its value
stands in the words of its fact, and its height is its value over its bar's total times the bar's height (within 2
pixels; the shares total is the count the prospectus prints for all classes); the votes blocks sum to 100; the
numbers drawn as the votes bar's labels are the blocks' values; no date, page, class or number is broken across lines;
no refused word is drawn; every string but the source line is set at 46 px or more (the source line at 30 or more);
the page is 3000 by 3000; between two strings set one above the other there is a clear row of pixels; a string with
50.1% carries "stockholders generally" itself or in the line that serves it (the line under the headline; the head of
the votes bar); a string with 61.1% carries "by beneficial ownership as of Sept. 30, 2026". With no arguments it checks both views (figure.png with elements.tsv; figure_b.png with
elements_b.tsv); a view's own headline and the line under it are drawn in that view only.
Last line "check_figure: PASS" or "check_figure: FAIL".
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common  # noqa: E402
from fold import norm  # noqa: E402

REFUSED = [r'\beconomics?\b', r'\bprofits?\b', r'\bthe money\b', r'\bvoted by\b', r'\bvotes the\b', r'\bintends?\b', r'\bplans? to\b',
           r'\bscheme\b', r'\bcaptur\w*', r'\bhidden\b', r'\bsecret\w*', r'\bso that\b', r'\bin order to\b', r'\bdesigned to\b', r'\b80%',
           r'\b(he|she|him|her|his|hers|himself|herself)\b']
GLUE = [r'(?:Nov|Dec|Sept)\. \d{1,2}, \d{4}', r'Pages? \d+', r'Form \S+', r'Class [A-Z]\b', r'\d[\d,.]*%?']
READ, FOOT, TOL = 46, 30, 2.0


def box(e):
    return [int(v) for v in e['box'].split(',')]


def page_numbers(text):
    out = []
    for m in re.finditer(r'\bPages? (\d+(?:(?:, | and | to )\d+)*)', text):
        out += re.findall(r'\d+', m.group(1))
    return out


def number_of(words):
    """the first count or percentage in a fact's words, commas dropped"""
    m = re.search(r'\d[\d,]*(?:\.\d+)?', words)
    return m.group(0).replace(',', '') if m else None


def check(entry=common.ENTRY, elements=None, figure=None, out=print):
    from PIL import Image
    rec = common.load(entry)
    els = common.read_tsv(elements or os.path.join(entry, 'elements.tsv'))
    bad, by = [], {}
    for e in els:
        if e['element_id'] in by:
            bad.append(f'{e["element_id"]}: drawn twice')
        by[e['element_id']] = e
    view = 'b' if (elements or '').endswith('_b.tsv') else 'a'
    for sid, s in rec['strings'].items():
        if not common.in_view(sid, view):
            if sid in by:
                bad.append(f'{sid}: drawn in view {view}, which is not its view')
            continue
        e = by.get(sid)
        if not e:
            bad.append(f'{sid}: not drawn')
        elif (e['text'], e['rests_on']) != (s['text'], s['rests_on']):
            bad.append(f'{sid}: drawn "{e["text"]}", the record has "{s["text"]}"')
        n = len(s['highlighted'].split(' | ')) if s['highlighted'] else 0
        if sum(i.startswith(sid + '-highlight-') for i in by) != n:
            bad.append(f'{sid}: highlights drawn are not the {n} of the record')
    # the 50.1% never stands without the matters it covers, in its own string or the line that serves it
    serves = {'headline': 'sub', 'headline-b': 'sub-b', 'whose': 'sub' if view == 'a' else 'sub-b', 'vF-num': 'head-votes-sub'}
    for e in els:
        if e['kind'] != 'highlight' and '50.1%' in e['text'] and 'stockholders generally' not in e['text']:
            other = by.get(serves.get(e['element_id'], ''), {}).get('text', '')
            if 'stockholders generally' not in other:
                bad.append(f'{e["element_id"]}: 50.1% without "on matters submitted to stockholders generally" in it or in the line that serves it')
    # the 61.1% is not fixed: it never stands without its date
    for e in els:
        if e['kind'] != 'block' and '61.1%' in e['text'] and 'by beneficial ownership as of Sept. 30, 2026' not in e['text']:
            bad.append(f'{e["element_id"]}: 61.1% without "by beneficial ownership as of Sept. 30, 2026"')
    texts = []
    for e in els:
        eid = e['element_id']
        facts, unknown = common.rows_of(rec, e['rests_on'])
        for u in unknown:
            bad.append(f'{eid}: rests on {u}, which is in no table')
        if e['kind'] == 'highlight':
            sid, _, n = eid.partition('-highlight-')
            want = (rec['strings'][sid]['highlighted'] if sid in rec['strings'] else '').split(' | ')
            if not n.isdigit() or int(n) > len(want) or e['text'] != want[int(n) - 1] or rec['strings'][sid]['text'].count(e['text']) != 1:
                bad.append(f'{eid}: not the words the record highlights')
            continue
        if e['kind'] == 'block':
            if eid not in rec['blocks']:
                bad.append(f'{eid}: a block drawn and not in the record')
            continue
        texts.append(e)
        if eid not in rec['strings']:
            bad.append(f'{eid}: drawn, and not in the record')
        if not facts:
            bad.append(f'{eid}: rests on nothing')
        for n in sorted(common.numbers(e['text'])):
            if not common.number_in(n, facts):
                bad.append(f'{eid}: number {n} is in none of its facts')
        for p in page_numbers(e['text']):
            if p not in {f['page'] for f in facts}:
                bad.append(f'{eid}: page {p} is the printed page of none of its facts')
        for q in common.quotes(e['text']):
            if not any(norm(q) in norm(f['words']) for f in facts):
                bad.append(f'{eid}: quotation not in its facts: "{q}"')
        for rx in REFUSED:
            if re.search(rx, e['text'], re.I):
                bad.append(f'{eid}: refused words: {rx}')
        for rx in GLUE:
            for m in re.finditer(rx, e['text']):
                if not any(m.group(0) in ln for ln in e['lines'].split(' / ')):
                    bad.append(f'{eid}: "{m.group(0)}" broken across lines')
        if float(e['size_px'] or 0) < (FOOT if eid == 'foot' else READ):
            bad.append(f'{eid}: set at {e["size_px"]} px')
    # the blocks
    for bid, b in rec['blocks'].items():
        e = by.get(bid)
        if not e:
            bad.append(f'{bid}: block not drawn')
            continue
        if e['value'] != b['value'] or e['rests_on'] != b['rests_on']:
            bad.append(f'{bid}: drawn with value {e["value"]}, the record has {b["value"]}')
        facts, _ = common.rows_of(rec, b['rests_on'])
        if not any(number_of(f['words']) == b['value'] or common.number_in(b['value'], [f]) or (b['value'] == '0' and 'not entitled to vote' in f['words'].lower()) for f in facts):
            bad.append(f'{bid}: value {b["value"]} is in none of its facts')
    if all(i in by for i in rec['blocks']):
        h = lambda i: box(by[i])[3] - box(by[i])[1]  # noqa: E731
        tot = rec['facts'].get('P-count-all')
        total = float(number_of(tot['words'].split('placement')[-1])) if tot else 0
        sbar = box(by['b-sN'])[3] - box(by['b-sA'])[1]
        for i in ('b-sA', 'b-sN'):
            want = sbar * float(rec['blocks'][i]['value']) / total if total else -1
            if abs(h(i) - want) > TOL + 1:
                bad.append(f'{i}: {h(i)} px high, its value gives {want:.1f}')
        if h('b-sF') > 14:
            bad.append('b-sF: the one share is drawn taller than a line')
        vbar = box(by['b-vA'])[3] - box(by['b-vF'])[1]
        for i in ('b-vF', 'b-vA', 'b-vN', 'b-vCo'):
            want = vbar * float(rec['blocks'][i]['value']) / 100
            if abs(h(i) - want) > TOL + 1:
                bad.append(f'{i}: {h(i)} px high, its value gives {want:.1f}')
        if abs(sum(float(rec['blocks'][i]['value']) for i in ('b-vF', 'b-vA', 'b-vN')) - 100) > 1e-9:
            bad.append('b-vF: the votes blocks do not sum to 100')
        for sid, bid in (('vF-num', 'b-vF'), ('vA-num', 'b-vA')):
            if sid in by and by[sid]['text'] != rec['blocks'][bid]['value'] + '%':
                bad.append(f'{sid}: drawn {by[sid]["text"]}, its block is {rec["blocks"][bid]["value"]}%')
        for sid, bid in (('sA-num', 'b-sA'), ('sN-num', 'b-sN')):
            if sid in by and by[sid]['text'].replace(',', '') != rec['blocks'][bid]['value']:
                bad.append(f'{sid}: drawn {by[sid]["text"]}, its block is {rec["blocks"][bid]["value"]}')
    im = Image.open(figure or os.path.join(entry, 'figure.png')).convert('RGB')
    pairs = 0
    if im.size != (3000, 3000):
        bad.append(f'the page is {im.size}, not 3000 by 3000')
    else:
        px = im.load()
        light = lambda p: min(p) > 150 or p[0] > 240  # noqa: E731  paper, white and the highlight, not ink
        for a in texts:
            for b in texts:
                ba, bb = box(a), box(b)
                if a is b or not (ba[0] < bb[2] and bb[0] < ba[2]) or not 0 <= bb[1] - ba[3] <= 40:
                    continue
                pairs += 1
                x0, x1 = max(ba[0], bb[0]), min(ba[2], bb[2])
                if not any(all(light(px[x, y]) for x in range(x0, x1)) for y in range(ba[3] - 12, bb[1] + 14)):
                    bad.append(f'no clear row of pixels between {a["element_id"]} and {b["element_id"]}')
    for b in bad:
        out('PROBLEM ' + b)
    out(f'{len(texts)} strings, {len(rec["blocks"])} blocks and {len(els) - len(texts) - len(rec["blocks"])} highlights on {len(rec["facts"])} facts; {pairs} stacked pairs with a clear row')
    out('check_figure: PASS' if not bad else 'check_figure: FAIL')
    return not bad


if __name__ == '__main__':
    if len(sys.argv) > 1:
        sys.exit(0 if check(elements=sys.argv[1], figure=sys.argv[2] if len(sys.argv) > 2 else None) else 1)
    ok = [check(elements=os.path.join(common.ENTRY, e), figure=os.path.join(common.ENTRY, f), out=lambda s, v=v: print(f'view {v}: {s}')) for v, (f, e) in common.VIEWS.items()]
    print('check_figure: PASS' if all(ok) else 'check_figure: FAIL')
    sys.exit(0 if all(ok) else 1)
