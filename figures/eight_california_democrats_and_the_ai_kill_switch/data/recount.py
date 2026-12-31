"""Reads the names and the days under the two bills again and counts the words in three papers.
python3 -I data/recount.py FOLDER   (the folder has the files named in sources.tsv; needs pdftotext)"""
import csv,re,subprocess,sys
from pathlib import Path
O=Path(__file__).resolve().parent.parent; rd=lambda n:list(csv.DictReader(open(O/n,encoding='utf-8'),delimiter='\t')); bad=[]; P=Path(sys.argv[1]); S=[r['file'] for r in rd('sources.tsv')]
M='January February March April May June July August September October November December'.split()
def names(f):
    t=(P/f).read_text(encoding='utf-8'); c=t[t.find('<cosponsors>'):t.find('</cosponsors>')]; R={}
    for m in re.findall(r'<item>(.*?)</item>',c,re.S):
        y,mo,d=re.search(r'<sponsorshipDate>([^<]+)',m)[1].split('-'); R[re.search(r'<lastName>([^<]+)',m)[1].lower()]=f'{M[int(mo)-1]} {int(d)}, {y}'
    return R
B={'the AI Kill Switch Act':names(S[1]),'the FRONTIER Act':names(S[2])}; E=rd('tables/the_eight.tsv')
for r in E:
    n=r['name'].split()[-1].lower()
    if r['backed_in_2026'] in B:
        d=B[r['backed_in_2026']].get(n); print(r['name'],'|',r['backed_in_2026'],'|',d)
        if d!=r['since']: bad.append(r['name'])
    elif any(n in x for x in B.values()): bad.append(r['name']+' is on a bill')
k=(len(E),sum(r['still_in_congress']=='yes' for r in E),sum(r['since']!='-' for r in E)); print('signed, still there, back something:',*k)
if k!=(8,6,5): bad.append('the count')
SF={r['source_id']:r['file'] for r in rd('sources.tsv')}
for r in rd('tables/the_prints.tsv'):
    t=re.sub(r'\s+',' ',re.sub(r'<[^>]+>',' ',(P/SF[r['source_id']]).read_text(encoding='utf-8'))); a='yes' if 'capability to promptly enact a full shutdown. ' in t else 'no'; b=re.search(r'means the cessation of operation of (?:any|all) of the following: \(1\) The training of a covered model\. \(2\) ([^.]+\.)',t)[1]; c='yes' if 'could cause disruptions to critical infrastructure' in t else 'no'; print(r['print'],'|',a,'|',b,'|',c)
    if (a,b,c)!=(r['has_the_sentence_on_the_switch'],r['what_has_to_stop'],r['has_the_sentence_on_critical_infrastructure']): bad.append('the print of '+r['print'])
T={'the report to Newsom':S[4],'the veto letter':S[3],'the "AI Bill of Rights"':S[10]}; X={k:re.sub(r'\s+',' ',subprocess.run(['pdftotext','-raw',str(P/f),'-'],capture_output=True).stdout.decode('utf-8','replace')) for k,f in T.items()}
for r in rd('tables/the_words.tsv'):
    n=len(re.findall(r['word'],X[r['paper']],re.I)); print(r['paper'],'|',r['word'],n)
    if str(n)!=r['times'] or len(X[r['paper']])<3000: bad.append(r['word'])
print('recount: PASS' if not bad else 'recount: FAIL '+'; '.join(bad))
