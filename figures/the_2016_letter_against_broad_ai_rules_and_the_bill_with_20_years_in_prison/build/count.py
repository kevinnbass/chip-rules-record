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
README=['# In 2016 the institute behind "If Anyone Builds It, Everyone Dies" told the White House not to put broad rules on AI. In 2026 it backed a bill with up to 20 years in prison', 'The institute is the Machine Intelligence Research Institute in Berkeley (MIRI). The book is by Nate Soares and Eliezer Yudkowsky. Soares ran the institute in 2016 and is its president today, and Yudkowsky helped start it ([the team', '## One institute, three answers', '| Year | What the institute wanted | Paper |', '| 2000 | Get to an AI smarter than we are "as quickly as possible". A smarter one would be a more moral one, was the idea. | [update of 2024', '| around 2003 | Yudkowsky found that this was "completely wrong". From then on the institute worked on the danger. | [update of 2024', '| 2016 | No "broad regulatory interventions". Help for research instead. | [letter of 2016', '| 2026 | A ban, a stop for the biggest models, and up to 20 years in prison in the bill that it backed. | [statement of 2026', 'The years 2000 and 2003 come from [its own update of January 4, 2024', '## The letter of 2016', "The White House had asked the public about AI. The answer of the institute is number 136 in [the government's own collection", ', pages 270 to 275 of the PDF. It\'s from Soares, "', '". The institute has it [on its website', 'too, from July 23, 2016. This is the place, on page 274:', "It wasn't a letter without worries. Further up it says:", 'And on any policy it says that it should "', '## The bill of 2026', '[The bill', 'by Bernie Sanders, S. 5493, is from September 23, 2026 ([as PDF', '). Three places in it:', '- **What\'s forbidden,** section 9(a): "', '". So already having such an AI is enough.', '- **One of the abilities on the list,** section 3(6)(D): "', '- **The penalty,** section 13(b): "', 'Prison is for people who make policy at a company with a charter and for people outside of such a company. The others lose the right to work in AI for ten years. It has to be reckless.', "The work on the biggest models would stop until a new federal department says that it's fully staffed and has written its rules, section 8. By December 25, 2026 the bill hadn't left committee, by [the official status file", ', looked at on that day.', '## What the institute says about the bill', '[Its statement', 'is from the same day. Aaron Scher wrote it, "', 'On the stop for the biggest models:', 'What it would change stands under "', '". There are four things. The threshold could be adjusted more often than once a year, that one stands further up. The other three:', '- **Chips:** "', '- **Research:** "', '" The bill doesn\'t have that, and it calls that "', '- **Medicine:** "', '" Getting such exceptions right "', '", it says, and "', "The prison term isn't on the list. We had the whole statement searched:", '| Word | Times |', '| "prison" | 0 |', '| "jail" | 0 |', '| "penalt" (penalty, penalties) | 0 |', '| "criminal" | 0 |', '| "20 years" | 0 |', '| "ban" | 6 |', '| "extinction" | 2 |', '## Soares in 2023, on officials who decide', 'On October 25, 2023 [he wrote on LessWrong', 'about AI labs that all say that theirs is safe:', 'The bill lets a new federal department decide who gets a charter for a big AI, section 12. The institute writes that "', '", and it calls the bill "', '## Why they turned to the government', 'From [the update of 2024', '## What speaks for them', '- **They were worried in 2016, too,** and they said so in the letter.', '- **The letter speaks of the near future,** when it speaks of the good that AI can do.', '- **They tell the story of 2000 themselves,** and the one of 2024, too.', "- **AI got much better in those ten years.** That's their reason.", '- **They did think of medicine.**', '- **They never asked for the 20 years.** Those are from the bill.', '- **The tables:** [the years', ', [the search', ', [every quotation', '- **The sources:** [sources.tsv', ', with addresses and SHA-256.', '- **What this page does not show:** [LIMITS.md', '> **Who wrote this.** Claude, which is made by Anthropic, read the letter, the bill and the statement and wrote this page. The bill would hit Anthropic, too. The letter is short, please read page 274 yourself.', '## Check it', 'python3 -IB build/count.py --check', 'It holds this page against its tables. Its last line is `count: PASS`. `--papers FOLDER` looks up every quotation in your own copies of the sources.']
LIMITS=['# What this page does not show', '- **That the institute was against all rules in 2016.** It was against broad ones.', "- **That it asked for the prison term** or likes it. Its statement doesn't mention it.", "- **That it's sure now.** It says that nobody knows for sure, and that's its reason to stop.", '- **That everybody at the institute thinks the same.** The letter is by Soares, the statement is by Scher and endorsed by three people for the institute.', '- **That the turn was kept quiet.** The institute has the letter, the update and the statement on its own website.', '- **That the bill bans all AI for medicine.** It could hit one that also has a forbidden ability, for example one that helps somebody make a biological weapon.', '- **That Soares spoke about this bill in 2023.** He wrote about officials and AI labs in general, three years before the bill.', '- **What the pages of the institute say today.** We read copies that were saved on December 25, 2026.']
# who says each quotation, in which source, on which page, and the first 12 signs of the SHA-256 of its words
PLACES=[('S3', 'the institute, 2024', '-', '9e1e0cf41bf9'), ('S3', 'the institute, 2024', '-', '4e173a5ac69c'), ('S1', 'the collection', '270', 'f361d45aa5da'), ('S1', 'Nate Soares, for the institute, 2016', '274', '7ffeec70b10b'), ('S1', 'Nate Soares, for the institute, 2016', '274', '1a14fc51ae2f'), ('S1', 'Nate Soares, for the institute, 2016', '270', '97ac3d8fff31'), ('S1', 'Nate Soares, for the institute, 2016', '271', '59d3f68ac046'), ('S1', 'Nate Soares, for the institute, 2016', '274', '1b1de4d8f719'), ('S6', 'S. 5493, section 9(a)', '-', '203696b6f3d9'), ('S6', 'S. 5493, section 3(6)(D)', '-', 'd32a722bf33c'), ('S6', 'S. 5493, section 13(b)', '-', '8cf81a95259f'), ('S4', 'the institute, 2026', '-', 'd19878db2b0c'), ('S4', 'the institute, 2026', '-', '9083673dc33a'), ('S4', 'the institute, 2026', '-', '2993dd4dab53'), ('S4', 'the institute, 2026', '-', '60cb18e81551'), ('S4', 'the institute, 2026', '-', '68c15f42ecc7'), ('S4', 'the institute, 2026', '-', 'bcb5446ade5b'), ('S4', 'the institute, 2026', '-', '828903ad025d'), ('S4', 'the institute, 2026', '-', '4642de5967d8'), ('S4', 'the institute, 2026', '-', 'a048f623f6bb'), ('S4', 'the institute, 2026', '-', '0dd460a2b48b'), ('S4', 'the institute, 2026', '-', '6880e203ce56'), ('S4', 'the institute, 2026', '-', '2c5cd983dc97'), ('S9', 'Nate Soares, 2023', '-', 'd832931ef05a'), ('S3', 'the institute, 2024', '-', '076f7939aa14'), ('S3', 'the institute, 2024', '-', '93395f6a9c44'), ('S3', 'the institute, 2024', '-', '451e3d5e6026')]
# the other tables, cell by cell, and the columns that stand on the page
TABLES={'the_search.tsv': [('prison', '0'), ('jail', '0'), ('penalt', '0'), ('criminal', '0'), ('20 years', '0'), ('ban', '6'), ('extinction', '2')], 'the_years.tsv': [('2000', 'Get to an AI smarter than we are "as quickly as possible". A smarter one would be a more moral one, was the idea.', 'S3'), ('around 2003', 'Yudkowsky found that this was "completely wrong". From then on the institute worked on the danger.', 'S3'), ('2016', 'No "broad regulatory interventions". Help for research instead.', 'S1'), ('2026', 'A ban, a stop for the biggest models, and up to 20 years in prison in the bill that it backed.', 'S4')]}
SHOWN={'the_search.tsv': ['word', 'times'], 'the_years.tsv': ['year', 'what_the_institute_wanted']}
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
    if [z['source_id'] for z in S]!=[f'S{i+1}' for i in range(9)] or [z['id'] for z in Q]!=[f'Q{i+1}' for i in range(27)] or any(z['source_id'] not in AD for z in Q): bad('ids')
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
