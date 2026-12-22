"""python3 -IB compare_wording.py FOLDER, with the texts saved as bill_s6088enr.htm, hr6875ih.htm, s4456is.htm, hr8170ih.htm, s4281is.htm, hr3447ih.htm, s1705is.htm. How much of each act's text stands in which section of S. 6088. Share of the act's 8-word runs that the section contains, with an unrelated bill as control."""
import re,html,sys
from pathlib import Path
S=Path(sys.argv[1] if len(sys.argv)>1 else '.').resolve()
def T(f):
    t=html.unescape(re.sub(r'<[^>]+>','',(S/f).read_text(errors='replace')));t=re.sub(r'-\n\s+','',t);return t
W=lambda t:re.findall(r"[a-z0-9]+",t.lower())
def sh(w,n=8):return {tuple(w[i:i+n]) for i in range(len(w)-n+1)}
B=T('bill_s6088enr.htm');cut=[(m.start(),m[1]) for m in re.finditer(r'(?m)^SEC\. (\d)\. ',B)]+[(len(B),'end')]
SEC={cut[i][1]:B[cut[i][0]:cut[i+1][0]] for i in range(len(cut)-1)}
if __name__=='__main__':
    print('words per section',{k:len(W(v)) for k,v in SEC.items()})
    X={k:sh(W(v)) for k,v in SEC.items()}
    for f in sorted(S.glob('[hs][r0-9]*.htm')):
        t=T(f.name)
        if len(t)<3000:continue
        i=t.find('Be it enacted');w=W(t[max(i,0):]);a=sh(w)
        print(f.name,len(w),'words |',' '.join(f'{k}:{100*len(a&x)/len(a):.0f}%' for k,x in X.items()),'| of the section:',' '.join(f'{k}:{100*len(a&x)/len(x):.0f}%' for k,x in X.items()))
