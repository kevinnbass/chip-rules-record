"""Amazon's share of the stock out of the prospectus, and the order of Jassy's sentences in the transcript.
python3 -I data/recount.py FOLDER   (the folder has the files named in sources.tsv)"""
import csv,html,re,sys
from pathlib import Path
O=Path(__file__).resolve().parent.parent; F={r['source_id']:Path(sys.argv[1])/r['file'] for r in csv.DictReader(open(O/'sources.tsv',encoding='utf-8'),delimiter='\t')}; bad=[]
def text(k): return re.sub(r'\s+',' ',html.unescape(re.sub('<[^>]+>',' ',re.sub('(?is)<(script|style)[^>]*>.*?</(script|style)>',' ',F[k].read_text(encoding='utf-8',errors='replace')))))
P=text('S3'); n=lambda s:int(s.replace(',','')); a=re.search(r'Google LLC will hold ([0-9,]+) and ([0-9,]+) shares of our Class N common stock, respectively, representing ([0-9.]+)% and ([0-9.]+)% of our outstanding Class N common stock, respectively, and ([0-9.]+)% and ([0-9.]+)% of our outstanding capital stock',P)
g=n(a[1])/n(a[2]); c=float(a[3])/float(a[4]); k=float(a[5])/float(a[6]); print('Amazon',a[1],'shares,',a[5],'percent; Google',a[2],'shares,',a[6],'percent; Amazon has',round(g,3),'times as many, by the percentages',round(c,3),'and',round(k,3)); bad+=['shares'] if abs(g-c)>0.01 or abs(g-k)>0.01 else []
T=text('S1'); W=('Having all that power invested in just a couple of companies','We will not like a world where','fall prey to legislating out open models','You own 20 to 25 percent of Anthropic','he actually believes there should be open-weights models','going to want governments doing it','small group of people that can vet those models'); L=[T.find(w) for w in W]; print('Jassy, places in the transcript',L); bad+=['order'] if -1 in L or L!=sorted(L) else []
R=(O/'README.md').read_text(encoding='utf-8'); bad+=['share'] if a[5]+' percent of Anthropic' not in R.split('\n')[0] else []
print('recount: PASS' if not bad else 'recount: FAIL '+'; '.join(bad))
