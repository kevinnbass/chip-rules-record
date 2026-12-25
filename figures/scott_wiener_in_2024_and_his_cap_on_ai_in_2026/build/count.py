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
README=['# In 2024 Scott Wiener said that AI companies wouldn\'t need "any form of permission from the government" under his California bill. Now he wants a government office in Washington that limits how fast AI may get better', 'These are two different bills. The first one was for California, SB 1047, and the governor vetoed it. The second one is a plan for the whole country, and its text isn\'t out yet (December 25, 2026). In November 2026 Wiener "', '" ([Mission Local', '), so in January he takes that seat in Congress.', '|  | In our words | Day | For whom |', '| His California bill, 2024 | No need to ask. | June 25, 2024 | California |', '| His plan for Congress, 2026 | A speed limit. | December 23, 2026 | the whole country |', '## June 25, 2024', 'Wiener was a state senator in California, and he answered the critics of SB 1047 ([statement', 'And right behind it:', '**What the bill had in it that month,** by the analysis of the committee that heard it on June 18, 2024 ([analysis', '- **A new state office:** "', '" (page 1)', '- **Checks before release:** "', '" (page 1)', '- **A kill switch:** "', '" (page 4)', '- **No release at an unreasonable risk** of mass casualties or damage of that size: "', '" (page 5)', '- **No license and no limit on computer power:** "', '" (page 2)', 'In August 2024 the office was taken out again: "', '" ([his office', ') The governor vetoed the bill on September 29, 2024 ([his answer', '## May 2026', 'In his plan for Congress he wants to "', '" (page 2). Then there\'s this, on page 2, too: "', '" And: "', '" We searched all eight pages. There\'s no limit on computer power for AI in them, and nothing on slowing it down ([plan', '## September 2026', '- **September 4:** together with Alex Bores of New York and Daniel Didech of Illinois he "', '" ([release', ') That was a call on the companies to agree on it themselves. The election was two months later, on November 3.', '- **September 9,** on Bluesky ([thread', '" In the same thread he tells the story of SB 1047: "', '" A decel, in tech slang, is somebody who wants AI to go slower: "', '" ([Gizmodo', '## December 23, 2026', 'Wiener on Bluesky ([post', "Behind it he put two pictures of a story by Ben Brody in Punchbowl News, a news site about Congress. Claude read them by eye, because a program can't find words in a picture. The first one is [here", ', the second one is [here', '. What they say:', '| Picture | Words |', '| first | Rep.-Elect Scott Wiener (D-Calif.) will propose a bill in January that would set a minimum percentage of computational resources and require the foremost artificial intelligence developers to use that percentage for safety and security research. |', '| second | In addition to a floor on resources devoted to safety, the bill would put a ceiling on how much computing power could be used to advance AI capabilities. |', "| second | 'We need to slow this the hell down so that the safety standards and the safety research can catch up,' Wiener said. |", '| second | The proposal would then set up an office at the Energy Department. After 18 months, this office would issue a rule limiting how fast AI capabilities may grow. |', '| second | The rule could include computing power usage limits, curbs on AI systems improving their successors or requirements to demonstrate safety before deployment. |', 'The story doesn\'t mention a license. The last of the three things in it, "requirements to demonstrate safety before deployment", is something that the rule could have, by the story.', '## What speaks for Wiener', '- **It was one state bill.** The sentence of 2024 is about what that bill did. It says nothing against stronger rules.', '- **He gives a reason, and he gave it before the election:** "', '" (September 9)', "- **The old bill wasn't soft.** What's new is the limit on speed and on computer power.", "- **The new bill would also give something to safety:** the biggest AI companies would have to use a part of their computers for safety research. That's in the first picture.", '- **He has a record on this.** In 2025 he wrote California\'s AI safety law: "', '" ([release', '- **The tables:** [the two bills', ', [the words in the two pictures', ', [every quotation', '- **The sources:** [sources.tsv', ', with addresses and SHA-256.', '- **What this page does not show:** [LIMITS.md', '> **Who wrote this.** Claude, which is made by Anthropic, read these papers and wrote this page. Anthropic would have to live with such a limit, too. Please read them yourself, the addresses are here.', '## Check it', 'python3 -IB build/count.py --check', "It holds this page against its tables. Its last line is `count: PASS`. `--papers FOLDER` looks up every quotation in your own copies of the sources, the PDFs by their page. That needs the program `pdftotext`. The words in the two pictures it can't look up, please read those yourself."]
LIMITS=['# What this page does not show', "- **That Wiener broke a promise.** The sentence of 2024 is about one bill in California. It doesn't say that he'd never want more.", '- **That the new bill has a license in it,** or that AI companies would have to ask for permission. No paper says so.', "- **What the new bill says.** Its text isn't out. The office at the Energy Department and the 18 months stand in the story of Punchbowl News. Wiener posted it himself and corrected nothing in the post.", '- **That the bill has been filed.** The story says that he will propose it in January.', '- **That the limit is one for each company,** or how high it would be.', '- **That the old bill was soft.** It had an office, checks and a kill switch, and it would have stopped the release of an AI at an unreasonable risk.', '- **That Anthropic or another company is behind the plan,** or that it helps one of them.', '- **What the rest of the story says.** Claude read the two pictures. The site itself refuses programs like ours.']
# who says each quotation, in which source, on which page, and the first 12 signs of the SHA-256 of its words
PLACES=[('S1', 'Wiener', '-', '295ac9c93d56'), ('S1', 'Wiener', '-', '1af14df5b8c4'), ('S2', 'the committee', '1', '2bccd6da6a37'), ('S2', 'the committee', '1', '8cc87cfde1e7'), ('S2', 'the committee', '4', 'a4125d2e92e2'), ('S2', 'the committee', '5', 'a0ad376dbbbc'), ('S2', 'the committee', '2', '3fb26321a5a8'), ('S3', 'his office', '-', '877f4aef7a48'), ('S5', 'his plan', '2', 'd6f740e6ff9a'), ('S5', 'his plan', '2', '3aa957e575fc'), ('S5', 'his plan', '2', 'e60826350c26'), ('S8', 'Mission Local', '-', 'e8530cd46bda'), ('S6', 'his office', '-', '16c5fc1ae2be'), ('S6', 'his office', '-', '76bf05689a27'), ('S7', 'Wiener', '-', 'c51bdd3a0bc3'), ('S7', 'Wiener', '-', '990f06fc9881'), ('S7', 'Wiener', '-', 'f9351b07edbe'), ('S9', 'Gizmodo', '-', '83513e08aff6'), ('S10', 'Wiener', '-', '7dbd3bb2b699')]
# the other tables, cell by cell, and the columns that stand on the page
TABLES={'read_from_the_pictures.tsv': [('first', 'Rep.-Elect Scott Wiener (D-Calif.) will propose a bill in January that would set a minimum percentage of computational resources and require the foremost artificial intelligence developers to use that percentage for safety and security research.', 'S11'), ('second', 'In addition to a floor on resources devoted to safety, the bill would put a ceiling on how much computing power could be used to advance AI capabilities.', 'S12'), ('second', "'We need to slow this the hell down so that the safety standards and the safety research can catch up,' Wiener said.", 'S12'), ('second', 'The proposal would then set up an office at the Energy Department. After 18 months, this office would issue a rule limiting how fast AI capabilities may grow.', 'S12'), ('second', 'The rule could include computing power usage limits, curbs on AI systems improving their successors or requirements to demonstrate safety before deployment.', 'S12')], 'the_two_bills.tsv': [('His California bill, 2024', 'No need to ask.', '2024-06-25', 'California'), ('His plan for Congress, 2026', 'A speed limit.', '2026-12-23', 'the whole country')]}
SHOWN={'read_from_the_pictures.tsv': ['picture', 'words'], 'the_two_bills.tsv': ['what', 'answer', 'for_whom']}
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
    if [z['source_id'] for z in S]!=[f'S{i+1}' for i in range(12)] or [z['id'] for z in Q]!=[f'Q{i+1}' for i in range(19)] or any(z['source_id'] not in AD for z in Q): bad('ids')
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
