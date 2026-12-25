"""Looks up the four passages of the first table with what stands right before and behind them, and looks for five words in the bill.
python3 -I data/recount.py FOLDER   (the folder has the files named in sources.tsv)"""
import csv,html,re,sys
from pathlib import Path
O=Path(__file__).resolve().parent.parent; Z=Path(sys.argv[1]); rd=lambda f:list(csv.DictReader(open(f,encoding='utf-8'),delimiter='\t')); bad=[]; R=(O/'README.md').read_text(encoding='utf-8')
W=lambda t:re.findall('[a-z0-9]+',t.lower()); text=lambda p:W(html.unescape(re.sub('<[^>]+>',' ',re.sub('(?is)<(script|style|noscript)[^>]*>.*?</(script|style|noscript)>',' ',p.read_text(encoding='utf-8',errors='replace')))))
T={r['source_id']:text(Z/r['file']) for r in rd(O/'sources.tsv') if not r['file'].endswith('.pdf')}; H=rd(O/'tables/what_he_wrote.tsv'); bad+=['four rows'] if len(H)!=4 else []
B=(('verges on fantasy','It would also considerably slow down AI'),('accidental, emergent intelligence','Or perhaps conversion of the UN'),('I proposed "nuking datacenters"','The taboo against first use of nuclear weapons'),('reluctant to use state military force to prevent that','And if diplomacy fails'))
for r,(x,y) in zip(H,B):
    a=T[r['source_id']]; b,x,y=W(r['words']),W(x),W(y); at=[i for i in range(len(a)-len(b)+1) if a[i:i+len(b)]==b]; ok=len(at)==1 and a[at[0]-len(x):at[0]]==x and a[at[0]+len(b):at[0]+len(b)+len(y)]==y and r['words'] in R
    print(r['day'],'|',r['where'],'| found once, between the words named here:',ok); bad+=[r['where']] if not ok else []
for w in ('missile','strike','military','bomb','destroy'):
    n=sum(x.startswith(w) for x in T['S6']); print('bill, words that start with',w,n); bad+=[w] if n else []
print('recount: PASS' if not bad else 'recount: FAIL '+'; '.join(bad))
