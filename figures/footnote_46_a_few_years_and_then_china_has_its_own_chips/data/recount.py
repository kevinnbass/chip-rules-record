"""Reads footnotes 46, 35 and 4 out of the essay by their numbers, finds the report in section 5(e) of the bill and adds up the vote name by name.
python3 -I data/recount.py FOLDER   (the folder has the files named in sources.tsv)"""
import csv,html,re,sys
import xml.etree.ElementTree as ET
from pathlib import Path
O=Path(__file__).resolve().parent.parent; rd=lambda n:list(csv.DictReader(open(O/n,encoding='utf-8'),delimiter='\t')); bad=[]; P=Path(sys.argv[1]); F={r['source_id']:P/r['file'] for r in rd('sources.tsv')}
t=' '.join(html.unescape(re.sub('<[^>]+>',' ',re.sub('(?is)<(script|style)[^>]*>.*?</(script|style)>',' ',F['S1'].read_text(encoding='utf-8',errors='replace')))).split()); end=t[t.rfind('Back to top')-60000:]
for n,w in ((46,('few years','their own chips')),(35,('China','many years','substantially longer')),(4,('Export controls for chips','mostly just work'))):
    m=re.findall(r'\u21a9\ufe0e '+str(n)+r' (.*?) \u21a9\ufe0e',end); note=m[-1] if m else ''; ok=all(x in note for x in w); print('footnote',n,len(note),'signs',ok)
    if not ok: bad.append('footnote '+str(n))
if 'China' in (re.findall(r'\u21a9\ufe0e 46 (.*?) \u21a9\ufe0e',end) or ['China'])[-1]: bad.append('footnote 46 names China')
b=' '.join(html.unescape(re.sub('<[^>]+>',' ',F['S6'].read_text(encoding='utf-8',errors='replace'))).split()); s5=re.search(r'SEC\. 5\. STRENGTHENING.*?SEC\. 6\. BLOCKING',b); s5=s5[0] if s5 else ''; e=re.search(r'\(e\) Report on Impact and Effectiveness.*?\(6\) Defined term',s5); e=e[0] if e else ''
print('the report, section 5(e):',len(e),'signs; days',re.findall(r'Not later than (\d+) days',e))
if re.findall(r'Not later than (\d+) days',e)!=['360'] or 'indigenous semiconductor industry' not in e or 'has been and remains effective' not in e or 'if any, that have failed to constrain the PRC' not in e: bad.append('the report in the bill')
N={}
for v in ET.fromstring(F['S4'].read_bytes()).iter('recorded-vote'): x=v.find('vote').text; N[x]=N.get(x,0)+1
print(N); G={'Yes':N.get('Yea',0)+N.get('Aye',0),'No':N.get('Nay',0)+N.get('No',0),'Not voting':N.get('Not Voting',0)}
for r in rd('tables/the_vote.tsv'):
    if str(G[r['how']])!=r['members']: bad.append('the vote: '+r['how'])
print('recount: PASS' if not bad else 'recount: FAIL '+'; '.join(bad))
