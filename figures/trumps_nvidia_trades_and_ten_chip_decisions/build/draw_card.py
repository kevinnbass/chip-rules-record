import sys; from pathlib import Path
B=Path(__file__).resolve().parent; sys.path.insert(0,str(B)); import draw27 as d
import csv,datetime as D
T=list(csv.DictReader(open(B.parent/'tables/trades_decisions_weekdays.csv',newline=''))); I=D.date.fromisoformat
tr=[r for r in T if r['row_kind']=='Nvidia trade']; days={I(r['day']) for r in tr}; big={I(r['day']) for r in tr if int(r['amount_as_filed'].split('-')[0].strip(' $').replace(',',''))>=500001}
dec=[I(r['day']) for r in T if r['row_kind']=='decision' and r['list']=='main']; wk=[I(r['day']) for r in T if r['row_kind']=='weekday of the base']
f=lambda L,s,a,b:sum(any(a<=(y-x).days<=b for y in s) for x in L); rows=[]
for l,s,a,b in (('Any trade within 7 days',days,-7,7),('Any trade within 3 days',days,-3,3),('Any trade in the week before',days,-7,-1),('Trade over $500,000 within 7 days',big,-7,7)):
    m,w=f(dec,s,a,b),f(wk,s,a,b); p,q=round(100*m/len(dec)),round(100*w/len(wk)); rows.append((l,[p,q],[f'{p}% ({m} of {len(dec)})',f'{q}% ({w} of {len(wk)})']))
g=d.Fig('Trump’s accounts traded Nvidia about as often around any weekday as around chip decisions',sub='Share of days with an Nvidia trade nearby, before or after. Decisions: 21 steps of the Trump administration on AI chips.',kicker='Trades and decisions',source='Trump’s reports at the U.S. Office of Government Ethics, trades through Sept. 24, 2026; federal notices, company statements',height=1000)
# four pairs over the whole height: the words above the bars, thick bars, large numbers
y=g.y+6; x=g.M
for c,w in ((d.ACC,'21 chip decisions'),(d.SLATE,'Every weekday, Jan. 27, 2025 to Sept. 17, 2026')): g.a.add_patch(d.Rectangle((x,y-20),24,24,facecolor=c,lw=0)); g.t(x+34,y,w,d.REG,25,d.BODY); x+=34+g.width(w,d.REG,25)+44
y+=30; st=(g.bottom+8-y)/len(rows); bh=43; full=1200-2*g.M-max(g.width(t,d.SEM,30) for r in rows for t in r[2])-14; top=max(v for r in rows for v in r[1])
for i,(l,V,S) in enumerate(rows):
    z=y+st*i+30; g.t(g.M,z,l,d.MED,29,d.INK)
    for j,(v,t) in enumerate(zip(V,S)): yy=z+11+j*(bh+3); w=full*v/top; g.a.add_patch(d.Rectangle((g.M,yy),w,bh,color=(d.ACC,d.SLATE)[j],lw=0)); g.t(g.M+w+13,yy+bh/2+10,t,d.SEM,30,d.INK)
sys.exit(0 if g.save(sys.argv[1] if len(sys.argv)>1 else str(B.parent/'CARD.png')) else 1)
