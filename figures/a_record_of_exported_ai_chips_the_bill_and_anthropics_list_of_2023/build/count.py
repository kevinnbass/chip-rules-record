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
README=["# A bill that both houses have passed lets the government keep a record of exported AI chips and who uses them. In 2023 a registry of AI chips and their uses stood on Anthropic's list for checking AI developers", '| Paper | Day | Page | What is recorded | Which chips | What for | Where it stands |', '| The chip bill, S. 6088 | December 2026 | 21 | "the location and current end-user of each such product" | AI chips for data centers that go abroad | to check whether a chip "has been illegally diverted" | passed by both houses, sent to the President on December 21, 2026 |', '| Anthropic to the Commerce Department | June 2023 | 15 | "transfers and uses" | "cutting-edge AI chips" | "to verify that model developers were complying with safety standards" | an idea that the government "could also explore" |', '| Rep. Bill Foster\'s next bill, as told to a reporter | November 12, 2026 | - | "licenses to operate advanced GPUs" | "advanced GPUs" | a way to disconnect smuggled chips | planned for 2027, no text yet |', '**The two lists have different purposes.** The record in the bill is part of a section against smuggling. The registry of 2023 was named as one way to check on the companies that build AI. This page puts the two papers side by side. Nothing here shows that the bill has it from Anthropic.', "## June 2023: Anthropic's list", 'The Commerce Department had asked for comments on how to hold AI companies to account. Anthropic answered with [21 pages', '. Page 15:', 'Right below that comes the list, all five points:', "Among the recommendations on the same page is this one. It doesn't name the registry:", '## November 12, 2026: Rep. Bill Foster on the next bill', 'Rep. Bill Foster of Illinois talked with [MIT Technology Review', 'about a bill for the new year:', "Those are the reporter's words. There's more on [the page on that bill", '## December 2026: the bill', '[S. 6088', ", the Export Controls Modernization Act of 2026. Section 4 is about proof that an exported chip hasn't been smuggled. Page 16 says that the Under Secretary of Commerce for Industry and Security", 'What the Under Secretary may do to enforce that begins at the bottom of page 20:', 'And page 21:', 'The section is meant for big chips. Page 14 tells the Under Secretary to keep its list of chips up to date', 'The [status file of the bill', ', in its version of December 24, 2026, has this as the last step on December 21:', '## What speaks against it', '- **Anthropic named the registry as an idea and didn\'t demand it.** The government "could also explore" it, and "Questions remain on how to make such a system robust, privacy-preserving, and minimally burdensome". What Anthropic did propose is something else, a register of big training runs, page 14: "', "- **No paper here shows a road from Anthropic's list to the bill.** The bill doesn't name Anthropic. And others wrote about tracking chips, too. [Yonadav Shavit", 'of Harvard, in a paper of 2023 that was out before Anthropic\'s comment: "', '" The [Center for AI Safety', ', in the same round of comments in June 2023: "', '- **The record in the bill is for chips that go abroad.** It stands among the rules for exports, and page 15 says: "', '" [...] "', '- **The bill says that it doesn\'t order a kill switch.** Page 15: "', '" [...] "', '" [...] "', '- **The bill says "may".** The Under Secretary can keep such a record and doesn\'t have to.', '- **The text of Rep. Foster\'s next bill isn\'t out.** What we have is one article: "', '" It doesn\'t say that chips in America would need the license.', '- **The same comment warns against rules that only count computing.** Page 13: "', '## What is in this folder', '- **The tables:** [the papers side by side', 'and [every quotation with its page', '- **The sources:** [sources.tsv', ', with addresses and SHA-256.', '- **What this page does not show:** [LIMITS.md', '## Check it', 'python3 -IB build/count.py --check', 'It holds this page against its tables. The last line is `count: PASS`. With `--papers FOLDER` it looks up every quotation in your own copies of the sources, on the page that the table names. That needs `pdftotext`.']
LIMITS=['# What this page does not show', "- **That the bill took the record from Anthropic.** It's two papers, three and a half years apart. The bill doesn't name Anthropic, and Anthropic's comment is older than the bill.", '- **That Anthropic demanded a registry of chips.** It wrote that the government "could also explore" one, among "Possible components".', "- **That there will be a record.** The bill lets the government keep one and doesn't order it.", '- **That chips in the United States would be in the record.** The bill says that nothing in the section directs the government to apply its requirements to chips in the United States.', '- **That the bill lets anybody switch a chip off.** It says that nothing in the section directs the government to require a kill switch.', '- **That the record in the bill is meant for checking AI developers.** Its section is about chips that were "illegally diverted".', "- **What Rep. Foster's next bill will say.** There is no text yet. The words are those of a reporter.", "- **Who first had the idea of tracking chips.** We name two others who wrote about it by June 2023. We didn't search for the first one, and we didn't search how the clause got into the bill.", "- **What Anthropic says about the clause on page 21 today.** We didn't search for that.", "- **Whether the bill has been signed.** The status file that we read is of December 24, 2026 and has no signature. Look at the address for today's.", '- **The day of Anthropic\'s comment.** The government\'s docket has it as received on June 7 and posted on June 15, 2023, so we write "June 2023". Our copy of the comment comes from [an open copy of the docket', ', and so does that of the Center for AI Safety.', "- **Yonadav Shavit's paper in its first form.** We read the version of May 30, 2023.", '- No transcript made by a machine is used here.']
# who says each quotation, in which source, on which page, and the first 12 signs of the SHA-256 of its words
PLACES=[('S1', 'S. 6088', '20', '41c361df1807'), ('S1', 'S. 6088', '20', '8600f22b1165'), ('S1', 'S. 6088', '21', '250114ee0b38'), ('S1', 'S. 6088', '21', '2bd3483060d9'), ('S1', 'S. 6088', '16', '5ab09602366e'), ('S1', 'S. 6088', '15', 'e5b859a0c8bb'), ('S1', 'S. 6088', '15', '252bbfa94592'), ('S1', 'S. 6088', '15', 'd20a42fb9f95'), ('S1', 'S. 6088', '15', '8b1c645514a4'), ('S1', 'S. 6088', '14', 'e7933a49dd59'), ('S2', 'the status file', '-', 'e0535ef261be'), ('S3', 'Anthropic', '15', 'a37f0aaa365e'), ('S3', 'Anthropic', '15', '471291bbc249'), ('S3', 'Anthropic', '15', 'b1c951817d61'), ('S3', 'Anthropic', '15', '6969a991dd74'), ('S3', 'Anthropic', '15', '077cf3f3b89b'), ('S3', 'Anthropic', '15', '429a28786776'), ('S3', 'Anthropic', '15', '0a2014279fb4'), ('S3', 'Anthropic', '15', 'f07374dd9523'), ('S3', 'Anthropic', '14', '5d43f30345e9'), ('S3', 'Anthropic', '13', '62eba369aecb'), ('S4', 'MIT Technology Review', '-', '475309987cd0'), ('S4', 'MIT Technology Review', '-', 'e6acde721117'), ('S5', 'Yonadav Shavit', '6', '5c1bffecca73'), ('S6', 'Center for AI Safety', '12', '2f8b35c009a1')]
# the other tables, cell by cell, and the columns that stand on the page
TABLES={'side_by_side.tsv': [('The chip bill, S. 6088', 'December 2026', '21', '"the location and current end-user of each such product"', 'AI chips for data centers that go abroad', 'to check whether a chip "has been illegally diverted"', 'passed by both houses, sent to the President on December 21, 2026', 'S1, S2'), ('Anthropic to the Commerce Department', 'June 2023', '15', '"transfers and uses"', '"cutting-edge AI chips"', '"to verify that model developers were complying with safety standards"', 'an idea that the government "could also explore"', 'S3'), ("Rep. Bill Foster's next bill, as told to a reporter", 'November 12, 2026', '', '"licenses to operate advanced GPUs"', '"advanced GPUs"', 'a way to disconnect smuggled chips', 'planned for 2027, no text yet', 'S4')]}
SHOWN={'side_by_side.tsv': ['paper', 'day', 'what_is_recorded', 'which_chips', 'what_for', 'status']}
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
    if [z['source_id'] for z in S]!=[f'S{i+1}' for i in range(6)] or [z['id'] for z in Q]!=[f'Q{i+1}' for i in range(25)] or any(z['source_id'] not in AD for z in Q): bad('ids')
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
        if a not in AD.values() and a not in ['https://github.com/kevinnbass/chip-rules-record/tree/main/figures/foster_next_bill_a_license_to_operate_a_gpu', 'https://mirrulations.s3.amazonaws.com/raw-data/NTIA/NTIA-2023-0005/binary-NTIA-2023-0005/comments_attachments/NTIA-2023-0005-0640_attachment_1.pdf']: bad('address '+a)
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
