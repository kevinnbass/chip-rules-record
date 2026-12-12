"""Check the card against its record.

    python3 -I -B build/check_figure.py [ELEMENTS] [FIGURE]

Fails unless: every string of record/strings.tsv is drawn once, word for word, resting on the same facts, and no other
string is drawn; every number in a string stands in the words of the facts it rests on or is the printed page of one;
every quotation in a string stands in those words; each "Page" string names the printed page of its fact; every
highlight is the one the record names; the speaker's column lies left of the prospectus's; the quotations of the prospectus stand
in order under the headline; the Class E pledge quotation is drawn whole, from "(ii) one share" to "in the future", and the Class E
vote sentence whole, from "Our Class E" to "Class T common stock"; no date, time, page, class or form name is broken across lines; no refused
word is drawn; every line but the source line is set at 64 px type or more; the page is 3000 by 3000; between two
strings set one above the other there is a clear row of pixels.
Last line "check_figure: PASS" or "check_figure: FAIL".
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common  # noqa: E402
from fold import norm  # noqa: E402

REFUSED = [r'\bbuys? (a |the |more )?votes?\b', r'\bintends?\b', r'\bplans? to\b', r'\bscheme\b', r'\bcaptur\w*', r'\bhidden\b',
           r'\breward(s|ed)?\b', r'\blaunder\w*', r'\bwill not give\b', r'\bsteer\w*', r'\bso that\b', r'\bin order to\b', r'\bcampaign\b']
GLUE = [r'(?:Nov|Dec|Sept)\. \d{1,2}, \d{4}', r'Page \d+', r'Form \S+', r'\d+:\d\d', r'Class [A-Z]\b']
READ, FOOT = 64, 30


def box(e):
    return [int(v) for v in e['box'].split(',')]


def check(entry=common.ENTRY, elements=None, figure=None, out=print):
    from PIL import Image
    rec = common.load(entry)
    els = common.read_tsv(elements or os.path.join(entry, 'elements.tsv'))
    bad, by = [], {}
    for e in els:
        if e['element_id'] in by:
            bad.append(f'{e["element_id"]}: drawn twice')
        by[e['element_id']] = e
    for sid, s in rec['strings'].items():
        e = by.get(sid)
        if not e:
            bad.append(f'{sid}: not drawn')
        elif (e['text'], e['rests_on']) != (s['text'], s['rests_on']):
            bad.append(f'{sid}: drawn "{e["text"]}", the record has "{s["text"]}"')
    for sid, s in rec['strings'].items():
        n = len(s['highlighted'].split(' | ')) if s['highlighted'] else 0
        if sum(i.startswith(sid + '-highlight-') for i in by) != n:
            bad.append(f'{sid}: highlights drawn are not the {n} of the record')
    texts = []
    for e in els:
        eid = e['element_id']
        if eid == 'r1-quote' and not (e['text'].startswith('"(ii) one share of Class E') and e['text'].endswith('in the future."')):
            bad.append(f'{eid}: the pledge sentence is not drawn whole')
        if eid == 'r2-quote' and not (e['text'].startswith('"Our Class E common stock will not have') and e['text'].endswith('redeem our Class T common stock."')):
            bad.append(f'{eid}: the vote sentence is not drawn whole')
        facts, unknown = common.rows_of(rec, e['rests_on'])
        for u in unknown:
            bad.append(f'{eid}: rests on {u}, which is in no table')
        if e['kind'] == 'highlight':
            sid, _, n = eid.partition('-highlight-')
            want = (rec['strings'][sid]['highlighted'] if sid in rec['strings'] else '').split(' | ')
            if not n.isdigit() or int(n) > len(want) or e['text'] != want[int(n) - 1] or rec['strings'][sid]['text'].count(e['text']) != 1:
                bad.append(f'{eid}: not the words the record highlights')
            continue
        texts.append(e)
        if eid not in rec['strings']:
            bad.append(f'{eid}: drawn, and not in the record')
        if not facts:
            bad.append(f'{eid}: rests on nothing')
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
        for rx in GLUE:
            for m in re.finditer(rx, e['text']):
                if not any(m.group(0) in ln for ln in e['lines'].split(' / ')):
                    bad.append(f'{eid}: "{m.group(0)}" broken across lines')
        if float(e['size_px'] or 0) < (FOOT if eid == 'foot' else READ):
            bad.append(f'{eid}: set at {e["size_px"]} px')
    order = ['headline', 'right-head', 'r1-quote', 'r1-other', 'r2-quote', 'foot']
    if all(i in by for i in order + ['left-quote']):
        tops = [box(by[i])[1] for i in order]
        if tops != sorted(tops):
            bad.append('the strings do not stand in order, top to bottom')
        if box(by['left-quote'])[2] >= box(by['r1-quote'])[0]:
            bad.append("left-quote: the speaker's column is not left of the prospectus's")
    im = Image.open(figure or os.path.join(entry, 'figure.png')).convert('RGB')
    pairs = 0
    if im.size != (3000, 3000):
        bad.append(f'the page is {im.size}, not 3000 by 3000')
    else:
        px = im.load()
        light = lambda p: min(p) > 120 or p[0] > 240  # noqa: E731  paper, white and the highlight, not ink
        for a in texts:
            for b in texts:
                ba, bb = box(a), box(b)
                if a is b or not (ba[0] < bb[2] and bb[0] < ba[2]) or not 0 <= bb[1] - ba[3] <= 40:
                    continue
                pairs += 1
                x0, x1 = max(ba[0], bb[0]), min(ba[2], bb[2])
                if not any(all(light(px[x, y]) for x in range(x0, x1)) for y in range(ba[3] - 10, bb[1] + 14)):
                    bad.append(f'no clear row of pixels between {a["element_id"]} and {b["element_id"]}')
    for b in bad:
        out('PROBLEM ' + b)
    out(f'{len(texts)} strings and {len(els) - len(texts)} highlights on {len(rec["facts"])} facts; {pairs} stacked pairs with a clear row')
    out('check_figure: PASS' if not bad else 'check_figure: FAIL')
    return not bad


if __name__ == '__main__':
    sys.exit(0 if check(elements=sys.argv[1] if len(sys.argv) > 1 else None, figure=sys.argv[2] if len(sys.argv) > 2 else None) else 1)
