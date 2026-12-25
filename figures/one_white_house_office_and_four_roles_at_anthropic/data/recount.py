"""Looks for each of the 34 people by name in the paper that puts them into the office, and counts the roles again.
python3 -I data/recount.py FOLDER   (the folder has the files named in sources.tsv; needs pdftotext)"""
import csv,html,re,subprocess,sys
from pathlib import Path
O=Path(__file__).resolve().parent.parent; rd=lambda n:list(csv.DictReader(open(O/n,encoding='utf-8'),delimiter='\t')); bad=[]; P=Path(sys.argv[1]); F={r['source_id']:r['file'] for r in rd('sources.tsv')}
def text(f):
    b=(P/f).read_bytes()
    if b[:4]==b'%PDF': return subprocess.run(['pdftotext','-raw',str(P/f),'-'],capture_output=True).stdout.decode('utf-8','replace')
    return html.unescape(re.sub(r'<[^>]+>',' ',re.sub(r'(?is)<(script|style)\b.*?</\1>',' ',b.decode('utf-8','replace'))))
C=rd('tables/the_count.tsv'); S=[0,0,0]
for r,n in zip(C,('the_16.tsv','the_18.tsv')):
    X=rd('tables/'+n); here=0
    for p in X:
        t=text(F[p['source_id']]); ok=p['name'].split()[-1].lower() in t.lower() and re.search(r'National\s+Security\s+Council|NSC|National\s+Security\s+Advisor',t); here+=bool(ok)
        if not ok: bad.append(p['name'])
    k=(len(X),sum(p['role_at_anthropic']=='yes' for p in X),sum(p['job_at_openai']!='-' for p in X)); S=[a+b for a,b in zip(S,k)]; print(r['office'],*k,'| named in the paper on the office:',here)
    if tuple(map(str,k))!=(r['people_found'],r['role_at_anthropic'],r['job_at_openai']): bad.append(n)
print('together',*S)
if tuple(map(str,S))!=(C[2]['people_found'],C[2]['role_at_anthropic'],C[2]['job_at_openai']): bad.append('together')
print('recount: PASS' if not bad else 'recount: FAIL '+'; '.join(bad))
