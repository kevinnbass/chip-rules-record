"""Draw the review card from TSVs and the two marked legislative excerpts."""
from pathlib import Path
from functools import lru_cache
from datetime import date
from PIL import Image, ImageDraw, ImageFont
import sys,re
O=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(O/'build'))
from derive import rows

W,H=3000,3750
L,R=90,W-90
PAPER,INK,SEC,MUT,LINE='#faf9f5','#141413','#4a4843','#706d65','#d8d4ca'
GREEN,RUST,GOLD='#2f6b4a','#9a3e20','#ffe48a'
TINTS=['#ebe9e1','#e0eee2','#d2e5d7','#c5decb','#b6d6be','#a7cdb3','#9cc5a9','#91bea0','#86b697','#79ad8b']
FONTS=['inter.woff2','newsreader.woff2']
HEAD=tuple(r['side']+' made {}'+end for r,end in zip(rows('scope'),(' AI laws.','.')))
def numbers():
    return tuple(int(x['count']) for x in rows('scope'))
def words(n):
    return 'zero one two three four five six seven eight nine ten'.split()[n]

def panel_three(fed,side):
    giants=sum(r['giant']=='yes' for r in fed)
    total=sum(int(r['mentions']) for r in fed)
    defense=next(r for r in fed if r['name'].startswith('Defense Authorization'))
    return (f"{words(giants).capitalize()} of {side}'s {words(len(fed))} are giant bills",
            f'{defense["mentions"]} of {total} mentions are in the defense act')

def penalty(r):
    cap=int(r['max_civil_penalty_usd'].replace(',',''))
    return f'up to ${cap/1_000_000:g} million per violation'

def day(t,year=True):
    d=date.fromisoformat(t)
    return d.strftime('%b. %-d'+(', %Y' if year else '')).replace('May.','May').replace('Jul.','July').replace('Jun.','June')
def month(t):
    return date.fromisoformat(t+'-01').strftime('%b')
@lru_cache(None)
def font(s,w,serif=False):
    f=ImageFont.truetype(str(O/'build'/'fonts'/FONTS[int(serif)]),s)
    f.set_variation_by_axes([w,72] if serif else [32,w])
    return f

