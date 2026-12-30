import sys; from pathlib import Path
B=Path(__file__).resolve().parent; sys.path.insert(0,str(B)); import draw27 as d
import csv,datetime as D
T=list(csv.DictReader(open(B.parent/'tables/trades_decisions_weekdays.csv',newline=''))); I=D.date.fromisoformat
tr=[r for r in T if r['row_kind']=='Nvidia trade']; days={I(r['day']) for r in tr}; big={I(r['day']) for r in tr if int(r['amount_as_filed'].split('-')[0].strip(' $').replace(',',''))>=500001}
dec=[I(r['day']) for r in T if r['row_kind']=='decision' and r['list']=='main']; wk=[I(r['day']) for r in T if r['row_kind']=='weekday of the base']
f=lambda L,s,a,b:sum(any(a<=(y-x).days<=b for y in s) for x in L); rows=[]
for l,s,a,b in (('Any trade within 7 days',days,-7,7),('Any trade within 3 days',days,-3,3),('Any trade in the week before',days,-7,-1),('Trade over $500,000 within 7 days',big,-7,7)):
    m,w=f(dec,s,a,b),f(wk,s,a,b); p,q=round(100*m/len(dec)),round(100*w/len(wk)); rows.append((l,[p,q],[f'{p}% ({m} of {len(dec)})',f'{q}% ({w} of {len(wk)})']))
g=d.Fig('Trump’s accounts traded Nvidia about as often around any weekday as around chip decisions',sub='Share of days with an Nvidia trade nearby, before or after. Decisions: ten steps of the Trump administration on AI chips.',kicker='Trades and decisions',source='Trump’s reports at the U.S. Office of Government Ethics, trades through Sept. 24, 2026; federal notices, Nvidia',height=1000)
g.groups(rows,['Ten chip decisions','Every weekday, Jan. 27, 2025 to Sept. 17, 2026']); sys.exit(0 if g.save(sys.argv[1] if len(sys.argv)>1 else str(B.parent/'CARD.png')) else 1)
