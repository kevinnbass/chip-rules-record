"""Holds this page against its tables.  python3 -IB build/count.py --check
With copies of the sources in a folder: python3 -IB build/count.py --papers FOLDER  (needs pdftotext)"""
import hashlib,html,json,re,subprocess,sys
from pathlib import Path
O=Path(__file__).resolve().parent.parent; F=[]; bad=F.append
def rows(n):
    L=[l.split('\t') for l in (O/n).read_text(encoding='utf-8').rstrip('\n').split('\n')]
    if any(len(r)!=len(L[0]) for r in L): bad(n+': a line with too few or too many cells'); return []
    return [dict(zip(L[0],r)) for r in L[1:]]
Q,D,B=(rows('tables/'+n+'.tsv') for n in('quotations','the_answers','the_list_and_the_bill')); S=rows('sources.tsv'); T,LI=((O/n).read_text(encoding='utf-8') for n in('README.md','LIMITS.md')); Y=T+LI; AD={z['source_id']:z['address'] for z in S}
fix=str.maketrans({'\u2019':"'",'\u2018':"'",'\u201c':'"','\u201d':'"'}); norm=lambda t:re.sub(r'[\W_]+','',t.translate(fix)).lower()
# the sentences of the page and of its limits, in their order
README=["# Under a Senate bill, the biggest AI models that are out today would have to ask the government if they can stay. If there's no yes after at most 180 days, they'd have to go", "The bill is S. 5856, the MONITOR Act, by Senator Adam Schiff, a Democrat from California. It came in on December 3, 2026 and went to the Senate's Commerce Committee ([status", '). It ends with that Congress on January 3, 2027. It can be brought back in the next one. The pages below are those of [the official print', '## Three answers', '- **Until then,** page 82: the model "', '- **After that,** page 83: "', '- **If the Director is late.** There is a deadline, page 79: "', '". The bill doesn\'t say what follows if the Director misses those 30 days. But the 180 days run on, and after them the model needs a yes to stay. No sentence in the bill turns silence into one.', '## The rest of section 9, and the fine', '- **Which models.** Those that took a lot of computing (page 12, the line is a 1 with 26 zeros), and others where the Director finds that "', '" (page 75). So the biggest ones, and not every AI. The bill names no model.', '- **Not every well-known model is over that line.** Dario Amodei, the CEO of Anthropic, wrote on X on December 8, 2026 about new bills in California. Several of them have a line that is ten times lower. He calls that positive, "', '" ([printed in full here', "). Schiff's bill has the higher line. So a model like that would only be in it if the Director finds it too risky or changes the line.", '- **When.** The rules start on "', '" (page 75). From that day on the models that are out get 180 days at most.', '- **The next big model** needs the yes before it comes out, page 75: "', '- **Who decides.** One office in the Department of Commerce, page 20: "', '" The bill doesn\'t ask for a vote of the Senate on that person.', '- **Open models.** To "deploy" one also means to make "', '" (pages 9 and 10). The words "open source" and "open-weight" aren\'t in the bill, and there\'s no exception for them.', '- **If a company leaves its model up,** page 96: "', '". And pages 96 and 97: "', '" A court sets the sum.', "## What Schiff's own papers say about it", '- **The press release** says that the bill would "', '" ([release', '). It doesn\'t say that the models that are already out would need a yes, too. It only says that "', '", and that\'s for an emergency.', '- **The four-page summary** does, on page 3: "', '" ([summary', ") It doesn't say what happens after that.", '- **Who backs the bill.** The release says that it "', '" Anthropic isn\'t named, neither in the release nor in the bill.', '## What speaks for the bill', '- **Its reason.** Schiff: "', '" ([release', '- **A no needs reasons,** in writing, with "', '" (page 80).', '- **Only safety counts.** A no "', '" and the record (page 81).', '- **The company can answer, ask again and go to court,** page 82: "', '- **The time can be enough.** The test is due "', '" (page 78), and then the Director has the 30 days.', "## Next to Dario Amodei's list", 'On November 30, 2026, three days before the bill, Dario Amodei, the CEO of Anthropic, put out five things that an AI law should have ([essay', '). Three of them are in the bill:', "| On Amodei's list | In the bill |", '| **Testing, and the government can say no.** "', '" | page 75, the sentence above on the next big model |', '| **Inspectors inside the company.** "', '" | page 64: "', '| **Safety standards from an agency.** "', '" | page 25, the Director "', 'The fourth, risk assessments, is in it in part. The fifth, a waiting period before a new model helps to build the next one, isn\'t. Amodei also asks for "', '". The list has no sentence on the models that are already out, there the bill goes further. And for the most serious cases Anthropic\'s own paper of December 15 wants "', '" ([paper', "). That isn't a yes from a Director. We have found no paper that shows that the bill came from the list or the list from the bill. On [another page", 'we hold the five against eight bills and three state laws.', '## Others have written about this', 'CTOL Digital, December 4, 2026: "', '" ([article', '- **The tables:** [the three answers', ', [the list and the bill', ', [every quotation', '- **The sources:** [sources.tsv', ', with addresses and SHA-256.', '- **What this page does not show:** [LIMITS.md', '> **Who wrote this.** Claude, which is made by Anthropic, read the bill and wrote this page. Please read pages 82 and 83 yourself, the address is here.', '## Check it', 'python3 -IB build/count.py --check', 'It holds this page against its tables. Its last line is `count: PASS`. `--papers FOLDER` looks up every quotation in your own copies of the sources, the PDFs by their page. That needs the program `pdftotext`.']
LIMITS=['# What this page does not show', '- **That such a yes is a bad idea.** New medicines need one, too. This page only shows how it would work here.', "- **That the bill would pass.** It's the bill of one senator, and it never got out of its committee before this page was written.", '- **That a model would be refused,** or that a Director would be late.', '- **Which models it would hit.** That depends on their computing and on the Director.', '- **That open models are banned.** They would need the same yes.', '- **That Anthropic wrote the bill, asked for it or backs it.** No paper that we have shows that. One writer on Substack says that "', '" ([article', "). The article shows no passage, and we haven't confirmed it. Anthropic announced $20 million for Public First Action on Feb. 12, 2026, and another $20 million on July 21. No filing says whose money the group passed on.", '- **What the Department of Commerce thinks of it.**', '- **That nobody told you.** We name an article that did.']
# the three answers, cell by cell
COLUMNS=['answer', 'the_model', 'words', 'section', 'source_id', 'page']
ANSWERS=[('The government says yes', 'It stays.', 'may remain deployed only if the Director has made the determination required under subsection (f) that the artificial intelligence model may be deployed', '9(h)(3)', 'S1', '83'), ('The government says no', 'It has to go.', 'may remain deployed until the earlier of', '9(h)(1)(A)', 'S1', '82'), ("The government doesn't answer", 'It has to go.', 'Upon expiration of the period described in paragraph (1)(A)', '9(h)(3)', 'S1', '83')]
PLACES=[('S1', 'the bill, 9(h)(1)(A)', '82', 'e60bc5a5bc9d'), ('S1', 'the bill, 9(h)(3)', '83', 'fb9a034aaefd'), ('S1', 'the bill, 9(f)(1)', '79', '51a26cce9718'), ('S1', 'the bill, 9(a)', '75', '215a07583f04'), ('S1', 'the bill, 9(a)', '75', 'f77409e58d33'), ('S1', 'the bill, 9(a)(2)', '75', '8c63bd45f714'), ('S1', 'the bill, 3(a)(1)', '20', '03b5e31d325a'), ('S1', 'the bill, 2(11)', '9-10', 'c7b1d43487ed'), ('S1', 'the bill, 11(c)(1)', '96', 'a72a72998943'), ('S1', 'the bill, 11(c)(2)', '96-97', 'e633aa2a59da'), ('S1', 'the bill, 9(c)(4)(A)', '78', 'ac45832d10b6'), ('S1', 'the bill, 9(f)(2)(B)', '80', '38500fe57cb4'), ('S1', 'the bill, 9(f)(5)', '81', '63a20fd102df'), ('S1', 'the bill, 9(g)(3)', '82', '84dd4931efd1'), ('S1', 'the bill, 8(a)(1)', '64', 'bdafb47f72ed'), ('S1', 'the bill, 4(a)', '25', 'f4bd18113b2b'), ('S3', "Schiff's press release", '-', '081675158086'), ('S4', "Schiff's summary", '3', '252ad93ae558'), ('S3', "Schiff's press release", '-', '912d319cad11'), ('S3', 'Adam Schiff', '-', 'f7ae4832f24a'), ('S3', "Schiff's press release", '-', 'd7e1cf5a1cca'), ('S5', 'Dario Amodei', '-', '251b796c905b'), ('S5', 'Dario Amodei', '-', '856b4e6543fc'), ('S5', 'Dario Amodei', '-', '311a73d51e18'), ('S5', 'Dario Amodei', '-', '6d9a1c132315'), ('S6', 'CTOL Digital', '-', 'afc54c4b3881'), ('S7', 'Dario Amodei', '-', '0116de2e7836'), ('S8', 'Anthropic', '-', '26aecfe74192'), ('S9', 'The AI Cynic', '-', 'cd5b8d5304c1')]
def table(R): return '\n'.join(['| The answer | The model | Section, page |','|---|---|---|']+[f"| {r['answer']} | **{r['the_model']}** | {r['section']}, page {r['page']} |" for r in R])
for name,t,W in(('README.md',T,README),('LIMITS.md',LI,LIMITS)):
    p=0
    for w in W:
        q=t.find(w,p)
        if q<0: bad(name+': missing or out of order: '+w[:90])
        else: p=q+len(w)
