"""Check the card against its record.

    python3 -I -B build/check_card.py [--elements FILE] [--sources DIR]

1. cells.tsv: each mark is filled, numbers, section or quote; every cell has words (25 at most) and a place; a section cell's
   numbers are in its own words or in the facts of its column `also`; a quote cell's printed words are in its words;
   no dots of omission stand inside a printed quotation; a numbers cell names exactly the bills, each with exactly the
   quarters, that record/namings_three_acts.tsv gives: beside its number ("H.R. 1: Q1; S. 2: Q2", the note the year),
   or in the note alone when every number of the cell has the same quarters.
2. Every cell of rows R1 to R6 is drawn exactly once (elements.tsv), as its own mark, section number or quotation.
3. Every string drawn is the string of record/strings.tsv it names, and every string of that table is drawn once.
4. Every number in a drawn string is in the words of the cells, facts or strings it rests on; every quotation in a
   drawn string is found, word for word (letters and digits), in those words, piece by piece where it is cut with "...".
5. The words the card must not use are absent, and the two foot lines are there.
6. No string's box leaves the card or overlaps another's; no mark overlaps a string.
7. With --sources DIR: build/requote.py finds every cell's and fact's words again in the sources.
Last line "check_card: PASS" or "check_card: FAIL (n problems)".
"""
import argparse
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common  # noqa: E402
import fold  # noqa: E402

ACTS = {'A': ('H.R. 6875', 'S. 4456'), 'B': ('H.R. 3447', 'S. 1705'), 'C': ('H.R. 8170', 'S. 4281')}
FORBIDDEN = re.compile(r"(?i)\b(because|targeted|chosen|courted|rewarded|bought|coordinated|orchestrated|directed|passed|"
                       r"pending|laws?|enacted|also|wrote|Anthropic's bills?|PAC|gifts?|donat\w*|audited|verified|lied|false|"
                       r"in return|thanks to)\b|\$")
FOOT = ('Made by scripts and AI models; not checked by a person.',
        'The House text as posted Dec. 8, 2026: a bill as introduced.')


def quarters(qs):
    """Quarters of one year in words: "Q3", "Q2 and Q3", "Q1 to Q3"."""
    if {q.split()[0] for q in qs} != {'2026'}:
        return 'not 2026 alone'
    n = sorted({q.split()[1] for q in qs})
    if len(n) > 2 and [int(x[1]) for x in n] == list(range(int(n[0][1]), int(n[-1][1]) + 1)):
        return f'{n[0]} to {n[-1]}'
    return ' and '.join(n)


