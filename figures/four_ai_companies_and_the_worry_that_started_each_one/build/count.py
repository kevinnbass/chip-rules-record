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
README=['# Every few years somebody gets so worried about AI that they start an AI company. Four of them, what each one was worried about, and what became of it', '| Year | Company | The worry, or the promise | Who and when | What became of it |', '| 2010 | DeepMind | ["It\'s my number 1 risk for this century"', '| Shane Legg, June 17, 2011 | [sold to Google in January 2014', '| 2015 | OpenAI | ["it seems like it would be good for someone other than Google to do it first"', '| Sam Altman, May 25, 2015 | [valued at $852 billion on March 31, 2026', '| 2021 | Anthropic | ["And so we decided to go off and do this on our own."', '| Dario Amodei, March 10, 2025 | [about $2 trillion on the stock market in December 2026', '| 2024 | Safe Superintelligence | ["We plan to advance capabilities as fast as possible while making sure our safety always remains ahead."', '| the company, started by Ilya Sutskever, December 25, 2026 | [valued at $32 billion in April 2025, no product by October 2026', '## 2010, DeepMind', 'DeepMind was [founded in November 2010', 'by Demis Hassabis, Shane Legg and Mustafa Suleyman. On June 17, 2011 [an interview with Shane Legg', 'came out. One question was if the risks from AI are bigger than other risks for mankind. The explanation under it:', 'His answer:', 'In January 2014 [Google bought DeepMind', '. Google agreed to form a board for the ethics of AI.', '## 2015, OpenAI', '[Sam Altman to Elon Musk', ', May 25, 2015:', 'In December 2015 [OpenAI started', "Since October 2025 the nonprofit has a company in it. [Delaware's attorney general", 'on the plan:', 'On March 31, 2026 [OpenAI was valued at $852 billion', '## 2021, Anthropic', '[Dario Amodei', 'on March 10, 2025, on why he and others left OpenAI. Before that he says that they wanted to build AI "', 'Anthropic [was founded in 2021', ". Its shares have been on the stock market since November 2026. In December 2026 it's worth about $2 trillion, by two counts: [", ', and [', '## 2024, Safe Superintelligence', "Ilya Sutskever was OpenAI's research director from the start. He [left in May 2024", 'and started Safe Superintelligence on June 19, 2024. [Its website', 'on December 25, 2026:', '[AI Magazine', ', October 21, 2026:', '## Nearly the same reason, eleven years apart', "Altman's email of 2015 stands above. This is from [Anthropic's constitution for Claude", ', in our copy of November 25, 2026:', '| Day | Who | Words |', '| May 25, 2015 | Sam Altman to Elon Musk | "', '| November 25, 2026 | Anthropic about itself | "if powerful AI is coming regardless, Anthropic believes it\'s better to have safety-focused labs at the frontier" |', "And on September 12, 2026 [Anthropic's CEO wrote", '## What speaks for them', '- **They may be right.** If AI comes anyway, it does matter who builds it.', '- **They say it openly,** Anthropic, too: "We don\'t think this is a contradiction".', '- **Anthropic wants to pull the others along.** [Its prospectus', ', page 241:', "- **OpenAI's nonprofit still has a say.** Delaware's attorney general made that a condition.", '- **Safe Superintelligence says that it doesn\'t have to hurry for money.** By its website safety there is "insulated from short-term commercial pressures".', '- **They all gave other reasons, too.** The companies wanted to do good things with AI.', '## What is in this folder', '- **The tables:** [the four steps', ', [the same reason twice', ', [every quotation', '- **The sources:** [sources.tsv', ', with addresses and SHA-256.', '- **What this page does not show:** [LIMITS.md', '> **Who wrote this.** Claude, which is made by Anthropic, read these papers and wrote this. Anthropic is one of the four. Please read them yourself.', '## Check it', 'python3 -IB build/count.py --check', 'python3 -I data/recount.py FOLDER', 'The first program holds this page against its tables. Its last line is `count: PASS`. `--papers FOLDER` looks up every quotation in your own copies of the sources. The second one takes the same folder and looks up the years, the four sums and the two sentences again. Its last line is `recount: PASS`.']
LIMITS=['# What this page does not show', '- **That one of them lied.** Every worry stands here in their own words.', '- **That they did it for the money.**', '- **That the worry was the only reason.** Each of these companies had more than one.', '- **That Legg started DeepMind because of what he said in 2011.** The interview came out seven months after the company was founded.', "- **That these are all such companies.** We took four for which there's a paper with the worry in it. There are more, xAI of 2023 among them.", "- **That the four sums can be compared to the dollar.** OpenAI's and Safe Superintelligence's are what investors agreed on in a round, Anthropic's is from the stock market, and for DeepMind there's only the sale.", '- **That Anthropic means OpenAI** when it writes of "developers less focused on safety". It gives no name.', "- **That Safe Superintelligence isn't safe.** Its whole sentence stands here, also the second half.", '- **What would have happened without them.**']
# who says each quotation, in which source, on which page, and the first 12 signs of the SHA-256 of its words
PLACES=[('S1', 'the interviewer', '-', 'f7958dbf787a'), ('S1', 'Shane Legg', '-', '2da5ace90c5b'), ('S3', 'Sam Altman', '-', 'ceef4d084961'), ('S3', 'Sam Altman', '-', '505b437526d2'), ('S3', 'Sam Altman', '-', '8998d604530b'), ('S4', 'OpenAI', '-', '6fbe7fd9eef7'), ('S4', 'OpenAI', '-', '6a1ca23ad198'), ('S5', 'Attorney General of Delaware', '-', 'cfbe351b4e7f'), ('S7', 'Dario Amodei', '-', '758a748cf7cc'), ('S7', 'Dario Amodei', '-', '095be4b42fff'), ('S9', 'CompaniesMarketCap', '-', '7bc6192a1c46'), ('S10', 'NeoTeo', '-', '76702c04310a'), ('S12', 'Safe Superintelligence', '-', 'db703e8929c0'), ('S12', 'Safe Superintelligence', '-', '98fc0c8e199b'), ('S12', 'Safe Superintelligence', '-', '05a0fe24dd56'), ('S13', 'AI Magazine', '-', '606f9c07bfd3'), ('S14', 'Anthropic', '-', '934e11e995a5'), ('S15', 'Dario Amodei', '-', '2c74cd71afef'), ('S8', 'Anthropic', '241', '4b8c752e8243')]
# the other tables, cell by cell, and the columns that stand on the page
TABLES={'the_reason_twice.tsv': [('May 25, 2015', 'Sam Altman to Elon Musk', "If it's going to happen anyway, it seems like it would be good for someone other than Google to do it first.", 'S3'), ('November 25, 2026', 'Anthropic about itself', "if powerful AI is coming regardless, Anthropic believes it's better to have safety-focused labs at the frontier", 'S14')], 'the_steps.tsv': [('2010', 'DeepMind', 'Shane Legg', 'June 17, 2011', "It's my number 1 risk for this century", 'S1', 'sold to Google in January 2014', 'S2'), ('2015', 'OpenAI', 'Sam Altman', 'May 25, 2015', 'it seems like it would be good for someone other than Google to do it first', 'S3', 'valued at $852 billion on March 31, 2026', 'S6'), ('2021', 'Anthropic', 'Dario Amodei', 'March 10, 2025', 'And so we decided to go off and do this on our own.', 'S7', 'about $2 trillion on the stock market in December 2026', 'S9'), ('2024', 'Safe Superintelligence', 'the company, started by Ilya Sutskever', 'December 25, 2026', 'We plan to advance capabilities as fast as possible while making sure our safety always remains ahead.', 'S12', 'valued at $32 billion in April 2025, no product by October 2026', 'S13')]}
SHOWN={'the_reason_twice.tsv': ['day', 'who', 'words'], 'the_steps.tsv': ['year', 'company', 'who_said_it', 'day_of_the_words', 'words', 'what_became_of_it']}
# files with their hashes
DATA={'data/recount.py': '29df2fde974e7d259adab6456485968dfde2e9a5ecda80559be77be8a7954665'}
S=rows('sources.tsv'); Q=rows('tables/quotations.tsv'); T,LI=((O/n).read_text(encoding='utf-8') for n in('README.md','LIMITS.md')); Y=T+LI; AD={z['source_id']:z['address'] for z in S}
fix=str.maketrans({'\u2019':"'",'\u2018':"'",'\u201c':'"','\u201d':'"'}); norm=lambda t:re.sub(r'[\W_]+','',t.translate(fix)).lower()
for name,t,W in(('README.md',T,README),('LIMITS.md',LI,LIMITS)):
    p=0
    for w in W:
        q=t.find(w,p)
        if q<0: bad(name+': missing or out of order: '+w[:90])
        else: p=q+len(w)
try:
    if [z['source_id'] for z in S]!=[f'S{i+1}' for i in range(15)] or [z['id'] for z in Q]!=[f'Q{i+1}' for i in range(19)] or any(z['source_id'] not in AD for z in Q): bad('ids')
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
