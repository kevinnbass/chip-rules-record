"""Check the seven cards against their strings table, and the table against the claim pages.

    python3 -I -B check_cards.py [--cards DIR] [--selftest]

DIR (default: the folder above this one, claims_checked/) holds <page>/card.png and <page>/card_elements.tsv for
each page of card_strings.tsv. Where <page>/claims.tsv is there too (in the repository), each quotation is also
checked against the claims.tsv row it names. Checks:
  1. every page has its two heads, two quotations, two name lines and a foot, at most one plain line; the heads are
     the same on all seven, except that a card whose two quotations come from one post heads its lower block
     "EARLIER IN THE SAME POST"; straight quotation marks only; no tab or line break;
  2. each quotation has at most 40 words and no double quotation mark inside; each highlighted span is whole words
     of its string, once;
  3. each quotation and name line carries a date, and each name line prints its date; the foot prints the dates of
     both name lines, opens with "Sources: " and ends with the sentence on how the card was made;
  4. no verdict word, arrow, tick or cross in any string that is not a quotation;
  5. a plain line of the form "a / b = x%" is recomputed;
  6. card_elements.tsv holds each string of the table once, as drawn (a quotation inside quotation marks), with
     its rests_on; each highlight sits inside its string's box and is part of a highlighted span; no string leaves
     the card or overlaps another; card.png is 3000 x 3000;
  7. with claims.tsv: the row each quotation names exists and its passage holds the quotation or is held by it;
     the plain line is the sentence of the row it names.
--selftest plants faults one at a time in copies held in memory and passes only if each is caught, then checks
that the unchanged copy passes. Last line "check_cards: PASS ..." or "check_cards: FAIL ...".
"""
import argparse
import copy
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
W = H = 3000
MONTHS = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October',
          'November', 'December']
NEEDED = ['head_his', 'his_quote', 'his_attr', 'head_rec', 'rec_quote', 'rec_attr', 'foot']
TAIL = 'Made by scripts and AI models; not checked by a person.'
SAME_POST_HEAD = 'EARLIER IN THE SAME POST'
REFUSED = re.compile(r'\b(false|falsely|wrong|debunk\w*|lie|lies|lied|lying|liar|misleading|incorrect|mistaken|myth|'
                     r'fake|bogus|untrue)\b|[←-⇿✓✔✗✘❌✅]', re.I)
CURLY = re.compile('[‘’“”`]')


def read_tsv(path):
    lines = open(path, encoding='utf-8').read().rstrip('\n').split('\n')
    h = lines[0].split('\t')
    return [dict(zip(h, ln.split('\t'))) for ln in lines[1:]]


def date_words(iso):
    y, m, d = (int(x) for x in iso.split('-'))
    return f'{MONTHS[m - 1]} {d}, {y}'


def drawn(r):
    return f'"{r["text"]}"' if r['block'].endswith('_quote') else r['text']


def norm(s):
    for a, b in (('’', "'"), ('‘', "'"), ('“', '"'), ('”', '"'), ('`', "'")):
        s = s.replace(a, b)
    return re.sub(r'\s+', ' ', s).strip().lower()


def spans(r):
    return [s for s in r.get('mark', '').split(' | ') if s]


def one_post(rows, page):
    """True when the two quotations of a card come from one source (one post of his)."""
    src = {r['block']: r['source'] for r in rows if r['page'] == page and r['block'] in ('his_quote', 'rec_quote')}
    return len(src) == 2 and src['his_quote'] == src['rec_quote']


