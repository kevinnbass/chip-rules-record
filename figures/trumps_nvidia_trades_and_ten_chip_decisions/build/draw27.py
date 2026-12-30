"""draw27.py: one look for all pictures of the wave of Dec. 30, 2026 (the look of Frontier Ledger). Import it from this folder: import draw27 as d
f=d.Fig(headline, sub='', kicker='', source='', height=1200)   1200 px wide; the headline is wrapped for you (at most 3 lines); height 900 to 1500
f.bars([(label,value,shown_text,accent True/False),...], sub_labels={label:'small line'})      horizontal bars, first the largest; at most 14
f.groups([(label,[v1,v2,..],[t1,t2,..])...], names=['A','B'])   two or three bars a row (colors: accent, slate, sand), with a legend
f.grid(rows, cols, cell)      matrix; cell(row,col) -> None or (kind, text); kind: 'for','against','mixed','only','none'; names= the words of the legend
f.timeline([(date 'YYYY-MM-DD', text, accent True/False),...])   dated events from top to bottom; at most 12
f.columns([(label,value,text,accent)...])                        upright columns, for time; at most 24
f.numbers([(big,'words under it'),...])                          two to four large numbers side by side
f.dots(n_total,n_on,'words','words for the others')              one dot a person or bill
f.note('one sentence under the figure')
f.save('figure.png')          checks: no text outside the picture, none over another; prints OK or what is wrong
Several parts can stand under each other; each takes height= (share of the free space, for example 0.3)."""
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt, matplotlib.dates as md, datetime as dt
from matplotlib import font_manager as fm
from matplotlib.patches import Rectangle, Circle
from pathlib import Path
F=Path(__file__).resolve().parent/'fonts'
SER=fm.FontProperties(fname=str(F/'FLSerif.ttf')); REG=fm.FontProperties(fname=str(F/'Inter-Regular.otf')); MED=fm.FontProperties(fname=str(F/'Inter-Medium.otf')); SEM=fm.FontProperties(fname=str(F/'Inter-SemiBold.otf'))
PAPER,INK,BODY,MUTED,LINE,ALT='#faf9f5','#17252d','#314049','#58656b','#d5d6d0','#f1efe8'
ACC,SLATE,SAND,BLUE='#be4426','#6f8694','#d9b99b','#2f5d7c'
class Fig:
    def __init__(s,headline,sub='',kicker='',source='',height=1200):
        s.W,s.H=1200,height; s.f=plt.figure(figsize=(12,height/100),dpi=100,facecolor=PAPER); s.a=s.f.add_axes([0,0,1,1]); s.a.set_xlim(0,1200); s.a.set_ylim(height,0); s.a.axis('off'); s.r=s.f.canvas.get_renderer(); s.M=64; s.T=[]
        y=58
        if kicker: s.t(s.M,y,kicker.upper(),SEM,19,ACC); y+=22
        for l in s.wrap(headline,SER,50,1072,3): y+=54; s.t(s.M,y,l,SER,50,INK)
        if sub:
            y+=12
            for l in s.wrap(sub,REG,23,1040,3): y+=32; s.t(s.M,y,l,REG,23,BODY)
        s.y=y+38; s.a.plot([s.M,1200-s.M],[height-74,height-74],color=LINE,lw=1.2); s.bottom=height-92
        L=s.wrap('Source: '+source,REG,17,860,2) if source else []
        for i,l in enumerate(L): s.t(s.M,height-46+i*23,l,REG,17,MUTED)
        s.t(1200-s.M,height-46,'Frontier Ledger',SER,24,INK,ha='right')
    def t(s,x,y,txt,fp,size,color,ha='left',va='baseline',rot=0):
        o=s.a.text(x,y,txt,fontproperties=fp,fontsize=size*0.72,color=color,ha=ha,va=va,rotation=rot,rotation_mode='anchor',parse_math=False); s.T.append(o); return o
    def width(s,txt,fp,size):
        o=s.a.text(0,0,txt,fontproperties=fp,fontsize=size*0.72,parse_math=False); w=o.get_window_extent(s.r).width; o.remove(); return w
    def wrap(s,txt,fp,size,w,most):
        L,c=[],''
        for x in txt.split():
            n=(c+' '+x).strip()
            if s.width(n,fp,size)<=w: c=n
            else: L.append(c); c=x
        L.append(c)
        if len(L)>most: raise SystemExit('too long, %d lines instead of %d: %s'%(len(L),most,txt))
        return L
    def room(s,height): h=(s.bottom-s.y)*(height or 1); y=s.y; s.y+=h+(18 if height else 0); return y,h-(18 if height else 0)
    def bars(s,rows,sub_labels={},height=None,title=''):
        y,h=s.room(height)
        if title: s.t(s.M,y+20,title,SEM,21,INK); y+=40; h-=40
        n=len(rows); st=min(h/n,84); top=max(r[1] for r in rows) or 1; lw=min(430,max(s.width(r[0],MED,23) for r in rows)+4); tw=max(s.width(r[2],SEM,23) for r in rows)+14; x=s.M+lw+24; full=1200-s.M-tw-x
        for i,(l,v,t,acc) in enumerate(rows):
            c=y+st*(i+.5); L=s.wrap(l,MED,23,430,2); sb=sub_labels.get(l); k=len(L)*28+(23 if sb else 0); b=c-k/2+21
            for q in L: s.t(s.M,b,q,MED,23,INK); b+=28
            if sb: s.t(s.M,b-3,sb,REG,18,MUTED)
            w=full*v/top; bh=min(34,st*.52); s.a.add_patch(Rectangle((x,c-bh/2),max(w,2),bh,color=ACC if acc else SLATE,lw=0)); s.t(x+max(w,2)+10,c+8,t,SEM,23,INK)
        return s
    def legend(s,items,y):
        x=s.M
        for c,w in items: s.a.add_patch(Rectangle((x,y-15),18,18,facecolor=c,edgecolor='#aab0ad' if c=='#ffffff' else c,lw=.8)); s.t(x+27,y,w,REG,20,BODY); x+=27+s.width(w,REG,20)+34
        if x>1200-s.M+34: raise SystemExit('legend too wide')
    def groups(s,rows,names,height=None):
        y,h=s.room(height); C=[ACC,SLATE,SAND]; s.legend(list(zip(C,names)),y+16); y+=44; h-=44; n=len(rows); k=len(names); st=min(h/n,40*k+34); top=max(v for r in rows for v in r[1]) or 1
        lw=min(400,max(s.width(r[0],MED,23) for r in rows)+4); tw=max(s.width(t,SEM,20) for r in rows for t in r[2])+14; x=s.M+lw+24; full=1200-s.M-tw-x; bh=min(28,(st-22)/k-4)
        for i,(l,V,T) in enumerate(rows):
            c=y+st*(i+.5); L=s.wrap(l,MED,23,400,3); b=c-len(L)*14+21
            for q in L: s.t(s.M,b,q,MED,23,INK); b+=28
            for j,(v,t) in enumerate(zip(V,T)): yy=c-(k*(bh+4))/2+j*(bh+4); w=max(full*v/top,2); s.a.add_patch(Rectangle((x,yy),w,bh,color=C[j],lw=0)); s.t(x+w+9,yy+bh/2+7,t,SEM,20,INK)
        return s
    def grid(s,rows,cols,cell,height=None,names=None):
        K={'for':(BLUE,'#ffffff'),'against':(ACC,'#ffffff'),'mixed':(SAND,INK),'only':('#e3e1d8',MUTED),'none':(PAPER,MUTED)}; names=names or {'for':'For','against':'Against','mixed':'Both or conditional','only':'Lobbied, side not stated','none':'Nothing found'}
        y,h=s.room(height); s.legend([(K[k][0] if k!='none' else '#ffffff',w) for k,w in names.items()],y+16); y+=36; h-=36
        lw=max(s.width(r,MED,21) for r in rows)+20; cw=(1200-2*s.M-lw)/len(cols); slant=len(cols)>9; H=[[c] for c in cols] if slant else [s.wrap(c,MED,17,cw-6,4) for c in cols]; hh=(max(s.width(c,MED,19) for c in cols)*.74+26) if slant else max(map(len,H))*21+14; rh=min((h-hh)/len(rows),66)
        for j,L in enumerate(H):
            if slant: s.t(s.M+lw+cw*(j+.5)-6,y+hh-10,L[0],MED,19,INK,rot=48).slanted=True; continue
            for i,l in enumerate(L): s.t(s.M+lw+cw*(j+.5),y+hh-12-(len(L)-1-i)*21,l,MED,17,INK,ha='center')
        for i,r in enumerate(rows):
            yy=y+hh+rh*i; s.t(s.M,yy+rh/2+7,r,MED,21,INK); s.a.plot([s.M,1200-s.M],[yy,yy],color=LINE,lw=.8)
            for j,c in enumerate(cols):
                v=cell(r,c) or ('none',''); bg,fg=K[v[0]]; s.a.add_patch(Rectangle((s.M+lw+cw*j+2,yy+2),cw-4,rh-4,facecolor=bg,edgecolor=LINE if v[0]=='none' else bg,lw=.6))
                if v[1]:
                    L=s.wrap(v[1],MED,15,cw-10,3)
                    for q,l in enumerate(L): s.t(s.M+lw+cw*(j+.5),yy+rh/2+6-(len(L)-1)*9+q*18,l,MED,15,fg,ha='center')
        return s
    def timeline(s,ev,height=None):
        y,h=s.room(height); st=min(h/len(ev),112); x=s.M+178; s.a.plot([x,x],[y+st*.5,y+st*(len(ev)-.5)],color=LINE,lw=3,zorder=1)
        for i,(d,t,acc) in enumerate(ev):
            c=y+st*(i+.5); D=dt.date.fromisoformat(d); M=['Jan.','Feb.','March','April','May','June','July','Aug.','Sept.','Oct.','Nov.','Dec.'][D.month-1]; s.t(x-22,c+7,f'{M} {D.day}, {D.year}',MED,20,ACC if acc else MUTED,ha='right'); s.a.add_patch(Circle((x,c),9,color=ACC if acc else SLATE,zorder=2))
            L=s.wrap(t,REG,22,1200-s.M-x-28,3); 
            for q,l in enumerate(L): s.t(x+26,c+8-(len(L)-1)*14+q*28,l,REG,22,INK)
        return s
    def columns(s,rows,height=None,title=''):
        y,h=s.room(height)
        if title: s.t(s.M,y+20,title,SEM,21,INK); y+=40; h-=40
        n=len(rows); cw=(1200-2*s.M)/n; top=max(r[1] for r in rows) or 1; base=y+h-34; H=base-y-34
        for i,(l,v,t,acc) in enumerate(rows): x=s.M+cw*i; k=H*v/top; s.a.add_patch(Rectangle((x+cw*.14,base-k),cw*.72,max(k,1.5),color=ACC if acc else SLATE,lw=0)); s.t(x+cw/2,base-k-9,t,SEM,min(22,cw*.34),INK,ha='center'); s.t(x+cw/2,base+26,l,REG,min(19,cw*.3),MUTED,ha='center')
        s.a.plot([s.M,1200-s.M],[base,base],color=INK,lw=1.2); return s
    def numbers(s,items,height=None):
        y,h=s.room(height or .3); cw=(1200-2*s.M)/len(items)
        for i,(b,w) in enumerate(items):
            s.t(s.M+cw*i,y+66,b,SER,78,ACC if i==0 else INK)
            for q,l in enumerate(s.wrap(w,REG,22,cw-34,4)): s.t(s.M+cw*i,y+104+q*29,l,REG,22,BODY)
        return s
    def dots(s,n,on,w_on,w_off,height=None):
        y,h=s.room(height); s.legend([(ACC,w_on),('#cfd3cf',w_off)],y+16); y+=46; h-=46; import math
        c=1; 
        while True:
            z=(1200-2*s.M)/c
            if math.ceil(n/c)*z<=h: break
            c+=1
        z=min(z,58)
        for i in range(n): s.a.add_patch(Circle((s.M+(i%c+.5)*z,y+(i//c+.5)*z),z*.38,color=ACC if i<on else '#cfd3cf',lw=0))
        return s
    def note(s,txt):
        for q,l in enumerate(s.wrap(txt,REG,20,1060,3)): s.y+=26; s.t(s.M,s.y,l,REG,20,MUTED)
        s.y+=14; return s
    def save(s,path):
        B=[(o,o.get_window_extent(s.r)) for o in s.T if o.get_text().strip()]; bad=[]
        for o,b in B:
            if b.x0<20 or b.x1>1186 or b.y0<4 or b.y1>s.H-4: bad.append('outside: '+o.get_text()[:60])
        for i,(o,b) in enumerate(B):
            for p,c in B[i+1:]:
                if getattr(o,'slanted',0) or getattr(p,'slanted',0): continue
                if min(b.x1,c.x1)-max(b.x0,c.x0)>2 and min(b.y1,c.y1)-max(b.y0,c.y0)>4: bad.append('one over the other: %s | %s'%(o.get_text()[:40],p.get_text()[:40]))
        s.f.savefig(path,dpi=250,facecolor=PAPER); plt.close(s.f); print('OK '+str(path) if not bad else 'WRONG '+'; '.join(bad[:8])); return not bad
