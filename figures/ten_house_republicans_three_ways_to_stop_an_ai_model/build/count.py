"""Counts the ten names again and looks for every quotation of README and LIMITS in tables/words.tsv. Last line: count: PASS"""
import csv,re,sys
from pathlib import Path
H=Path(__file__).resolve().parent.parent;L=lambda n:list(csv.DictReader(open(H/'tables'/(n+'.tsv'),encoding='utf-8'),delimiter='\t',quoting=csv.QUOTE_NONE));e=[]
R,M,W=L('republicans'),L('measures'),L('words');t=(H/'README.md').read_text(encoding='utf-8');l=(H/'LIMITS.md').read_text(encoding='utf-8')
if len(R)!=10 or len({r['member'] for r in R})!=10 or any(r['party']!='R' for r in R):e.append('ten different Republicans')
if [int(m['republicans']) for m in M]!=[7,2,1]:e.append('seven, two and one')
for m in M:
    if sum(r['measure']==m['measure'] for r in R)!=int(m['republicans']):e.append('the names on '+m['measure'])
    if not re.search(re.escape(m['measure'])+r' \|.*\| '+m['republicans']+r' \|',t):e.append('README row of '+m['measure'])
    if m['source_id'] not in {s.split('\t')[0] for s in (H/'sources.tsv').read_text(encoding='utf-8').splitlines()}:e.append('no source '+m['source_id'])
for r in R:
    if f"| {r['member']} | {r['state']} | {r['measure']} |" not in t:e.append('README lacks '+r['member'])
n=lambda k:{'six':6,'fifteen':15,'two':2}[k];x=re.search(r'The FRONTIER Act has (\w+), the AI Kill Switch Act (\w+), the draft (\w+)\.',l)
if not x or [n(k) for k in x.groups()]!=[int(m['democrats']) for m in M]:e.append('the Democrats in LIMITS')
q=[w['words'] for w in W];K=lambda s:re.sub(r'\s+',' ',s).strip(' .,')
for y in (t+'\n'+l).split('\n'):
    for k in ([K(y[2:])] if y.startswith('> ') else [K(k) for i,k in enumerate(y.split('"')) if i%2]):
        if k and not any(k in w for w in q):e.append('no source for the words '+k[:60])
print('count: PASS' if not e else 'count: FAIL '+'; '.join(e));sys.exit(bool(e))
