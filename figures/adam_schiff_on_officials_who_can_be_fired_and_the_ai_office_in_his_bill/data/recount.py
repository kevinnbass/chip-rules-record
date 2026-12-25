"""Counts the words on firing in the bill, looks up who appoints the Director, counts the senators under the letter
and looks for the case of 1886 in the majority opinion of 2026 (needs pdftotext).
python3 -I data/recount.py FOLDER   (the folder has the files named in sources.tsv)"""
import csv,html,re,subprocess,sys
from pathlib import Path
O=Path(__file__).resolve().parent.parent; F={r['source_id']:Path(sys.argv[1])/r['file'] for r in csv.DictReader(open(O/'sources.tsv',encoding='utf-8'),delimiter='\t')}; bad=[]
def text(k): return re.sub(r'\s+',' ',html.unescape(re.sub('<[^>]+>',' ',re.sub('(?is)<(script|style)[^>]*>.*?</(script|style)>',' ',F[k].read_text(encoding='utf-8',errors='replace')))))
B=text('S5'); print('signs in the bill:',len(B)); bad+=['short'] if len(B)<90000 else []
for r in csv.DictReader(open(O/'tables/words_in_the_bill.tsv',encoding='utf-8'),delimiter='\t'):
    n=len(re.findall(re.escape(r['word']),B,re.I)); print(f"{r['word']:20} {n}"); bad+=[r['word']] if n!=int(r['times']) else []
w=re.findall('Director appointed by the Secretary of ([A-Z][a-z]+)',B); print('the Director is appointed by the Secretary of',w); bad+=['who'] if w!=['Commerce'] else []
d=[B[m.start():m.start()+90] for m in re.finditer(r'(?i)Director (?:shall|may) (?:serve|be (?:appointed|removed|dismissed|fired))',B)]; print('sentences on the Director serving or being removed:',len(d)); bad+=['serve'] if d else []
L=text('S1'); i=L.find('In addition to Schiff'); s=L[i:L.find('Full text of the letter',i)]; n=5+len(re.findall('[(][DIR]-[A-Z]',s)); print('senators under the letter:',n); bad+=['senators'] if i<0 or n!=28 else []
P=subprocess.run(['pdftotext','-raw',str(F['S3']),'-'],capture_output=True,check=True).stdout.decode('utf-8','replace').split('\f'); M=[t for t in P if 'Opinion of the Court' in t[:400]]; a=sum('Perkins' in t for t in M); b=sum('Perkins' in t for t in P); print('pages of the majority opinion:',len(M),'with the case of 1886:',a,'of',b,'in the whole print'); bad+=['1886'] if len(M)<30 or a or not b else []
print('recount: PASS' if not bad else 'recount: FAIL '+'; '.join(bad))
