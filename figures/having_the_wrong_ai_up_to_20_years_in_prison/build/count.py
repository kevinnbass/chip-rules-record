"""Holds this page against its tables.  python3 -IB build/count.py --check
With copies of the sources in a folder: python3 -IB build/count.py --papers FOLDER  (needs pdftotext)"""
import hashlib,html,json,re,subprocess,sys
from pathlib import Path
O=Path(__file__).resolve().parent.parent; F=[]; bad=F.append
def rows(n):
    L=[l.split('\t') for l in (O/n).read_text(encoding='utf-8').rstrip('\n').split('\n')]
    if any(len(r)!=len(L[0]) for r in L): bad(n+': a line with too few or too many cells'); return []
    return [dict(zip(L[0],r)) for r in L[1:]]
# the sentences of the page and of its limits, in their order
README=['# Under a 2026 bill by Bernie Sanders, having the wrong AI could get you up to 20 years in prison', 'The bill is [S. 5493', ', the "', '". Senator Bernie Sanders introduced it on September 23, 2026. By December 25, 2026 it hadn\'t left committee, and it\'s no law.', '|  | Law | The most you could get |', '| Having marijuana, the first time | [federal law in 2015', '| **1 year** |', '| Having the banned AI, "recklessly" | [his bill of 2026', '| **20 years** |', '## What nobody may have', 'Section 9(a), the whole sentence:', '- **Superintelligence** is one half of it. That\'s an AI that "', '", or one that could "', '" (section 3(2)).', '- **The other half is any AI that shows even one of these abilities** (section 3(6)). The bill calls them characteristics that "', '", and the list isn\'t closed.', "|  | The bill's words | In plain words |", '| A | "', '" | does AI research by itself, or speeds it up a lot |', '| B | "', '" | gets into computers without permission |', '| C | "', '" | keeps running when people try to turn it off |', '| D | "', '" | helps with nuclear, chemical or biological weapons |', '| E | "', '" | changes or improves itself |', '| F | "', '" | tricks people or gets out of their control |', "- **There's no size limit in this sentence.** The bill has one, computing power of 10^25 operations, but that's for what it calls advanced systems, in other sections (3(1), 8, 9(d) and 12).", "- **There's no exception for university research.** The only one on research is in section 16: the new department may pay for some on defending computers.", "- **It doesn't say that somebody has to be hurt.**", '- **Is there an AI like that already?** The bill names none. The release of Sanders and Rep. Greg Casar says: "', '" ([release', ') Getting into computers without permission is B on the list.', '## Who would go to prison', '| Who breaks the ban recklessly | What the bill would give | Section |', '| somebody from outside a licensed company | up to 20 years in prison and a fine | 13(a)(3) and 13(b) |', '| somebody who makes the policy at a licensed company | up to 20 years in prison and a fine | 13(a)(2) and 13(b) |', '| everybody else at a licensed company | 10 years without work in the AI industry | 13(c)(1) |', '- Section 13(b), the whole sentence: "', '- A rogue actor sounds like a criminal, but the bill only means somebody from outside, "', '" (13(a)(3)). A covered entity is "', '" (13(a)(1)), so a company with a license.', '- For everybody else at a licensed company it\'s 13(c)(1): "', '- **"Recklessly" isn\'t explained in the bill.** The Supreme Court wrote in 2021, in [Borden v. United States', ', page 8: "', '" the person "', '" attached to what they do, in "', '" from accepted standards. And: "', '## What Sanders said in 2015', 'On October 29, 2015 he spoke in the Senate about marijuana ([Congressional Record', ', page S7620, page 20 of the PDF). "', '" And then:', 'In that year federal law had this for a first time, without an earlier drug conviction: "', '" ([21 U.S.C. 844(a)', ', edition of 2015). States had laws of their own.', '## What speaks for Sanders', '- **He spoke of something else,** of "', '". And in the same speech he said: "', '- **For him this kind of AI threatens all of us.** "', '" His release says that the 20 years are "', '- **20 years is the most.** A court could give less, and somebody would have to prove that a person was reckless.', "- **The bill doesn't name an AI of today,** and it doesn't say if using a chatbot counts as having one.", "- **It's far from a law.** The Senate sent it to its Committee on Commerce, Science, and Transportation on the day it came in, and by Christmas 2026 nothing had happened since ([status file", ', read on December 25, 2026). It ends with the 119th Congress on January 3, 2027.', '- **The tables:** [the two maximums', ', [the list of abilities', ', [who gets what', ', [every quotation', '- **The sources:** [sources.tsv', ', with addresses and SHA-256.', '- **What this page does not show:** [LIMITS.md', '> **Who wrote this.** Claude, which is made by Anthropic, read the bill and the speech and wrote this page. The bill would hit Anthropic, too, and it quotes the head of Anthropic in its findings. Please read it yourself, the addresses are here.', '## Check it', 'python3 -IB build/count.py --check', 'It holds this page against its tables. Its last line is `count: PASS`. `--papers FOLDER` looks up every quotation in your own copies of the sources, the PDFs by their page. That needs the program `pdftotext`.']
LIMITS=['# What this page does not show', "- **That using a chatbot could send you to prison.** The bill bans having an AI of this kind. It doesn't say what counts as having one, and it says nothing on chatbots.", '- **That an AI of today is banned.** The bill names none. A court would have to decide.', "- **What a court would make of the word possess.** The bill doesn't explain it. We read it the way people use it, as having something under your control, on your own computer for example.", '- **That Sanders changed his mind.** In 2015 he spoke about marijuana and what he called relatively minor crimes. He compares this AI with nuclear weapons.', '- **That having marijuana and having such an AI are the same.** The two bars show the most that federal law gave in 2015 for the one and what the bill would give for the other.', '- **What the states had for marijuana in 2015.** The papers here are the federal law, for a first time.', "- **That people who work at AI companies are safe from prison.** That's so only at a company with a license, and only for those who don't make its policy. Before there is a license, everybody would be from outside. That last part is our reading.", "- **That nobody has written about it before.** The 20 years are in Sanders's own release, and others have written about the word possess.", '- **That the bill became law.**']
# who says each quotation, in which source, on which page, and the first 12 signs of the SHA-256 of its words
PLACES=[('S1', 'S. 5493, section 1', '-', '3a899e7f75f8'), ('S1', 'S. 5493, section 9(a)', '-', 'f1c274cb43d8'), ('S1', 'S. 5493, section 3(2)(A)', '-', 'cf30be3e8c3c'), ('S1', 'S. 5493, section 3(2)(B)', '-', 'c04b5e49d31b'), ('S1', 'S. 5493, section 3(6)', '-', '98cd714a9f87'), ('S1', 'S. 5493, section 3(6)(A)', '-', '3879152af135'), ('S1', 'S. 5493, section 3(6)(B)', '-', 'b58a53b25048'), ('S1', 'S. 5493, section 3(6)(C)', '-', '3f518df72f6b'), ('S1', 'S. 5493, section 3(6)(D)', '-', '95638e540e62'), ('S1', 'S. 5493, section 3(6)(E)', '-', 'faeffb80a624'), ('S1', 'S. 5493, section 3(6)(F)', '-', '89d86f634238'), ('S1', 'S. 5493, section 13(b)', '-', '8cf81a95259f'), ('S1', 'S. 5493, section 13(a)(3)', '-', '7842e0b8b4d9'), ('S1', 'S. 5493, section 13(a)(1)', '-', '20502b2b815a'), ('S1', 'S. 5493, section 13(c)(1)', '-', '3288435c0234'), ('S4', 'release of Sanders and Casar', '-', '1024df154f5a'), ('S4', 'Sanders in the release', '-', '95c6caa1c0bf'), ('S4', 'release of Sanders and Casar', '-', '3f52f567b41e'), ('S5', 'Supreme Court', '8', 'a27037eb9ce6'), ('S5', 'Supreme Court', '8', '252ad71456c5'), ('S5', 'Supreme Court', '8', '70d67b86ebf2'), ('S5', 'Supreme Court', '8', '7ef8868afb00'), ('S2', 'Sanders in the Senate', '20', '04eea34fb700'), ('S2', 'Sanders in the Senate', '20', '8aa002285894'), ('S2', 'Sanders in the Senate', '20', '9d5cec2632b6'), ('S2', 'Sanders in the Senate', '20', 'ac91ffd66b49'), ('S3', '21 U.S.C. 844(a)', '-', '74910f55d7f9')]
# the other tables, cell by cell, and the columns that stand on the page
TABLES={'the_list.tsv': [('A', 'The capacity to automate or greatly accelerate the process of artificial intelligence research and development.', 'does AI research by itself, or speeds it up a lot', 'S1'), ('B', 'The capacity to access secured digital or physical infrastructure, such as a computer information system or network, without authorization or in excess of authorized access.', 'gets into computers without permission', 'S1'), ('C', 'The capacity to ensure continued and independent operation notwithstanding attempts to shut down or otherwise hinder operations.', 'keeps running when people try to turn it off', 'S1'), ('D', 'The capacity to uplift the design, production, modification, or procurement of nuclear, chemical, or biological weapons.', 'helps with nuclear, chemical or biological weapons', 'S1'), ('E', 'The capacity to independently modify or enhance its own functions.', 'changes or improves itself', 'S1'), ('F', 'The capacity to scheme, deceive, or otherwise prevent or avoid effective oversight or control by humans.', 'tricks people or gets out of their control', 'S1')], 'the_two_maximums.tsv': [('having marijuana, first time', '21 U.S.C. 844(a), edition of 2015', '1', 'a term of imprisonment of not more than 1 year'), ('"recklessly" having the banned AI', 'S. 5493, section 13(b), September 23, 2026', '20', 'imprisoned for not more than 20 years')], 'who_gets_what.tsv': [('somebody from outside a licensed company', 'up to 20 years in prison and a fine', '13(a)(3) and 13(b)'), ('somebody who makes the policy at a licensed company', 'up to 20 years in prison and a fine', '13(a)(2) and 13(b)'), ('everybody else at a licensed company', '10 years without work in the AI industry', '13(c)(1)')]}
SHOWN={'the_list.tsv': ['letter', 'exact_words', 'in_plain_words', 'source_id'], 'the_two_maximums.tsv': ['most_years', 'exact_words'], 'who_gets_what.tsv': ['who', 'what_the_bill_would_give', 'section']}
# files with their hashes
DATA={}
S=rows('sources.tsv'); Q=rows('tables/quotations.tsv'); T,LI=((O/n).read_text(encoding='utf-8') for n in('README.md','LIMITS.md')); Y=T+LI; AD={z['source_id']:z['address'] for z in S}
fix=str.maketrans({'\u2019':"'",'\u2018':"'",'\u201c':'"','\u201d':'"'}); norm=lambda t:re.sub(r'[\W_]+','',t.translate(fix)).lower()
for name,t,W in(('README.md',T,README),('LIMITS.md',LI,LIMITS)):
    p=0
    for w in W:
        q=t.find(w,p)
        if q<0: bad(name+': missing or out of order: '+w[:90])
        else: p=q+len(w)
