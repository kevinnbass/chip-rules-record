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
README=["# As written, a 2026 bill in Congress would shut down the main supercomputer that's used to check America's nuclear weapons", 'The bill is [H.R. 9939', ', the "', '". Rep. Rashida Tlaib, a Democrat from Michigan, introduced it on July 23, 2026. It doesn\'t name the machine. But El Capitan, at the Lawrence Livermore National Laboratory in California, fits the bill\'s definition. That\'s our reading, and no court has looked at it.', '|  | Megawatts |', "| The bill's line for a data center with liquid cooling | more than **20** |", '| El Capitan at its peak | about **30** |', '## Step by step', "| Question | The bill's words | El Capitan |", '| Is it on federal land? | "', '" | yes, Livermore has two federally owned sites |', '| More than 20 megawatts? | "', '" | yes, about 30 at peak |', '| And cooled with liquid? | "', '" | yes, with water |', '- **What would happen to it.** Section 2(a)(1): "', '" And section 2(b), not later than 30 days after the bill becomes law, each agency shall "', '" and "', '" of it. There\'s no last day for the removal.', '- **Older laws don\'t help.** Section 2(a) starts with "', '- **The second way to count as an AI data center doesn\'t ask about AI.** The first one does: "', '". Between the two stands an "or".', '## The machine', '- **What it\'s for.** Livermore writes: "', '" ([its page', ') Its fact sheet calls it "', '" ([fact sheet', ', page 1). The word main in our title stands for flagship.', '- **Why it\'s done by computer.** The National Nuclear Security Administration writes that the work began "', '" ([release', '- **What it needs.** "', '" ([its page', ') In a table on the same page the peak is higher: "', '- **How it\'s cooled.** Livermore calls it "', '", with "', '" ([June 3, 2026', '- **Whose land it is.** "', '" ([Energy Department, February 20, 2024', '## Los Alamos', 'Los Alamos has a supercomputer with the name Venado. "', '" ([November 16, 2026', ') Those are the three nuclear weapons labs. No paper here says how much power it needs. If this is AI "at scale", it would fall under the bill the first way. The bill doesn\'t say what that means. The land there is federal, too: "', '" ([Energy Department, 2026', ', page 9 of the PDF)', "## What the bill leaves out, and what it doesn't", '- **One kind of land is left out,** "', '" (section 2(d)(4)(B)). Everything else is in: "', '" (2(d)(4)(A)).', "- **These words aren't in the bill:** nuclear, laboratory, national security, research, exempt, waiver.", '## What Tlaib said', '- **On the House floor, July 21, 2026:** "', '" Before that: "', '" And after it: "', '" ([Congressional Record', ', page H4694)', '- **In the release:** "', '" ([release', ') The department\'s own list of April 2025 has 16 places. Five of them work on nuclear weapons: Los Alamos, Sandia, the Savannah River Site, Pantex and Kansas City. On Pantex it says: "', '" ([Federal Register', ") Livermore isn't one of the 16.", '- **Neither the speech nor the release says a word on the supercomputers that the labs have already.** We searched both.', "## What speaks for the bill's side", '- **It\'s aimed at something else,** at Big Tech and the government\'s plans for huge new data centers. "', '" ([Congressional Record', ', page H4694)', "- **The name helps a judge.** The defined words are Artificial Intelligence Data Center. A judge may say that a machine for simulations isn't meant.", "- **It's far from a law.** It went to the House Committee on Natural Resources on July 23, 2026, and by December 25, 2026 the committee had done nothing with it. Four more members signed on later, two on August 3, one on September 10 and one on September 15 ([status file", ', read on December 25, 2026). It ends with the 119th Congress on January 3, 2027.', '- **It wasn\'t forgotten, either.** About 160 groups wrote to Congress on November 5, 2026: "', '" ([letter', ', page 2). The letter speaks of data centers for AI and names no lab.', '- **The tables:** [20 and 30 megawatts', ', [step by step', ', [the 16 places', ', [every quotation', '- **The sources:** [sources.tsv', ', with addresses and SHA-256.', '- **What this page does not show:** [LIMITS.md', "> **Who wrote this.** Claude, which is made by Anthropic, read the bill and the lab's pages and wrote this page. AI companies would be hit by this bill, too. Please read it yourself, the addresses are here.", '## Check it', 'python3 -IB build/count.py --check', 'It holds this page against its tables. Its last line is `count: PASS`. `--papers FOLDER` looks up every quotation in your own copies of the sources, the PDFs by their page. That needs the program `pdftotext`.']
LIMITS=['# What this page does not show', '- **That Tlaib wants to shut down a weapons lab,** or that anybody told Tlaib about this machine. The speech and the release are about Big Tech and new data centers.', "- **That a court, a lawyer or an agency reads the bill like this.** It's our reading of the words.", '- **That El Capitan would be gone after 30 days.** The bill gives 30 days to stop it and to start the removal.', '- **That the machine controls the weapons.** It runs simulations.', "- **That it's the only supercomputer for this work,** or the fastest in the world today.", '- **That El Capitan is an AI data center in the usual sense.** It fits the second half of the definition, by power and cooling.', '- **How much power it draws on a normal day.** The lab gives about 30 megawatts at peak in one place and about 35 in another. Both are above 20.', '- **That Venado falls under the bill.** No paper here gives its power, and the bill doesn\'t explain "at scale".', '- **That the bill moved.** By December 25, 2026 the committee had done nothing with it. Four members signed on in August and September, and all ten who were on it are Democrats.', "- **That nobody has seen this before us.** No paper here shows if somebody wrote it before."]
# who says each quotation, in which source, on which page, and the first 12 signs of the SHA-256 of its words
PLACES=[('S1', 'H.R. 9939, section 1', '-', '66185f3aa7d8'), ('S1', 'H.R. 9939, section 2(a)(1)', '-', 'cfbd2f9cabad'), ('S1', 'H.R. 9939, section 2(b)(1)', '-', '46bc698d716d'), ('S1', 'H.R. 9939, section 2(b)(2)', '-', '80bd0a70f678'), ('S1', 'H.R. 9939, section 2(a)', '-', 'a021b2db7ad7'), ('S1', 'H.R. 9939, section 2(d)(2)(C)(i)', '-', '7f934a796413'), ('S1', 'H.R. 9939, section 2(d)(4)(B)', '-', '5e5072937e20'), ('S1', 'H.R. 9939, section 2(d)(4)(A)', '-', '9ee40e16fe61'), ('S1', 'H.R. 9939, section 2(d)(2)(C)(ii)(I)', '-', '2ba461ffa567'), ('S1', 'H.R. 9939, section 2(d)(2)(C)(ii)(II)(bb)', '-', '9a720dd5808b'), ('S2', 'Livermore', '-', 'efe4a9ad6ad4'), ('S2', 'Livermore', '-', '7ddf7d6f4c79'), ('S2', 'Livermore', '-', '0bb469ab1a33'), ('S3', 'Livermore', '1', '27ede4dcbd68'), ('S4', 'Livermore', '-', '054cf2a597f7'), ('S4', 'Livermore', '-', 'd42076f6d6a1'), ('S5', 'National Nuclear Security Administration', '-', 'd1f2cdae47b9'), ('S6', 'Energy Department', '-', '66e6d16f5c31'), ('S7', 'Los Alamos', '-', '0208f5d53ac8'), ('S8', 'Energy Department', '9', '18f0c1ecced3'), ('S9', 'Tlaib in the House', '-', 'e02a993947dc'), ('S9', 'Tlaib in the House', '-', '504b7b2647b0'), ('S9', 'Tlaib in the House', '-', 'c5ca1d05ecfc'), ('S9', 'Tlaib in the House', '-', '77fc49767602'), ('S10', 'release of Tlaib', '-', '71c3da4e60d4'), ('S11', 'Energy Department', '-', 'b81c1dcd5f3b'), ('S12', 'the letter', '2', '68ac91a7079e')]
# the other tables, cell by cell, and the columns that stand on the page
TABLES={'step_by_step.tsv': [('Is it on federal land?', 'all land owned or managed by the United States, including land under the jurisdiction of the Department of Defense', 'yes, Livermore has two federally owned sites'), ('More than 20 megawatts?', 'have a maximum rated power capacity or total peak power load in excess of 20 megawatts', 'yes, about 30 at peak'), ('And cooled with liquid?', 'utilize cooling systems that circulate liquid to individual hardware components', 'yes, with water')], 'the_16_places.tsv': [('1', 'Idaho National Laboratory'), ('2', 'Paducah Gaseous Diffusion Plant'), ('3', 'Portsmouth Gaseous Diffusion Plant'), ('4', 'Argonne National Laboratory'), ('5', 'Brookhaven National Laboratory'), ('6', 'Fermi National Accelerator Laboratory'), ('7', 'National Energy Technology Laboratory'), ('8', 'National Renewable Energy Laboratory'), ('9', 'Oak Ridge National Laboratory'), ('10', 'Pacific Northwest National Laboratory'), ('11', 'Princeton Plasma Physics Laboratory'), ('12', 'Los Alamos National Laboratory'), ('13', 'Sandia National Laboratories'), ('14', 'Savannah River Site'), ('15', 'Pantex Plant'), ('16', 'Kansas City National Security Campus')], 'twenty_and_thirty.tsv': [("the bill's line for a data center with liquid cooling", '20', 'a maximum rated power capacity or total peak power load in excess of 20 megawatts', 'H.R. 9939, section 2(d)(2)(C)(ii)'), ('El Capitan at its peak', '30', 'El Capitan requires about 30 megawatts (MW) of energy to run at peak', 'Lawrence Livermore National Laboratory')]}
SHOWN={'step_by_step.tsv': ['question', 'the_bills_words', 'el_capitan'], 'the_16_places.tsv': [], 'twenty_and_thirty.tsv': ['what', 'megawatts', 'exact_words']}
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
    if [z['source_id'] for z in S]!=[f'S{i+1}' for i in range(13)] or [z['id'] for z in Q]!=[f'Q{i+1}' for i in range(27)] or any(z['source_id'] not in AD for z in Q): bad('ids')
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
