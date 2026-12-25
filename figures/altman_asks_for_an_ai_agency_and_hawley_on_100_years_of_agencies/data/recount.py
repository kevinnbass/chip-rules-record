"""The days between the hearing and the two plans, the order of the two sentences in the record, and the word license in Altman's post.
python3 -I data/recount.py FOLDER   (the folder has the files named in sources.tsv)"""
import csv,datetime,html,re,sys
from pathlib import Path
O=Path(__file__).resolve().parent.parent; F={r['source_id']:Path(sys.argv[1])/r['file'] for r in csv.DictReader(open(O/'sources.tsv',encoding='utf-8'),delimiter='\t')}; bad=[]
def text(k): return re.sub(r'\s+',' ',html.unescape(re.sub('<[^>]+>',' ',re.sub('(?is)<(script|style)[^>]*>.*?</(script|style)>',' ',F[k].read_text(encoding='utf-8',errors='replace')))))
R=(O/'README.md').read_text(encoding='utf-8'); day=lambda s:datetime.datetime.strptime(s,'%B %d, %Y').date(); T=list(csv.DictReader(open(O/'tables/the_days.tsv',encoding='utf-8'),delimiter='\t'))
for a,say in((2,'22 days later'),(3,'115 days after the hearing')):
    n=(day(T[a]['day'])-day(T[0]['day'])).days; print(T[a]['day'],n,'days after the hearing'); bad+=[say] if say not in R or str(n)!=say.split()[0] else []
H=text('S1'); a=H.find('Number one, I would form a new agency'); b=H.find('They usually get controlled by the people'); m=H.find('Maybe this agency would be different',b); print('the record: Altman at sign',a,', Hawley at sign',b,', his maybe',m-b,'signs later'); bad+=['order'] if not 0<a<b<m or m-b>200 else []
P=text('S6'); P=P[P.find('This is an urgent moment for AI'):P.find('and the broad benefits of superintelligence.')]; n=len(re.findall('(?i)licen[sc]',P)); print("Altman's post:",len(P),'signs, license',n,'times, agency',len(re.findall('agency',P)),'times'); bad+=['post'] if n or len(P)<2000 or 'agency' not in P else []
print('recount: PASS' if not bad else 'recount: FAIL '+'; '.join(bad))
