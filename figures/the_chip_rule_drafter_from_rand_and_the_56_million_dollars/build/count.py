#!/usr/bin/env python3
"""The awards to RAND by year, and to the three think tanks: makes tables/ from sources/ and tests the numbers.
  python3 build/count.py           writes the tables, then tests
  python3 build/count.py --check   writes nothing; exit 1 when something has changed
  python3 build/count.py --check list=FILE center=FILE anthropic_chips=FILE ...   also compares every award with a copy of the donor's list
      (tab-separated, with the columns record, grantee, title, dollars, dated, areas) and looks up each quotation in a page that you saved yourself
Python 3, standard library only."""
import csv, html, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tsv(p):
    with open(p, encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
AWARDS, QUO, MONEY = (tsv(f'{ROOT}/sources/{n}.tsv') for n in ('awards', 'quotations', 'rand_money'))
SRC = {r['key']: r for r in tsv(f'{ROOT}/sources.tsv')}
AI, YEARS = 'Navigating Transformative AI', [str(y) for y in range(2020, 2026)]
RAND, CSET, IFP = 'RAND Corporation', 'Center for Security and Emerging Technology', 'Institute for Progress'
def words(n): return next(q['exact_words'] for q in QUO if q['order'] == str(n))
def pick(who=RAND, year=None, ai=True): return [int(a['dollars']) for a in AWARDS if a['grantee'] == who and (year is None or a['dated'][:4] == year) and (not ai or a['areas'] == AI)]
def total(*a, **k): return sum(pick(*a, **k))
def tables():
    a = [['year', 'awards_to_rand_for_work_on_advanced_ai', 'dollars']] + [[y, len(pick(RAND, y)), total(RAND, y)] for y in YEARS] + [['all', len(pick()), total()]]
    b = [['think_tank', 'all_awards', 'all_dollars', 'awards_for_work_on_advanced_ai', 'dollars_for_work_on_advanced_ai']] + [[g, len(pick(g, ai=False)), total(g, ai=False), len(pick(g)), total(g)] for g in (CSET, RAND, IFP)]
    c = [['think_tank', 'date', 'dollars', 'title', 'area']] + [[x['grantee'], x['dated'], x['dollars'], x['title'], x['areas']] for x in AWARDS]
    d = [['about', 'exact_words', 'source', 'address']] + [[q['who_it_is_about'], q['exact_words'], SRC[q['source_key']]['source'], SRC[q['source_key']]['address']] for q in QUO]
    e = [['year_to', 'federal_money_spent', 'total_revenue', 'percent']] + [[m['year_to'], m['federal_money_spent'], m['total_revenue'], round(100 * int(m['federal_money_spent']) / int(m['total_revenue']))] for m in MONEY]
    return {n: '\n'.join('\t'.join(map(str, r)) for r in t) + '\n' for n, t in (('1_awards_to_rand_by_year', a), ('2_three_think_tanks', b), ('3_the_25_awards', c), ('4_quotations', d), ('5_rand_and_the_government', e))}
def plain(s):
    s = html.unescape(re.sub(r'<[^>]+>', ' ', re.sub(r'(?is)<(script|style)\b.*?</\1>', ' ', s)))
    return ' '.join(re.sub(r"[^\w' ]+", ' ', s.lower().replace('\u2019', "'").replace('\xa0', ' ')).split())
def check(files):
    bad = []
    def ok(what, got, want): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, t in tables().items():
        with open(f'{ROOT}/tables/{n}.tsv', encoding='utf-8') as f: ok(f'table {n}', f.read() == t, True)
    ok('awards to RAND for work on advanced AI', (len(pick()), total()), (11, 56030751))
    ok('by year', [total(RAND, y) for y in YEARS], [30751, 0, 0, 16000000, 19500000, 20500000])
    ok('by the end of 2024', sum(total(RAND, y) for y in YEARS[:5]), 35530751)
    ok('all awards', [(len(pick(g, ai=False)), total(g, ai=False)) for g in (CSET, RAND, IFP)], [(5, 107750000), (17, 86955751), (3, 21456660)])
    ok("the government's share of RAND, three years", [round(100 * int(m['federal_money_spent']) / int(m['total_revenue'])) for m in MONEY], [64, 68, 60])
    with open(f'{ROOT}/README.md', encoding='utf-8') as f: page = f.read()
    for v in [total(g, ai=False) for g in (CSET, RAND, IFP)] + [total(RAND, y) for y in YEARS if total(RAND, y)] + [total()] + [int(m[k]) for m in MONEY for k in ('federal_money_spent', 'total_revenue')]: ok(f'${v:,} stands on the page', f'${v:,}' in page, True)
    for k, p in files:
        if k == 'list':
            g = lambda rows: sorted((r['record'], r['grantee'], r['dated'], r['dollars'], r['title'], r['areas']) for r in rows if r['grantee'] in (RAND, CSET, IFP))
            ok('the awards in your copy of the list', g(tsv(p)) == g(AWARDS), True); continue
        with open(p, encoding='utf-8', errors='replace') as f: t = plain(f.read())
        for q in QUO:
            if q['source_key'] == k: ok(f'{k}: quotation {q["order"]} is in the saved page', plain(q['exact_words']) in t, True)
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    a = sys.argv[1:]
    if '--check' not in a:
        os.makedirs(f'{ROOT}/tables', exist_ok=True)
        for n, t in tables().items():
            with open(f'{ROOT}/tables/{n}.tsv', 'w', encoding='utf-8') as f: f.write(t)
    sys.exit(check([x.split('=', 1) for x in a if '=' in x]))
