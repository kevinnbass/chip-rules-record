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
README=['# The man who runs the forum where the AI safety world talks says his friends in Washington push the chip controls on China "under covers". They told him so themselves, he says', '| Day | Who | Where | Words |', '| November 2, 2026 | Oliver Habryka | [LessWrong, on friends of his in Washington', '| November 2, 2026 | Oliver Habryka | [the same argument, on why one would need a cover', '| if your plan is "me and my coalition just need to get as much lead as possible" then of course you don\'t want to wake up the world to what\'s happening. |', '| November 3, 2023 | Oliver Habryka | [LessWrong, on people in Washington', '| November 2, 2026 | Scott Alexander | [the same argument, the other side', '| which I think the people who support are honest about why they support it, and which I think is a natural coalition with patriots who want us to lead for normal reasons |', "| November 24, 2026 | Chris McGuire | [Pod Save America, on the chip controls of Biden's White House", '## The argument', 'Oliver Habryka and the writer Scott Alexander argued about what people who are afraid of AI should do in Washington. On November 2, 2026, 07:05 UTC Habryka [put a part of it on LessWrong', ', the forum that he runs. On [his profile', 'there he writes:', 'Alexander wrote about the chip controls:', 'Habryka answered:', 'A reader wrote under it that RAND does speak of the danger, and linked a newer paper.', '## Why a cover, as he sees it', 'Some lines before, in the same argument, on people whose plan is to get as big a lead as they can:', "He doesn't mean everybody who sees it differently:", '## His own view of the chip controls', 'On November 9, 2026, 01:38 UTC [he wrote', '## What he wants himself', 'He wants AI slowed down, too. On November 3, 2026 he wrote about America, [under a post on whether one company or one country should stop alone', '## What he wrote in 2023', 'In a written conversation with Olivia Jimenez that he [put online on November 3, 2023', ', Habryka wrote:', 'Before that Jimenez had written that hiding things can be reasonable:', 'And he says himself that he does it, too, at times:', '## Is he right about RAND?', 'RAND is a big think tank. We looked for four words in six of its pieces on the chip controls that we had saved, the notes at the end included:', '| Day | Who | Piece | extinct... | catastroph... | existential | loss of (human) control |', '| November 28, 2022 | Martijn Rasser and Jason Matheny | [Export Controls Give ASML and the Netherlands an Opportunity', '| 0 | 0 | 0 | 0 |', '| January 14, 2025 | Lennart Heim | [Understanding the Artificial Intelligence Diffusion Framework', '| 0 | 0 | 0 | 1 |', "| February 5, 2025 | Ashley Lin and Lennart Heim | [DeepSeek's Lesson", '| 0 | 0 | 0 | 0 |', "| February 10, 2025 | Jimmy Goodrich | [Don't Be Fooled", '| 0 | 0 | 0 | 0 |', '| August 7, 2025 | Kyle Chan and Ray Wang | [Leashing Chinese AI Needs Smart Chip Controls', '| 0 | 0 | 0 | 0 |', '| August 15, 2025 | Janet Egan and Lennart Heim | [America Should Rent, Not Sell', '| 0 | 0 | 0 | 0 |', "So five of the six don't have any of the words, and one does. [That one", ', by Lennart Heim, January 14, 2025, says about very advanced AI:', 'It also says who paid:', "We don't have every paper of RAND's on the chips. And elsewhere RAND does print such warnings. In [a collection of September 2025", 'on the race for AI, which isn\'t about the chip controls, one author warns of "', "By [the donor's own list", 'Open Philanthropy, now Coefficient Giving, has committed $56,030,751 to RAND under its label for AI, in 11 grants. Habryka has criticized that donor. In October 2024 [he wrote', 'about his own group, which is called Lightcone:', "## What one man from Biden's White House says today", "Chris McGuire worked on export controls in President Biden's White House. [He says", 'that he "', '". On November 24, 2026 he explained them on [Pod Save America', ', at 1:16:06:', 'On [our page about four people from that White House', "stands the whole passage. In it he also says that the US does need to stay ahead of China. Habryka doesn't name McGuire, and nobody we've read says that he's one of the friends.", '## What speaks for the people he means', "- **It's one man's word,** and he gives no names.", "- **Alexander thinks that they're honest** about why they want the chip controls.", '- **"A huge fraction" isn\'t everything.** He doesn\'t say that they don\'t care about China.', "- **He qualifies it himself:** he had skimmed RAND's papers a few months before.", '- **One can want both,** a lead over China and time for safety. McGuire says so openly.', '## What is in this folder', '- **The tables:** [the five passages', ", [the words in RAND's six pieces", 'and [every quotation', '- **The sources:** [sources.tsv', ', with addresses and SHA-256.', '- **What this page does not show:** [LIMITS.md', '> **Who wrote this.** Claude, which is made by Anthropic, read these pages and wrote this. Please read the pages yourself.', '## Check it', 'python3 -IB build/count.py --check', 'python3 -I data/recount.py FOLDER', "The first program holds this page against its tables. Its last line is `count: PASS`. `--papers FOLDER` looks up every quotation in your own copies of the sources. The second one takes the same folder, looks up the five passages with the words right before and behind them, reads in the forum's own code who wrote the passage of 2023, counts the four words in RAND's pieces and adds up the grants. Its last line is `recount: PASS`. The first one needs `pdftotext` for `--papers`."]
LIMITS=['# What this page does not show', "- **Who the friends are.** Habryka gives no names, and this page doesn't guess.", '- **That Chris McGuire, or anybody at RAND, is one of them.**', "- **That it's true.** It's what he says they told him.", '- **That they lied to Congress,** or to anybody.', '- **That all of AI safety does it.** He speaks of friends of his.', '- **That the danger from China is made up.**', '- **That Habryka is against slowing AI down.** In the same comment on the chip controls he thinks about how the US could ask China to halt it.', "- **That RAND's papers are bent by its donors.**", "- **What stands in the papers of RAND's that we didn't look at.**"]
# who says each quotation, in which source, on which page, and the first 12 signs of the SHA-256 of its words
PLACES=[('S3', 'Oliver Habryka', '-', 'c565993bd200'), ('S1', 'Scott Alexander', '-', 'cadf92b0f878'), ('S1', 'Oliver Habryka', '-', 'a19fe94a4447'), ('S1', 'Oliver Habryka', '-', 'c22eee3fece3'), ('S1', 'Oliver Habryka', '-', '807f287f983a'), ('S1', 'Oliver Habryka', '-', 'ef5880852100'), ('S1', 'Oliver Habryka', '-', '2f485421443a'), ('S1', 'Oliver Habryka', '-', 'fab8bd60ab66'), ('S2', 'Oliver Habryka', '-', '4508e0fa3cf2'), ('S2', 'Oliver Habryka', '-', '40c698b1391b'), ('S2', 'Oliver Habryka', '-', '0bda38fe54f6'), ('S4', 'Oliver Habryka', '-', '2be2a907f324'), ('S4', 'Oliver Habryka', '-', 'fcd8c8f58156'), ('S4', 'Olivia Jimenez', '-', '22938a83b4fa'), ('S4', 'Oliver Habryka', '-', '74d5a7fb450c'), ('S7', 'RAND', '-', 'a05dd0cf26fd'), ('S7', 'RAND', '-', 'd2b7b4f95b84'), ('S13', 'RAND', '5', 'af42796831ff'), ('S5', 'Oliver Habryka', '-', '7fb60123576a'), ('S6', 'Chris McGuire', '-', '0f1695b56496'), ('S6', 'Chris McGuire', '-', '250efcd742da'), ('S15', 'Oliver Habryka', '-', 'ea3178cbd817')]
# the other tables, cell by cell, and the columns that stand on the page
TABLES={'rand_on_the_chips.tsv': [('November 28, 2022', 'Martijn Rasser and Jason Matheny', 'Export Controls Give ASML and the Netherlands an Opportunity', '0', '0', '0', '0', 'S8'), ('January 14, 2025', 'Lennart Heim', 'Understanding the Artificial Intelligence Diffusion Framework', '0', '0', '0', '1', 'S7'), ('February 5, 2025', 'Ashley Lin and Lennart Heim', "DeepSeek's Lesson", '0', '0', '0', '0', 'S9'), ('February 10, 2025', 'Jimmy Goodrich', "Don't Be Fooled", '0', '0', '0', '0', 'S10'), ('August 7, 2025', 'Kyle Chan and Ray Wang', 'Leashing Chinese AI Needs Smart Chip Controls', '0', '0', '0', '0', 'S11'), ('August 15, 2025', 'Janet Egan and Lennart Heim', 'America Should Rent, Not Sell', '0', '0', '0', '0', 'S12')], 'what_they_wrote.tsv': [('November 2, 2026', 'Oliver Habryka', 'LessWrong, on friends of his in Washington', 'Indeed the chip sanctions are my standard go-to example of how our friends in DC are building policy coalitions under covers that are completely disconnected from a huge fraction of their true beliefs (and they have also just told me they are doing that).', 'S1'), ('November 2, 2026', 'Oliver Habryka', 'the same argument, on why one would need a cover', 'if your plan is "me and my coalition just need to get as much lead as possible" then of course you don\'t want to wake up the world to what\'s happening.', 'S1'), ('November 3, 2023', 'Oliver Habryka', 'LessWrong, on people in Washington', 'I think the one thing that feels bad to me is people in DC trying to recruit fellow EAs or X-risk concerned people into important policy positions while also explicitly asking them to keep the strength of their personal connections on the down-low, and punishing people who openly talk about who they knew and their social relationships within DC.', 'S4'), ('November 2, 2026', 'Scott Alexander', 'the same argument, the other side', 'which I think the people who support are honest about why they support it, and which I think is a natural coalition with patriots who want us to lead for normal reasons', 'S1'), ('November 24, 2026', 'Chris McGuire', "Pod Save America, on the chip controls of Biden's White House", 'But slowing China down gives us the ability to actually slow ourselves down more while also protecting ourselves. That was always the thesis.', 'S6')]}
SHOWN={'rand_on_the_chips.tsv': ['day', 'who', 'title', 'extinct', 'catastroph', 'existential', 'loss_of_control'], 'what_they_wrote.tsv': ['day', 'who', 'where', 'words']}
# files with their hashes
DATA={'data/recount.py': 'bc58b543b6b1a997dae9a45919f7450aff78a2e22b76e15965ef6ea373a2d72c'}
S=rows('sources.tsv'); Q=rows('tables/quotations.tsv'); T,LI=((O/n).read_text(encoding='utf-8') for n in('README.md','LIMITS.md')); Y=T+LI; AD={z['source_id']:z['address'] for z in S}
fix=str.maketrans({'\u2019':"'",'\u2018':"'",'\u201c':'"','\u201d':'"'}); norm=lambda t:re.sub(r'[\W_]+','',t.translate(fix)).lower()
for name,t,W in(('README.md',T,README),('LIMITS.md',LI,LIMITS)):
    p=0
    for w in W:
        q=t.find(w,p)
        if q<0: bad(name+': missing or out of order: '+w[:90])
        else: p=q+len(w)
try:
    if [z['source_id'] for z in S]!=[f'S{i+1}' for i in range(15)] or [z['id'] for z in Q]!=[f'Q{i+1}' for i in range(22)] or any(z['source_id'] not in AD for z in Q): bad('ids')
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
        if a not in AD.values() and a not in ['https://audioboom.com/posts/8980845.mp3', 'https://github.com/kevinnbass/chip-rules-record/tree/main/figures/that_was_always_the_thesis_four_from_bidens_white_house']: bad('address '+a)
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
