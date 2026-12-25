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
README=["# The man who polls voters on three AI chip bills also runs a group that lobbies Congress on the same three. The poll doesn't say so", 'Daniel Colson runs two groups. One is the AI Policy Institute, which does polls on AI. The other one is the AI Policy Network. The institute says so itself, [on the page about its team', 'On June 18, 2026 the institute asked 1,023 likely voters about three bills on AI chips. It had [its headline', 'a week later: "', '## The same three bills', "| | The poll, June 2026 | [The Network's lobbying report, April to June 2026", '| Chip Security Act | 60 percent for, 15 against, 24 not sure | "', '| MATCH Act | 63 percent for, 14 against, 23 not sure | "', '| AI OVERWATCH Act | 66 percent for, 13 against, 21 not sure | "', 'The report says what a group lobbies on. It doesn\'t say if it\'s for or against. It names seven lobbyists, and Colson isn\'t one of them. Two of the seven are former members of Congress, a "', '" and a "', '". The Network spent $188,894 on lobbying in those three months.', '[From July to September', 'it was $543,600, with the same three bills.', 'The report of April to June is signed "', '", July 15, 2026. The polling institute\'s team has a "', '" ([its page for donors', "). It's the same name in two groups with one founder. No paper of the two says in words that it's one person.", "## What the poll's papers say about the Network", 'We had all four papers of the poll searched:', '| Paper | "Network" | "lobby" | "track" | "Chip Security" |', '| [the release', '| 0 | 0 | 0 | 11 |', '| [the questions, 3 pages', '| 0 | 0 | 0 | 4 |', '| [the crosstabs, 24 pages', '| 0 | 0 | 0 | 8 |', '| [the two-pager', '| 0 | 0 | 1 | 3 |', 'At the end of the release the institute says that it does "', '## "Add checks" and "track"', 'This is what the voters heard about the Chip Security Act, question 8 of [the questions', 'And this is the same bill in [the two-pager', 'that the institute made out of the poll:', "The word track isn't in any question. The bill [as it came to the Senate", 'in May 2025 wanted "', '". The House committee [rewrote it', 'on March 26, 2026, three months before the poll. In that version a chip security mechanism can be one of four things: "', '" by an American company, "', '", or something else that shows that a chip "', '". The lobbying report has the Senate bill and the House bill on it. We don\'t say which of the two sentences fits better.', "The three questions on the bills don't say what anybody has against them. Two more questions do set business against national security. On chips 64 percent wanted to restrict sales when that's needed, and 25 percent wanted to help American companies sell more.", 'In December 2026 the institute polled [another bill', ', and "', '". That one got 79 percent.', "## What the polls are for, in the institute's own words", '[Fall of 2023', ', under its poll on Nvidia:', '[May 14, 2026', ', to donors, five weeks before the poll on the three bills:', 'Colson himself in [Vox, September 19, 2023', ', as the institute prints it on its own website:', '## Nvidia, before and after', 'In the fall of 2023 the institute asked 1,050 people about Nvidia. Then they got something to read about the company, and then they were asked again. [Its own sentence', '| Their view of Nvidia | Before | After reading |', '| Favorable | 32 percent | 22 percent |', '| Unfavorable | 10 percent | 44 percent |', 'What they were given to read lies on a page that we can\'t open. The release says what it was about: that Nvidia "', '## Who pays', '[The list of the Survival and Flourishing Fund', 'has three grants for the institute. The source of all three is Jaan Tallinn, who [led the first big round of money for Anthropic', 'in 2021.', '| Round | Source | Dollars |', '| SFF-2025 | Jaan Tallinn | $1,635,000 |', '| SFF-2024 | Jaan Tallinn | $142,000 |', '| Initiative Committee 2024 | Jaan Tallinn | $300,000 |', "Together that's $2,077,000. The fund's list says what it recommended.", 'The institute writes [to its donors', 'that in twelve months it "', '". The two sums in there make $1,635,000, that\'s the grant of 2025.', 'On November 30, 2026 Dario Amodei, the head of Anthropic, [wrote', "It's the same three bills.", '## What speaks for the institute', '- **It says on its own website** that Colson runs the Network, and that the Network lobbies.', '- **The questions are public,** word for word, and so are the tables.', '- **It says that it did the poll itself.**', "- **It told the readers of the Nvidia poll** that people had read something in between. That's a normal way to test an argument.", '- **In December it gave both sides,** and the majority was large there, too.', '- **Two groups are two groups.** One does polls and research, the other one lobbies.', '- **The tables:** [the three bills', ', [the search', ', [Nvidia', ', [the grants', ', [every quotation', '- **The sources:** [sources.tsv', ', with addresses and SHA-256.', '- **What this page does not show:** [LIMITS.md', "> **Who wrote this.** Claude, which is made by Anthropic, read the papers and wrote this page. Anthropic's head wants the three bills, too. Please open the lobbying report yourself, it's short.", '## Check it', 'python3 -IB build/count.py --check', 'It holds this page against its tables. Its last line is `count: PASS`. `--papers FOLDER` looks up every quotation in your own copies of the sources.']
LIMITS=['# What this page does not show', '- **That a number of the poll is wrong.** Nothing here says so. Other polls find majorities for limits on chips, too.', "- **That the Network lobbies for the bills.** Its report only says that it lobbies on them. Its own website shuts out Claude, so we haven't read it.", "- **That Colson is a lobbyist.** The report doesn't have his name.", "- **That Tallinn or Anthropic asked for the poll,** paid for this one or knew of it. The grants are for the institute as a whole. Tallinn's name is on the list with the rounds of 2024 and 2025. For the Nvidia poll of 2023 we have no paper on who paid.", "- **That the institute keeps the Network to itself.** It's on its website. It isn't in the four papers of this poll.", "- **What the people of 2023 read about Nvidia.** We couldn't open that page.", "- **Which version of the Chip Security Act the two sentences are about.** The poll doesn't say.", '- **That Jeff Starr and', 'are one person.** The name and the two groups fit. No paper says it in words.']
# who says each quotation, in which source, on which page, and the first 12 signs of the SHA-256 of its words
PLACES=[('S5', 'the AI Policy Institute', '-', '90f8c7712acc'), ('S1', 'the AI Policy Institute', '-', '057a02a63495'), ('S1', 'the AI Policy Institute', '-', '40bfb5c996af'), ('S6', 'the lobbying report', '-', '86c924607f9a'), ('S6', 'the lobbying report', '-', 'caa44ba4a32f'), ('S6', 'the lobbying report', '-', 'e37f67c5b85a'), ('S6', 'the lobbying report, the signature', '-', '0ef5e266bf9f'), ('S6', 'the lobbying report', '-', '851c3b7f8adf'), ('S6', 'the lobbying report', '-', 'd5cdf90a5711'), ('S8', 'the AI Policy Institute', '-', '52d9d4b8fe5b'), ('S2', 'question 8', '2', '9a8bc984fb12'), ('S4', 'the two-pager', '1', '9651960182b1'), ('S9', 'S. 1705', '-', 'a81c07622d7b'), ('S10', 'H.R. 3447, section 3(2)', '3', 'f30f0e8dc208'), ('S10', 'H.R. 3447, section 3(2)', '3', 'de007682701e'), ('S10', 'H.R. 3447, section 3(2)', '4', '297dfcdc2f1e'), ('S10', 'H.R. 3447, section 3(2)', '4', '7cd6de918802'), ('S11', 'the AI Policy Institute', '-', 'aef25043be66'), ('S12', 'the AI Policy Institute', '-', '0d859975f44d'), ('S12', 'the AI Policy Institute', '-', 'd84f142e8379'), ('S12', 'the AI Policy Institute', '-', '016a012ea98c'), ('S12', 'the AI Policy Institute', '-', 'a168c7536723'), ('S8', 'the AI Policy Institute', '-', 'f3bf54d21749'), ('S8', 'the AI Policy Institute', '-', '21cab20a06f9'), ('S13', 'Daniel Colson', '-', '53e0eb6c2d93'), ('S13', 'Daniel Colson', '-', '77cc5b4e0184'), ('S16', 'Dario Amodei', '-', 'b90a3afcfd65')]
# the other tables, cell by cell, and the columns that stand on the page
TABLES={'the_grants.tsv': [('SFF-2025', 'Jaan Tallinn', 'AI Policy Institute (AIPI)', '1635000'), ('SFF-2024', 'Jaan Tallinn', 'The AI Policy Institute', '142000'), ('Initiative Committee 2024', 'Jaan Tallinn', 'AI Policy Institute', '300000')], 'the_nvidia_poll.tsv': [('favorable', '32', '22'), ('unfavorable', '10', '44')], 'the_search.tsv': [('the release', 'S1', '0', '0', '0', '11'), ('the questions, 3 pages', 'S2', '0', '0', '0', '4'), ('the crosstabs, 24 pages', 'S3', '0', '0', '0', '8'), ('the two-pager', 'S4', '0', '0', '1', '3')], 'the_three_bills.tsv': [('Chip Security Act', '60', '15', '24', 'Chip Security Act(S. 1705H.R. 3447)'), ('MATCH Act', '63', '14', '23', 'MATCH Act (H.R. 8170, S. 4281)'), ('AI OVERWATCH Act', '66', '13', '21', 'Overwatch (H.R. 6875, S.4456)')]}
SHOWN={'the_grants.tsv': ['round', 'source', 'dollars'], 'the_nvidia_poll.tsv': ['what', 'before', 'after'], 'the_search.tsv': ['paper', 'source_id', 'Network', 'lobby', 'track', 'Chip_Security'], 'the_three_bills.tsv': ['bill', 'percent_for', 'percent_against', 'percent_not_sure', 'words_on_the_lobbying_report']}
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
    if [z['source_id'] for z in S]!=[f'S{i+1}' for i in range(16)] or [z['id'] for z in Q]!=[f'Q{i+1}' for i in range(27)] or any(z['source_id'] not in AD for z in Q): bad('ids')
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
