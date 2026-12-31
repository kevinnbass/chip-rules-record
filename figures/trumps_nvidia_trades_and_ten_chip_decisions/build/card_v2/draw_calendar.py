"""draw_calendar.py OUT.png [--control]: one square = one weekday, Jan. 27, 2025 to Sept. 17, 2026. From the folder of this page: python3 -IB build/card_v2/draw_calendar.py /tmp/calendar.png
Shade is counted from the 106 Nvidia trades in tables/trades_decisions_weekdays.csv, never typed in. --control drops the trades of 2025 and must fail."""
import sys,csv,datetime as D
from pathlib import Path
P=Path(__file__).resolve().parents[2]; T,OUT=P/'tables/trades_decisions_weekdays.csv',sys.argv[1]; sys.path.insert(0,str(P/'build')); import draw27 as d
R=list(csv.DictReader(open(T,encoding='utf-8'))); I=D.date.fromisoformat
days={I(r['day']) for r in R if r['row_kind']=='Nvidia trade'}
if '--control' in sys.argv: days={x for x in days if x.year!=2025}
W=[]; x=I('2025-01-27')
while x<=I('2026-09-17'):
    if x.weekday()<5: W.append(x)
    x+=D.timedelta(1)
kind={w:'on' if w in days else 'near' if any(abs((w-t).days)<=7 for t in days) else 'none' for w in W}
n={k:sum(v==k for v in kind.values()) for k in('on','near','none')}; hit=n['on']+n['near']; print(n,hit,len(W))
if (hit,len(W),round(100*hit/len(W)))!=(394,429,92): sys.exit('FAIL: the count is not the 394 of 429 (92%) of the text')
C={'on':'#2f4a5a','near':'#a7b9c4','none':d.PAPER}
g=d.Fig('Almost any weekday falls within a week of an Nvidia trade by Trump’s accounts',sub='One square is one weekday, Jan. 27, 2025 to Sept. 17, 2026. 394 of 429 are filled: 92%.',kicker='The calendar',source='Trump’s reports at the U.S. Office of Government Ethics, trades through Sept. 24, 2026. “Within a week” is seven days, before or after.',height=1360)
x=g.M; y=g.y+2
for k,w in(('on','Nvidia trade that day'),('near','Trade within a week'),('none','No trade within a week')):
    t=f'{w}: {n[k]}'; g.a.add_patch(d.Rectangle((x+1,y-19),22,22,facecolor=C[k],edgecolor=d.ACC if k=='none' else C[k],lw=1.6)); g.t(x+33,y,t,d.MED,23,d.INK); x+=33+g.width(t,d.MED,23)+36
M=sorted({(w.year,w.month) for w in W}); y+=30; L=132; st=(g.bottom+4-y)/len(M); cw=(1200-2*g.M-L)/23
N='Jan. Feb. March April May June July Aug. Sept. Oct. Nov. Dec.'.split()
for i,(a,m) in enumerate(M):
    yy=y+st*i; g.t(g.M,yy+st/2+7,f'{N[m-1]} {a}' if i==0 or m==1 else N[m-1],d.SEM if i==0 or m==1 else d.REG,21,d.INK)
    for j,w in enumerate([w for w in W if (w.year,w.month)==(a,m)]):
        k=kind[w]; q=1.2 if k=='none' else 0; g.a.add_patch(d.Rectangle((g.M+L+cw*j+2+q,yy+2.5+q),cw-4-2*q,st-5-2*q,facecolor=C[k],edgecolor=d.ACC if k=='none' else 'none',lw=1.6 if k=='none' else 0))
for o in [o for o in g.T if o.get_text()=='Frontier Ledger']: g.T.remove(o); o.remove()
sys.exit(0 if g.save(OUT) else 1)
