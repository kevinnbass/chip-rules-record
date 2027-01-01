"""python3 -IB build/card_v2/draw_card_v3.py NEW_FOLDER : draws the newer card, CARD__v3.png of this page, as CARD.png there: the Census series to scale, and two passages cut from the printed bill. Every number and word is asserted against papers/ beside this file. The series comes out of the Census file by from_census.py. Needs pdftoppm and pdftotext (poppler) and Pillow."""
import subprocess, re, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageChops
H=Path(__file__).resolve().parent; P=H/'papers'; B=Path(sys.argv[1]).resolve(); B.mkdir(exist_ok=True); PDF=str(P/'s4214.pdf')
LOOK=H.parent/'fonts'
S=[(a,int(b)) for a,b in (l.split('\t') for l in (H/'series.tsv').read_text().strip().split('\n')[1:])]
assert S[0]==('Jan-14',1637) and S[-1]==('Oct-26',105186) and len(S)==154 and max(v for _,v in S)==105186
M='Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec'.split()
assert all(d==f'{M[i%12]}-{14+i//12}' for i,(d,_) in enumerate(S))
def crop(name,page,first,last,marks,indent=0):
    """whole printed lines first..last of a page, line numbers cut off, key words yellow"""
    D=600; f=str(B/f'p{page}'); subprocess.run(['pdftoppm','-r',str(D),'-f',str(page),'-l',str(page),'-png','-singlefile',PDF,f],check=True)
    x=subprocess.run(['pdftotext','-bbox-layout','-f',str(page),'-l',str(page),PDF,'-'],capture_output=True,text=True,check=True).stdout
    W=[(float(a),float(b),float(c),float(d),w) for a,b,c,d,w in re.findall(r'<word xMin="([\d.]+)" yMin="([\d.]+)" xMax="([\d.]+)" yMax="([\d.]+)">(.*?)</word>',x)]
    im=Image.open(f+'.png').convert('RGB'); k=D/72
    dig=[w for w in W if w[4].isdigit() and 1<=int(w[4])<=25]; from collections import Counter
    edge=Counter(round(w[2]) for w in dig).most_common(1)[0][0]; num={int(w[4]):w for w in dig if abs(w[2]-edge)<=1.5}; assert set(range(first,last+1))<=set(num)
    rows=[]
    for n in range(first,last+1):
        y=(num[n][1]+num[n][3])/2; L=sorted(w for w in W if w[1]<y<w[3] and w[0]>num[n][2]+1); rows.append(L)
    text=[' '.join(w[4] for w in L) for L in rows]; print(name,text)
    x0=min(w[0] for L in rows for w in L); x1=max(w[2] for L in rows for w in L)
    y0=min(w[1] for w in rows[0]); y1=max(w[3] for w in rows[-1]); hl=Image.new('RGB',im.size,'white'); d=ImageDraw.Draw(hl)
    for i,a,b in marks:
        t=[w[4] for w in rows[i]]; A=a.split(); s=next(q for q in range(len(t)) if t[q:q+len(A)]==A); E_=b.split(); e=next(q for q in range(s,len(t)) if t[q:q+len(E_)]==E_)+len(E_)-1
        d.rectangle([rows[i][s][0]*k-6,rows[i][s][1]*k+4,rows[i][e][2]*k+6,rows[i][e][3]*k-2],fill='#ffe27a')
    im=ImageChops.multiply(im,hl).crop((int(x0*k)-14,int(y0*k)-6,int(x1*k)+14,int(y1*k)+6)); o=B/f'crop_{name}.png'; im.save(o); print(name,im.size); return o
a=crop('stop',8,4,9,[(1,'the','new'),(2,'or','com-'),(3,'mence','until\u2014'),(4,'1 or','enacted')])
b=crop('chips_1',12,23,25,[(2,'shall','export,')]); c=crop('chips_2',13,1,5,[(2,'any','in'),(3,'effect','to'),(4,'the','3(b)(1);')])
from PIL import ImageFont
def F(fam,size,wt):
    f=ImageFont.truetype(str(LOOK/(fam+'.woff2')),size); ax=f.get_variation_axes()
    f.set_variation_by_axes([wt if b'eight' in (a['name'] if isinstance(a['name'],bytes) else a['name'].encode()) else min(max(size/3,a['minimum']),a['maximum']) for a in ax]); return f
INK,SUB,GR,LN='#141413','#4a4843','#5d594f','#a39b8c'
X,W=135,2730; C=Image.new('RGB',(3000,4200),'#faf9f5'); d=ImageDraw.Draw(C); boxes=[]
def T_(x,y,s,f,col,anchor='la'):
    d.text((x,y),s,font=f,fill=col,anchor=anchor); q=d.textbbox((x,y),s,font=f,anchor=anchor); assert q[0]>=100 and q[2]<=2900,(s,q); boxes.append((s,q)); return q
