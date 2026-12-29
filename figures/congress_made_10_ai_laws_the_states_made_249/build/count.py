"""Counts the tables again and holds the page and the card against them.  python3 -IB build/count.py --check"""
import re, sys
from collections import Counter
from pathlib import Path
O = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(O / 'build'))
import draw_card
F = []


def ok(x, w):
    if not x:
        F.append(w)


def rows(n):
    L = [l.split('\t') for l in (O / n).read_text(encoding='utf-8').rstrip('\n').split('\n')]
    ok(all(len(r) == len(L[0]) for r in L), n + ': a line with too few or too many cells')
    return [dict(zip(L[0], r)) for r in L[1:]]


SAYS = 'times_it_says_artificial_intelligence'
fed, st, alll, wait, cnt, both, out, sam = (rows('tables/' + n + '.tsv') for n in (
    'congress_10_laws', 'states_249_laws', 'every_federal_law_read', 'passed_by_congress_not_yet_law', 'states_count', 'both_ways', 'left_out', 'sample_opened_at_the_states'))
src = rows('sources.tsv')
T, LI, ALT = ((O / n).read_text(encoding='utf-8') for n in ('README.md', 'LIMITS.md', 'ALT.txt'))
plain = lambda t: t.translate({0x2019: "'", 0x201c: '"', 0x201d: '"'})
nf, ns = len(fed), len(st)
title = f'Congress made {nf} AI laws. The states made {ns}.'
# Congress, a second way: out of every law read
again = {re.sub(r'\W', '', r['bill']).upper(): int(r[SAYS]) for r in alll if int(r[SAYS]) > 0}
ok(again == {re.sub(r'\W', '', r['bill']).upper(): int(r[SAYS]) for r in fed}, 'the federal laws are not those among all laws read that say the words')
nums = sorted(int(r['public_law'].split('-')[1]) for r in alll if r['public_law'].startswith('119-'))
ok(nums == list(range(1, 165)) and len(alll) == 167, 'a public law is missing from those read')
for r in fed:
    ok((int(r['characters']) >= 150000) == (r['giant_act'] == 'yes'), 'giant: ' + r['bill'])
    ok(f"| [{r['name']}]({r['paper']}) | {r['bill']} | {r['became_law']} | {r[SAYS]} | {r['giant_act']} |" in T, 'not on the page: ' + r['bill'])
for r in fed + st:
    ok(int(r[SAYS]) >= 1 and '2025-01-03' <= r['became_law'] <= '2026-12-28' or r in st and r['became_law'] >= '2025-01-01', 'words or day: ' + r['bill'])
# the states
keys = [(r['state'], r['bill'], r['became_law'][:4]) for r in st]
ok(len(set(keys)) == ns, 'a state law twice')
twins = {(r['state'], b, r['became_law'][:4]) for r in st for b in r['same_law_in_the_other_chamber'].split(', ') if b}
ok(not twins & set(keys), 'the same law counted in both chambers')
ok(not {(r['place'], r['bill']) for r in out} & {k[:2] for k in keys}, 'a law that was left out is counted')
c = Counter(r['state'] for r in st)
ok({r['place']: int(r['laws']) for r in cnt} == c and len(cnt) == 47 and 'All 47 places' in T, 'the count by state')
for r in cnt[:10]:
    ok(f"| {r['place']} | {r['laws']} |" in T, 'not on the page: ' + r['place'])
small = lambda R: sum(r['giant_act'] == 'no' for r in R)
ok([(r['congress'], r['states']) for r in both] == [(str(nf), str(ns)), (str(small(fed)), str(small(st)))], 'both ways')
for r in both:
    ok(f"| {r['congress']} | {r['states']} |" in T, 'both ways, on the page')
once = lambda R: sum(r[SAYS] == '1' for r in R)
ok(f'{once(st)} of the {ns} state laws and {once(fed)} of the {nf} federal ones say it exactly once' in LI, 'how many say it once')
# waiting bills
ok(len(wait) == 10 and any(r['bill'] == 'S. 6088' for r in wait) and not {r['bill'] for r in wait} & {r['bill'] for r in fed}, 'the waiting bills')
ok(f'If all ten become law, Congress has {nf + len(wait)}.' in T, 'the sum with the waiting bills')
for r in wait:
    ok(f"| [{r['bill']}]({r['paper']}) | {r['sent_to_the_president']} |" in T, 'not on the page: ' + r['bill'])
o = [r for r in sam if r['opened'] == 'yes']
ok(all(int(r[SAYS]) > 0 for r in o) and f'{len(sam)} laws were drawn by lot and asked for at the states: {len(o)} opened, and all {len(o)} say' in T, 'the sample')
other = rows('tables/every_other_enrolled_text_read.tsv')
bare = lambda b: re.sub(r'\W', '', b).upper()
ok(len(other) == len({r['bill'] for r in other}) == 223 and {bare(r['bill']): r[SAYS] for r in other if r[SAYS] != '0'} == {bare(r['bill']): r[SAYS] for r in wait}, 'the waiting bills are not those among all enrolled texts that say the words')
ok(f'{len(other) - 1 + len(alll)} texts of this Congress' in T and f'We read the other {len(other) - 1}, too' in T, 'the number of enrolled texts')
ok(not {bare(r['bill']) for r in other} & {bare(r['bill']) for r in alll}, 'a law among the other texts')
# page, card, addresses
ok(T.startswith(f'# {title}\n\n![{ALT.strip()}](CARD.png)'), 'the title or the words under the picture')
ok(draw_card.numbers() == (nf, ns) and ' '.join(draw_card.HEAD).format(nf, ns) == title and ALT.startswith('A card under the title: ' + title), 'the title of the card')
ok(ALT.strip().endswith('At the foot: ' + plain(draw_card.FOOT)), 'the foot of the card')
AD = {r['address'] for r in src} | {r['paper'] for r in fed + wait}
for a in re.findall(r'\]\(([^)\s]+(?:\([^)]*\))?[^)\s]*)\)', T + LI):
    ok(a in AD if a.startswith('http') else (O / a).exists(), 'address or file: ' + a)
for r in src:
    ok(re.fullmatch('[0-9a-f]{64}|-', r['sha256_of_the_saved_file']), 'hash of ' + r['source_id'])
n = draw_card.difference(draw_card.draw())
ok(n == 0, f'the card: {n} pixels differ')
print(nf, 'federal laws,', ns, 'state laws,', len(alll), 'federal laws read,', len(src), 'sources,', n, 'pixels differ')
for x in F[:30]:
    print('FAULT', x)
print('count: FAIL' if F else 'count: PASS')
sys.exit(1 if F else 0)
