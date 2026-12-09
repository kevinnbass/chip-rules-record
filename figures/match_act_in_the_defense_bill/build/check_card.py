"""Check the card against its record.

    python3 -I -B build/check_card.py [--elements FILE] [--sources DIR]

1. cells.tsv: each mark is filled, hollow, number or word; a number cell's value is the number (of days or percent) its
   own words give; a word cell's value is one of WORDS below and its words hold what that value says; a hollow cell names its control words and where they were found; no cell's words exceed 25 words.
2. Every cell of rows R1 to R8 is drawn exactly once (elements.tsv), as its own mark, number or word; each unit is drawn
   once beside each number of its row, each note under its own number, the tag beside its own mark.
3. Every string drawn is the string of record/strings.tsv it names, and every string of that table is drawn.
4. Every number in a drawn string is in the words of the cells or facts it rests on; every quotation in a drawn
   string is found, word for word (letters and digits), in those words; a post's date is its time in Central.
5. Each cell tied to a row of the comparison (record/comparison_rows.tsv) agrees with that row: same text, and
   filled or a number where the row quotes the provision in that text, hollow where it does not.
6. The words the card must not use are absent, and the foot line is there.
7. No string's box leaves the card or overlaps another's; no mark overlaps a string.
8. With --sources DIR: build/requote.py finds every cell's and fact's words again in the texts.
Last line "check_card: PASS" or "check_card: FAIL (n problems)".
"""
import argparse
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common  # noqa: E402
import fold  # noqa: E402

FORBIDDEN = ['stay legal', 'stays legal', 'lied', ' lie ', 'weak', 'false', 'loophole', 'misleading', 'also', 'passed', 'pending',
             ' law', 'enacted']
# the number of times each repeated string is drawn: the units beside the numbers of their rows
# a word cell prints a word in place of a mark: the words allowed, and what the cell's own words must hold for each
WORDS = {'by number': 'Export Control Classification Number'}
REPEATS = {'T47': ('R2', 'number'), 'T48': ('R6', 'number')}
FOOT = 'Made by scripts and AI models; not checked by a person.'


