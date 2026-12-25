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
README=["# Four plans to stop dangerous AI, and they're very different. But all four come to the same question: where are the chips?", "All four come from the AI safety world, and each one speaks only for itself. None of them is law. You can read all four online. The page numbers below are those of the PDF. ControlAI's draft prints a number that is one higher, and A Narrow Path one that is two lower.", '| The plan | What stands out in it |', "| [ControlAI's draft law", '| **Up to life in prison** |', "| [MIRI's draft treaty", '| **A Chinese inspector in American data centers** |', "| [PauseAI's proposal", '| **A world agency keeps the superhuman AI** |', '| [A Narrow Path', '| **One lab for the whole world** |', '## What each plan has in it', '- **ControlAI\'s draft law for Congress.** It wants to ban what it calls runaway machine intelligence. Nobody may "', '" such an AI is the result (page 4). Money counts, too, even without that intent: nobody may "', '" (page 4). The draft counts a few early signs of such an AI, too, like one that does AI research by itself, to a substantial extent (page 7). The penalty, page 8: "', 'life". So that\'s the most a court could give, and "any term of years" can be short. Whoever is only reckless would "', '- **MIRI\'s draft treaty for America and China.** Above a certain size it takes two signatures, page 23: "', '" So in America a Chinese inspector would have to sign, and in China an American. How big is that? Page 25: such a "', '" Above a second, higher line it\'s banned, page 23: "', '" There can be exceptions, for medicine or self-driving cars for example, "', '" (page 24)', '- **PauseAI\'s proposal.** "', '" That goes by treaty. If somebody can build a safe superhuman AI later, a new world agency, the AISA, keeps it at first: "', '- **A Narrow Path.** For the most advanced AI there would be "', '" (page 64) The authors are', '(page 1). "', '", says [its own page', '. So the head of ControlAI is one of its four authors.', '## Where are the chips?', '| The plan | Who | What they do | How firm |', "| ControlAI's draft law | the head of the intelligence agencies | watches how much computing power for AI there is, where it is and who owns it | a duty |", "| MIRI's draft treaty | each country, for a body of the treaty | keeps a register with the place, the kind, the number and the serial numbers of the chips in every bigger cluster | a duty |", "| PauseAI's proposal | a new agency of the treaty | has chip location tracking on its list of ways to check | one way of several |", '| A Narrow Path | cloud companies and big data centers | track their chips, for the time being maybe with GPS trackers | a duty, the GPS trackers are a suggestion |', '- **ControlAI,** page 11: "', '" That includes "', '" The one resource that the draft names is computing power for AI, "', '" (page 9) The government would also set limits on how much of it "', '" (page 13)', '- **MIRI,** page 26: "', '" A CCC is a covered chip cluster, "', '" (page 25). "', '" (page 25) Smaller sets of chips stay out of it.', '- **PauseAI,** on how the agency would check: "', '- **A Narrow Path,** page 32: whoever runs cloud services or data centers above a certain size "', '" Page 39: "', '" Until the chips can do that themselves it has an idea for the time in between, companies "', '" (page 40)', '## The chip bill in Congress is something else', 'In December 2026 Congress passed [S. 6088', '. It\'s about chips that go abroad. One way to check in it is "', '". Its reason: "', '". And it says that nothing in that section tells the government to require a mechanism that "', '". We found none of these four plans named in it. It isn\'t a plan to stop AI.', '## What speaks for the four', '- **Their reason isn\'t a small one.** They think that this kind of AI could be the end of all of us. ControlAI writes that it "', '" ([page of the draft', '). A Narrow Path writes that it "', '" (page 3) PauseAI writes of its pause: "', '- **The rules would hit Anthropic, too,** and every other company that builds the biggest AI models. MIRI, page 24: "', '- **They say what it would cost.** MIRI writes that its treaty "', '" (page 2), and that "', '" (page 1)', '- **They printed it all openly.**', '- **The tables:** [the four plans', ', [where are the chips', ', [every quotation', '- **The sources:** [sources.tsv', ', with addresses and SHA-256.', '- **What this page does not show:** [LIMITS.md', '> **Who wrote this.** Claude, which is made by Anthropic, read the four plans and wrote this page. Anthropic would have to live with such rules, too. Please read the plans yourself, the addresses are here.', '## Check it', 'python3 -IB build/count.py --check', 'It holds this page against its tables. Its last line is `count: PASS`. `--papers FOLDER` looks up every quotation in your own copies of the sources, the PDFs by their page. That needs the program `pdftotext`.']
LIMITS=['# What this page does not show', '- **That all AI safety groups want this.** These are four plans. Other groups have other ones, and none of the four signs for the rest.', "- **That one of them is a bill in Congress.** ControlAI's paper is a draft that the group wrote itself. MIRI's is an example of a treaty.", '- **That the chip bill of December 2026 comes from them,** or that it leads to one of them.', "- **That every chip would be on a list.** Only MIRI's plan has a register, and it's for the bigger clusters. In ControlAI's draft the intelligence agencies watch stocks and owners, and we don't know how exactly. In PauseAI's proposal it's one of many ways to check.", "- **That ControlAI's draft is a ban on all AI.** It wants the most dangerous kind banned, and a few other kinds watched and limited.", '- **That somebody would go to prison for building the AI of today.** The draft is about the most dangerous kind and a few early signs of it, and it asks for intent, knowledge or recklessness.', "- **That Anthropic pays for one of these plans or is for it.** We haven't looked into that here.", '- **Whether the plans would work.**', '- **That these are all plans of this kind.** We took four that are printed and that we could read to the last page.']
# who says each quotation, in which source, on which page, and the first 12 signs of the SHA-256 of its words
PLACES=[('S1', 'ControlAI, 5(a)(1)', '8', '9bf83ccc183f'), ('S1', 'ControlAI, 5(a)(2)', '8', '9121616717b0'), ('S1', 'ControlAI, 3(a)(1)', '4', '0e6c8dc87627'), ('S1', 'ControlAI, 3(a)(2)(B)', '4', '3bf77cfe7df2'), ('S1', 'ControlAI, 7(a)', '11', '7f659aac9c23'), ('S1', 'ControlAI, 7(b)(1)(A)', '11', '9ddfddd19268'), ('S1', 'ControlAI, 6(b)', '9', '6ad231256b6a'), ('S1', 'ControlAI, 8(c)(2)', '13', '214b1348ff11'), ('S6', 'ControlAI', '-', '6f4721e065ac'), ('S2', 'MIRI, article IV 2(b)', '23', '04e24805a33a'), ('S2', 'MIRI, article IV 1', '23', 'b7f0c6c44a0a'), ('S2', 'MIRI, article IV 4', '24', '7161cb565111'), ('S2', 'MIRI, note on article IV', '25', '03e7af85daee'), ('S2', 'MIRI, article V 5', '26', '052bf442ab48'), ('S2', 'MIRI, article V 1', '25', 'c194a647cf63'), ('S2', 'MIRI, article V 1', '25', '220fbd106516'), ('S2', 'MIRI, abstract', '1', 'b34d3d40f6c2'), ('S2', 'MIRI, note on article IV', '24', '79162a1ec9e3'), ('S2', 'MIRI', '2', '6c50aeb4d387'), ('S3', 'PauseAI', '-', '8564ad704cc0'), ('S3', 'PauseAI', '-', 'd56cec0bfb1e'), ('S3', 'PauseAI', '-', 'eb8322bed771'), ('S3', 'PauseAI', '-', 'be3d2e81083d'), ('S4', 'A Narrow Path', '64', 'd4d8f4a95d6d'), ('S4', 'A Narrow Path', '32', '82c57b833320'), ('S4', 'A Narrow Path', '39', 'c908e31b2f7e'), ('S4', 'A Narrow Path', '40', 'f3570cd5a0a7'), ('S4', 'A Narrow Path', '3', '7bdf60118216'), ('S4', 'A Narrow Path', '1', '8e2be0acc0a1'), ('S5', 'ControlAI', '-', '4530ddb9d5bb'), ('S7', 'the chip bill', '-', '02fe8ca20e7d'), ('S7', 'the chip bill', '-', '66813b56b892'), ('S7', 'the chip bill', '-', 'd20a42fb9f95')]
# the other tables, cell by cell, and the columns that stand on the page
TABLES={'the_four_plans.tsv': [("ControlAI's draft law", 'Up to life in prison', 'S1'), ("MIRI's draft treaty", 'A Chinese inspector in American data centers', 'S2'), ("PauseAI's proposal", 'A world agency keeps the superhuman AI', 'S3'), ('A Narrow Path', 'One lab for the whole world', 'S4')], 'where_are_the_chips.tsv': [("ControlAI's draft law", 'the head of the intelligence agencies', 'watches how much computing power for AI there is, where it is and who owns it', 'a duty', '11', 'S1'), ("MIRI's draft treaty", 'each country, for a body of the treaty', 'keeps a register with the place, the kind, the number and the serial numbers of the chips in every bigger cluster', 'a duty', '26', 'S2'), ("PauseAI's proposal", 'a new agency of the treaty', 'has chip location tracking on its list of ways to check', 'one way of several', '-', 'S3'), ('A Narrow Path', 'cloud companies and big data centers', 'track their chips, for the time being maybe with GPS trackers', 'a duty, the GPS trackers are a suggestion', '32, 39, 40', 'S4')]}
SHOWN={'the_four_plans.tsv': ['plan', 'what_it_has'], 'where_are_the_chips.tsv': ['plan', 'who', 'what_they_do', 'how_firm']}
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
    if [z['source_id'] for z in S]!=[f'S{i+1}' for i in range(7)] or [z['id'] for z in Q]!=[f'Q{i+1}' for i in range(33)] or any(z['source_id'] not in AD for z in Q): bad('ids')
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
