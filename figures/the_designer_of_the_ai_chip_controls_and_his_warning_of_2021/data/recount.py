"""Searches both papers for the words again.
python3 -I data/recount.py FOLDER   (needs pdftotext)"""
import csv,re,subprocess,sys
from pathlib import Path
O=Path(__file__).resolve().parent.parent; rd=lambda n:list(csv.DictReader(open(O/n,encoding='utf-8'),delimiter='\t')); bad=[]; P=Path(sys.argv[1]); S={r['source_id']:r['file'] for r in rd('sources.tsv')}
t=[re.sub(r'\s+',' ',subprocess.run(['pdftotext',str(P/S[k]),'-'],capture_output=True,check=True).stdout.decode('utf-8','replace')).lower() for k in ('S1','S2')]
for r in rd('tables/the_search.tsv'):
    n=[x.count(r['words']) for x in t]; print(r['words'],*n)
    if [str(x) for x in n]!=[r['times_in_2021'],r['times_in_2026']]: bad.append(r['words'])
for r in rd('tables/the_two_headings.tsv'):
    if r['heading'].lower() not in t[('2021','2026').index(r['year'])]: bad.append(r['heading'])
print('recount: PASS' if not bad else 'recount: FAIL '+'; '.join(bad))