def check(entry, elements_path=None, sources=None, out=print):
    rec = common.load(entry)
    els = common.read_tsv(elements_path or os.path.join(entry, 'elements.tsv'))
    P = []
    cells, strings, facts, comp = rec['cells'], rec['strings'], rec['facts'], rec['comparison']

    # 1
    for cid, c in cells.items():
        if c['mark'] not in ('filled', 'hollow', 'number', 'word'):
            P.append(f'{cid}: mark {c["mark"]}')
        if c['mark'] == 'word' and (c['value'] not in WORDS or WORDS[c['value']].lower() not in c['words'].lower()):
            P.append(f'{cid}: word "{c["value"]}" is not a word its own words give')
        n = len(c['words'].replace(' ... ', ' ').replace(' | ', ' ').split())
        if n > 25:
            P.append(f'{cid}: {n} words')
        if c['mark'] == 'number':
            m = re.search(r'(\d+) (days|percent)', c['words'])
            if not m or m.group(1) != c['value']:
                P.append(f'{cid}: value {c["value"]} is not the number its words give')
        if c['mark'] == 'hollow' and not (c['control_words'] and c['control_place']):
            P.append(f'{cid}: hollow without a control found')
        if c['mark'] != 'hollow' and not c['place']:
            P.append(f'{cid}: no place')

    # 2
    for cid, c in cells.items():
        drawn = [e for e in els if e['kind'] in ('mark', 'number', 'word') and e['rests_on'] == cid]
        want = c['value'] if c['mark'] in ('number', 'word') else c['mark']
        if len(drawn) != 1:
            P.append(f'{cid}: drawn {len(drawn)} times')
        elif drawn[0]['text'] != want:
            P.append(f'{cid}: drawn as {drawn[0]["text"]}, record says {want}')
    for e in els:
        if e['kind'] in ('mark', 'number', 'word') and e['rests_on'] not in cells and e['rests_on'] != 'legend':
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
            P.append(f'{e["element_id"]}: drawn "{e["text"]}", strings.tsv has "{s["text"]}"')
        if ids[1:] != s['rests_on'].split():
            P.append(f'{e["element_id"]}: rests on {ids[1:]}, strings.tsv says {s["rests_on"].split()}')
        rests = s['rests_on'].split()
        words = []
        for rid in rests:
            w = common.row_words(rec, rid)
            if w is None:
                P.append(f'{sid}: rests on {rid}, which is in no table')
            else:
                words.append(w)
        have = common.numbers(' '.join(words))
        for num in sorted(common.numbers(s['text']) - have):
            P.append(f'{sid}: number {num} is in none of {rests}')
        joined = fold.norm(' '.join(facts[r]['words'] for r in rests if r in facts and facts[r]['kind'] == 'post'))
        for q in common.quotes(s['text']):
            if fold.norm(q) not in joined and not any(fold.norm(q) in fold.norm(w) for w in words):
                P.append(f'{sid}: quotation not found in its rows: "{q[:60]}"')
        for r in (rests if s['kind'] == 'subline' else []):
            if r in facts and facts[r]['kind'] == 'post':
                for d in re.findall(r'[A-Z][a-z]+\.? \d{1,2}, \d{4}', s['text']):
                    if d != common.post_date_words(facts[r]):
                        P.append(f'{sid}: date {d} is not the post date {common.post_date_words(facts[r])}')
    for sid in strings:
        want = 1
        if sid in REPEATS:
            row, mark = REPEATS[sid]
            want = sum(1 for c in cells.values() if c['row'] == row and c['mark'] == mark)
        if seen.get(sid, 0) != want:
            P.append(f'{sid}: drawn {seen.get(sid, 0)} times, {want} expected')

    # 5
    for cid, c in cells.items():
        rid = c['comparison_row']
        if not rid:
            continue
        if rid not in comp:
            P.append(f'{cid}: comparison row {rid} not held')
            continue
        row = comp[rid]
        if c['column'] == 'D':
            terms = [t.strip().lower() for t in row['absent_terms_in_that_section'].split('|') if t.strip()]
            quoted = bool(row['defense_words'].strip())
            if c['mark'] == 'hollow':
                mine = [t.strip().lower() for t in c['words'].split(' | ')]
                if quoted and not all(t in terms for t in mine):
                    P.append(f'{cid}: hollow, but {rid} quotes the defense text')
            elif not quoted:
                P.append(f'{cid}: {c["mark"]}, but {rid} quotes nothing of the defense text')
            elif c['mark'] == 'number' and c['value'] not in common.numbers(row['defense_words']):
                P.append(f'{cid}: {c["value"]} days, not in {rid}')
        else:
            if common.SRC_OF.get(row['standalone_source']) != c['source_id']:
                P.append(f'{cid}: {rid} is about {row["standalone_source"]}, the cell about {c["source_id"]}')
            quoted = bool(row['standalone_words'].strip())
            if (c['mark'] == 'hollow') == quoted:
                P.append(f'{cid}: {c["mark"]}, but {rid} {"quotes" if quoted else "quotes nothing of"} that text')
            if c['mark'] == 'number' and c['value'] not in common.numbers(row['standalone_words']):
                P.append(f'{cid}: {c["value"]} days, not in {rid}')

    # 6
    for sid, s in strings.items():
        for f in FORBIDDEN:
            if f.lower() in (' ' + s['text'] + ' ').lower():
                P.append(f'{sid}: holds "{f.strip()}"')
    if not any(s['text'] == FOOT for s in strings.values()):
        P.append('the foot line is missing')

    # 7
    boxes = []
    for e in els:
        x0, y0, x1, y1 = map(int, e['box'].split(','))
        if x0 < 0 or y0 < 0 or x1 > 3000 or y1 > 3000:
            P.append(f'{e["element_id"]}: leaves the card')
        for (b, t) in boxes:
            if x0 < b[2] and b[0] < x1 and y0 < b[3] and b[1] < y1:
                P.append(f'{e["element_id"]} overlaps {t}')
        boxes.append(((x0, y0, x1, y1), e['element_id']))

    ok_req = True
    if sources:
        import requote
        ok_req = requote.check(sources, entry, out=lambda s: out('  ' + s))
        if not ok_req:
            P.append('requote failed')
    for p in P:
        out('PROBLEM ' + p)
    nf = sum(1 for c in cells.values() if c['mark'] == 'filled')
    nh = sum(1 for c in cells.values() if c['mark'] == 'hollow')
    nn = sum(1 for c in cells.values() if c['mark'] == 'number')
    nw = sum(1 for c in cells.values() if c['mark'] == 'word')
    out(f'cells: {len(cells)} ({nf} filled, {nh} hollow, {nn} numbers, {nw} word); elements: {len(els)}; strings: {len(strings)}'
        + ('; words found again in the texts' if sources and ok_req else ''))
    out('check_card: PASS' if not P else f'check_card: FAIL ({len(P)} problems)')
    return not P


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--elements')
    ap.add_argument('--sources')
    ap.add_argument('--entry', default=common.ENTRY)
    a = ap.parse_args()
    sys.exit(0 if check(a.entry, a.elements, a.sources) else 1)
