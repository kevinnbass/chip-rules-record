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
README=['# Amazon owns 14.6 percent of Anthropic. Its CEO says that it\'s "very dangerous" to have all the power over AI in just a couple of companies, and he doesn\'t think that we\'ll want governments to do the checking', '| Question | Who | In his own words |', '| Is it dangerous? | Andy Jassy, Amazon, December 16, 2026 | ["', '| Who should check new models? | Andy Jassy, Amazon, December 16, 2026 | ["I don\'t think we\'re going to want governments doing it"', '| Who should check new models? | Dario Amodei, Anthropic, July 27, 2026 | ["', '| Ban open models? | Andy Jassy, Amazon, December 16, 2026 | ["we will be making a huge mistake as a country if we fall prey to legislating out open models"', '| Ban open models? | Dario Amodei, Anthropic, July 27, 2026 | ["', '## Andy Jassy, December 2026', 'Andy Jassy runs Amazon. In an interview for the All-In podcast that came out on December 16, 2026, David Friedberg asked him what happens to the world if open AI models are regulated away. Those are models that anybody can download and run. Jassy, by [the transcript on Happy Scribe', 'And on the open models:', 'Then Friedberg came to Anthropic. He said that Amazon owns "20 to 25 percent" of it. The prospectus has two numbers for that, 14.6 and 23.6, see below. Jassy on Anthropic\'s CEO:', 'And in the same answer, on who should check the models:', 'So Jassy wants new models looked at before they come out, too:', 'And a few sentences later:', "He doesn't say who picks that small group of people.", '## Dario Amodei, July 2026', "Dario Amodei runs Anthropic. On July 27, 2026 he published [Anthropic's position on open-weights models", 'His third point:', 'He says that recent proposals of the industry come close to that, with tests for the most capable models only,', 'And he writes that this is close to a consensus:', 'And at the end:', 'He has two worries about open models. It\'s hard to put guardrails on them, and "once weights are released they cannot be withdrawn". A model that\'s good enough could be used for cyberattacks or biological attacks. He doesn\'t write there that the government itself has to run the tests.', '## What Amazon owns', "[Anthropic's prospectus", 'of November 18, 2026, page 22, on the shares after the sale, as of September 30, 2026:', 'It says that this is class N stock for Amazon and Google. On page 21:', "Amazon also has notes that can be turned into more shares. They aren't in the 14.6 percent. The next sentence on page 22 says what it would be", 'And it says that Amazon "has elected not to waive" that cap for the offering. So Friedberg\'s "20 to 25 percent" can be the number with the notes.', '## What speaks for them', '- **Amodei is against a ban on open models,** and Jassy says that he believes him.', "- **By the proposals that Amodei praises, small models wouldn't be tested at all.**", '- **Jassy wants checks before a model comes out, too.** He wants the industry to get together and do it, and Amodei wants it to be mandatory.', "- **Jassy sells an open model of his own.** It's called Ergo, he praises it in the same answer, and [TIKR", ", a site on stocks, writes that Amazon's plan for cheaper AI leans on it.", '- **Jassy doesn\'t expect that only two or three are left.** He thinks that in about three years there will be "about half a dozen to eight Western models that are about as good as each other", with Anthropic, OpenAI and Amazon among them.', '- **Nobody asked Jassy about a law that Amodei wants.** He speaks about laws against open models.', '## What is in this folder', '- **The tables:** [who said what', ', [every quotation', '- **The sources:** [sources.tsv', ', with addresses and SHA-256.', '- **What this page does not show:** [LIMITS.md', "> **Who wrote this.** Claude, which is made by Anthropic, read these papers and wrote this. It's about Anthropic's own CEO and one of its biggest owners. Please read them yourself.", '## Check it', 'python3 -IB build/count.py --check', 'python3 -I data/recount.py FOLDER', "The first program holds this page against its tables. Its last line is `count: PASS`. `--papers FOLDER` looks up every quotation in your own copies of the sources. The second one takes the same folder, holds the percentages of Amazon and Google in the prospectus against their numbers of shares, and looks if Jassy's sentences stand in this order in the transcript. Its last line is `recount: PASS`."]
LIMITS=['# What this page does not show', "- **That the transcript is right to the letter.** It was made by a machine. We held six of Jassy's sentences against the sound, and they stand. The others, and all of Friedberg's words, we have only from the transcript.", '- **That Jassy spoke against Amodei or against Anthropic.** He says that Amodei thinks there should be open models.', "- **That Jassy is against a law that Amodei wants.** He wasn't asked about one.", '- **That Anthropic wants to ban open models.** Amodei writes that it has never been for that.', '- **That Amodei wants the government to run the tests.** He writes "mandatory" and "requiring", and not who does it.', '- **That there is such a law today.**', '- **That Friedberg\'s "20 to 25 percent" is wrong.** With all its notes turned into shares Amazon would have 23.6 percent, by the prospectus.', '- **What Amazon owns today.** The 14.6 percent are from the prospectus of November 18, 2026.', '- **What Amazon does for or against laws on AI.**', "- **How much more Amazon's share would be worth with fewer companies.** The curve is our conclusion, without numbers, and it holds only if Anthropic is among those that are left.", '- **That Jassy expects only two or three.** He thinks that in about three years there will be "about half a dozen to eight" strong Western models.']
# who says each quotation, in which source, on which page, and the first 12 signs of the SHA-256 of its words
PLACES=[('S1', 'Andy Jassy', '-', 'ac6ef3cd03c9'), ('S1', 'Andy Jassy', '-', '639fb72718dd'), ('S1', 'Andy Jassy', '-', '36b3fe66dd0e'), ('S1', 'Andy Jassy', '-', 'ebd2624c2da0'), ('S1', 'Andy Jassy', '-', 'cf98a934db14'), ('S1', 'Andy Jassy', '-', 'ecb30d879d84'), ('S1', 'Andy Jassy', '-', '4151f22d7a29'), ('S1', 'Andy Jassy', '-', '5138ac419c8f'), ('S1', 'Andy Jassy', '-', '914a1c399911'), ('S1', 'Andy Jassy', '-', '1830e8e496bd'), ('S2', 'Dario Amodei', '-', '3b695e2b19dd'), ('S2', 'Dario Amodei', '-', 'eda930e1c9a6'), ('S2', 'Dario Amodei', '-', '172ebae434dd'), ('S2', 'Dario Amodei', '-', '6852e907c7e9'), ('S2', 'Dario Amodei', '-', '980b9d93eaf2'), ('S2', 'Dario Amodei', '-', 'b61bd75b388f'), ('S3', 'Anthropic', '22', '9965dd8e81f3'), ('S3', 'Anthropic', '22', 'f7dabf614794'), ('S3', 'Anthropic', '21', '59aaf559b42a'), ('S3', 'Anthropic', '22', 'a7131382754b')]
# the other tables, cell by cell, and the columns that stand on the page
TABLES={'the_days.tsv': [('Is it dangerous?', 'Andy Jassy, Amazon, December 16, 2026', 'Having all that power invested in just a couple of companies is very dangerous.', 'S1'), ('Who should check new models?', 'Andy Jassy, Amazon, December 16, 2026', "I don't think we're going to want governments doing it", 'S1'), ('Who should check new models?', 'Dario Amodei, Anthropic, July 27, 2026', 'All sufficiently capable models, open and closed, should go through mandatory safety testing.', 'S2'), ('Ban open models?', 'Andy Jassy, Amazon, December 16, 2026', 'we will be making a huge mistake as a country if we fall prey to legislating out open models', 'S1'), ('Ban open models?', 'Dario Amodei, Anthropic, July 27, 2026', 'Anthropic has never advocated for a ban on open-weights models.', 'S2')]}
SHOWN={'the_days.tsv': ['question', 'who', 'words', 'source_id']}
# files with their hashes
DATA={'data/recount.py': '2393afb3869ee9cd8236d9847470e9505309109c8704788eeb9a1c8f592fa105'}
S=rows('sources.tsv'); Q=rows('tables/quotations.tsv'); T,LI=((O/n).read_text(encoding='utf-8') for n in('README.md','LIMITS.md')); Y=T+LI; AD={z['source_id']:z['address'] for z in S}
fix=str.maketrans({'\u2019':"'",'\u2018':"'",'\u201c':'"','\u201d':'"'}); norm=lambda t:re.sub(r'[\W_]+','',t.translate(fix)).lower()
for name,t,W in(('README.md',T,README),('LIMITS.md',LI,LIMITS)):
    p=0
    for w in W:
        q=t.find(w,p)
        if q<0: bad(name+': missing or out of order: '+w[:90])
        else: p=q+len(w)
try:
    if [z['source_id'] for z in S]!=[f'S{i+1}' for i in range(4)] or [z['id'] for z in Q]!=[f'Q{i+1}' for i in range(20)] or any(z['source_id'] not in AD for z in Q): bad('ids')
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
