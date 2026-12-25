"""Looks up the years, the sums and the two sentences again.
python3 -I data/recount.py FOLDER   (the folder has the files named in sources.tsv)"""
import csv,html,re,sys
from pathlib import Path
O=Path(__file__).resolve().parent.parent; Z=Path(sys.argv[1]); rd=lambda f:list(csv.DictReader(open(f,encoding='utf-8'),delimiter='\t')); F={r['source_id']:Z/r['file'] for r in rd(O/'sources.tsv')}; bad=[]
fix=str.maketrans({'\u2019':"'",'\u2018':"'",'\u201c':'"','\u201d':'"','\xa0':' '})
def text(k): return re.sub(r'\s+',' ',html.unescape(re.sub('<[^>]+>',' ',re.sub('(?is)<(script|style|noscript)[^>]*>.*?</(script|style|noscript)>',' ',F[k].read_text(encoding='utf-8',errors='replace'))))).translate(fix)
T=rd(O/'tables/the_steps.tsv'); C=[('S2',r'Mustafa Suleyman ?in November (\d{4})'),('S4',r'\w+ 11, (\d{4})'),('S8',r'Anthropic was founded in (\d{4})'),('S11',r'June 19, (\d{4}) ?, Sutskever posted on X')]
y=[re.search(p,text(k))[1] for k,p in C]; print('years:',y); bad+=['years'] if y!=[r['year'] for r in T] else []
s=[re.search(r'at \$(\d+) billion valuation',text('S6'))[1],re.search(r'Market cap: \$(\d\.\d+) Trillion',text('S9'))[1],re.search(r'valued it at US\$(\d+)bn',text('S13'))[1]]; print('OpenAI, Anthropic (trillion), Safe Superintelligence:',s)
bad+=['sums'] if '$'+s[0]+' billion' not in T[1]['what_became_of_it'] or round(float(s[1]))!=2 or '$'+s[2]+' billion' not in T[3]['what_became_of_it'] else []
for r in rd(O/'tables/the_reason_twice.tsv'):
    ok=r['words'] in text(r['source_id']); print(r['day'],r['who'],'found' if ok else 'MISSING'); bad+=[r['who']] if not ok else []
print('years between the two:',2026-2015); print('recount: PASS' if not bad else 'recount: FAIL '+'; '.join(bad))
