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
README=['# In 1997 Congress wrote a speed limit for computers into a law. Two years later a Mac was over it, and in 2001 Joe Biden, Hillary Clinton and Chuck Schumer voted to throw it out', 'The limit was for computers that go to about 50 countries, China among them. In October 2022 Joe Biden was president, and his government brought in new limits, this time for AI chips.', '## The number that kept running away', 'The limit was counted in MTOPS, millions of theoretical operations a second.', '| When | What | MTOPS |', '| early 1990s | the first limit ([source', ') | 195 |', '| November 1997 | Congress writes the limit into a law ([source', ') | 2,000 |', '| October 1999 | a Mac, the G4 with 400 MHz ([source', ') | 2,469 |', '| January 2000 | the limit goes up ([source', ') | 6,500 |', '| February 2000 | the next one is announced ([source', ') | 12,500 |', '| April 2001 | the limit by then ([source', ') | 85,000 |', 'From 2,000 to 85,000 is 42.5 times as much, in less than four years.', '## The law of 1997', '[Public Law 105-85', ', section 1211, signed on November 18, 1997:', "It was no ban. The seller had to tell the government first, and any of five offices could object within ten days. Then he needed a license. [The government's own auditors", 'on the countries: "', '## The Mac', 'In 1999 Apple brought out a desktop computer, the G4. [Senator Maria Cantwell', 'told an audience in Seattle about it on April 17, 2001:', '[The auditors', 'had the chip of that Mac in a table of November 1999: Motorola G4, 400 MHz, 2,469. The number in the law was 2,000.', '## Did it work?', '[A Senate report', "of April 2, 2001 quotes Bill Clinton's Secretary of Defense, William Cohen, from a letter of January 2001. The brackets and stars are in the report:", 'And the auditors, in the same report: "', '## September 6, 2001: the vote', 'The bill was S. 149, the Export Administration Act of 2001. [Section 702(l)', 'threw the number out:', '"Subtitle B of title XII" is the law of 1997 with the 2,000. The committee [wrote why', '" So the president could have found a better rule, and the rest of the bill was on controls that stay.', '[The vote', ', number 275, was 85 to 14:', '| Senator | Party and state | Vote |', '| Joe Biden | D-DE | Yea |', '| Hillary Clinton | D-NY | Yea |', '| Chuck Schumer | D-NY | Yea |', '| John Kerry | D-MA | Yea |', '| Maria Cantwell | D-WA | Yea |', '| John McCain | R-AZ | Nay |', 'Of the 50 Democrats 48 voted yes. Cantwell had said of the bill: "', '" President George W. Bush was for it, too, by [a letter of the manufacturers', 'that was printed in the Record that day: "', '## What became of it', 'The House got the bill on September 10, 2001. By [the list of its actions', 'it was "', '" there, and that\'s the last thing that happened to it. The next morning was September 11. That\'s a row of days, and no paper here says that one led to the other. So the bill never became law.', "## Today's limits", '[October 2022', ", Joe Biden's government:", 'They\'re counted in another way than the old ones, by speed times the length of the numbers, and the line for chips was "', '". One year later, [in October 2023', ', the same office changed them. The new rule makes "', 'Chuck Schumer, [on September 17, 2026', '## A phone of today', '[Apple', 'on a phone that came out in September 2022: it has "', '". The limit of 1997 was 2,000 million operations a second, and 17 trillion is 8,500 times as many. Apple counts short and simple operations there, and the old limit counted others, so the two can\'t be compared one to one. But the distance is that big.', "## What speaks for today's limits", "- **An AI chip isn't a Mac.** The best ones go into data centers, and nobody has them on a desk.", '- **China is stronger today** than it was in 2001.', "- **The bill of 2001 didn't drop every control.** It only took the number out of the law.", '- **Both parties were for the bill of 2001,** and so was a Republican president.', "- **A limit that has to be raised can still slow somebody down** while it's in force.", '## What is in this folder', '- **The tables:** [the numbers', ', [the votes', ', [every quotation', '- **The sources:** [sources.tsv', ', with addresses and SHA-256.', '- **What this page does not show:** [LIMITS.md', '> **Who wrote this.** Claude, which is made by Anthropic, read the laws and the vote and wrote this. Anthropic is for strict limits on chips for China. Please open the vote and the law yourself.', '## Check it', 'python3 -IB build/count.py --check', 'python3 -I data/recount.py FOLDER', 'The first program holds this page against its tables. Its last line is `count: PASS`. `--papers FOLDER` looks up every quotation in your own copies of the sources. The second one takes the same folder, reads the vote again, senator by senator, and works out how much the number grew. Its last line is `recount: PASS`.']
LIMITS=['# What this page does not show', '- **That Joe Biden voted to end all controls on what goes abroad.** The bill took one number out of a law and had a whole part on controls that stay.', '- **Why he voted yes.** We looked for no speech of his on it.', "- **That the law of 1997 banned the Mac.** The seller had to ask first. That Apple couldn't sell it in 52 countries is what Maria Cantwell said.", "- **That the bill died because of September 11.** It lay in the House since the day before, and that's all we have.", "- **That the limits of 2022 use the same measure.** They don't.", "- **That the limits of today don't work,** or that they do. This page is about what happened with the first one.", "- **What William Cohen left out or in.** We read his letter in the Senate's report, with its cuts.", '- **How fast a phone is in the old measure.** Apple prints another one.', '- **What the limit was after 2001.** We found no paper that we could open.']
# who says each quotation, in which source, on which page, and the first 12 signs of the SHA-256 of its words
PLACES=[('S1', 'the law of 1997', '-', '6c75be0ce2c8'), ('S2', 'the General Accounting Office', '-', '12fcd05de37f'), ('S4', 'Maria Cantwell', '-', 'a10bcfc7bc2e'), ('S4', 'Maria Cantwell', '-', 'c7b7a6cb9a14'), ('S4', 'Maria Cantwell', '-', '8a02b969832a'), ('S5', 'William Cohen, quoted in the report', '-', 'db4364ccd463'), ('S5', 'the General Accounting Office, quoted in the report', '-', 'e5c30ef9a844'), ('S5', 'the committee', '-', '86e45dd1b2e1'), ('S6', 'the bill', '-', '42070480f900'), ('S8', 'the National Association of Manufacturers', '1', 'b40813c9fd95'), ('S9', 'the list of actions', '-', 'f8ae7cc1cff0'), ('S10', 'the Commerce Department', '-', '496f7da42f92'), ('S10', 'the Commerce Department', '-', '38963b203dff'), ('S11', 'the Commerce Department', '-', 'b040ffbee8b7'), ('S12', 'Chuck Schumer', '-', '672cd425ee09'), ('S13', 'Apple', '-', '3369854e5f2a')]
# the other tables, cell by cell, and the columns that stand on the page
TABLES={'the_numbers.tsv': [('early 1990s', 'the first limit', '195', 'S5'), ('November 1997', 'Congress writes the limit into a law', '2,000', 'S1'), ('October 1999', 'a Mac, the G4 with 400 MHz', '2,469', 'S3'), ('January 2000', 'the limit goes up', '6,500', 'S2'), ('February 2000', 'the next one is announced', '12,500', 'S2'), ('April 2001', 'the limit by then', '85,000', 'S5')], 'the_votes.tsv': [('Joe Biden', 'D-DE', 'Yea', 'S7'), ('Hillary Clinton', 'D-NY', 'Yea', 'S7'), ('Chuck Schumer', 'D-NY', 'Yea', 'S7'), ('John Kerry', 'D-MA', 'Yea', 'S7'), ('Maria Cantwell', 'D-WA', 'Yea', 'S7'), ('John McCain', 'R-AZ', 'Nay', 'S7')]}
SHOWN={'the_numbers.tsv': ['when', 'what', 'mtops'], 'the_votes.tsv': ['senator', 'party_and_state', 'vote']}
# files with their hashes
DATA={'data/recount.py': 'c305acb1e8c0279b9ee53881379dfd7115027e2e0264392c7b77e916264a0ef8'}
S=rows('sources.tsv'); Q=rows('tables/quotations.tsv'); T,LI=((O/n).read_text(encoding='utf-8') for n in('README.md','LIMITS.md')); Y=T+LI; AD={z['source_id']:z['address'] for z in S}
fix=str.maketrans({'\u2019':"'",'\u2018':"'",'\u201c':'"','\u201d':'"'}); norm=lambda t:re.sub(r'[\W_]+','',t.translate(fix)).lower()
for name,t,W in(('README.md',T,README),('LIMITS.md',LI,LIMITS)):
    p=0
    for w in W:
        q=t.find(w,p)
        if q<0: bad(name+': missing or out of order: '+w[:90])
        else: p=q+len(w)
try:
    if [z['source_id'] for z in S]!=[f'S{i+1}' for i in range(13)] or [z['id'] for z in Q]!=[f'Q{i+1}' for i in range(16)] or any(z['source_id'] not in AD for z in Q): bad('ids')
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
