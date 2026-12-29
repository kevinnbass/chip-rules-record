"""Regenerate map, monthly series, article labels and ranking from the entry."""
from collections import Counter
from datetime import datetime
import csv, re, sys
from pathlib import Path
O = Path(__file__).resolve().parents[1]
T = O/'tables'
SAYS='times_it_says_artificial_intelligence'

def rows(name):
    with (T/(name+'.tsv')).open() as f:
        return list(csv.DictReader(f,delimiter='\t',quoting=csv.QUOTE_NONE))

# Positions in the schematic map. Odd rows are offset by half a cell.
grid=[
'AK .. .. .. .. .. .. .. .. .. .. ME',
'.. .. .. .. .. .. .. .. .. VT NH',
'WA ID MT ND MN WI .. MI .. NY MA RI',
'OR NV WY SD IA IL IN OH PA NJ CT',
'.. CA UT CO NE MO KY WV VA MD DE',
'.. AZ NM KS OK AR TN NC SC',
'HI .. .. .. TX LA MS AL GA',
'.. .. .. .. .. .. .. .. FL .. PR']
def outputs():
    st, fed = rows('states_249_laws'), rows('congress_10_laws')
    by_state=Counter(r['state'] for r in st)
    names={r['code']:r['state'] for r in rows('places')}
    cells=[(code,names[code],y,x,by_state[names[code]]) for y,row in enumerate(grid)
           for x,code in enumerate(row.split()) if code!='..']
    assert sorted(names)==sorted(r[0] for r in cells)
    yield 'map','code state row column laws',cells
    sm,fm=(Counter(r['became_law'][:7] for r in group) for group in (st,fed))
    years=sorted({k[:4] for k in sm|fm})
    months=[f'{year}-{month:02}' for year in years for month in range(1,13)]
    yield 'monthly','month states congress',[(m,sm[m],fm[m]) for m in months]
    ranked=[]
    for r in sorted(fed,key=lambda r:-int(r[SAYS])):
        name=r['name']
        name=name.replace('National Defense Authorization Act for Fiscal Year ', 'Defense Authorization · FY ')
        name=re.sub(r' Act(?: of |, )\d+$','',name).replace(' act of ',' · ')
        name=name.removesuffix(' Act').replace('Bipartisan American ','American ').replace(' and Extensions','').replace('Take Care of America\'s ','')
        ranked.append([r['bill'],name,r[SAYS],r['giant_act']])
    yield 'mentions','bill name mentions giant',ranked
    source={x['source_id']:x for x in rows('../sources')}
    edition=source['S33']['what'].split('edition of ')[1]
    through=datetime.strptime(edition,'%b. %d, %Y').date()
    chip=next(r['bill'] for r in rows('passed_by_congress_not_yet_law') if r['paper']==source['S21']['address'])
    limit=re.search(r'([\d,]+) characters or more',(O/'README.md').read_text())[1]
    yield 'scope','side count cutoff giant_threshold pending',[
        ('Congress',len(fed),max(r['became_law'] for r in fed),limit,chip),
        ('The states',len(st),through,limit,'')]

def files():
    for name,header,data in outputs():
        body='\t'.join(header.split())+'\n'+''.join('\t'.join(map(str,row))+'\n' for row in data)
        yield T/(name+'.tsv'),body
if __name__=='__main__':
    for path,body in files():
        if '--write' in sys.argv:
            path.write_text(body)
        elif body!=path.read_text():
            sys.exit('Mismatch in '+path.name)
    print('derived tables: PASS')