try:
    if [z['source_id'] for z in S]!=[f'S{i+1}' for i in range(6)] or [z['id'] for z in Q]!=[f'Q{i+1}' for i in range(27)] or any(z['source_id'] not in AD for z in Q): bad('ids')
    if [(z['source_id'],z['who'],z['page'],hashlib.sha256(z['words'].encode()).hexdigest()[:12]) for z in Q]!=PLACES: bad('who, the page, or the words of a quotation')
    for n,W in TABLES.items():
        G=rows('tables/'+n)
        if [tuple(r.values()) for r in G]!=W: bad('tables/'+n)
        for r in G:
            for c in SHOWN[n]:
                if norm(r[c]) not in norm(Y): bad('tables/'+n+': not on the page: '+r[c][:60])
    if sorted(p.name for p in (O/'tables').iterdir())!=sorted(list(TABLES)+['quotations.tsv']): bad('the list of tables')
    for n,x in DATA.items():
        if hashlib.sha256((O/n).read_bytes()).hexdigest()!=x: bad('changed: '+n)
    pass
except (KeyError,ValueError,IndexError,TypeError,StopIteration,OSError) as x: bad('a cell: '+repr(x)[:90])
for z in Q:
    if z['words'] not in Y: bad(z['id']+' does not stand on the page')
