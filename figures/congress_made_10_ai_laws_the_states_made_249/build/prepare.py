"""Optional source audit. Supply a directory of source bodies named by source_id and
the Frontier Ledger database (or its fl_ mirror). Only needed to refresh evidence."""
import csv, hashlib, html, re, sqlite3, subprocess, sys
import xml.etree.ElementTree as ET
from datetime import datetime
from pathlib import Path

O = Path(__file__).resolve().parents[1]
P = Path(sys.argv[1])
db = sqlite3.connect(Path(sys.argv[2]).resolve().as_uri()+'?mode=ro&immutable=1',uri=True)
def read(path):
    with (O/path).open() as f:
        return list(csv.DictReader(f,delimiter='\t',quoting=csv.QUOTE_NONE))
def save(name,cols,rows):
    with (O/'tables'/name).open('w') as f:
        w=csv.writer(f,delimiter='\t',lineterminator='\n',quoting=csv.QUOTE_NONE)
        w.writerow(cols.split())
        w.writerows(rows)
src={r['source_id']:r for r in read('sources.tsv')}
fed=read('tables/congress_10_laws.tsv')
st=read('tables/states_249_laws.tsv')
def paper(i):
    return P/('S'+str(i))
def norm(t):
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>',' ',t)))
audit=[]
for i in [*range(1,27),29,30,31]:
    sha=hashlib.sha256(paper(i).read_bytes()).hexdigest()
    match=sha==src[f'S{i}']['sha256_of_the_saved_file']
    assert match or i in (23,29,30)
    audit.append([f'S{i}',sha,'yes' if match else 'no'])
save('reopened.tsv','source_id sha256 same_bytes_as_sources_tsv',audit)
for i,r in enumerate(fed):
    t=norm(paper(i*2+1).read_text())
    b=ET.parse(paper(i*2+2)).find('bill')
    assert r['bill'].split()[-1]==b.findtext('number')
    assert r['paper']==src[f'S{i*2+1}']['address']
    assert len(t)==int(r['characters'])
    assert len(re.findall(r'artificial intelligence',t,re.I))==int(r['times_it_says_artificial_intelligence'])
    if i==len(fed)-1:
        s=norm(paper(23).read_text())
        assert datetime.fromisoformat(r['became_law']).strftime('%B %d, %Y')+', the President signed into law' in s and r['bill'] in s
    else:
        assert b.findtext('latestAction/actionDate')==r['became_law']
        assert b.findtext('latestAction/text').startswith(('Became Public Law','Signed by President'))
assert ET.parse(paper(22)).findtext('bill/latestAction/text')=='Presented to President.'
tab='fl_state_ai_measures' if db.execute("select 1 from sqlite_master where name='fl_state_ai_measures'").fetchone() else 'state_ai_measures'
places=dict(db.execute(f"""select distinct upper(substr(measure_key,1,2)),state from {tab}
    where state=place and kind='Bill' and state not in ('District of Columbia','Guam')"""))
assert len(places)==51
dates=set(db.execute(f"select state, number, status_date from {tab} where status='Became law'"))
assert all((r['state'],r['bill'],r['became_law']) in dates for r in st)
save('places.tsv','code state',sorted(places.items()))
day=next(i.findtext('actionDate') for i in ET.parse(paper(4)).findall('bill/actions/item')
    if i.findtext('text','').startswith('On passage Passed'))
hr=norm(paper(25).read_text())
part=re.search(r'\(c\) Moratorium\.-- \(1\) In general\.--Except as provided .*?entered into interstate commerce\.',hr)[0]
v=ET.parse(paper(24))
vote_day=datetime.strptime(v.findtext('vote_date').split(',  ')[0],'%B %d, %Y').date().isoformat()
save('votes.tsv','sources day years yeas nays passage',[
    ['S4 S25',day,re.search(r'(\d+)-year',part)[1],'','',part],
    ['S24',vote_day,'',v.findtext('count/yeas'),v.findtext('count/nays'),v.findtext('vote_document_text')]])
proof=[]
for i in (26,29,30,31):
    r=next(r for r in st if r['text']==src[f'S{i}']['address'])
    highlight=cap=event=''
    if i==26:
        # S26 is the registered plain text. The law list cites a separate file.
        timeline=tab.removesuffix('state_ai_measures')+'posted_timeline'
        bill=re.sub(r'(?<=\D)(?=\d)',' ',r['bill'])
        event,=db.execute(f"select events from {timeline} where month=? and events like ?",
                          (r['became_law'][:7],'%The governor signs '+bill+' (%')).fetchone()
        assert event.startswith(r['became_law']+' BILL: The governor signs '+bill+' (')
        t=norm(paper(i).read_text())
        assert t.strip().startswith(bill+' ')
        assert len(re.findall('artificial intelligence',t,re.I))==int(r['times_it_says_artificial_intelligence'])
        a=re.search(r'22757\.12\. \(a\) (A large frontier developer shall .*? a frontier AI framework) that applies',t)[1]
        highlight=re.search(r'shall (write, .*? publish) on its internet website',a)[1]
        b=re.search(r'22757\.15\. \(a\) (A large frontier developer .*? per violation\.)',t)[1]
        cap=re.search(r'does not exceed .*?\(\$([\d,]+)\) per violation',b)[1]
        sentences=tab.removesuffix('state_ai_measures')+'ai_law_sentences'
        key,=db.execute(f"select measure_key from {tab} where state=? and number=? and status_date=?",
                        (r['state'],r['bill'],r['became_law'])).fetchone()
        clauses=dict(db.execute(f"select sentence_key,sentence from {sentences} where bill_key=?",(key,)))
        assert a in clauses[key+'|34'] and b in clauses[key+'|82']
        effective=crop=''
    elif i==29:
        t=norm(paper(i).read_text())
        assert 'At the beginning of the interaction' in t
        a=re.search(r'An operator must provide .*? is (.*?)\.',t)[1]
        b=re.search(r'At least every .*?continued interaction\.',t)[0]
        assert 'Sec. 3.' in t and 'Sec. 9.' in t
        effective=datetime.strptime(re.search(r'This act takes effect (.*?)\.',t)[1],'%B %d, %Y').date().isoformat()
        crop=''
    else:
        text=subprocess.check_output(['pdftotext','-f','1','-l','1','-layout',paper(i),'-']).decode()
        t=' '.join(text.split()).replace('arti- ficial','artificial')
        if i==30:
            a=re.search('A nonhuman entity.*?following titles:',t)[0]
            b=re.search(r'\(5\) Registered nurse.*?RN;',t)[0]
            rect=(94,403,315,416)
        else:
            a=re.search('A person is guilty of an offense if.*?the person:',t)[0]
            b=re.search(r'e\. Uses a robot.*?purpose\.',t)[0]
            rect=(95,457,473,473)
        effective=''
        x,y,u,w=rect
        out='crop_'+str(i)
        crop=out+'.png'
        subprocess.run(['pdftoppm','-singlefile','-png','-gray','-r','576','-x',str(x*8),'-y',str(y*8),
            '-W',str((u-x)*8),'-H',str((w-y)*8),paper(i),O/'build'/out],check=True)
    proof.append([f'S{i}',r['state'],r['bill'],r['became_law'],effective,a,b,crop,highlight,cap,event])
save('passages.tsv','source_id state bill became_law effective first second crop highlight max_civil_penalty_usd S33_signing_event',proof)
print('Checked federal texts, dates, state dates, votes and extracts.')
