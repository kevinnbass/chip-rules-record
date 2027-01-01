#!/usr/bin/env python3
"""The comments on open AI models, counted again from tables/one_row_a_comment.tsv (Python 3, nothing else needed).
  python3 -B build/count.py                  prints the count
  python3 -B build/count.py --check          counts again, compares with the numbers on the page and the cards, and every file with MANIFEST.sha256; exit 1 on any difference
  python3 -B build/count.py --older FILE     compares row by row with the table of the older page (tables/the_334_comments.tsv), as it was on December 31, 2026
  python3 -B build/count.py --selftest       changes each counted row once, in memory, and demands that the count notices"""
import csv, hashlib, os, sys
from collections import Counter
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OPEN, RULE, WAIT, NONE = 'leave them open', 'a binding rule', 'wait, or be ready for limits', 'no clear side'
def tsv(p):
    with open(p, encoding='utf-8', newline='') as f: return list(csv.DictReader(f, delimiter='\t'))
def table(n): return tsv(os.path.join(ROOT, 'tables', n))
def count(rows):
    """every number of the page that rests on the comments"""
    one = [r for r in rows if r['counts'] == 'yes']; c = Counter((r['sender'], r['answer']) for r in one)
    of = lambda s: (sum(r['sender'] == s for r in one),) + tuple(c[s, a] for a in (OPEN, RULE, WAIT, NONE))
    fund = Counter((r['answer'], r['donor_had_funded']) for r in one if r['sender'] == 'group')
    was = Counter(r['older_page'] for r in rows); o = lambda s, a: was[f'{s}, {a}']
    return {'comments in the docket': len(rows), 'second copies': len(rows) - len(one), 'different comments': len(one),
            'people: all, open, rule, wait, no clear side': of('person'), 'groups: all, open, rule, wait, no clear side': of('group'), 'companies: all, open, rule, wait, no clear side': of('company'),
            'letters of experts: all, open, rule, wait, no clear side': of('letter of experts in their own names'), 'government: all, open, rule, wait, no clear side': of('government'),
            'all of them, for open models': sum(r['answer'] == OPEN for r in one),
            'people on neither side': sum(r['sender'] == 'person' and r['answer'] in (WAIT, NONE) for r in one),
            'groups for a rule: all, the donor had funded': (fund[RULE, 'yes'] + fund[RULE, 'no'], fund[RULE, 'yes']),
            'groups the donor had funded: all, open, rule, wait, no clear side': (sum(v for (a, d), v in fund.items() if d == 'yes'),) + tuple(fund[a, 'yes'] for a in (OPEN, RULE, WAIT, NONE)),
            'the older page: people, open, rule': (sum(v for k, v in was.items() if k.startswith('person, ')), o('person', OPEN), o('person', 'a binding limit')),
            'the older page: groups, rule': (sum(v for k, v in was.items() if k.startswith('group, ')), o('group', 'a binding limit')),
            'people of March 6, 2024': sum(r['sender'] == 'person' and r['received'] == '2024-03-06' for r in one), 'people of March 26 and 27, 2024': sum(r['sender'] == 'person' and r['received'] in ('2024-03-26', '2024-03-27') for r in one)}
WANT = {'comments in the docket': 334, 'second copies': 7, 'different comments': 327, 'people: all, open, rule, wait, no clear side': (242, 165, 22, 6, 49), 'groups: all, open, rule, wait, no clear side': (40, 13, 8, 2, 17),
        'companies: all, open, rule, wait, no clear side': (42, 19, 4, 7, 12), 'letters of experts: all, open, rule, wait, no clear side': (2, 1, 0, 1, 0), 'government: all, open, rule, wait, no clear side': (1, 0, 0, 1, 0), 'all of them, for open models': 198, 'people on neither side': 55,
        'groups for a rule: all, the donor had funded': (8, 3), 'groups the donor had funded: all, open, rule, wait, no clear side': (9, 2, 3, 0, 4),
        'the older page: people, open, rule': (243, 169, 19), 'the older page: groups, rule': (43, 11), 'people of March 6, 2024': 57, 'people of March 26 and 27, 2024': 93}
