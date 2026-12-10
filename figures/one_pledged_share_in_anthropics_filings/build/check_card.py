"""Check the card against its record.

    python3 -I -B build/check_card.py [ELEMENTS] [FIGURE]

ELEMENTS defaults to elements.tsv and FIGURE to figure.png of this folder. Fails unless: every string of
record/strings.tsv is drawn once, word for word, and nothing else is drawn as a string; every cell is drawn with its
own mark (filled or hollow), its quotation word for word, its section and its number; no quotation drawn runs over 25
words; every number in a string stands in the words it rests on; every quotation in a string is found in those words;
the stations stand in order, 1 to 6, top to bottom, and each cell's words lie inside its own station; no date, dollar
amount or section number is broken across lines; the refused words are absent; the page is 3000 by 3000; the headline
and the subline take at most three lines each and the foot at most four; the stations and the numbers take at least
60% of the height; between two strings set one above the other there is at least one clear row of pixels; and every
line of a string meant to be read is at least 46 px tall (the sections and the source line of the foot at least 30).
Last line "check_card: PASS" or "check_card: FAIL".
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common  # noqa: E402

REFUSED = [r'\bso that\b', r'\bto keep\b', r'\bin order to\b', r'\bcontrols?\b', r'\bloop\b', r'\bslush\b', r'\btargeted\b',
           r'\bchosen\b', r'\bcourted\b', r'\brewarded\b', r'\bbought\b', r'\bcoordinated\b', r'\borchestrated\b',
           r'\blaundered\b', r'\bthe company approves\b', r'\bwent to\b', r'\bgave to\b']
GLUE = [r'(?:Jan|Feb|March|April|May|June|July|Aug|Sept|Oct|Nov|Dec)\.? \d{1,2}, \d{4}', r'\$[\d.,]+ billion',
        r'sec\. \d+\([a-z]+\)', r'Class [A-Z]\b']
PAPER = (0xf7, 0xf4, 0xee)
# Type: a line of a string meant to be read is at least 46 px tall at 3000 wide (8.5 px at 560 wide); the sections and
# the source line (foot-1) are the fine print, at least 30 px. A line is the type size in pixels times 1.2.
LINE_READ, LINE_FINE = 46, 30
FINE_PRINT = {'section'}
FINE_IDS = {'foot-1'}


def box(e):
    return [int(v) for v in e['box'].split(',')]


def check(entry=common.ENTRY, elements=None, figure=None, quiet=False, out=print):
    rec = common.load(entry)
    els = common.read_tsv(elements or os.path.join(entry, 'elements.tsv'))
    figure = figure or os.path.join(entry, 'figure.png')
    bad = []
    byid = {}
    for e in els:
        if e['element_id'] in byid:
            bad.append(f'{e["element_id"]}: drawn twice')
        byid[e['element_id']] = e
    for sid, s in rec['strings'].items():
        e = byid.get(sid)
        if not e:
            bad.append(f'{sid}: not drawn')
        elif e['text'] != s['text']:
            bad.append(f'{sid}: drawn "{e["text"]}", strings.tsv has "{s["text"]}"')
    for e in els:
        k = e['kind']
        if k in ('mark', 'quote', 'section', 'number', 'station number'):
            continue
        if e['element_id'] not in rec['strings']:
            bad.append(f'{e["element_id"]}: a string drawn that strings.tsv lacks')
    for cid, c in rec['cells'].items():
        if c['mark'] in ('filled', 'hollow'):
            m = byid.get(cid + '-mark')
            if not m or m['text'].split()[0] != c['mark']:
                bad.append(f'{cid}: drawn as {m["text"].split()[0] if m else "nothing"}, record says {c["mark"]}')
        if c['words'] and c['mark'] != 'number':
            q = byid.get(cid + '-quote')
            if not q or q['text'] != '"' + c['words'] + '"':
                bad.append(f'{cid}: quotation drawn {q["text"] if q else "nowhere"}, cells.tsv has "{c["words"]}"')
            if len(c['words'].split()) > 25:
                bad.append(f'{cid}: quotation of {len(c["words"].split())} words, 25 at most')
        if c['value']:
            v = byid.get(cid + '-value')
            if not v or v['text'] != c['value']:
                bad.append(f'{cid}: number drawn {v["text"] if v else "nowhere"}, cells.tsv has {c["value"]}')
            if not all(common.number_in(n, c['words']) for n in common.numbers(c['value'])):
                bad.append(f'{cid}: number {c["value"]} is not in its words')
        s = byid.get(cid + '-section')
        if not s or s['text'] != c['section']:
            bad.append(f'{cid}: section drawn {s["text"] if s else "nowhere"}, cells.tsv has {c["section"]}')
    for sid, s in rec['strings'].items():
        rests = [r for r in s['rests_on'].split() if r != sid]
        words = ' '.join(common.row_words(rec, r) or '' for r in rests)
        for n in common.numbers(s['text']):
            if not common.number_in(n, words):
                bad.append(f'{sid}: number {n} is in none of its words')
        for q in common.quotes(s['text']):
            from fold import norm
            if norm(q) not in norm(words):
                bad.append(f'{sid}: quotation not in its words: "{q}"')
        for rx in REFUSED:
            if re.search(rx, s['text'], re.I):
                bad.append(f'{sid}: refused words: {rx}')
    # stations in order, each cell's elements inside its station
    tops = {}
    for st in '123456':
        e = byid.get('station-' + st)
        if not e:
            bad.append(f'station {st}: not drawn')
            continue
        tops[st] = box(e)[1]
    order = sorted(tops, key=lambda s: tops[s])
    if order != sorted(tops):
        bad.append(f'stations out of order top to bottom: {" ".join(order)}')
    else:
        lims = [tops[s] for s in sorted(tops)] + [min(box(byid[c + '-value'])[1] for c in ('N1', 'N2', 'N3') if c + '-value' in byid)]
        for e in els:
            m = re.match(r'(S(\d)[AB]?)-', e['element_id'])
            if m and m.group(2) in tops:
                i = int(m.group(2)) - 1
                b = box(e)
                if b[1] < lims[i] - 10 or b[3] > lims[i + 1]:
                    bad.append(f'{e["element_id"]}: outside station {m.group(2)}')
    for e in els:
        lines = e['lines'].split(' / ') if e['lines'] else []
        for rx in GLUE:
            for m in re.finditer(rx, e['text']):
                if lines and not any(m.group(0) in ln for ln in lines):
                    bad.append(f'{e["element_id"]}: "{m.group(0)}" broken across lines')
    for e in els:
        if e['kind'] in ('mark',):
            continue
        need = LINE_FINE if (e['kind'] in FINE_PRINT or e['element_id'] in FINE_IDS) else LINE_READ
        try:
            line = float(e.get('size_px') or '') * 1.2
        except ValueError:
            bad.append(f'{e["element_id"]}: no type size recorded')
            continue
        if line < need:
            bad.append(f'{e["element_id"]}: a line of {line:.1f} px, under {need} px')
    # the page
    from PIL import Image
    im = Image.open(figure).convert('RGB')
    if im.size != (3000, 3000):
        bad.append(f'page is {im.size}, not 3000 x 3000')
    nl = lambda i: len(byid[i]['lines'].split(' / ')) if i in byid else 0  # noqa: E731
    if nl('headline') > 3 or nl('subline') > 3:
        bad.append('headline or subline over three lines')
    if sum(nl(f) for f in ('foot-1', 'foot-2', 'foot-3')) > 4:
        bad.append('foot over four lines')
    if tops:
        low = max(box(byid[c + '-section'])[3] for c in ('N1', 'N2', 'N3') if c + '-section' in byid)
        share = (low - min(tops.values())) / 3000
        if share < 0.60:
            bad.append(f'stations and numbers take {100 * share:.0f}% of the height, under 60%')
    px = im.load()
    texts = [e for e in els if e['kind'] not in ('mark', 'station number')]
    pairs = 0
    for a in texts:
        for b in texts:
            ba, bb = box(a), box(b)
            if a is b or not (ba[0] < bb[2] and bb[0] < ba[2]) or not (0 <= bb[1] - ba[3] <= 30):
                continue
            pairs += 1
            x0, x1 = max(ba[0], bb[0]), min(ba[2], bb[2])
            ok = any(all(px[x, y] == PAPER for x in range(x0, x1)) for y in range(ba[3] - 8, bb[1] + 8))
            if not ok:
                bad.append(f'no clear row of pixels between {a["element_id"]} and {b["element_id"]}')
    cells = rec['cells']
    kinds = {k: sum(1 for c in cells.values() if c['mark'] == k) for k in ('filled', 'hollow', 'number')}
    if not quiet:
        out(f'cells: {len(cells)} ({kinds["filled"]} filled, {kinds["hollow"]} hollow, {kinds["number"]} numbers); elements: {len(els)}; strings: {len(rec["strings"])}; stacked pairs with a clear row: {pairs}')
        for b in bad:
            out('PROBLEM ' + b)
        out('check_card: PASS' if not bad else 'check_card: FAIL')
    return not bad


if __name__ == '__main__':
    sys.exit(0 if check(elements=sys.argv[1] if len(sys.argv) > 1 else None, figure=sys.argv[2] if len(sys.argv) > 2 else None) else 1)
