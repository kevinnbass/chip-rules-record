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
README=["# Three people warned in 2019 and 2020 that controls on chips could push China to build its own. Then they went to Biden's White House, and in 2022 the controls came", 'This is about three papers from one think tank, the Center for Security and Emerging Technology at Georgetown University (CSET). Jason Matheny ran it, and Saif Khan and Ben Buchanan worked there. All three wanted controls on the machines that make chips. On the chips themselves they had doubts, and they wrote down why. In October 2022, under President Biden, the Commerce Department put controls on both at once.', '## The three warnings', '| When | Who | Where it stands | Later |', '| January 10, 2019 | Jason Matheny | a letter to the Commerce Department | White House, then head of RAND from July 2022 |', '| April 2020 | Saif Khan, with Carrick Flynn | a paper for Brookings | White House, 2021 to 2023 |', "| August 2020 | Ben Buchanan | a paper for CSET and an article in Foreign Affairs | the White House's first special adviser for AI |", '**Matheny** wrote to the Commerce Department, which had asked for comments ([the letter', '). The headline of the part on chips: "', '". On the first page it says why:', 'And further down: "', '**Khan** wrote with Carrick Flynn, [for Brookings', '. "These states" are the United States with Taiwan and South Korea:', 'The note to that sentence says: "', '" SME are the machines.', '**Buchanan** wrote it twice in August 2020. In [a CSET paper', ', page 15:', 'And in [Foreign Affairs', '## What they wanted in its place', '- **Matheny:** "', '- **Khan and Flynn:** "', '- **Buchanan:** "', '## Then they went to the White House', '- **Matheny** "', '" ([RAND\'s page on Matheny', '). So he had left when the rule came.', '- **Khan:** "', '" ([Institute for Progress', '- **Buchanan** was "', '", says [a podcast of November 18, 2026', '. The next sentence there: "', '" Buchanan says in it: "', '[The rule', 'stands in the Federal Register of October 13, 2022. It says what it does: "', '" And: "', '## What they said later', '**Matheny** in April 2023, as head of RAND, to a panel of the Senate ([the hearing', ', page 6, in the written statement). To keep bad actors away from advanced AI, he asked the government to "', '**Buchanan** in November 2025, asked for the best case of the other side ([Foreign Affairs', 'And two sentences later: "', 'The Foreign Affairs article of 2020 knew about 2014, too. Two paragraphs above its warning it says: "', '## Anthropic', '- **Buchanan** wrote on [a form for the House', ', signed on July 16, 2026: "', '- **Matheny** was one of the first five trustees of Anthropic, whom the company named in September 2023. [Its page', 'says when the former trustees left: "', "- **Dario Amodei,** Anthropic's CEO, answered this argument in January 2026, in two notes to [an essay", '. Note 35: "', '" Note 46, on slowing down the autocracies for a few years: "', "- **And in February 2026** he said on [Dwarkesh Patel's podcast", ', about export controls on chips to China:', "He spoke of the arguments in general. In that answer he doesn't name Matheny, Khan or Buchanan.", 'So Matheny wrote that the controls would push others to build. Amodei says that China builds with or without them, and that the controls win a few years.', '## Who says it today', 'Nvidia does. The New York Times wrote about it in December 2026, in a story on what it calls Nvidia\'s "influence campaign". We have [a page on Nvidia\'s warning', ', which goes back to 2023.', '## What the letter gets wrong', "It has an example. When America stopped Intel's chips for China's TaihuLight supercomputer, it says, China put in its own. That mixes up two machines. [The government's own list", 'of February 18, 2015 names two others, "', '", and the centers in Changsha, Guangzhou and Tianjin. The TaihuLight stands in Wuxi ([TOP500', "). The headline and the reason in the letter don't hang on that example, and our post doesn't use it.", '## What speaks for them', '- **They wanted controls from the start,** on the machines. In 2022 the machines were in the rule, too.', '- **Buchanan had named the good side in the same papers:** a benefit "for a number of years", and that such controls "', '". One of the options in the Foreign Affairs article is "', '- **The letter says "not currently".** It\'s older than ChatGPT, and almost four years older than the rule.', "- **Buchanan gives a reason** why the argument isn't right: China had started long before.", '- **Matheny was a trustee for about three months.**', '- **The tables:** [the three warnings', ', [every quotation', '- **The sources:** [sources.tsv', ', with addresses and SHA-256.', '- **What this page does not show:** [LIMITS.md', "> **Who wrote this.** Claude, which is made by Anthropic, read the papers and wrote this page. Anthropic wants the controls on chips, and two of these three people have had a role there. Please read the letter yourself, it's three pages without its list of sources.", '## Check it', 'python3 -IB build/count.py --check', 'It holds this page against its tables. Its last line is `count: PASS`. `--papers FOLDER` looks up every quotation in your own copies of the sources.']
LIMITS=['# What this page does not show', "- **That the three were against every control on chips.** They weren't. They named a risk and wanted the machines controlled.", '- **That the warning came true.** This page doesn\'t measure how far China\'s chip industry has come. Buchanan said in November 2025 that the Chinese "', '- **That Matheny wrote or signed the rule of October 2022.** He had left by then.', "- **What Khan and Buchanan wrote in the rule.** Khan's page says that he led the work on semiconductor policy, and Buchanan speaks of a small group. The rule names neither of them.", '- **That Anthropic had anything to do with a change of mind.** No paper that we have says so.', '- **That Amodei called this letter fishy, or knows it.** He spoke of the arguments against the controls in general.', "- **That nobody has told this before.** We looked twice and didn't find it, that's all.", "- **What the New York Times story says word for word.** Our programs can't open it. The two words come from Kevin's post of December 19, 2026.", '- **Who pays the think tank.** We say where they worked, and not that nobody paid for it.', '- **That all three said "chip controls".** That\'s our short word. The letter says "export controls on AI chips", and the two others say it for chips in general.']
# who says each quotation, in which source, on which page, and the first 12 signs of the SHA-256 of its words
PLACES=[('S1', 'Jason Matheny', '3', '85f1adfd0b9f'), ('S1', 'Jason Matheny', '1', '5719ff2ad2f0'), ('S1', 'Jason Matheny', '3', '0528bc2f6e7c'), ('S2', 'Saif Khan and Carrick Flynn', '8', 'c5403d9bd25a'), ('S2', 'Saif Khan and Carrick Flynn', '13', 'e30b14e9efe0'), ('S3', 'Ben Buchanan', '25', '61db81bc1841'), ('S4', 'Ben Buchanan', '-', '5c7cfe16cef9'), ('S1', 'Jason Matheny', '1', 'a351a1ca2fde'), ('S2', 'Saif Khan and Carrick Flynn', '8', 'ae8906bf95cd'), ('S4', 'Ben Buchanan', '-', 'ab1478c9f507'), ('S5', 'RAND on Jason Matheny', '1', '4daffcc3b5fa'), ('S6', 'the Institute for Progress on Saif Khan', '-', '97f6d298b539'), ('S7', 'the host of Machine Gods', '-', '5bf98dacad8b'), ('S7', 'the host of Machine Gods', '-', '11eea79fc9aa'), ('S7', 'Ben Buchanan', '-', 'c1083d6a54bf'), ('S8', 'the Commerce Department', '1', '7dacd42f2c30'), ('S8', 'the Commerce Department', '1', 'd8985fc5dad6'), ('S9', 'Jason Matheny', '10', '20e76e408eda'), ('S10', 'Ben Buchanan', '-', 'de6758fd4b17'), ('S10', 'Ben Buchanan', '-', 'e1e1fd863ee0'), ('S4', 'Ben Buchanan', '-', '816c61d789e4'), ('S11', 'Ben Buchanan', '1', '4fed8dd1bc04'), ('S12', 'Anthropic', '-', 'f25093fad5e9'), ('S13', 'Dario Amodei', '-', '6e7df2956e6c'), ('S13', 'Dario Amodei', '-', 'ed2836a7f4c4'), ('S14', 'Dario Amodei', '-', 'be5b9cbc6e4b'), ('S15', 'the Commerce Department', '-', '3f1fe7c14240'), ('S4', 'Ben Buchanan', '-', 'b0d5a8db8c2c'), ('S4', 'Ben Buchanan', '-', '5d77cd351a37'), ('S10', 'Ben Buchanan', '-', '53e25f5b0ae3')]
# the other tables, cell by cell, and the columns that stand on the page
TABLES={'the_three_warnings.tsv': [('January 10, 2019', 'Jason Matheny', 'a letter to the Commerce Department', 'White House, then head of RAND from July 2022'), ('April 2020', 'Saif Khan, with Carrick Flynn', 'a paper for Brookings', 'White House, 2021 to 2023'), ('August 2020', 'Ben Buchanan', 'a paper for CSET and an article in Foreign Affairs', "the White House's first special adviser for AI")]}
SHOWN={'the_three_warnings.tsv': ['when', 'who', 'where', 'later']}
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
    if [z['source_id'] for z in S]!=[f'S{i+1}' for i in range(16)] or [z['id'] for z in Q]!=[f'Q{i+1}' for i in range(30)] or any(z['source_id'] not in AD for z in Q): bad('ids')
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
        if a not in AD.values() and a not in ['https://github.com/kevinnbass/congress-nvidia-posts-anthropic-gifts/tree/main/figures/LH20-nvidia-the-ecosystem-warning']: bad('address '+a)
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
