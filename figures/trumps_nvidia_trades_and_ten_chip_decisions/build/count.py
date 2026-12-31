"""python3 -IB build/count.py --check : counts the numbers of the picture and the page again from the tables and draws the picture a second time."""
import collections,csv,datetime as D,math,sys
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
dec=[d(r['day']) for r in tab('chip_decisions.csv') if r['list']=='main']; wide=[d(r['day']) for r in tab('chip_decisions.csv') if r['list']!='left out']; every=[d(r['day']) for r in tab('chip_decisions.csv')]
wk=[]; x=D.date(2025,1,27)
while x<=D.date(2026,9,17):
    if x.weekday()<5: wk.append(x)
    x+=D.timedelta(1)
f=lambda L,s,a,b:sum(any(a<=(y-x).days<=b for y in s) for x in L)
ck('trades, purchases, days',(len(tr),sum(r['what'].startswith('purchase') for r in tr),len(days)),(106,79,95))
ck('decisions, weekdays',(len(dec),len(wk),sum(x in set(wk) for x in dec)),(21,429,20))
N={'7':(f(dec,days,-7,7),f(wk,days,-7,7)),'3':(f(dec,days,-3,3),f(wk,days,-3,3)),'0':(f(dec,days,0,0),f(wk,days,0,0)),'before':(f(dec,days,-7,-1),f(wk,days,-7,-1)),'after':(f(dec,days,1,7),f(wk,days,1,7)),'big':(f(dec,big,-7,7),f(wk,big,-7,7))}
ck('with a trade: within 7 days, 3 days, the same day, the week before, the week after, over $500,000 within 7 days',N,{'7':(19,394),'3':(16,284),'0':(4,94),'before':(15,293),'after':(17,291),'big':(10,222)})
ck('the wider list within 7 days',(f(wide,days,-7,7),len(wide)),(28,33))
after=lambda n,k,p:sum(math.comb(n,i)*p**i*(1-p)**(n-i) for i in range(k,n+1)); ck('17 of 21 or more in the week after, by chance, percent',round(100*after(21,17,291/429)),15)
v=lambda a,b:[D.date(*b) if x==D.date(*a) else x for x in dec]; ck('H200 rule by the day in force, within 7 days',f(v((2026,1,13),(2026,1,15)),days,-7,7),18); m=v((2025,5,13),(2025,5,7)); ck('diffusion rule by May 7: the same counts',(f(m,days,-7,7),f(m,days,-3,3),f(m,days,0,0),f(m,days,-7,-1),f(m,days,1,7),f(m,big,-7,7)),(19,16,4,15,17,10))
ck('all steps within 7 days',(f(every,days,-7,7),len(every)),(43,50))
P=lambda k,n:f'{round(100*k/n)}% ({k} of {n})'; WORDS=['106 Nvidia trades','394 of 429','92%','three days','19 of 21 chip decisions','Nineteen of the 21','16 of 21 decisions','four of 21','15 of 21','17 of 21','ten of 21','18 of 21','28 of 33','43 of 50','about 15% of the time']+[P(N[k][0],21)+' against '+P(N[k][1],429) for k in('7','3','before','big')]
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
