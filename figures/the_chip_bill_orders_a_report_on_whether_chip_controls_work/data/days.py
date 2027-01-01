"""Reads the days of the second card out of the bill's own PDF again.
python3 -I data/days.py S6088_enrolled.pdf   (source S18 in sources.tsv; needs pdftotext)
Every passage of tables/days_in_the_bill.tsv must stand once on its page, the day is taken from the passage itself,
and every quotation of the bill with a page number must stand on that page."""
import csv,hashlib,re,subprocess,sys
from pathlib import Path
O=Path(__file__).resolve().parent.parent; rd=lambda n:list(csv.DictReader(open(O/n,encoding='utf-8'),delimiter='\t',quoting=csv.QUOTE_NONE)); bad=[]; F=Path(sys.argv[1])
S=next(r for r in rd('sources.tsv') if r['source_id']=='S18')
if hashlib.sha256(F.read_bytes()).hexdigest()!=S['sha256_of_the_saved_file']: bad.append('another version of the bill')
flat=lambda t:re.sub(r'[\W_]+','',t).lower()
P=[flat(p) for p in subprocess.run(['pdftotext','-raw',str(F),'-'],capture_output=True,check=True).stdout.decode('utf-8').split('\f')]
def day(t):
    if t.startswith('Beginning on the date of the enactment'): return 0
    m=re.search(r'(?:Not|No) later than (one year|\d+ days) after the date of the enactment',t); return 365 if m[1]=='one year' else int(m[1].split()[0])
for r in rd('tables/days_in_the_bill.tsv'):
    w=r['the_bills_words']; n=P[int(r['page'])-1].count(flat(w)); print('page',r['page'],'day',day(w),r['step'])
    if n!=1 or str(day(w))!=r['latest_day'] or P[int(r['page'])-1].count(flat(w)+'x'): bad.append(r['step'])
Q=[z for z in rd('tables/quotations.tsv') if z['source_id']=='S18']
for z in Q:
    if flat(z['words']) not in P[int(z['page'])-1]: bad.append(z['id'])
print(len(Q),'quotations looked up in the bill')
print('days: PASS' if not bad else 'days: FAIL '+'; '.join(bad)); sys.exit(bool(bad))