def check():
    bad = []
    def ok(what, got, want): print('OK ' if got == want else 'BAD', what, got if not isinstance(got, (list, set)) or len(got) < 9 else len(got), '' if got == want else f'| wanted {want}'); got == want or bad.append(what)
    rows = table('one_row_a_comment.tsv'); got = count(rows)
    for k, v in WANT.items(): ok(k, got[k], v)
    by = {r['number']: r for r in rows}
    ok('every number once', len(by), len(rows)); ok('every address is that of its number', [r['number'] for r in rows if not r['address'].endswith('/NTIA-2023-0009-' + r['number'][1:])], [])
    ok('a second copy points to a comment that counts, with the same answer', [r['number'] for r in rows if r['counts'] != 'yes' and not (by[r['counts'][-5:]]['counts'] == 'yes' and by[r['counts'][-5:]]['answer'] == r['answer'])], [])
    ok('no name stands beside a person', [r['number'] for r in rows if r['sender'] == 'person' and r['name_of_group_or_company']], [])
    G = table('the_40_groups.tsv'); A = table('awards_before_the_comments.tsv'); t = Counter()
    for r in A: t[r['number']] += int(r['dollars'])
    key = lambda r, n: (r['number'], r[n], r['answer'], r['donor_had_funded'])
    ok('the table of groups says the same as the table of comments', {key(r, 'group') for r in G} == {key(r, 'name_of_group_or_company') for r in rows if r['sender'] == 'group' and r['counts'] == 'yes'}, True)
    ok('a group counts as funded when an award stands in the table, and only then', {r['number'] for r in G if r['donor_had_funded'] == 'yes'} == set(t), True)
    ok('each sum of awards', [r['number'] for r in G if r['dollars_awarded_by_march_2024'] != (str(t[r['number']]) if r['number'] in t else '')], [])
    ok('no award is later than March 2024', max(r['month'] for r in A) <= '2024-03', True); ok('Johns Hopkins, dollars', t['N0328'], 59001983); ok('the three groups, dollars', t['N0328'] + t['N0259'] + t['N0251'], 75670233)
    seen = set()
    with open(os.path.join(ROOT, 'MANIFEST.sha256'), encoding='utf-8') as f:
        for l in f:
            h, n = l.rstrip('\n').split('  ', 1); seen.add(n); p = os.path.join(ROOT, n)
            if not os.path.isfile(p) or hashlib.sha256(open(p, 'rb').read()).hexdigest() != h: print('BAD file changed or missing:', n); bad.append(n)
    here = {os.path.relpath(os.path.join(d, n), ROOT) for d, s, fs in os.walk(ROOT) for n in fs if '__pycache__' not in d} - {'MANIFEST.sha256'}
    ok('files of the folder that the manifest leaves out', sorted(here - seen), [])
    print('count: PASS' if not bad else f'count: FAIL, {len(bad)} differences'); return bool(bad)
def older(path):
    """the seven second copies, the three researchers and the word 'rule' for 'limit' are the only differences"""
    old = {r['number']: r for r in tsv(path)}; rows = table('one_row_a_comment.tsv'); bad = 0; moved = []
    for r in rows:
        o = old.get(r['number'])
        if o is None: bad += r['older_page'] != 'left out as a second copy'; continue
        kind = o['from'].split(':')[0]; bad += r['older_page'] != f"{kind}, {o['answer']}" or ' '.join(o['the sentence that decides'].split()) != r['sentence_that_decides'] or o['address'] != r['address'] or o['answer'].replace('a binding limit', RULE) != r['answer']
        if kind != r['sender'] or r['counts'] != 'yes': moved.append(r['number'])
    bad += bool(set(old) - {r['number'] for r in rows}); print('rows that count otherwise than on the older page:', ', '.join(moved)); print('older: PASS' if not bad and len(moved) == 7 else f'older: FAIL, {bad}'); return bool(bad or len(moved) != 7)
def selftest():
    rows = table('one_row_a_comment.tsv'); missed = [r['number'] for r in rows if r['counts'] == 'yes' and count([dict(x, answer=NONE if r['answer'] != NONE else OPEN) if x is r else x for x in rows]) == WANT]
    print('rows whose change was not noticed:', missed or 'none'); return bool(missed)
if __name__ == '__main__':
    a = sys.argv[1:]
    if a == ['--check']: sys.exit(check())
    if a == ['--selftest']: sys.exit(selftest())
    if len(a) == 2 and a[0] == '--older': sys.exit(older(a[1]))
    if a: sys.exit(__doc__)
    for k, v in count(table('one_row_a_comment.tsv')).items(): print(k + ':', v)
