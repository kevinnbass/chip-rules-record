"""Reads the numbers of the second card again, out of your own copies of the law, the auditors' report and Apple's page.
python3 -I data/recount_chips.py FOLDER     (the files are named in sources.tsv: S1, S3 and S14)"""
import csv,html,re,sys
from pathlib import Path
O=Path(__file__).resolve().parent.parent; P=Path(sys.argv[1]); bad=[]
rd=lambda n:list(csv.DictReader(open(O/n,encoding='utf-8'),delimiter='\t',quoting=csv.QUOTE_NONE)); S={r['source_id']:r['file'] for r in rd('sources.tsv')}
raw={i:(P/S[i]).read_text(encoding='utf-8',errors='replace') for i in ('S1','S3','S14')}; flat={i:re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',t))) for i,t in raw.items()}
# table 1 of the report: the block between two headings, its rows between ruled lines, the first cell of numbers is "single processor"
block=raw['S3'].split('| Available October 1999')[1].split('| Estimated available by December 1999')[0]; chips={}
for part in re.split(r'\|-{9,}\|',block):
    cells=[[c.strip() for c in l.strip().strip('|').split(':')] for l in part.splitlines() if ':' in l]
    if cells: chips[' '.join(c[0] for c in cells if c[0])]=cells[0][1]
law=re.search(r'performance level of more than ([\d,]+) millions of theoretical operations per second',flat['S1'])[1]
T=rd('tables/limit_and_chips.tsv'); print('the law:',law); [print('October 1999:',k,v) for k,v in chips.items()]
if T[0]['mtops']!=law or {r['in_the_paper']:r['mtops'] for r in T[1:]}!=chips or len(chips)!=4: bad.append('the table')
n=lambda s:int(s.replace(',','')); g4=n(chips['Motorola G4 400 Mhz']); over=[k for k,v in chips.items() if n(v)>n(law)]; pc=f'{(g4/n(law)-1)*100:.0f} percent'; print('over the limit:',', '.join(over),'; the G4 by',pc)
if g4!=max(map(n,chips.values())) or len(over)!=2 or pc+' over' not in (O/'README.md').read_text(encoding='utf-8'): bad.append('the G4')
print('licenses: 141 of 4,092 is',f'{141/4092:.1%}')
# what the page and its limits say beside the card, in the words of the papers
for i,words in (('S1','Approved November 18, 1997'),('S3','There are 50 tier 3 countries including China'),('S3','up to 7,000 MTOPS could be exported to civilian end-users without a license'),('S3','was raised from 7,000 to 12,300 MTOPS, effective immediately'),('S3','On July 27, 1999, the President proposed changes'),('S3','A level of 6,500 MTOPS was also established for the notification requirement, also effective January 2000'),('S3','must apply directly to Commerce for a license'),('S3','From November 1997 (the date of the act) through August 1999, the United States approved for export 4,092 high performance computers'),('S3','One hundred and forty-one of the computers going to certain sensitive countries, or 3.4 percent of the total, required a license'),('S3','estimates provided by the manufacturers and are subject to change'),('S3','8,983'),('S14','G4, 350, 400MHz'),('S14','Introduced: 9/15/1999')):
    if words not in flat[i]: bad.append('not in '+i+': '+words)
print('recount_chips: PASS' if not bad else 'recount_chips: FAIL '+'; '.join(bad)); sys.exit(1 if bad else 0)