def wrap(s,f):
    L=['']
    for w in s.split():
        if d.textlength((L[-1]+' '+w).strip(),font=f)<=W: L[-1]=(L[-1]+' '+w).strip()
        else: L.append(w)
    return L
y=115
for l in ("Bernie Sanders' 2026 bill would stop new AI data centers",'here and chips for them in countries without laws like his'): T_(X,y,l,F('inter',101,700),INK); y+=124
y+=18; T_(X,y,'Private data center construction in America, yearly pace, each month since 2014',F('inter',62,400),SUB); y+=125
H=735; top=105186*1.0; base=y+H; n=len(S); bw=W/n; px=[]
for i,(m,v) in enumerate(S):
    hh=v/top*H; px.append(hh); d.rectangle([round(X+i*bw),round(base-hh),round(X+(i+1)*bw)-4,base],fill='#c96442' if i==n-1 else '#3b4a5e')
    if m[:3]=='Jan' and int(m[4:])%2==0: T_(X+i*bw,base+22,str(2000+int(m[4:])),F('inter',54,500),SUB)
assert all(abs(h_/H-v/top)<1e-9 for h_,(_,v) in zip(px,S))
d.line([X,base+2,X+W,base+2],fill='#77736a',width=5)
xr=X+(n-1)*bw-34
T_(xr-50,y-24,'$105 billion a year',F('newsreader',130,700),'#9a3e20','ra'); T_(xr-110,y+122,'October 2026',F('inter',58,600),INK,'ra')
i=next(q for q,(m,_) in enumerate(S) if m=='Mar-26'); assert S[i][1]==58121
my=base-px[i]-16; mx=X+i*bw
d.line([mx-330,my,mx+bw-4,my],fill='#77736a',width=5)
T_(mx-352,my-68,'March 2026: Bernie Sanders',F('inter',58,600),INK,'ra'); T_(mx-352,my+2,'introduces his bill',F('inter',58,600),INK,'ra')
T_(X,base-190,'$1.6 billion a year',F('inter',58,600),INK); T_(X,base-124,'in January 2014',F('inter',58,400),SUB)
y=base+140; LW=800; BX=X+LW+50; BW=X+W-BX; wide=max(Image.open(q).width for q in (a,b,c)); sc=(BW-56)/wide; GAP=round(100*sc)
def box(paths,y,head):
    """heading on the left, the printed lines on the right, every crop at one scale"""
    I=[Image.open(q) for q in paths]; I=[q.resize((round(q.width*sc),round(q.height*sc)),Image.LANCZOS) for q in I]; h_=sum(q.height for q in I)+GAP*(len(I)-1)+56
    d.rectangle([BX,y,X+W,y+h_],fill='white',outline=LN,width=4); yy=y+28
    for q in I: C.paste(q,(BX+28,yy)); yy+=q.height+GAP
    hy=y+8
    for l in head: assert T_(X,hy,l,h2,INK)[2]<=BX-20,l; hy+=84
    return y+h_
h2=F('inter',68,700)
y=box([a],y,['Page 8: no new','AI data centers until','Congress passes','a list of laws'])+48
y=box([b,c],y,['Pages 12 and 13:','no chips for AI data','centers in any country','without laws like that'])+48
f=F('inter',50,400)
for l in wrap("The chart counts all private data centers, the bill would stop the ones for AI. The money is for construction, servers are not in it. U.S. Census Bureau, seasonally adjusted, December 1, 2026, October preliminary. S. 4214 by Senator Sanders, March 25, 2026. In December 2026 it was in committee. The list of laws runs from page 8 to page 10.",f): T_(X,y,l,f,GR); y+=68
for s_,q in boxes:
    if q[1]<base and q[3]>base-H:
        for i_,h_ in enumerate(px):
            a0=X+i_*bw; assert not (q[0]<a0+bw and q[2]>a0 and q[3]>base-h_),('label on a bar',s_,S[i_])
C=C.crop((0,0,3000,y+80)); C.save(B/'CARD.png')
for q in range(len(boxes)):
    for r in range(q):
        A,B_=boxes[q][1],boxes[r][1]; assert A[2]<=B_[0] or B_[2]<=A[0] or A[3]<=B_[1] or B_[3]<=A[1],('overlap',boxes[q],boxes[r])
print(C.size,round(C.height/3000,3)); C.resize((390,round(390*C.height/3000)),Image.LANCZOS).save(B/'preview390.png')
