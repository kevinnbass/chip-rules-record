"""python3 -IB build/card_v2/from_census.py : reads the column "Data center" out of the Census Bureau's own file (papers/census_privsatime.xlsx) and holds it against series.tsv. Standard library only."""
import re, zipfile, xml.etree.ElementTree as ET
from pathlib import Path
H=Path(__file__).resolve().parent; z=zipfile.ZipFile(H/'papers/census_privsatime.xlsx'); N={'m':'http://schemas.openxmlformats.org/spreadsheetml/2006/main'}
S=[''.join(t.text or '' for t in s.iter('{%s}t'%N['m'])) for s in ET.fromstring(z.read('xl/sharedStrings.xml'))]
def cell(c):
    v=c.find('m:v',N); return None if v is None else S[int(v.text)] if c.get('t')=='s' else v.text
rows=[{re.match('[A-Z]+',c.get('r'))[0]:cell(c) for c in r} for r in ET.fromstring(z.read('xl/worksheets/sheet1.xml')).iter('{%s}row'%N['m'])]
head=next(r for r in rows if r.get('A')=='Date'); col=next(k for k,v in head.items() if v and ' '.join(v.split())=='Data center')
got=[(r['A'][:6],int(float(r[col]))) for r in rows if r.get('A') and re.match(r'[A-Z][a-z]{2}-\d\d',r['A']) and r.get(col)][::-1]
want=[(a,int(b)) for a,b in (l.split('\t') for l in (H/'series.tsv').read_text().strip().split('\n')[1:])]
assert got==want,(len(got),len(want),[x for x in zip(got,want) if x[0]!=x[1]][:3]); print('series: PASS,',len(got),'months')
