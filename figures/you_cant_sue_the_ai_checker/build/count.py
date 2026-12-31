"""Holds this page against its tables.  python3 -IB build/count.py --check
With copies of the sources in a folder: python3 -IB build/count.py --papers FOLDER  (needs pdftotext)"""
import hashlib,html,json,re,subprocess,sys
from pathlib import Path
O=Path(__file__).resolve().parent.parent; F=[]; bad=F.append
def rows(n):
    L=[l.split('\t') for l in (O/n).read_text(encoding='utf-8').rstrip('\n').split('\n')]
    if any(len(r)!=len(L[0]) for r in L): bad(n+': a line with too few or too many cells'); return []
    return [dict(zip(L[0],r)) for r in L[1:]]
Q,D,C,SW,ONE=(rows('tables/'+n+'.tsv') for n in('quotations','side_by_side','other_ways_to_count','the_same_words','the_count')); LAWS=[(O/'data'/n).read_text(encoding='utf-8').strip() for n in('frontier_act_section_5q.txt','us_code_42_247d-6d.txt','control_the_340_words_before.txt')]; S=rows('sources.tsv'); T,LI=((O/n).read_text(encoding='utf-8') for n in('README.md','LIMITS.md')); Y=T+LI; AD={z['source_id']:z['address'] for z in S}
fix=str.maketrans({'\u2019':"'",'\u2018':"'",'\u201c':'"','\u201d':'"'}); norm=lambda t:re.sub(r'[\W_]+','',t.translate(fix)).lower()
# the sentences of the page and of its limits, in their order
README=['# Under a House bill of 2026, if an AI kills more than 50 people, you couldn\'t sue the ones who checked it, unless you prove "willful misconduct". The shield comes from the law behind the covid vaccines, and almost two thirds of its words are the same', 'The bill is the FRONTIER Act, [H.R. 9925', ', brought in on July 23, 2026 by Jay Obernolte, a Republican, and Lori Trahan, a Democrat. It had until January 3, 2027, the end of the 119th Congress. The biggest AI companies would have to hire outside checkers, the bill calls one an IVO: "', '" (section 5(b)). The checkers would hand in a report "', '" (5(f)(1)).', '## Side by side', 'The words in bold stand in both, in runs of five or more, in the same order.', 'The first sentence of the bill goes on: "', '" In print the two first sentences stand on [pages 50 and 51 of the bill', 'and on [page 1 of the law', '## The count', 'Section 5(q) of the bill has 340 words. 221 of them stand in runs of five or more words that are word for word in the vaccine law, that\'s 65 percent. The longest run has 37 words. With runs of ten or more it\'s still 173 words, 51 percent. Two programs counted it. As a control we took the 340 words that stand right before 5(q) in the same bill. There it\'s 11 words, 3 percent, the kind that stands in many laws, like "the provisions of this section".', 'Our program counts it again from the two texts in [data', '## What the shield does', '- **What it\'s for.** A "catastrophic risk", section 2(6): "', '- **Careless isn\'t enough, and reckless isn\'t, either.** The bill takes its "willful misconduct" from the vaccine law, and there it\'s "', '" ((c)(1)(B))', "- **If you only lost your house,** there's no way around it. The one exception is for death or serious physical injury.", "- **It's the covid vaccine shield.** In March 2020 the health department put the drugs, tests and vaccines against COVID-19 under [that law", '. It wrote: "', '" ([Federal Register', ") No paper here says how far that still goes today.", "## What the sponsor's summary says", "In July 2026 Representative Trahan's office put out [a summary, section by section", '. It has a long paragraph on section 5, page 2: "', '" and more. The words immune, immunity, liability, lawsuit and misconduct aren\'t in it.', "## Anthropic's draft has a shield, too", '[Its own draft for Congress', 'of September 2026, page 20: "', '" The exception: "', '" And a checker who knowingly writes something wrong isn\'t protected: "', '" By subsection (m) an evaluator "', '" The draft doesn\'t name the vaccine law. We have [a page on the whole draft', '## What speaks for the shield', '- **It only covers the checkers.** Neither the bill nor the draft gives it to the AI company. Anthropic\'s draft says that a state may "', '" (page 35)', '- **It has already become smaller.** In December 2026 Trahan put out [a new draft', 'for the next Congress. It protects work "', '" and not "', '" (page 85) So a checker who is reckless about the truth could be sued. And [the summary of that draft', 'says that the shield is there, page 4: it "', '- **Without one, perhaps nobody takes the job.** A checker could be ruined by one mistake.', '- **A checker can lose the license.**', "**Another bill has no such shield.** [Senator Schiff's bill of December 2026", 'doesn\'t protect the checkers from lawsuits. And for the AI company it says, page 105: "', '## Others have written about this', '- **IAPP,** June 2026, on the House draft before the bill: "', '" ([article', '- **GRC Careers,** December 2026, on the new draft: "', '" ([article', '- **The tables:** [side by side', ', [the count', ', [the count with longer runs', ', [the same words', ', [every quotation', '- **The texts:** [section 5(q) of the bill', ', [the vaccine law', '- **The sources:** [sources.tsv', ', with addresses and SHA-256. Anthropic\'s draft isn\'t here, because it\'s marked "Privileged & Confidential".', '- **What this page does not show:** [LIMITS.md', "> **Who wrote this.** Claude, which is made by Anthropic, read the bill, the law and the draft and wrote this page. Please read section 5(q) yourself, it's short.", '## Check it', 'python3 -IB build/count.py --check', 'It counts the words again and holds this page against its tables. Its last line is `count: PASS`. `--papers FOLDER` looks up every quotation in your own copies of the sources, the PDFs by their page. That needs the program `pdftotext`.']
LIMITS=['# What this page does not show', "- **That you couldn't sue the AI company.** The shield is for the checker.", "- **That anybody could sue when it's fewer than 50 people.** The bill speaks of the risk and not of the number of dead. A court would have to say.", '- **That the vaccine makers did something wrong,** or that their shield was wrong.', "- **That Anthropic took its words from the vaccine law.** Its draft doesn't name it, and only short runs of words are the same.", "- **Why the summary leaves the shield out.** No paper here says why.", '- **How common such shields are.** We only laid this one next to the vaccine law.', "- **That it's new.** We name two articles that wrote about it. Neither of them puts the vaccine law next to it.", '- **How the vaccine law stands today.** The papers here are its text and the notice of March 2020.']
# the pairs, and the count
PAIRS=[('The shield', '(a)(1)', '5(q)(1)'), ('The one way around it', '(d)(1)', '5(q)(2)'), ('Who has to prove what', '(c)(3)', '5(q)(2)(B)'), ('Whoever followed the rules', '(c)(4)', '5(q)(2)(B)'), ('Which law counts', '(e)(2)', '5(q)(2)(C)'), ('When papers have to be handed over', '(e)(6)(A)', '5(q)(2)(D)')]
COUNT=[('5', '221', '340', '65', '11'), ('6', '210', '340', '62', '6'), ('8', '173', '340', '51', '0'), ('10', '173', '340', '51', '0')]
PLACES=[('S1', 'the bill, 5(q)(1)', '-', '938ff4c654e0'), ('S1', 'the bill, 5(q)(2)', '-', '31c67b0d7db6'), ('S1', 'the bill, 5(q)(2)(B)', '-', '83547d0d4105'), ('S1', 'the bill, 5(q)(2)(B)', '-', '656d87ca1dbe'), ('S1', 'the bill, 5(q)(2)(C)', '-', '51856c88bd84'), ('S1', 'the bill, 5(q)(2)(D)', '-', 'a5d36a0412db'), ('S1', 'the bill, 2(6)(A)', '-', 'd59d96dcc505'), ('S1', 'the bill, 5(b)', '-', 'ee4e24b4be98'), ('S1', 'the bill, 5(f)(1)', '-', '1a3f61e4e19e'), ('S1', 'the bill, end of 5(q)(1)', '-', 'ddb4a942f2b4'), ('S2', 'the vaccine law, (a)(1)', '-', 'f62498ec7c48'), ('S2', 'the vaccine law, (d)(1)', '-', 'c2575737d643'), ('S2', 'the vaccine law, (c)(3)', '-', '0d279c763c92'), ('S2', 'the vaccine law, (c)(4)', '-', '0c4377841e6c'), ('S2', 'the vaccine law, (e)(2)', '-', '2c57d7b7c320'), ('S2', 'the vaccine law, (e)(6)(A)', '-', 'a05e042407a1'), ('S2', 'the vaccine law, (c)(1)(B)', '-', '5b16188224df'), ('S3', 'the health department', '-', '4c2bb04dadc0'), ('S4', 'the summary, section 5', '2', 'ca2eefc5a967'), ('S5', 'the draft, 8(n)(1)', '20', '0386651a43b3'), ('S5', 'the draft, end of 8(n)(1)', '20', '8b26aaf9fee7'), ('S5', 'the draft, 8(n)(3)', '20', '775c88035862'), ('S5', 'the draft, 8(m)', '20', '48e2f8110bfd'), ('S5', 'the draft, 8(n)(2)', '20', '403e7c5e6bb2'), ('S5', 'the draft, 14(c)(5)', '35', 'e48fe210332a'), ('S6', 'the new draft, 11(n)(1)', '85', '75c69efcdec4'), ('S6', 'the new draft, 11(n)(2)', '85', '1ff7bf2889be'), ('S8', 'the summary of the new draft, section 11', '4', 'fe77fa2e39dc'), ('S7', "Schiff's bill, 12(c)", '105', '537c4dffbdea'), ('S9', 'IAPP', '-', 'a57489670477'), ('S10', 'GRC Careers', '-', '83ac1e3f4e04')]
def spans(a,b,n=5):  # places in a of runs of n or more words that stand in b in the same order
    w=lambda t:[(m.start(),m.end(),m[0].lower()) for m in re.finditer(r'[A-Za-z0-9]+',t)]
    A,B=w(a),w(b); x=[i[2] for i in A]; y=[i[2] for i in B]; G={tuple(y[k:k+n]) for k in range(len(y)-n+1)}; on=[False]*len(x)
    for k in range(len(x)-n+1):
        if tuple(x[k:k+n]) in G: on[k:k+n]=[True]*n
    out=[]
    for i,(s,e,_) in enumerate(A):
        if on[i]:
            if out and i and on[i-1]: out[-1][1]=e
            else: out.append([s,e])
    return out,sum(on),len(x)
