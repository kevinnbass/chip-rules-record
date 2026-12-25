"""Adds up the four votes, looks up every member in the roll call of December 21 again, and counts the words in both bills.
python3 -I data/recount.py FOLDER   (the folder has the files named in sources.tsv; needs pdftotext)"""
import csv,html,re,subprocess,sys
import xml.etree.ElementTree as ET
from pathlib import Path
O=Path(__file__).resolve().parent.parent; rd=lambda n:list(csv.DictReader(open(O/n,encoding='utf-8'),delimiter='\t')); bad=[]; P=Path(sys.argv[1]); F={r['source_id']:P/r['file'] for r in rd('sources.tsv')}
T=rd('tables/the_44_members.tsv'); V=rd('tables/the_votes.tsv')
for col,row in (('april_22_amendment_75',V[0]),('april_22_the_report',V[1]),('april_22_more_controls',V[2])):
    y,n=(sum(r[col]==w for r in T) for w in ('yes','no')); print(col,y,n)
    if (str(y),str(n))!=(row['yes'],row['no']): bad.append(col)
sheet=' '.join(subprocess.run(['pdftotext','-raw',str(F['S5']),'-'],capture_output=True).stdout.decode('utf-8','replace').split())
for w in ('19Y-25N','36Y-8N'):
    if sheet.count(w)!=1: bad.append(w)
roll=[(v.find('legislator').get('name-id'),v.find('vote').text) for v in ET.parse(F['S14']).getroot().iter('recorded-vote')]; tally={}
for i,v in roll: tally[v]=tally.get(v,0)+1
print('December 21',tally)
if (tally.get('Yea'),tally.get('Nay',0))!=(int(V[3]['yes']),int(V[3]['no'])): bad.append('December 21')
who={}
for m in ET.parse(F['S17']).getroot().iter('member'):
    i=m.find('member-info')
    if any(c.get('comcode')=='FA00' for c in m.iter('committee')): who[(i.findtext('firstname')+' '+i.findtext('lastname'),i.findtext('party'),i.find('state').get('postal-code'))]=i.findtext('bioguideID')
R=dict(roll); W={'Yea':'yes','Not Voting':'did not vote','Nay':'no',None:'no vote in the House'}; both=0
for r in T:
    k=(r['member'],r['party'],r['state'])
    if k not in who or W[R.get(who[k])]!=r['december_21_the_chip_bill']: bad.append(r['member'])
    both+=r['april_22_the_report']=='yes' and r['december_21_the_chip_bill']=='yes'
print('yes in April and yes in December',both)
if both!=31: bad.append('the 31')
web=lambda f:' '.join(html.unescape(re.sub('<[^>]+>',' ',f.read_text(encoding='utf-8',errors='replace'))).split()).lower()
a=re.search(r'sec\. 3\. report on impact.*?sec\. 4\. approp',web(F['S2']))[0]; e=re.search(r'\(e\) report on impact and effectiveness.*?sec\. 6\. blocking',web(F['S1']))[0]
am=' '.join(re.sub(r'-\s*\n\s*','',subprocess.run(['pdftotext','-raw',str(F['S3']),'-'],capture_output=True).stdout.decode('utf-8','replace')).split()).lower()
for r in rd('tables/the_words.tsv'):
    c=[str(t.count(r['words'])) for t in (a,am,e)]; print(r['words'],c)
    if c!=[r['april_as_introduced'],r['amendment_75_voted_down'],r['december_section_5e']]: bad.append(r['words'])
print('recount: PASS' if not bad else 'recount: FAIL '+'; '.join(bad))