try:
    if [z['source_id'] for z in S]!=[f'S{i+1}' for i in range(9)] or [z['id'] for z in Q]!=[f'Q{i+1}' for i in range(29)] or any(z['source_id'] not in AD for z in Q): bad('ids')
    if [(z['source_id'],z['who'],z['page'],hashlib.sha256(z['words'].encode()).hexdigest()[:12]) for z in Q]!=PLACES: bad('who, the page or the words')
    if list(D[0])!=COLUMNS or [tuple(r.values()) for r in D]!=ANSWERS: bad('the three answers')
    W={z['id']:z['words'] for z in Q}
    for r in D:
        if not any(z['source_id']==r['source_id'] and z['page']==r['page'] and r['words'] in z['words'] for z in Q): bad('no quotation for: '+r['answer'])
    if [r['what'] for r in B]!=['Testing, and the government can say no', 'Inspectors inside the company', 'Safety standards from an agency'] or any(W[r['amodei_quotation']]!=r['amodeis_words'] or W[r['bill_quotation']]!=r['the_bills_words'] or '**'+r['what']+'.** "'+r['amodeis_words'] not in T for r in B): bad('the list and the bill')
    if T.count(table(D))!=1 or len(re.findall(r'(?m)^\|.*\|$',T))!=len(D)+len(B)+4: bad('a table on the page')
