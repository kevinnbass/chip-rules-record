"""Looks up the five passages of the first table with what stands right before and behind them, reads in the forum's own code who wrote the passage of 2023, counts four words in RAND's pieces on the chips, and adds up the donor's grants to RAND.
python3 -I data/recount.py FOLDER   (the folder has the files named in sources.tsv)"""
import csv,html,re,sys
from pathlib import Path
O=Path(__file__).resolve().parent.parent; Z=Path(sys.argv[1]); rd=lambda f:list(csv.DictReader(open(f,encoding='utf-8'),delimiter='\t',quoting=csv.QUOTE_NONE)); bad=[]; R=(O/'README.md').read_text(encoding='utf-8')
W=lambda t:''.join(re.findall('[a-z0-9]',t.lower())); F={r['source_id']:Z/r['file'] for r in rd(O/'sources.tsv')}; full=lambda p:p.read_text(encoding='utf-8',errors='replace')
flat=lambda t:html.unescape(re.sub('<[^>]+>',' ',re.sub('(?is)<(script|style|noscript)[^>]*>.*?</(script|style|noscript)>',' ',t)))
text=lambda p:flat(full(p)) if p.suffix=='.html' else full(p); H=rd(O/'tables/what_they_wrote.tsv'); bad+=['five rows'] if len(H)!=5 else []
B=(('last skimmed through them a few months ago.','Lance Spencer'),('substantially explained causally, in the sense that','You want to avoid both waking up other countries'),('',"I've heard this a lot from a bunch of EAs in DC"),('mostly when discussing Chinese chip sanctions,',"I don't think there's much effort to get Anthropic a lead"),('Chris McGuire','a pause of 0.8 seconds'))
for r,(x,y) in zip(H,B):
    n=W(text(F[r['source_id']])).count(W(x)+W(r['words'])+W(y)); ok=n>=1 and r['words'] in R
    print(r['day'],'|',r['who'],'| found between the words named here:',ok); bad+=[r['where']] if not ok else []
t=full(F['S4']); L=[(m.start(),m[1]) for m in re.finditer('display-name="([^"]+)" submitted-date=',t)]; q=W(H[2]['words'])
who=[w for i,(a,w) in enumerate(L) if q in W(flat('<'+t[a:(L[i+1][0] if i+1<len(L) else a+6000)]))]; print('the passage of 2023 was written by:',who); bad+=['who wrote it'] if who!=['habryka'] else []
for r in rd(O/'tables/rand_on_the_chips.tsv'):
    w=re.findall("[a-z]+",text(F[r['source_id']]).lower()); c=[sum(x.startswith(k) for x in w) for k in ('extinct','catastroph','existential')]+[sum(w[i:i+3]==['loss','of','control'] or w[i:i+4]==['loss','of','human','control'] for i in range(len(w)))]
    ok=c==[int(r[k]) for k in ('extinct','catastroph','existential','loss_of_control')]; print(r['day'],'|',r['who'],c,ok); bad+=[r['title']] if not ok else []
g=[int(r['amount_usd']) for r in rd(F['S14']) if r['grantee']=='RAND Corporation']; print('grants to RAND:',len(g),format(sum(g),',')); bad+=['grants'] if format(sum(g),',') not in R or 'in '+str(len(g))+' grants' not in R else []
print('recount: PASS' if not bad else 'recount: FAIL '+'; '.join(bad))
