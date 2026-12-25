"""Reads the vote again, senator by senator, and works out how much the number grew.
python3 -I data/recount.py FOLDER"""
import csv,html,re,sys
from pathlib import Path
O=Path(__file__).resolve().parent.parent; rd=lambda n:list(csv.DictReader(open(O/n,encoding='utf-8'),delimiter='\t')); bad=[]; P=Path(sys.argv[1]); S={r['source_id']:r['file'] for r in rd('sources.tsv')}
R=rd('tables/the_votes.tsv'); t=(P/S[R[0]['source_id']]).read_text(encoding='utf-8',errors='replace'); t=re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',t)))
A=set(re.findall(r"([A-Z][A-Za-z'\-]+) \(([DRI]-[A-Z]{2})\), (Yea|Nay|Not Voting)",t)); y=sum(x[2]=='Yea' for x in A); n=sum(x[2]=='Nay' for x in A); print(len(A),'senators,',y,'yes,',n,'no')
if (len(A),y,n)!=(100,85,14): bad.append('the count')
for r in R:
    if (r['senator'].split()[-1],r['party_and_state'],r['vote']) not in A: bad.append(r['senator'])
M={r['when']:int(r['mtops'].replace(',','')) for r in rd('tables/the_numbers.tsv')}; k=M['April 2001']/M['November 1997']; print('from',M['November 1997'],'to',M['April 2001'],'is',k,'times')
if f'{k:.1f} times' not in (O/'README.md').read_text(encoding='utf-8'): bad.append('the times')
print('recount: PASS' if not bad else 'recount: FAIL '+'; '.join(bad))