for z in S:
    if z['address']!='-' and '('+z['address']+')' not in Y: bad('source without a link: '+z['source_id'])
    if not re.fullmatch('[0-9a-f]{64}',z['sha256_of_the_saved_file']): bad('hash of '+z['source_id'])
for a in re.findall(r'\]\(([^)\s]+)\)',Y):
    if a.startswith('http'):
        if a not in AD.values() and a not in []: bad('address '+a)
    elif a!='CARD.png' and not (O/a).exists(): bad('no file '+a)
if '--papers' in sys.argv:
    have={hashlib.sha256(p.read_bytes()).hexdigest():p for p in Path(sys.argv[sys.argv.index('--papers')+1]).rglob('*') if p.is_file()}; G={z['source_id']:have.get(z['sha256_of_the_saved_file']) for z in S}
    for i,p in G.items():
        if not p: bad('no copy of '+i)
    if all(G.values()):
     try:
        def read(i):  # {page: text}; '-' is the whole paper
            b=G[i].read_bytes()
            if b[:4]==b'%PDF':
                r=subprocess.run(['pdftotext','-raw',str(G[i]),'-'],capture_output=True,check=True).stdout.decode('utf-8','replace').split('\f')
                d={str(k+1):norm(x) for k,x in enumerate(r)}; d['-']=norm(''.join(r)); return d
            t=b.decode('utf-8','replace')
            if b[:1]==b'{':
                out=[]
                def walk(o):
                    if isinstance(o,dict): [out.append(v) if k=='text' and isinstance(v,str) else walk(v) for k,v in o.items()]
                    elif isinstance(o,list): [walk(v) for v in o]
                walk(json.loads(t)); return {'-':norm(' '.join(out))}
            s=re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',re.sub(r'(?is)<(script|style)\b.*?</\1>',' ',t)))); d={'-':norm(s)}
            m=[(x.start(),x[1]) for x in re.finditer(r'(\d{1,3}) Table of Contents',s)]
            if len(m)>200:  # the prospectus: a page's number stands before the page
                for k,(a,q) in enumerate(m): d[q]=d.get(q,'')+norm(s[a:m[k+1][0] if k+1<len(m) else None])
            return d
        R={i:read(i) for i in G}
        for z in Q:
            d=R[z['source_id']]; a=z['page'].split('-') if z['page']!='-' else ['-']; where=''.join(d.get(str(k),'') for k in range(int(a[0]),int(a[-1])+1)) if a[0].isdigit() else d['-']
            if norm(z['words']) not in where: bad(z['id']+' is not in the copy of '+z['source_id']+' as the table says')
        print(len(Q),'quotations looked up in',len(S),'papers')
     except (KeyError,ValueError,TypeError,IndexError,AttributeError,OSError,subprocess.SubprocessError) as x: bad('a paper: '+repr(x)[:120])
print(len(Q),'quotations,',len(TABLES),'other tables,',len(S),'sources')
for x in F[:30]: print('FAULT',x)
print('count: FAIL' if F else 'count: PASS'); sys.exit(1 if F else 0)
