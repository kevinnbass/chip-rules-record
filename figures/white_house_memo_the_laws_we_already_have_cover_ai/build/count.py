"""python3 -IB build/count.py --check   finds every quotation of the memo on its page, counts the words and the laws anew from its text,
holds README.md and LIMITS.md against the tables, and plants faults to see that each one is caught."""
import csv,hashlib,re,sys
from pathlib import Path
P=Path(__file__).resolve().parents[1]
MEMO='memo/SI_Force_Protecting_America'; ORDER='order/executive_order_14409.htm'
T=['quotations','words_in_the_memo','law_lines','laws_under_the_justice_department','counts']
plain=lambda s:s.replace('’',"'").replace('‘',"'").replace('“','"').replace('”','"')
key=lambda c:re.sub(r'[\s.]','',c)      # 22 U.S.C § 2778 and 22 U.S.C. § 2778 are one law
def ok(c,w):
    if not c: raise SystemExit('count: FAIL '+w)
def pages(raw):
    """The pages as running text. A word that is parted at the end of a line keeps its hyphen: all of these are real ones."""
    return [re.sub(r'\s+',' ',re.sub(r'(\w)-\n\s*(\w)',r'\1-\2',p)) for p in raw.split('\f') if p.strip()]
def times(B,s):
    n=[len(re.findall(s,p,re.I)) for p in B]
    return sum(n),[i for i,x in enumerate(n,1) if x]
def law_lines(raw):
    """Each line of the lists of laws in part II, The Department of Justice, pages 5 to 10: 'o' in the lists of crimes, a dot in the civil one."""
    out,under,kind,now=[],'','crime',None
    for page,p in enumerate(raw.split('\f'),1):
        if not 5<=page<=10: continue
        for l in p.split('\n'):
            if re.match(r'III\.\s',l): return out
            if 'civil enforcement statutes may include' in l: kind,under='civil','Civil enforcement'
            if re.match(r'\d+$',l.strip()) or not l.strip(): now=None if kind=='crime' else now; continue
            head=re.match(r'\s+•\s+([A-Z][A-Za-z ]+)\.',l) if kind=='crime' else None
            item=re.match(r'\s+o\s+(\S.*)' if kind=='crime' else r'\s+•\s+(\S.*)',l)
            if head: under,now=head[1],None
            elif item: now=dict(page=page,kind=kind,under=under,text=item[1].strip()); out.append(now)
            elif now is not None and l.startswith('      '): now['text']+=' '+l.strip()
    return out
def split(L):
    for l in L:
        if 'text' in l: l['citation'],l['name']=(x.strip() for x in l.pop('text').split(': ',1))
    return L
_lines=law_lines
law_lines=lambda raw:split(_lines(raw))
def load():
    f={n:(P/n).read_text(encoding='utf-8') for n in ('README.md','LIMITS.md','sources.tsv',MEMO+'.txt',ORDER,*(f'tables/{t}.tsv' for t in T))}
    f['pdf']=hashlib.sha256((P/(MEMO+'.pdf')).read_bytes()).hexdigest(); return f