def check(entry, elements_path=None, sources=None, out=print):
    rec = common.load(entry)
    els = common.read_tsv(elements_path or os.path.join(entry, 'elements.tsv'))
    P = []
    cells, strings, facts = rec['cells'], rec['strings'], rec['facts']

    namings = common.read_tsv(os.path.join(entry, 'record/namings_three_acts.tsv'))

    # 1
    for cid, c in cells.items():
        if c['mark'] not in ('filled', 'numbers', 'section', 'quote'):
            P.append(f'{cid}: mark {c["mark"]}')
        n = len(c['words'].replace(' ... ', ' ').split())
        if not 0 < n <= 25:
            P.append(f'{cid}: {n} words')
        if not c['place']:
            P.append(f'{cid}: no place')
        if c['mark'] == 'section':
            for num in sorted(common.numbers(c['value']) - common.numbers(common.row_words(rec, cid).replace(c['value'], ''))):
                P.append(f'{cid}: number {num} is in none of its words')
        if c['mark'] == 'numbers':
            rows = [n for n in namings if n['side'] == c['scope'] and n['bill'] in ACTS[c['column']]]
            got = {b: quarters([n['quarter'] for n in rows if n['bill'] == b]) for b in sorted({n['bill'] for n in rows})}
            note = strings[cid + '-note']['text']
            if ':' in c['value']:
                said = dict(x.split(': ') for x in c['value'].split('; '))
                if said != got or note != '2026':
                    P.append(f'{cid}: says {c["value"]} ({note}), the table of namings gives {got}')
            else:
                said = {b.strip(): note[6:] for b in c['value'].split(',')}
                if said != got or note[:6] != '2026, ':
                    P.append(f'{cid}: says {c["value"]} ({note}), the table of namings gives {got}')
        if c['mark'] == 'quote':
            if '...' in c['value']:
                P.append(f'{cid}: dots inside the quotation {c["value"]}')
            at = 0
            hay = fold.norm(c['words'])
            for piece in common.pieces(c['value'].strip('"')):
                j = hay.find(fold.norm(piece), at)
                if j < 0:
                    P.append(f'{cid}: quotation not found in its words: "{piece}"')
                    break
                at = j + len(fold.norm(piece))

    # 2
    want_ids = {f'R{r}-{c}' for r in range(1, 7) for c in 'ABC'}
    if set(cells) != want_ids:
        P.append(f'cells are not the eighteen of the grid: {sorted(set(cells) ^ want_ids)}')
    for cid, c in cells.items():
        drawn = [e for e in els if e['kind'] in ('mark', 'numbers', 'section', 'quote') and e['rests_on'] == cid]
        want = 'filled' if c['mark'] == 'filled' else c['value']
        if len(drawn) != 1:
            P.append(f'{cid}: drawn {len(drawn)} times')
        elif drawn[0]['text'] != want:
            P.append(f'{cid}: drawn as {drawn[0]["text"]}, record says {want if c["mark"] != "hollow" else c["mark"]}')
    for e in els:
        if e['kind'] != 'string' and e['rests_on'] not in cells:
            P.append(f'{e["element_id"]}: a mark resting on no cell')

    # 3 and 4
    seen = {}
    for e in els:
        if e['kind'] != 'string':
            continue
        ids = e['rests_on'].split()
        sid = ids[0]
        if sid not in strings:
            P.append(f'{e["element_id"]}: string {sid} not in strings.tsv')
            continue
        seen[sid] = seen.get(sid, 0) + 1
        s = strings[sid]
        if e['text'] != s['text']:
            P.append(f'{e["element_id"]}: drawn "{e["text"]}", strings.tsv has "{s["text"]}" ({sid})')
        rests = s['rests_on'].split()
        if ids[1:] != rests:
            P.append(f'{e["element_id"]}: rests on {ids[1:]}, strings.tsv says {rests}')
        words = []
        for rid in rests:
            w = common.row_words(rec, rid)
            if w is None:
                P.append(f'{sid}: rests on {rid}, which is in no table')
            else:
                words.append(w)
        for num in sorted(common.numbers(s['text']) - common.numbers(' '.join(words))):
            P.append(f'{sid}: number {num} is in none of {rests}')
        for q in [x for y in common.quotes(s['text']) for x in common.pieces(y)]:
            if not any(fold.norm(q) in fold.norm(w) for w in words):
                P.append(f'{sid}: quotation not found in its rows: "{q[:60]}"')
    for sid in strings:
        if seen.get(sid, 0) != 1:
            P.append(f'{sid}: drawn {seen.get(sid, 0)} times')

    # 5
    for sid, t in [(i, s['text']) for i, s in strings.items()] + [(i, c['value']) for i, c in cells.items()]:
        m = FORBIDDEN.search(t)
        if m:
            P.append(f'{sid}: holds "{m.group(0)}"')
    for line in FOOT:
        if not any(s['text'] == line for s in strings.values()):
            P.append(f'a foot line is missing: {line}')

    # 6
    boxes = []
    for e in els:
        x0, y0, x1, y1 = map(int, e['box'].split(','))
        if x0 < 0 or y0 < 0 or x1 > 3000 or y1 > 3000:
            P.append(f'{e["element_id"]}: leaves the card')
        for (b, t) in boxes:
            if x0 < b[2] and b[0] < x1 and y0 < b[3] and b[1] < y1:
                P.append(f'{e["element_id"]} overlaps {t}')
        boxes.append(((x0, y0, x1, y1), e['element_id']))

    if sources:
        import requote
        if not requote.check(sources, entry, out=lambda s: out('  ' + s)):
            P.append('requote failed')
    for p in P:
        out('PROBLEM ' + p)
    n = {m: sum(1 for c in cells.values() if c['mark'] == m) for m in ('filled', 'numbers', 'section', 'quote')}
    out(f'cells: {len(cells)} ({n["filled"]} filled, {n["numbers"]} bill numbers, {n["section"]} section numbers, {n["quote"]} quotations); '
        f'elements: {len(els)}; strings: {len(strings)}')
    out('check_card: PASS' if not P else f'check_card: FAIL ({len(P)} problems)')
    return not P


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--elements')
    ap.add_argument('--sources')
    ap.add_argument('--entry', default=common.ENTRY)
    a = ap.parse_args()
    sys.exit(0 if check(a.entry, a.elements, a.sources) else 1)
