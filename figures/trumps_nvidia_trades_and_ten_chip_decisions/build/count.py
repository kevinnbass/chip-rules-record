"""python3 -IB build/count.py --check : counts the numbers of the picture and the page again from the tables and draws the picture a second time."""
import collections,csv,datetime as D,sys
from pathlib import Path
E=Path(__file__).resolve().parent.parent
def tab(n): return list(csv.DictReader(open(E/'tables'/n,newline='')))
def stop(w): print('count: FAIL: '+w); sys.exit(1)
def ck(w,a,b):
    print(w+':',a)
    if a!=b: stop(f'{w}: {a}, the page says {b}')
T=tab('trades_decisions_weekdays.csv'); d=D.date.fromisoformat
tr=[r for r in T if r['row_kind']=='Nvidia trade']; days={d(r['day']) for r in tr}; low=lambda r:int(r['amount_as_filed'].split('-')[0].strip(' $').replace(',',''))
big={d(r['day']) for r in tr if low(r)>=500001}
dec=[d(r['day']) for r in tab('chip_decisions.csv') if r['list']=='main']; wide=[d(r['day']) for r in tab('chip_decisions.csv')]
wk=[]; x=D.date(2025,1,27)
while x<=D.date(2026,9,17):
    if x.weekday()<5: wk.append(x)
    x+=D.timedelta(1)
f=lambda L,s,a,b:sum(any(a<=(y-x).days<=b for y in s) for x in L)
ck('trades, purchases, days',(len(tr),sum(r['what'].startswith('purchase') for r in tr),len(days)),(106,79,95))
ck('decisions, weekdays',(len(dec),len(wk),sum(x in set(wk) for x in dec)),(10,429,10))
N={'7':(f(dec,days,-7,7),f(wk,days,-7,7)),'3':(f(dec,days,-3,3),f(wk,days,-3,3)),'0':(f(dec,days,0,0),f(wk,days,0,0)),'before':(f(dec,days,-7,-1),f(wk,days,-7,-1)),'big':(f(dec,big,-7,7),f(wk,big,-7,7))}
ck('with a trade: within 7 days, 3 days, the same day, the week before, over $500,000 within 7 days',N,{'7':(9,394),'3':(7,284),'0':(0,94),'before':(6,293),'big':(6,222)})
ck('the wider list within 7 days',(f(wide,days,-7,7),len(wide)),(13,17))
WORDS=['106 Nvidia trades','394 of 429','92%','Three days'.lower() and 'three days']
def same():
    import subprocess,sys,tempfile
    from PIL import Image,ImageChops
    with tempfile.TemporaryDirectory() as t:
        z=subprocess.run([sys.executable,'-IB',str(E/'build/draw_card.py'),t+'/x.png'],capture_output=True,text=True)
        if z.returncode: stop('the picture was not drawn: '+z.stderr[-300:])
        a=Image.open(E/'CARD.png').convert('RGB'); b=Image.open(t+'/x.png').convert('RGB')
        if a.size!=b.size: stop('the size of the picture')
        d=ImageChops.difference(a,b).convert('L').histogram()
        if sum(d[40:])>a.size[0]*a.size[1]*.002: stop('the picture drawn again is another one')
page=(E/'README.md').read_text()+(E/'ALT.txt').read_text()
for w in WORDS:
    if w not in page: stop('not on the page: '+w)
if '--check' in sys.argv: same()
print('count: PASS')