def check(f):
    rd=lambda n:list(csv.DictReader(f[n].splitlines(),delimiter='\t',quoting=csv.QUOTE_NONE))
    Q,W,LL,LAWS,C=(rd(f'tables/{t}.tsv') for t in T); S={r['source_id']:r for r in rd('sources.tsv')}; R,L,raw=f['README.md'],f['LIMITS.md'],f[MEMO+'.txt']
    ok(f['pdf']==S['S1']['sha256'],'the PDF of the memo'); ok(hashlib.sha256(f[ORDER].encode('utf-8')).hexdigest()==S['S5']['sha256'],'the executive order'); order=re.sub(r'\s+',' ',re.sub(r'<[^>]+>','',f[ORDER])); B=pages(raw); ok(len(B)==18,'18 pages')
    for i,p in enumerate(raw.split('\f')[:18],1): ok(re.search(r'\n\s*'+str(i)+r'\s*$',p),f'page {i} in its place')
    for q in Q:
        w=q['words']
        if q['source_id']=='S5': ok(w in order,q['id']+' is not in the order')
        else: ok(w in B[int(q['page'])-1],q['id']+' is not on page '+q['page']); ok((P/f"pages/memo_page_{int(q['page']):02d}.png").is_file(),'picture of page '+q['page'])
        if 'page' in [x.strip() for x in q['where_used'].split(',')]: ok(plain(w).rstrip(';') in plain(R).replace('**',''),q['id']+' is not in README.md')
        if 'limits' in q['where_used']: ok(plain(w).rstrip(';') in plain(L),q['id']+' is not in LIMITS.md')
    ok([q['id'] for q in Q if 'card' in q['where_used']]==['Q01'],'the sentence on the card')
    for w in W:
        t,ps=times(B,w['searched_as']); ok(str(t)==w['times'] and (', '.join(map(str,ps)) or 'none')==w['pages'],'the count of '+w['word']); ok(f"| {w['word']} | {t} | {w['pages']} |" in R,w['word']+' in README.md')
    found=law_lines(raw); ok([(str(x['page']),x['kind'],x['under'],x['citation'],x['name']) for x in found]==[(x['page'],x['kind'],x['under'],x['citation'],x['name']) for x in LL],'the lines with a law')
    diff={}
    for x in found: diff.setdefault(key(x['citation']),[]).append(x)
    ok([(key(x['citation']),str(x['times']),x['pages'],x['kind']) for x in LAWS]==[(k,str(len(v)),', '.join(map(str,sorted({y['page'] for y in v}))),v[0]['kind']) for k,v in diff.items()],'the different laws')
    crime=[x for x in found if x['kind']=='crime']; dc=len({key(x['citation']) for x in crime}); civ=len(found)-len(crime)
    ok(f"The seven lists of crimes have {len(crime)} lines with {dc} different laws. The list of civil laws on page 10 adds {civ}. That makes {len(diff)}." in R and len({x['under'] for x in crime})==7,'the count of the laws in README.md')
    for u in dict.fromkeys(x['under'] for x in crime):
        v=[x for x in crime if x['under']==u]; ok(f"| {u} | {len(v)} | {', '.join(map(str,sorted({x['page'] for x in v})))} |" in R,'the list '+u)
    for x in LAWS: ok(f"| {x['law']} | {plain(x['citation'])} | {plain(x['name'])} | {x['times']} | {x['pages']} |" in R,'law '+x['law']+' in README.md')
    six=[x for x in found if x['page']==6]; ok(f"{len(six)} laws are listed under it" in R and len(six)==10,'the ten of page 6')
    n={x['what']:int(x['times']) for x in C}; ok(n=={'pause':times(B,'paus')[0],'permission':times(B,'permission')[0],'laws':len(diff)},'the numbers on the card')
    ok(f'''Times it says "pause": {n['pause']}. Times it says "permission": {n['permission']}. Laws listed for the Justice Department: {n['laws']}.''' in R,'the numbers on the card in README.md')
    for a in ('S2','S3','S5'): ok(S[a]['address'] in R,'address of '+a)
    ok(S['S4']['address'] in L,'address of S4')
    said=plain(L).split('"')[1::2]; ok(plain(L).count('"')%2==0 and len(said)>8,'the quotation marks in LIMITS.md')
    for x in said: ok(x.startswith('were pulled offline') or any(x in plain(p) for p in (*B,order)),'quoted in LIMITS.md and not in the memo or the order: '+x[:50])
    for t in (R,L):
        for x in re.findall(r'\]\((?!http)([^)#]+)\)',t): ok(x in ('CARD.png','../chip_bill_own_rules_leave_out_the_chips_in_irans_drones/README.md') or (P/x).exists(),'link '+x)
    return len(Q),len(W),len(found),len(diff)
def planted(f):
    """Each of these must be refused."""
    F=[('a changed word in the sentence of the card','tables/quotations.tsv','every single day','every day'),('a quotation on another page','tables/quotations.tsv','Q12\tS1\t15','Q12\tS1\t14'),
       ('a word count','tables/words_in_the_memo.tsv','pause\tpaus\t0\tnone','pause\tpaus\t1\t2'),('the word pause in the memo',MEMO+'.txt','The United States is the world leader','The pause is the world leader'),
       ('a law left out of the table','tables/laws_under_the_justice_department.tsv',re.search(r'(?m)^7\t.*\n',f['tables/laws_under_the_justice_department.tsv'])[0],''),('a law taken out of the memo',MEMO+'.txt','18 U.S.C. § 1344: Bank Fraud','18 U.S.C. § 1343: Wire Fraud'),
       ('the number of laws on the card','tables/counts.tsv','laws\t50','laws\t51'),('the number of laws on the page','README.md','That makes 50.','That makes 51.'),('where appropriate left out on the page','README.md',', where appropriate, to protect',' to protect'),
       ('another picture of the numbers','README.md','"permission": 0.','"permission": 1.'),('a quotation in the limits','LIMITS.md','frontier SI models and technology where safety','frontier SI models where safety'),('a dead link','README.md','(tables/counts.tsv)','(tables/count.tsv)'),('another PDF','pdf',f['pdf'][:8],'00000000'),('a changed word in the order',ORDER,'mandatory governmental','governmental'),('the order quoted without mandatory','README.md','creation of a mandatory governmental','creation of a governmental')]
    for name,n,a,b in F:
        ok(a in f[n],'planted fault finds no place: '+name); g={**f,n:f[n].replace(a,b,1)}
        try: check(g)
        except SystemExit as e: continue
        ok(False,'planted fault not caught: '+name)
    return len(F)
if __name__=='__main__':
    if sys.argv[1:]!=['--check']: raise SystemExit(__doc__)
    f=load(); a,b,c,d=check(f); n=planted(f)
    print(a,'quotations found on their pages,',b,'words counted,',c,'lines with a law,',d,'different laws,',n,'planted faults caught'); print('count: PASS')