def check(rows, elements, claims, sizes):
    """rows: the strings table; elements: page -> rows of card_elements.tsv; claims: page -> rows of claims.tsv or
    None; sizes: page -> (width, height) of card.png. Returns the problems found."""
    P = []
    pages = []
    for r in rows:
        if r['page'] not in pages:
            pages.append(r['page'])
    heads = {}
    for r in rows:
        for k, v in r.items():
            if v is None or '\t' in v or '\n' in v:
                P.append(f'{r["page"]} {r["block"]}: bad cell {k}')
        if CURLY.search(r['text']):
            P.append(f'{r["page"]} {r["block"]}: curly or back quotation mark')
        if r['block'] == 'head_rec' and one_post(rows, r['page']):
            if r['text'] != SAME_POST_HEAD:
                P.append(f'{r["page"]} head_rec: both quotations are one post, so the head reads "{SAME_POST_HEAD}", not "{r["text"]}"')
        elif r['block'].startswith('head_'):
            heads.setdefault(r['block'], set()).add(r['text'])
    for b, v in heads.items():
        if len(v) != 1:
            P.append(f'{b}: not the same on all cards: {sorted(v)}')
    for page in pages:
        pr = [r for r in rows if r['page'] == page]
        by = {r['block']: r for r in pr}
        blocks = [r['block'] for r in pr]
        for b in NEEDED:
            if blocks.count(b) != 1:
                P.append(f'{page}: block {b} appears {blocks.count(b)} times')
        if blocks.count('plain') > 1 or set(blocks) - set(NEEDED) - {'plain'}:
            P.append(f'{page}: more than one plain line or an unknown block')
        if any(blocks.count(b) != 1 for b in NEEDED):
            continue
        for b in ('his_quote', 'rec_quote'):
            q = by[b]['text']
            if len(q.replace(' ... ', ' ').split()) > 40:
                P.append(f'{page} {b}: over 40 words')
            if '"' in q:
                P.append(f'{page} {b}: a double quotation mark inside the quotation')
        for r in pr:
            for m in spans(r):
                if len(re.findall(r'(?<![\w])' + re.escape(m) + r'(?![\w])', r['text'])) != 1:
                    P.append(f'{page} {r["block"]}: highlighted "{m}" is not whole words of the string, once')
        for b in ('his_quote', 'his_attr', 'rec_quote', 'rec_attr'):
            if not re.fullmatch(r'\d{4}-\d\d-\d\d', by[b]['date']):
                P.append(f'{page} {b}: no date')
        for b in ('his_attr', 'rec_attr'):
            if re.fullmatch(r'\d{4}-\d\d-\d\d', by[b]['date']) and date_words(by[b]['date']) not in by[b]['text']:
                P.append(f'{page} {b}: does not print its date {by[b]["date"]}')
            q = by[b.replace('attr', 'quote')]
            if by[b]['date'] != q['date']:
                P.append(f'{page} {b}: date {by[b]["date"]} is not the quotation\'s {q["date"]}')
        foot = by['foot']['text']
        if not foot.startswith('Sources: ') or not foot.endswith(TAIL):
            P.append(f'{page} foot: does not open with "Sources: " and end with the sentence on how it was made')
        for b in ('his_attr', 'rec_attr'):
            if re.fullmatch(r'\d{4}-\d\d-\d\d', by[b]['date']) and date_words(by[b]['date']) not in foot:
                P.append(f'{page} foot: does not print the date of {b}')
        for r in pr:
            if not r['block'].endswith('_quote') and REFUSED.search(r['text']):
                P.append(f'{page} {r["block"]}: refused word or mark "{REFUSED.search(r["text"]).group(0)}"')
        if 'plain' in by:
            m = re.search(r'([\d,]+) / ([\d,]+) = ([\d.]+)%', by['plain']['text'])
            if m:
                a, b2 = int(m[1].replace(',', '')), int(m[2].replace(',', ''))
                if f'{100 * a / b2:.1f}' != m[3]:
                    P.append(f'{page} plain: {m[1]} / {m[2]} is not {m[3]}%')
        # the drawn elements
        els = elements.get(page)
        if els is None:
            P.append(f'{page}: no card_elements.tsv')
            continue
        strings = [e for e in els if e['kind'] == 'string']
        for r in pr:
            hit = [e for e in strings if e['block'] == r['block']]
            if len(hit) != 1:
                P.append(f'{page} {r["block"]}: drawn {len(hit)} times')
                continue
            if hit[0]['text'] != drawn(r):
                P.append(f'{page} {r["block"]}: drawn text differs from the table: {hit[0]["text"][:60]}')
            if hit[0]['rests_on'] != r['rests_on']:
                P.append(f'{page} {r["block"]}: rests_on differs from the table')
        if len(strings) != len(pr):
            P.append(f'{page}: {len(strings)} strings drawn, {len(pr)} in the table')
        boxes = []
        for e in els:
            x0, y0, x1, y1 = (int(v) for v in e['box'].split(','))
            if x0 < 0 or y0 < 0 or x1 > W or y1 > H or x0 >= x1 or y0 >= y1:
                P.append(f'{page} {e["element_id"]}: box {e["box"]} leaves the card')
            if e['kind'] == 'string':
                for (bx0, by0, bx1, by1, bid) in boxes:
                    if x0 < bx1 and bx0 < x1 and y0 < by1 and by0 < y1:
                        P.append(f'{page} {e["element_id"]}: overlaps {bid}')
                boxes.append((x0, y0, x1, y1, e['element_id']))
            elif e['kind'] == 'highlight':
                own = [s for s in strings if s['block'] == e['block']]
                r = by.get(e['block'])
                if not own or not r or not any(e['text'] in m for m in spans(r)):
                    P.append(f'{page} {e["element_id"]}: highlight "{e["text"]}" is not part of a highlighted span of {e["block"]}')
                else:
                    sx0, sy0, sx1, sy1 = (int(v) for v in own[0]['box'].split(','))
                    if x0 < sx0 - 40 or x1 > sx1 + 40 or y0 < sy0 - 40 or y1 > sy1 + 40:
                        P.append(f'{page} {e["element_id"]}: highlight outside its string')
            else:
                P.append(f'{page} {e["element_id"]}: unknown kind {e["kind"]}')
        if sizes.get(page) != (W, H):
            P.append(f'{page}: card.png is {sizes.get(page)}, not {W} x {H}')
        # the claim page's rows
        cl = claims.get(page) if claims else None
        if cl is not None:
            for r in pr:
                m = re.match(r'claims\.tsv (\w+) (\d+) (\d+)', r['rests_on'])
                if not m:
                    if r['block'] in ('his_quote', 'rec_quote', 'plain') and not r['rests_on'].startswith('source '):
                        P.append(f'{page} {r["block"]}: rests on no row and no source')
                    continue
                row = [c for c in cl if (c['text'], c['paragraph'], c['sentence_no']) == m.groups()]
                if len(row) != 1:
                    P.append(f'{page} {r["block"]}: claims.tsv has no row {m.groups()}')
                    continue
                row = row[0]
                if r['block'] == 'plain':
                    if r['text'] not in row['sentence']:
                        P.append(f'{page} plain: not the sentence of claims.tsv {m.groups()}')
                else:
                    a, b2 = norm(r['text']), norm(row['passage_or_note'])
                    if a not in b2 and b2 not in a:
                        P.append(f'{page} {r["block"]}: quotation and the passage of claims.tsv {m.groups()} do not hold each other')
    return P