def bold(a,b):
    r=a
    for s,e in reversed(spans(a,b)[0]): r=r[:s]+'**'+r[s:e]+'**'+r[e:]
    return r
def table(R): return '\n'.join(['| | The vaccine law, 2005 | The AI bill, 2026 |','|---|---|---|']+[f"| {r['what']} | {bold(r['the_vaccine_law'],r['the_bill'])}<br>{r['place_in_the_law']} | {bold(r['the_bill'],r['the_vaccine_law'])}<br>{r['place_in_the_bill']} |" for r in R])
for name,t,W in(('README.md',T,README),('LIMITS.md',LI,LIMITS)):
    p=0
    for w in W:
        q=t.find(w,p)
        if q<0: bad(name+': missing or out of order: '+w[:90])
        else: p=q+len(w)
try:
    if [z['source_id'] for z in S]!=[f'S{i+1}' for i in range(12)] or [z['id'] for z in Q]!=[f'Q{i+1}' for i in range(31)] or any(z['source_id'] not in AD for z in Q): bad('ids')
    if [(z['source_id'],z['who'],z['page'],hashlib.sha256(z['words'].encode()).hexdigest()[:12]) for z in Q]!=PLACES: bad('who, the page or the words')
    words={(z['who'],z['words']) for z in Q}
    if [(r['what'],r['place_in_the_law'],r['place_in_the_bill']) for r in D]!=PAIRS or any(('the vaccine law, '+r['place_in_the_law'],r['the_vaccine_law']) not in words or ('the bill, '+r['place_in_the_bill'],r['the_bill']) not in words for r in D): bad('side by side')
    for r in D:
        if norm(r['the_bill']) not in norm(LAWS[0]) or norm(r['the_vaccine_law']) not in norm(LAWS[1]): bad('not in the texts in data: '+r['what'])
    if T.count(table(D))!=1 or len(re.findall(r'(?m)^\|.*\|$',T))!=len(D)+2: bad('the table on the page')
    now=[]
    for r in C:
        s,a,t=spans(LAWS[0],LAWS[1],int(r['runs_of_at_least'])); now.append((r['runs_of_at_least'],str(a),str(t),str(round(100*a/t)),str(spans(LAWS[2],LAWS[1],int(r['runs_of_at_least']))[1])))
    if [tuple(r.values()) for r in C]!=now or now!=COUNT: bad('the count')
    if [tuple(r.values()) for r in ONE]!=[('H.R. 9925, section 5(q)',now[0][2],now[0][1],now[0][3],'runs of five or more words, word for word')]: bad('the one row of the count')
    s=[LAWS[0][a:b] for a,b in spans(LAWS[0],LAWS[1])[0]]; k=[len(re.findall('[A-Za-z0-9]+',x)) for x in s]
    if [r['text'] for r in SW]!=s or [int(r['words']) for r in SW]!=k or sum(k)!=int(now[0][1]): bad('the same words')
    if f"Section 5(q) of the bill has {now[0][2]} words. {now[0][1]} of them" not in T or f"that's {now[0][3]} percent. The longest run has {max(k)} words. With runs of ten or more it's still {now[3][1]} words, {now[3][3]} percent." not in T or not 60<int(now[0][3])<67: bad('the numbers on the page')
    if len(re.findall('[A-Za-z0-9]+',LAWS[2]))!=int(now[0][2]) or "There it's "+now[0][4]+' words, '+str(round(100*int(now[0][4])/int(now[0][2])))+' percent' not in T: bad('the control')
