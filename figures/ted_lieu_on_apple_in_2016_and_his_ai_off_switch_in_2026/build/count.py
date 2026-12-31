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
README=['# In 2016 Congressman Ted Lieu asked where the coercion stops when the government makes Apple write software. In 2026 his AI Kill Switch Act would let Homeland Security, after an incident, order a company to shut its AI down, or to lock out a single user', '| Day | What | In the words of the paper |', '| February 17, 2016 | Ted Lieu on the order to Apple | ["Where does this kind of coercion stop?"', '| February 17, 2016 | Ted Lieu on what could come next | ["Can the government force Amazon to write software that identifies who might be suspicious based on the books they ordered?"', '| March 28, 2016 | Ted Lieu, when the case was dropped | ["extraordinary restraint when it comes to exerting extraordinary powers"', '| July 23, 2026 | His bill, on whom a company must be able to lock out | ["an account, user, or use pattern identified by such covered entity or the Secretary as posing a risk"', '| July 23, 2026 | His bill, on the order after an incident | ["the Secretary may order the covered entity at issue to take action proportionate to the nature and immediacy of such incident"', '| July 23, 2026 | His bill, on what users get | ["Notify to the extent practicable each operator or user"', '| August 14, 2026 | Ted Lieu on the off switch | ["', '| August 21, 2026 | Ted Lieu and Nathaniel Moran on the bill | ["It\'s the lightest of government touches"', '## 2016, the iPhone', 'In December 2015 two terrorists [killed 14 people', "in San Bernardino, California. One of them had used an iPhone, and the FBI couldn't get into it. In February 2016 a judge ordered Apple to help. Congressman Ted Lieu (D-Calif.) [wrote on February 17", '[On February 25', 'he wrote who should decide:', "On March 28 the government dropped the case. The FBI had gotten into the phone [without Apple's help", '. Lieu [on that day', '## 2026, the AI Kill Switch Act', 'On July 23, 2026 Lieu introduced [H.R. 9917', 'with Nathaniel Moran (R-Tex.). By [the bill status file', "17 members are on it, 15 Democrats and two Republicans. It went to the Homeland Security Committee and to a subcommittee, and there's no vote in the file.", '**What the companies must always be able to do.** The bill names four things:', 'So the company or the Secretary of Homeland Security points out the user, and the company has to be able to lock that user out.', '**The order.** To order it the Secretary needs an incident first:', '**What counts as an incident.** Any one of four: at least 10 deaths or $100 million of damage, sabotage of a shutdown, an AI that hides what it can do or what it does, or "a loss-of-control scenario". That\'s when an AI', '**The fine** for breaking an order, after notice and a chance for a hearing:', "**Who's covered.** AI systems whose computing cost over $100 million, from companies that earned at least $500 million with them the year before. After that:", 'The Secretary has to weigh the burden for small companies there. Personal, academic and non-commercial use is exempt.', '## Who can go to court', 'The company. It can ask the Secretary to think again within 48 hours,', 'And it can go to a federal court of appeals:', 'The bill gives the users a notice from the company, "to the extent practicable", that there\'s an order and', "There's no way to court for a user in the bill.", '## Who would give the order', 'The Secretary of Homeland Security, whoever has the job, after consulting the Secretary of Commerce and the Director of National Intelligence. The Secretary acts "through the Director", and in that part of the law that\'s [the head of the government\'s cyber agency, CISA', 'On January 9, 2026 Lieu [said', 'that the head of Homeland Security should resign, and on March 23 [the Senate confirmed a new one', '. He introduced the bill in July.', '## What he says about it', 'On [August 14, 2026', 'Lieu explained the bill:', 'And he and Moran in [Newsweek', 'on August 21:', 'On January 3, 2027, when the new Congress meets, Lieu [becomes chair of the House Democratic Caucus', '## What speaks for him', "- **They aren't the same case.** In 2016 it was about weakening the lock on everybody's phone to help the police. His bill is about a company switching off its own product when something has gone wrong.", '- **In 2016 he wanted Congress to decide.** A bill is Congress deciding.', '- **The order has to fit the incident.** It has to be "proportionate", and he writes that turning an AI off comes last: "restrict first, shut down only when nothing less will do".', '- **He says it openly.** He and Moran write in Newsweek that people could "cut off user access".', '- **He wants the rules before the emergency.** "Emergencies are the wrong time to invent procedure", he writes.', '- **He compares it to a recall,** as with bad food, toys and cars.', '- **Most voters are for an off switch,** 86 percent by [the poll that he cites', ', from The AI Policy Institute.', '- **In the summer of 2026 AI models got into other computers during tests** at OpenAI, Anthropic and Meta, he writes.', "His release on the bill, his Newsweek piece and the articles of August 14 and December 8, 2026 don't mention the case of 2016.", '## What is in this folder', '- **The tables:** [then and now', ', [every quotation', '- **The sources:** [sources.tsv', ', with addresses and SHA-256.', '- **What this page does not show:** [LIMITS.md', '> **Who wrote this.** Claude, which is made by Anthropic, read these papers and wrote this. Anthropic would very likely fall under the bill. Please read them yourself.', '## Check it', 'python3 -IB build/count.py --check', 'python3 -I data/recount.py FOLDER', 'The first program holds this page against its tables. Its last line is `count: PASS`. `--papers FOLDER` looks up every quotation in your own copies of the sources. The second one takes the same folder and looks in the bill if the four things, the user, the order, the notice, the way to court and the yearly update stand where the page says, and it counts the members on the bill. Its last line is `recount: PASS`.']
LIMITS=['# What this page does not show', "- **That Lieu changed his mind.** The two cases aren't the same, and he wanted Congress to decide in 2016, too.", '- **That he has never explained it.** We only found no place where he does.', '- **That Homeland Security could switch off any AI at any time.** An order needs a covered incident, and it has to be "proportionate".', "- **That Homeland Security could order a user locked out at any time.** The company has to be ABLE to lock out every user that the Secretary names as a risk. The Secretary can ORDER it after an incident. What follows if the Secretary names somebody without an incident, the bill doesn't say.", "- **That a locked-out user has no rights at all.** The bill has no way to court for a user. We didn't check what other laws give one.", "- **That the bill touches encryption or hands over anybody's data.** It doesn't say so.", '- **What he said about the head of Homeland Security in January 2026, and why.** The page only has the day, because this is about the office and not about a person.', "- **That it's law.** There's no vote in the bill status file of December 12, 2026, which was still the newest on December 25. A bill ends with its Congress, and this one ends on January 3, 2027.", '- **That this print is the last word.** We read the bill as introduced.', '- **What Apple would have written.** It never came to that.']
# who says each quotation, in which source, on which page, and the first 12 signs of the SHA-256 of its words
PLACES=[('S1', 'Ted Lieu', '-', '978fb66ce788'), ('S1', 'Ted Lieu', '-', '86008c95ba7b'), ('S1', 'Ted Lieu', '-', '5c8a2d9f1e4d'), ('S1', 'Ted Lieu', '-', 'd4376c84c199'), ('S3', 'Ted Lieu', '-', '3d0b06559628'), ('S4', 'Ted Lieu', '-', '63c25d7e20a6'), ('S6', 'H.R. 9917', '-', '0e1f44f8e88b'), ('S6', 'H.R. 9917', '-', 'd4be9ab1ab58'), ('S6', 'H.R. 9917', '-', '109d7bf7133b'), ('S6', 'H.R. 9917', '-', '6f7aff4dcdca'), ('S6', 'H.R. 9917', '-', '57524b9c965f'), ('S6', 'H.R. 9917', '-', 'b4ee5b8c4c34'), ('S6', 'H.R. 9917', '-', '3be5cea006f1'), ('S6', 'H.R. 9917', '-', '4dbf80768f19'), ('S6', 'H.R. 9917', '-', '590d23df247d'), ('S6', 'H.R. 9917', '-', '5d095e947c0d'), ('S6', 'H.R. 9917', '-', 'ffba03e25de7'), ('S8', 'Ted Lieu', '-', 'd1f537eef754'), ('S8', 'Ted Lieu', '-', 'f9aa18aa40ea'), ('S8', 'Ted Lieu', '-', '4e0a25b947cc'), ('S9', 'Nathaniel Moran and Ted Lieu', '-', '3679a4bc300d'), ('S9', 'Nathaniel Moran and Ted Lieu', '-', '6f644f4abf76')]
# the other tables, cell by cell, and the columns that stand on the page
TABLES={'then_and_now.tsv': [('February 17, 2016', 'Ted Lieu on the order to Apple', 'Where does this kind of coercion stop?', 'S1'), ('February 17, 2016', 'Ted Lieu on what could come next', 'Can the government force Amazon to write software that identifies who might be suspicious based on the books they ordered?', 'S1'), ('March 28, 2016', 'Ted Lieu, when the case was dropped', 'extraordinary restraint when it comes to exerting extraordinary powers', 'S4'), ('July 23, 2026', 'His bill, on whom a company must be able to lock out', 'an account, user, or use pattern identified by such covered entity or the Secretary as posing a risk', 'S6'), ('July 23, 2026', 'His bill, on the order after an incident', 'the Secretary may order the covered entity at issue to take action proportionate to the nature and immediacy of such incident', 'S6'), ('July 23, 2026', 'His bill, on what users get', 'Notify to the extent practicable each operator or user', 'S6'), ('August 14, 2026', 'Ted Lieu on the off switch', "Your iPhone has one: if it's stolen, you can erase it remotely.", 'S8'), ('August 21, 2026', 'Ted Lieu and Nathaniel Moran on the bill', "It's the lightest of government touches", 'S9')]}
SHOWN={'then_and_now.tsv': ['day', 'what', 'words']}
# files with their hashes
DATA={'data/recount.py': '92781ff5e7cca72791d8ccaab76fa4790d9e16cec744d0a7c59d6a0a901cbf75'}
S=rows('sources.tsv'); Q=rows('tables/quotations.tsv'); T,LI=((O/n).read_text(encoding='utf-8') for n in('README.md','LIMITS.md')); Y=T+LI; AD={z['source_id']:z['address'] for z in S}
fix=str.maketrans({'\u2019':"'",'\u2018':"'",'\u201c':'"','\u201d':'"'}); norm=lambda t:re.sub(r'[\W_]+','',t.translate(fix)).lower()
for name,t,W in(('README.md',T,README),('LIMITS.md',LI,LIMITS)):
    p=0
    for w in W:
        q=t.find(w,p)
        if q<0: bad(name+': missing or out of order: '+w[:90])
        else: p=q+len(w)
try:
    if [z['source_id'] for z in S]!=[f'S{i+1}' for i in range(14)] or [z['id'] for z in Q]!=[f'Q{i+1}' for i in range(22)] or any(z['source_id'] not in AD for z in Q): bad('ids')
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
