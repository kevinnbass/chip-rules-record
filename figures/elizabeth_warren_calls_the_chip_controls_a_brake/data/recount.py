"""Adds up the vote name by name, reads who is on the two bills and counts the words again.
python3 -I data/recount.py FOLDER   (the folder has the files named in sources.tsv)"""
import csv,html,re,sys
import xml.etree.ElementTree as ET
from collections import Counter
from pathlib import Path
O=Path(__file__).resolve().parent.parent; rd=lambda n:list(csv.DictReader(open(O/n,encoding='utf-8'),delimiter='\t')); bad=[]; P=Path(sys.argv[1]); F={r['source_id']:P/r['file'] for r in rd('sources.tsv')}
C=Counter()
for v in ET.parse(F['S5']).iter('recorded-vote'):
    p=v.find('legislator').get('party'); w={'Yea':'yes','Aye':'yes','Nay':'no','No':'no','Not Voting':'did_not_vote'}.get(v.find('vote').text,'other'); C[({'R':'Republicans','D':'Democrats'}.get(p,p),w)]+=1; C[('Together',w)]+=1
for r in rd('tables/the_vote.tsv'):
    x=[str(C[(r['who'],k)]) for k in ('yes','no','did_not_vote')]; print(r['who'],*x)
    if x!=[r['yes'],r['no'],r['did_not_vote']]: bad.append('the vote, '+r['who'])
for s,first in (('S3','Cotton'),('S4','Banks')):
    b=ET.parse(F[s]).find('.//bill'); n=[x.findtext('lastName') for x in b.find('sponsors')]; c=[x.findtext('lastName') for x in b.find('cosponsors')]; print(b.findtext('title'),'|',n[0],'|',len(c),'more, Warren is number',c.index('Warren')+1 if 'Warren' in c else 'none')
    if n[0]!=first or 'Warren' not in c: bad.append(s)
web=lambda f:' '.join(html.unescape(re.sub('<[^>]+>',' ',re.sub('(?is)<(script|style)[^>]*>.*?</(script|style)>',' ',f.read_text(encoding='utf-8',errors='replace')))).split())
a,b=web(F['S1']),web(F['S2']); a=a[a.index('DOSHI: Well, good afternoon'):]; a=a.split('(END)')[0]
for r in rd('tables/the_words.tsv'):
    w=r['word']+('(?![a-z])' if r['word']=='race' else ''); x=[str(len(re.findall(w,t,re.I))) for t in (a,b)]; print(r['word'],*x)
    if x!=[r['in_the_talk'],r['in_the_bill']] or min(len(a),len(b))<20000: bad.append('the word '+r['word'])
print('recount: PASS' if not bad else 'recount: FAIL '+'; '.join(bad))