def load(cards):
    rows = read_tsv(os.path.join(HERE, 'card_strings.tsv'))
    pages = sorted({r['page'] for r in rows})
    elements, claims, sizes = {}, {}, {}
    have_claims = True
    for p in pages:
        e = os.path.join(cards, p, 'card_elements.tsv')
        if os.path.exists(e):
            elements[p] = read_tsv(e)
        c = os.path.join(cards, p, 'claims.tsv')
        if os.path.exists(c):
            claims[p] = read_tsv(c)
        else:
            have_claims = False
        png = os.path.join(cards, p, 'card.png')
        if os.path.exists(png):
            from PIL import Image
            with Image.open(png) as im:
                sizes[p] = im.size
    return rows, elements, (claims if have_claims else None), sizes


def selftest(rows, elements, claims, sizes):
    def first(rs, page_prefix, block):
        return next(r for r in rs if r['page'].startswith(page_prefix) and r['block'] == block)

    plants = []

    def p1(R, E):   # a quotation with one word changed on the card only
        e = next(x for x in E[first(R, '01', 'his_quote')['page']] if x['block'] == 'his_quote' and x['kind'] == 'string')
        e['text'] = e['text'].replace('physical testing', 'physical tests')
    plants.append(('a drawn quotation with one word changed (testing -> tests)', p1, 'drawn text differs', False))

    def p2(R, E):   # a quotation with one word changed in the table and on the card
        r = first(R, '01', 'rec_quote')
        e = next(x for x in E[r['page']] if x['block'] == 'rec_quote' and x['kind'] == 'string')
        r['text'] = r['text'].replace('single Ascend', 'dual Ascend')
        e['text'] = drawn(r)
    plants.append(('a quotation with one word changed in the table and on the card (single -> dual)', p2, 'do not hold each other', True))

    def p3(R, E):   # a missing date
        r = first(R, '04', 'his_attr')
        r['date'] = ''
    plants.append(('a name line without its date', p3, 'his_attr: no date', False))

    def p4(R, E):   # a date moved
        r = first(R, '02', 'rec_attr')
        r['date'] = '2026-11-18'
    plants.append(('a date moved (November 17 -> 18)', p4, 'does not print its date', False))

    def p5(R, E):   # a refused word
        r = first(R, '09', 'plain')
        e = next(x for x in E[r['page']] if x['block'] == 'plain' and x['kind'] == 'string')
        r['text'] = r['text'] + ' His figure is false.'
        e['text'] = r['text']
    plants.append(('a verdict word in the plain line', p5, 'refused word', False))

    def p6(R, E):   # a curly mark
        r = first(R, '04', 'rec_quote')
        r['text'] = r['text'].replace("Huawei's", 'Huawei’s')
    plants.append(('a curly quotation mark', p6, 'curly', False))

    def p7(R, E):   # arithmetic
        r = first(R, '09', 'plain')
        e = next(x for x in E[r['page']] if x['block'] == 'plain' and x['kind'] == 'string')
        r['text'] = r['text'].replace('2.0%', '1.3%')
        e['text'] = r['text']
        r['mark'] = '1.3%'
    plants.append(('the plain line\'s result changed (2.0% -> 1.3%)', p7, 'is not 1.3%', False))

    def p8(R, E):   # a string left off the card
        pg = first(R, '06', 'foot')['page']
        E[pg] = [x for x in E[pg] if x['block'] != 'foot']
    plants.append(('the foot left off a card', p8, 'foot: drawn 0 times', False))

    caught, skipped = 0, 0
    for i, (what, fn, want, needs_claims) in enumerate(plants, 1):
        if needs_claims and claims is None:
            print(f'plant {i} skipped: {what} (needs claims.tsv beside the cards)')
            skipped += 1
            continue
        R, E = copy.deepcopy(rows), copy.deepcopy(elements)
        fn(R, E)
        probs = check(R, E, claims, sizes)
        hit = [p for p in probs if want in p]
        if hit:
            caught += 1
            print(f'plant {i} caught: {what} ({hit[0]})')
        else:
            print(f'plant {i} MISSED: {what} (problems: {probs[:2]})')
    clean = check(rows, elements, claims, sizes)
    print('clean copy: every check passes' if not clean else f'clean copy: {len(clean)} problems')
    n = len(plants) - skipped
    ok = caught == n and not clean
    print(f'check_cards selftest: {"PASS" if ok else "FAIL"} ({caught} of {n} planted faults caught'
          + (f', {skipped} skipped' if skipped else '') + ')')
    return ok


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--cards', default=os.path.dirname(HERE))
    ap.add_argument('--selftest', action='store_true')
    a = ap.parse_args()
    rows, elements, claims, sizes = load(a.cards)
    if a.selftest:
        return 0 if selftest(rows, elements, claims, sizes) else 1
    probs = check(rows, elements, claims, sizes)
    for p in probs:
        print('PROBLEM', p)
    pages = sorted({r['page'] for r in rows})
    print(f'cards: {len(pages)}; strings: {len(rows)}; elements: {sum(len(v) for v in elements.values())}; '
          f'claims rows: {"checked" if claims is not None else "not checked (no claims.tsv beside the cards)"}')
    print('check_cards: PASS' if not probs else f'check_cards: FAIL ({len(probs)} problems)')
    return 0 if not probs else 1


if __name__ == '__main__':
    sys.exit(main())