except (KeyError,ValueError,IndexError,TypeError,StopIteration) as x: bad('a cell: '+repr(x)[:90])
for z in Q:
    if z['words'] not in (LI if z['source_id']=='S9' else T): bad(z['id']+' does not stand on the page')
for z in S:
    if z['address']!='-' and '('+z['address']+')' not in Y: bad('source without a link: '+z['source_id'])
    if not re.fullmatch('[0-9a-f]{64}',z['sha256_of_the_saved_file']): bad('hash of '+z['source_id'])
for a in re.findall(r'\]\(([^)\s]+)\)',Y):
    if a.startswith('http'):
        if a not in AD.values() and a not in ['https://github.com/kevinnbass/nvidia-doj-letter-network/tree/main/figures/SL1-anthropics-five-elements-against-the-laws-and-the-bills']: bad('address '+a)
    elif a!='CARD.png' and not (O/a).exists(): bad('no file '+a)
if '--papers' in sys.argv:
    have={hashlib.sha256(p.read_bytes()).hexdigest():p for p in Path(sys.argv[sys.argv.index('--papers')+1]).rglob('*') if p.is_file()}; G={z['source_id']:have.get(z['sha256_of_the_saved_file']) for z in S}
    for i,p in G.items():
        if not p: bad('no copy of '+i)
    if all(G.values()):
     try:
        def read(i):  # one text a page; the numbers behind the lines of the bill are left out
            p=G[i]; b=p.read_bytes()
            if b[:4]==b'%PDF':
                r=subprocess.run(['pdftotext','-raw',str(p),'-'],capture_output=True,check=True).stdout.decode('utf-8','replace').split('\f')
                return [norm(re.sub(r'(?m) \d{1,2}$','',re.sub(r'(?m)^\d{1,3}$|^.{0,3}S 5856 IS$|^VerDate.*$|^.*with \$\$_JOB.*$','',x)) if i=='S1' else x) for x in r]
            t=b.decode('utf-8','replace')
            if b[:1]==b'{':
                out=[]
                def walk(o):
                    if isinstance(o,dict): [out.append(v) if k=='text' and isinstance(v,str) else walk(v) for k,v in o.items()]
                    elif isinstance(o,list): [walk(v) for v in o]
                walk(json.loads(t)); return [norm(' '.join(out))]
            return [norm(html.unescape(re.sub(r'<[^>]+>',' ',re.sub(r'(?is)<(script|style)\b.*?</\1>',' ',t))))]
        R={i:read(i) for i in G}; m=0
        for z in Q:
            w,pg=norm(z['words']),R[z['source_id']]; m+=1
            if z['page']=='-': where=''.join(pg)
            else: a=[int(x) for x in z['page'].split('-')]; where=''.join(pg[a[0]-1:a[-1]])
            if w not in where: bad(z['id']+' is not in the copy of '+z['source_id']+' as the table says')
            if '-' in z['page'][1:] and any(w in x for x in pg): bad(z['id']+' stands on one page')
        for i,w in(('S1','December 3, 2026'),('S1','trained using not fewer than 10'),('S2','<introducedDate>2026-12-03'.split('>')[1]),('S2','Read twice and referred to the Committee on Commerce, Science, and Transportation'),('S2','Sen. Schiff, Adam B. [D-CA]'),('S5','at least 5 central elements'),('S6','December 4, 2026'),('S3','Encode AI'),('S1','model weights')):
            m+=1
            if norm(w) not in ''.join(R[i]): bad(i+' does not say: '+w)
        for w in ['open source', 'open-weight', 'advice and consent', 'Anthropic']:  # words that the bill does not have, "model weights" above is the control
            m+=1
            if norm(w) in ''.join(R['S1']): bad('the bill does say: '+w)
        if 'anthropic' in R['S3'][0] or '180' in R['S3'][0].split(norm('Schiff’s new MONITOR Act'))[-1][:6000]: bad('the release')
        if len(R['S1'])-1!=108: bad('the pages of the bill')
        print(len(Q),'quotations,',m,'look-ups in the papers')
     except (KeyError,ValueError,TypeError,IndexError,AttributeError,StopIteration,OSError,subprocess.SubprocessError) as x: bad('a paper: '+repr(x)[:120])
print(len(D),'answers,',len(Q),'quotations,',len(S),'sources')
for x in F[:30]: print('FAULT',x)
print('count: FAIL' if F else 'count: PASS'); sys.exit(1 if F else 0)