except (KeyError,ValueError,IndexError,TypeError,StopIteration) as x: bad('a cell: '+repr(x)[:90])
for z in Q:
    if z['words'] not in T.replace('**',''): bad(z['id']+' does not stand on the page')
for z in S:
    if z['address']!='-' and '('+z['address']+')' not in Y: bad('source without a link: '+z['source_id'])
    if not re.fullmatch('[0-9a-f]{64}',z['sha256_of_the_saved_file']): bad('hash of '+z['source_id'])
for a in re.findall(r'\]\(([^)\s]+)\)',Y):
    if a.startswith('http'):
        if a not in AD.values() and a not in ['https://github.com/kevinnbass/anthropic-political-money-and-network/tree/main/figures/what_the_37_pages_of_anthropics_own_ai_bill_say']: bad('address '+a)
    elif a!='CARD.png' and not (O/a).exists(): bad('no file '+a)
if '--papers' in sys.argv:
    have={hashlib.sha256(p.read_bytes()).hexdigest():p for p in Path(sys.argv[sys.argv.index('--papers')+1]).rglob('*') if p.is_file()}; G={z['source_id']:have.get(z['sha256_of_the_saved_file']) for z in S}
    for i,p in G.items():
        if not p: bad('no copy of '+i)
    if all(G.values()):
     try:
        def read(i):  # one text a page; the numbers behind the lines of two bills are left out
            p=G[i]; b=p.read_bytes()
            if b[:4]==b'%PDF':
                r=subprocess.run(['pdftotext','-raw',str(p),'-'],capture_output=True,check=True).stdout.decode('utf-8','replace').split('\f')
                return [norm(re.sub(r'(?m) \d{1,2}$','',re.sub(r'(?m)^\d{1,3}$|^.{0,3}S 5856 IS$|^VerDate.*$|^.*with \$\$_JOB.*$|^[Gg]:.*$|^December 3, 2026.*$','',x)) if i in('S6','S7') else x) for x in r]
            t=b.decode('utf-8','replace')
            if b[:1]==b'{':
                out=[]
                def walk(o):
                    if isinstance(o,dict): [out.append(v) if k=='text' and isinstance(v,str) else walk(v) for k,v in o.items()]
                    elif isinstance(o,list): [walk(v) for v in o]
                walk(json.loads(t)); return [norm(' '.join(out))]
            return [norm(html.unescape(re.sub(r'<[^>]+>',' ',re.sub(r'(?is)<(script|style)\b.*?</\1>',' ',t))))]
        R={i:read(i) for i in G}; m=0
        for z in Q:
            w,pg=norm(z['words']),R[z['source_id']]; m+=1
            if z['page']=='-': where=''.join(pg)
            else: a=[int(x) for x in z['page'].split('-')]; where=''.join(pg[a[0]-1:a[-1]])
            if w not in where: bad(z['id']+' is not in the copy of '+z['source_id']+' as the table says')
            if '-' in z['page'][1:] and any(w in x for x in pg): bad(z['id']+' stands on one page')
        for i,w in(('S1','Mr. Obernolte (for himself, Mrs. Trahan'),('S1','July 23, 2026'),('S1',LAWS[0]),('S1',LAWS[2]),('S2',LAWS[1]),('S2','Dec. 30, 2005'),('S3','March 17, 2020'),('S3','any vaccine'),('S3','any diagnostic'),('S4','willful violations are criminal'),('S5','Last edited 9/29/26'),('S6','PROTECTION FOR GOOD-FAITH PERFORMANCE'),('S1','revoke an IVO'),('S11','An IVO shall be immune')):
            m+=1
            if norm(w) not in ''.join(R[i]): bad(i+' does not say: '+w[:80])
        for w in('immune','immunity','liability','lawsuit','misconduct'):  # "willful violations are criminal" above is the control
            m+=1
            if w in ''.join(R['S4']): bad('the summary does say: '+w)
        if ''.join(R['S7']).count('immun')!=2: bad('the word immunity in the bill of Senator Schiff')  # twice, both times that nothing creates it
        if '247d6d' in ''.join(R['S5']): bad('the draft does name the vaccine law')
        print(len(Q),'quotations,',m,'look-ups in the papers')
     except (KeyError,ValueError,TypeError,IndexError,AttributeError,StopIteration,OSError,subprocess.SubprocessError) as x: bad('a paper: '+repr(x)[:120])
print(len(D),'pairs,',len(Q),'quotations,',len(S),'sources')
for x in F[:30]: print('FAULT',x)
print('count: FAIL' if F else 'count: PASS'); sys.exit(1 if F else 0)
