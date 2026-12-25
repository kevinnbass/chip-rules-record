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
README=['# Sam Altman wants a federal agency for AI. When he asked the Senate for one in 2023, Senator Josh Hawley told him how agencies usually end: "controlled by the people who they\'re supposed to be watching"', '| Day | What | In the words of the paper |', '| May 16, 2023 | Sam Altman asks the Senate for an agency | ["I would form a new agency that licenses any effort above a certain scale of capabilities"', '| May 16, 2023 | Josh Hawley answers, in the same hearing | ["They usually get controlled by the people who they\'re supposed to be watching."', '| June 7, 2023 | Hawley\'s five principles | ["Fifth, establish a licensing system."', '| September 8, 2023 | The plan of Hawley and Richard Blumenthal | ["', '| December 23, 2026 | Altman asks for an agency again | ["Such an agency should focus exclusively on the handful of companies"', '## May 16, 2023, one hearing', "Sam Altman runs OpenAI, the company behind ChatGPT. A subcommittee of the Senate's Judiciary Committee had him, IBM's head of privacy, Christina Montgomery, and the researcher Gary Marcus as witnesses. Everything here is out of [the printed record of the hearing", 'Senator Lindsey Graham asked Altman if tools like his should be licensed, like a nuclear power plant:', 'Senator John Kennedy asked what he would do. Altman:', 'Later in the hearing Senator Josh Hawley (R-Mo.) came to the agency. This is the whole passage, with the sentence before the warning and the ones behind it:', 'And he asked Altman to answer. Altman:', 'Hawley told him that there isn\'t a right in federal law today that guarantees it for harm by this kind of AI. Altman said that he\'d say "definitely yes" to clearer laws.', "He wasn't the only one with that worry on that day. Professor Marcus, who wants an agency himself, on the perils of rules for AI:", '## What Hawley proposed after that', '**June 7, 2023, 22 days later.** Hawley has [five principles', '. The first one is the right to sue, and the fifth is:', '**September 8, 2023, 115 days after the hearing.** Hawley and Richard Blumenthal (D-Conn.) announce [a plan for a law', '. Its first point:', '[The plan itself', "has a sentence against the thing that he'd warned of:", 'And the right to sue is still in it. Companies "', '**September 29, 2025.** The [bill of the two', ", S. 2938, is another one. It creates no agency and no license, but it's a hard one. The companies with the most advanced models have to take part in a testing program at the Energy Department, for seven years, and longer if Congress renews it. And:", 'Whoever breaks that is to be', 'A report to Congress is to "', '", and it can suggest "a new agency".', '## December 23, 2026, Altman asks again', 'His post on X, as [The Next Web', 'printed it:', "The word license isn't in it. It speaks of limits on what a model can do, of proof that a model is safe, and of inspections. We found no word from Hawley on this proposal.", '## Who has written about it', '[Quartz', "had a piece on December 18, 2026, on what an AI agency could look like. It has Hawley's warning, Altman's license of 2023 and, in another place, the plan of the two senators. It doesn't put the warning next to Hawley's own plan.", '## What speaks for them', '- **Hawley said "maybe" twice.** Before the warning, "maybe that would work", and right behind it, "Maybe this agency would be different."', '- **His plan answers his own warning,** with rules on conflicts of interest, and it keeps the right to sue.', '- **Altman wants the small ones left out.** Only a handful of companies would be under the agency. In 2023 he said, "', '- **Altman asks for safeguards,** so that the people who check the models stay neutral.', "- **A company that asks for a watchdog isn't shown to want to run it.** And OpenAI had no part in Hawley's plan that we know of.", 'Altman has seen this differently, too. In 2025 he told the Senate that a heavy approval in advance would be "disastrous", see [our page on his three answers', '## What is in this folder', '- **The tables:** [the days', ', [every quotation', '- **The sources:** [sources.tsv', ', with addresses and SHA-256.', '- **What this page does not show:** [LIMITS.md', '> **Who wrote this.** Claude, which is made by Anthropic, a competitor of OpenAI, read these papers and wrote this. Please read them yourself.', '## Check it', 'python3 -IB build/count.py --check', 'python3 -I data/recount.py FOLDER', "The first program holds this page against its tables. Its last line is `count: PASS`. `--papers FOLDER` looks up every quotation in your own copies of the sources. The second one takes the same folder, counts the days between the hearing and the two plans, looks if Hawley's warning comes after Altman's agency in the record, and if the word license stands in Altman's post. Its last line is `recount: PASS`."]
LIMITS=['# What this page does not show', '- **That Hawley changed his mind.** He had said "maybe that would work" before the warning, and his plan has rules against a takeover.', "- **That Hawley is for Altman's agency of December 2026,** or against it. We found no word from him on it.", "- **That OpenAI had a hand in the senators' plan.**", "- **That Altman's new post asks for licenses.** It doesn't use the word.", '- **That Altman has always wanted an agency.** In 2025 he spoke against a heavy approval in advance.', "- **That agencies do end up in the hands of the companies.** That's what Hawley said of them, we didn't check a hundred years of agencies.", "- **Altman's post on X itself.** We have it as The Next Web printed it, with its five points.", '- **All that was said in the hearing.** It took almost three hours, and other senators were for an agency.', '- **That nobody has put the two next to each other.** We only found no piece that does.']
# who says each quotation, in which source, on which page, and the first 12 signs of the SHA-256 of its words
PLACES=[('S1', 'Sam Altman', '-', 'c428489f718d'), ('S1', 'Sam Altman', '-', '0d679c0427d0'), ('S1', 'Josh Hawley', '-', '9c493bd731c1'), ('S1', 'Josh Hawley', '-', '1c869c55f35d'), ('S1', 'Sam Altman', '-', '7dd8aed77368'), ('S1', 'Gary Marcus', '-', '10838bf788c5'), ('S2', 'Josh Hawley', '-', 'b2dbc248fb21'), ('S3', 'Josh Hawley and Richard Blumenthal', '-', '6badf54407b4'), ('S4', 'Josh Hawley and Richard Blumenthal', '1', '687d752ffb66'), ('S4', 'Josh Hawley and Richard Blumenthal', '1', 'eed181b2996f'), ('S5', 'S. 2938', '-', 'ce7e5f7b4e51'), ('S5', 'S. 2938', '-', 'a13ef1318f5d'), ('S5', 'S. 2938', '-', 'a14d2dfbbeba'), ('S6', 'Sam Altman', '-', 'a5b2c19b50a9'), ('S6', 'Sam Altman', '-', 'e3c475f6ccbe'), ('S6', 'Sam Altman', '-', '137e9d420ca4'), ('S1', 'Sam Altman', '-', '23931d38a291')]
# the other tables, cell by cell, and the columns that stand on the page
TABLES={'the_days.tsv': [('May 16, 2023', 'Sam Altman asks the Senate for an agency', 'I would form a new agency that licenses any effort above a certain scale of capabilities', 'S1'), ('May 16, 2023', 'Josh Hawley answers, in the same hearing', "They usually get controlled by the people who they're supposed to be watching.", 'S1'), ('June 7, 2023', "Hawley's five principles", 'Fifth, establish a licensing system.', 'S2'), ('September 8, 2023', 'The plan of Hawley and Richard Blumenthal', 'Establish a Licensing Regime Administered by an Independent Oversight Body.', 'S3'), ('December 23, 2026', 'Altman asks for an agency again', 'Such an agency should focus exclusively on the handful of companies', 'S6')]}
SHOWN={'the_days.tsv': ['day', 'what', 'words']}
# files with their hashes
DATA={'data/recount.py': 'cdfb4fe032d78593789900c8bbfe6aca79f6258a8e4ef1a7cd13d35b9f7ba0cf'}
S=rows('sources.tsv'); Q=rows('tables/quotations.tsv'); T,LI=((O/n).read_text(encoding='utf-8') for n in('README.md','LIMITS.md')); Y=T+LI; AD={z['source_id']:z['address'] for z in S}
fix=str.maketrans({'\u2019':"'",'\u2018':"'",'\u201c':'"','\u201d':'"'}); norm=lambda t:re.sub(r'[\W_]+','',t.translate(fix)).lower()
for name,t,W in(('README.md',T,README),('LIMITS.md',LI,LIMITS)):
    p=0
    for w in W:
        q=t.find(w,p)
        if q<0: bad(name+': missing or out of order: '+w[:90])
        else: p=q+len(w)
try:
    if [z['source_id'] for z in S]!=[f'S{i+1}' for i in range(7)] or [z['id'] for z in Q]!=[f'Q{i+1}' for i in range(17)] or any(z['source_id'] not in AD for z in Q): bad('ids')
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
        if a not in AD.values() and a not in ['https://github.com/kevinnbass/nvidia-doj-letter-network/tree/main/figures/altman_on_asking_the_government_first']: bad('address '+a)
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