def draw():
    img=Image.new('RGB',(W,H),PAPER)
    d=ImageDraw.Draw(img)
    inkboxes=[]
    def label(x,y,t,s=52,w=600,color=INK,a='l',serif=False,width=None,mark=None):
        t=str(t)
        if width:
            while d.textlength(t,font=font(s,w,serif))>width:
                s-=1
        f=font(s,w,serif)
        assert s>=40,(t,s)
        x=round(x-{'l':0,'m':.5,'r':1}[a]*d.textlength(t,font=f))
        x0,y0,x1,y1=d.textbbox((x,y),t,anchor='ls',font=f)
        assert x0>=0 and x1<W and y0>=0 and y1<H,(t,x0,y0,x1,y1)
        for X,Y,U,V,T in inkboxes:
            if min(x1,U)>max(x0,X) and min(y1,V)>max(y0,Y):
                raise ValueError(f'Overlap: {T} / {t}')
        inkboxes.append((x0,y0,x1,y1,t))
        if mark:
            pre=t[:t.index(mark)]
            left=x+d.textlength(pre,font=f)
            d.rectangle((left-2,y0-3,left+d.textlength(mark,font=f)+2,y1+3),fill=GOLD)
        d.text((x,y),t,font=f,fill=color,anchor='ls')
        return x+d.textlength(t,font=f)
    def line(y,x=L,end=R,c=INK,th=4):
        d.line((x,y,end,y),fill=c,width=th)
    from itertools import count as counter
    next_panel=counter(1)
    def panel(x,y,end,t,size=66,offset=78):
        n=next(next_panel)
        line(y,x,end)
        label(x,y+offset,n,size,760,MUT)
        label(x+71,y+offset,t,size,740,width=end-x-71)
    def hexagon(x,y,c):
        d.polygon([(x+u,y+v) for u,v in [(0,-131),(111,-65),(111,65),(0,131),(-111,65),(-111,-65)]],fill=c)
    nf,ns=numbers()
    fc,sc=rows('scope')
    cells=rows('map')
    monthly=rows('monthly')
    fed=rows('mentions')
    places={r['code']:r['state'] for r in cells}
    top=sorted([r for r in cells if int(r['laws'])>nf],key=lambda r:-int(r['laws']))
    first=monthly[0]['month'][:4]
    last=monthly[-1]['month'][:4]
    title=[a.format(b) for a,b in zip(HEAD,(nf,ns))]
    x=label(L,121,title[0],120,650,RUST,serif=True)
    label(x+45,121,title[1],120,650,GREEN,serif=True)
    label(L,217,f'Laws that say “artificial intelligence” at least once   ·   {first}–{last}   ·   {places["PR"]} included',68,500,SEC,width=R-L)
    panel(L,263,R,f'At least {len(top)} states each passed more than {fc["side"]}')
    label(R,341,'Darker green means more laws',51,530,SEC,'r')
    # Ranked comparison in the open space north of the map
    for i,r in enumerate(top+[{'state':fc['side'],'laws':nf}]):
        v=int(r['laws'])
        y=431+63*i
        c=GREEN if v>nf else RUST
        x=762+round(860*v/int(top[0]['laws']))
        label(450,y,r['state'],55,690,c)
        d.rectangle((762,y-34,x-1,y-6),fill=c)
        label(x+18,y,v,56,750,c)
    for r in cells:
        j=int(r['row'])
        x=224+232*int(r['column'])+116*(j%2)
        y=561+202*j
        v=int(r['laws'])
        c=TINTS[v] if v<nf else ('#194b32' if r==top[0] else GREEN)
        fg=PAPER if v>nf else (MUT if not v else INK)
        hexagon(x,y,c)
        label(x,y-15 if v else y+21,r['code'],58,660,fg,'m')
        if v:
            label(x,y+73,v,94,760,fg,'m')
    hexagon(1970,575,RUST)
    label(1970,613,nf,113,750,PAPER,'m')
    label(1970,770,fc['side'],59,740,RUST,'m')
    active=sum(int(r['laws'])>0 and r['code']!='PR' for r in cells)
    label(423,1817,f'{active} states',86,650,GREEN,serif=True)
    label(423,1888,f'and {places["PR"]}',62,610,GREEN)
    label(423,1955,'are in our list.',57,510,SEC)
    label(L,2083,'Gray: not in our list. The state count is a minimum.',54,520,SEC)
    # Same units above and below zero
    peak=max(monthly,key=lambda r:int(r['states']))
    mon=date.fromisoformat(peak['month']+'-01').strftime('%B %Y')
    panel(L,2143,R,f'States peaked at {peak["states"]} laws in {mon}')
    label(2110,2220,'States above',54,700,GREEN)
    label(R,2220,fc['side']+' below',54,700,RUST,'r')
    base=2574
    step=112
    xcols=[]
    for i,row in enumerate(monthly):
        x=L+61+i*step+int(i>=12)*121
        xcols.append(x)
        v=int(row['states'])
        u=int(row['congress'])
        if v:
            d.rectangle((x-34,base-v*6,x+34,base-1),fill=GREEN)
        label(x,base-v*6-13,v,49,710,GREEN if v else MUT,'m')
        if u:
            d.rectangle((x-34,base,x+34,base+u*6-1),fill=RUST)
            label(x,base+u*6+50,u,49,750,RUST,'m')
        label(x,base+133,month(row['month']),48,590,SEC,'m')
    for i in [0,12]:
        a,b=xcols[i]-54,xcols[i+11]+54
        line(base,a,b,INK,2)
        label(a,2305,monthly[i]['month'][:4],64,730)
        line(2282,a+198,a+620,LINE)
        group=monthly[i:i+12]
        label(a+698,2305,f'{sum(int(r["states"]) for r in group)} state laws',51,690,GREEN)
        label(b,2305,f'{sum(int(r["congress"]) for r in group)} federal',51,690,RUST,'r')
    h,s=rows('votes')
    for v in (h,s):
        x=xcols[[r['month'] for r in monthly].index(v['day'][:7])]
        d.ellipse((x-10,2725,x+10,2745),fill=RUST)
    label(L,2804,day(h['day']),49,730,RUST)
    label(433,2804,f'House votes for a {h["years"]}-year pause on enforcing some state AI laws.',49,560,INK,width=1390)
    label(1901,2804,day(s['day']),49,730,RUST)
    label(R,2804,f'Senate drops its AI section, {s["yeas"]}–{s["nays"]}.',49,560,INK,'r',width=766)
    # Short titles and direct phrase counts
    headline,detail=panel_three(fed,fc['side'])
    panel(L,2839,1415,headline,60,71)
    label(L+71,2959,detail,48,550,SEC)
    def diamond(y):
        x=L+17
        d.polygon([(x,y-35),(x+16,y-19),(x,y-3),(x-16,y-19)],fill=RUST)
    diamond(3007)
    label(L+60,3007,f'{sum(r["giant"]=="yes" for r in fed)} giant acts of {fc["giant_threshold"]} characters or more',48,550,SEC)
    label(1415,3007,'Mentions',48,650,RUST,'r')
    for i,r in enumerate(fed):
        y=3057+56*i
        if i:line(y-42,L,1415,LINE,2)
        if r['giant']=='yes':
            diamond(y)
        label(L+60,y,r['name'],49,660 if not i else 510,INK,width=856)
        label(1264,y,r['bill'],48,510,SEC,'r')
        label(1415,y,r['mentions'],50,730,RUST,'r')
    # Quotations and marked facsimiles
    a=1488
    panel(a,2839,R,'What the states wrote',60,71)
    ca,wa,ore,nd=rows('passages')
    def citation(y,r,signed=False):
        bill=re.sub(r'(?<=\D)(?=\d)',' ',r['bill'])
        label(a,y,r['state']+'  ·  '+bill,51,720,GREEN)
        stamp=day(r['became_law']).replace('Sep.', 'Sept.')
        label(R,y,('Signed ' if signed else '')+stamp,48,540,SEC,'r')
    citation(2962,ca,True)
    before,after=ca['first'].split(ca['highlight'])
    first,mark=ca['highlight'].rsplit(', ',1)
    first+=','
    prefix,*tail=after.rsplit(' ',4)
    framework=' '.join(tail)
    assert ' '.join((before+first,mark+prefix,framework))==ca['first']
    label(a,3018,'“'+before+first,50,530,mark=first)
    label(a,3074,mark+prefix,50,530,mark=mark)
    label(a,3130,framework+'”',50,530)
    label(R,3130,'Fine '+penalty(ca),50,680,INK,'r')
    line(3148,a,R,LINE,2)
    citation(3194,wa)
    label(a,3247,f'From {day(wa["effective"])}, a companion chatbot’s operator must say',50,510)
    label(a,3300,'at the start that it is “'+wa['first']+'”.',50,530,mark=wa['first'])
    line(3318,a,R,LINE,2)
    citation(3364,ore)
    def clip(r,y,width,lft,rgt,x=a):
        src=Image.open(O/'build'/r['crop']).convert('L')
        bg=Image.new('RGB',src.size,'white')
        ImageDraw.Draw(bg).rectangle((lft,5,rgt,src.height-6),fill=GOLD)
        m=Image.composite(bg,Image.new('RGB',src.size,INK),src)
        height=round(width*m.height/m.width)
        assert x+width<=R and y+height<3622
        img.paste(m.resize((width,height),Image.Resampling.LANCZOS),(x,y))
    label(a,3419,'AI can’t use',49,510)
    clip(ore,3371,1120,144,815,R-1120)
    line(3444,a,R,LINE,2)
    citation(3491,nd)
    intent=nd['first'].split(', ')[1]
    label(a,3544,f'An offense if done “{intent}”',48,510,width=R-a)
    clip(nd,3552,R-a,198,735)
    line(3622)
    label(L,3673,f'State list through {day(sc["cutoff"])}.  {fc["side"]} through {day(fc["cutoff"])}.  The chip export bill, {fc["pending"]}, was not yet law.',49,580,SEC,width=R-L)
    label(L,3726,'Sources    GovInfo, White House, U.S. Senate, state legislatures and Frontier Ledger.',44,530,MUT)
    return img

def difference(im):
    """how many pixels of CARD.png are not as drawn"""
    from PIL import Image, ImageChops
    with Image.open(O / 'CARD.png') as f:
        old = f.convert('RGB')
    if old.size != im.size:
        return im.size[0] * im.size[1]
    d = ImageChops.difference(old, im)
    if not d.getbbox():
        return 0
    r, g, b = d.split()
    return im.size[0] * im.size[1] - ImageChops.lighter(ImageChops.lighter(r, g), b).histogram()[0]


if __name__ == '__main__':
    card = draw()
    if '--write' in sys.argv:
        card.save(O / 'CARD.png')
        for width in (390,1000):
            card.resize((width,round(card.height*width/card.width)),Image.Resampling.LANCZOS).save(O/f'preview{width}.png')
        print('card written', card.size)
    else:
        n = difference(card)
        print(n, 'pixels differ')
        print('card: FAIL' if n else 'card: PASS')
        sys.exit(1 if n else 0)
