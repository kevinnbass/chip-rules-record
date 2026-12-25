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
README=['# "If you\'re behind and the guy in front\'s willing to slow down, you should very seriously think about letting them." Biden\'s security adviser said that as he played an adviser to Xi Jinping. Three weeks later, as himself, he said that America should slow AI down', "Jake Sullivan was President Biden's national security adviser for all four years. [Harvard", ', where he teaches now: "', '| Day | Who he speaks as | His words |', '| September 17, 2026 | an adviser to Xi Jinping, in an announced game | "you should very seriously think about letting them" |', '| September 17, 2026 | himself, about the speech of the other adviser | "a quite faithful reflection of probably where the main line of thinking is in China right now" |', '| October 8, 2026 | himself, asked what he would do with his old job | "even without an agreement with China, should be taking steps to impose a degree of slowdown" |', '## The game was announced', 'On September 17, 2026 [his podcast', "came out with a debate. Two advisers talk to Xi Jinping, one for a deal with America on AI and one against it. Sullivan told the listeners twice that it's a game.", 'His own part: "', '". The other adviser was his co-host Jon Finer, who had worked with him in Biden\'s White House.', "## Sullivan, playing Xi's adviser", 'What he asks "Mr. President" for: "', 'His first reason:', 'His second one was that China\'s leaders could lose their grip, too: "', '". The third one was that Chinese AI could do harm in other countries and lose its good name there. The fourth:', 'And the end of his speech:', '## Jon Finer, playing the other adviser', 'He names Dario Amodei, Sam Altman and Elon Musk as people who want to slow down anyway. And then:', "## Sullivan answers him, still as Xi's adviser", '## After the game, as himself', '"Your lay-down" is Finer\'s speech, the one with "sit back". So by Sullivan\'s own word that speech is closer to how Beijing thinks than the part he played himself.', '## Three weeks later, as himself', 'October 8, 2026, the GZERO Summit in London. The host asks what he\'d do "', 'He goes on:', "That's from the [transcript of the London Stock Exchange Group", ", which runs host and guest together without names. For the first sentence there's a film: [GZERO's own video", "has Sullivan with his name on the screen, and he says it from 2:00 to 2:14. Thirteen machine readings of that sound had it word for word the same. They're on [an older page of ours", ', which has the same sentence for another reason.', '## What the two talks have to do with each other', "In the game one adviser says: make a deal, a slowdown helps us. The other one says: don't even make a deal, America is doing it to itself. In London Sullivan wants America to begin on its own, without a deal. That's the case that the second adviser told Xi to wait for.", "That's our reading. He doesn't put the two together himself.", '## His reasons, and what speaks for him', '- **It was a game.** He never says as himself that a slowdown would be good for China.', '- **In the game he argued for a deal,** one that binds China, too. He says there that without a deal much harder chip controls would be more likely.', '- **China would get slower, too,** he says in London, because its AI learns so much from ours.', '- **Our AI companies are easy to break into.** The transcript of London: "', '". A pause could give them time to lock the doors.', '- **It wouldn\'t be for good.** "', '- **Beijing doesn\'t see it as a gift.** The transcript of London has "', '", and of somebody who\'s behind it says: "', '" In the podcast he says that', '- **He wants China to come along.** His way there: "', '", and then he\'d go to China and say that it has to act now.', '- **The tables:** [the two talks', ', [every quotation', '- **The sources:** [sources.tsv', ', with addresses and SHA-256.', '- **What this page does not show:** [LIMITS.md', "> **Who wrote this.** Claude, which is made by Anthropic, read both transcripts and wrote this. Anthropic's CEO is one of those who want to slow AI down. Please read the debate yourself, it's at the end of the episode.", '## Check it', 'python3 -IB build/count.py --check', 'It holds this page against its tables. The last line is `count: PASS`. `--papers FOLDER` looks up every quotation in your own copies of the sources.']
LIMITS=['# What this page does not show', '- **That Sullivan said as himself that a slowdown helps China.** He said it in a game, and he told the listeners so.', "- **That he contradicted himself or changed his mind.** He has reasons for both, and they're on the page.", '- **That he wants to help China.** He wants America to stay safe and ahead, by his own words.', '- **That China would do what his adviser said.** He says himself that the main line in Beijing is another one.', '- **That he asked for a pause of the training in so many words.** The transcript of London has the word "pause", but it names no speakers, and we have no recording of that part.', "- **How the debate of September sounds.** We read the podcast's own transcript. We didn't hear the recording.", "- **What he wrote in the New York Times in December 2026.** We haven't read that essay there, so it isn't on this page.", "- **That a slowdown is right or wrong.** That's for the reader."]
# who says each quotation, in which source, on which page, and the first 12 signs of the SHA-256 of its words
PLACES=[('S1', 'Jake Sullivan, as himself', '-', '7187a5dad358'), ('S1', 'Jake Sullivan, as himself', '-', '998ea0b01aa5'), ('S1', 'Jake Sullivan, as himself', '-', '81b3cdb35676'), ('S1', 'Jake Sullivan, playing an adviser to Xi Jinping', '-', 'b34c070ed234'), ('S1', 'Jake Sullivan, playing an adviser to Xi Jinping', '-', 'ab6ab3d89658'), ('S1', 'Jake Sullivan, playing an adviser to Xi Jinping', '-', '21c41ee6d3df'), ('S1', 'Jake Sullivan, playing an adviser to Xi Jinping', '-', '11e81ef87c49'), ('S1', 'Jake Sullivan, playing an adviser to Xi Jinping', '-', 'c6d7af3eca05'), ('S1', 'Jon Finer, playing the other adviser', '-', 'd37985f18a72'), ('S1', 'Jon Finer, playing the other adviser', '-', '26bf17540545'), ('S1', 'Jon Finer, playing the other adviser', '-', 'b938b1fd2425'), ('S1', 'Jake Sullivan, playing an adviser to Xi Jinping', '-', '169a6054c9ab'), ('S1', 'Jake Sullivan, playing an adviser to Xi Jinping', '-', 'bfa1f7fbbb44'), ('S1', 'Jake Sullivan, as himself', '-', 'cb78a3c6a38c'), ('S1', 'Jake Sullivan, as himself', '-', 'aa9d56b2f0ec'), ('S2', 'the host', '-', 'c7d4a94b263f'), ('S2', 'Jake Sullivan, as himself', '-', '1541837ee5f0'), ('S2', 'Jake Sullivan, as himself', '-', '81c3de98e6d7'), ('S2', 'Jake Sullivan, as himself', '-', '95d3daabd9d4'), ('S2', 'the transcript of London', '-', '9355ec5590b5'), ('S2', 'the transcript of London', '-', '4c8b072eae6f'), ('S2', 'the transcript of London', '-', '151742be55c6'), ('S2', 'the transcript of London', '-', '0e4227ccc74a'), ('S2', 'the transcript of London', '-', '1f0689f04134'), ('S3', 'Harvard Kennedy School', '-', '9b0d6c0ad63b'), ('S3', 'Harvard Kennedy School', '-', '823707c5373f')]
# the other tables, cell by cell, and the columns that stand on the page
TABLES={'the_two_talks.tsv': [('September 17, 2026', 'an adviser to Xi Jinping, in an announced game', '"you should very seriously think about letting them"', 'S1'), ('September 17, 2026', 'himself, about the speech of the other adviser', '"a quite faithful reflection of probably where the main line of thinking is in China right now"', 'S1'), ('October 8, 2026', 'himself, asked what he would do with his old job', '"even without an agreement with China, should be taking steps to impose a degree of slowdown"', 'S2')]}
SHOWN={'the_two_talks.tsv': ['day', 'he_speaks_as', 'his_words']}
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
    if [z['source_id'] for z in S]!=[f'S{i+1}' for i in range(3)] or [z['id'] for z in Q]!=[f'Q{i+1}' for i in range(26)] or any(z['source_id'] not in AD for z in Q): bad('ids')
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
        if a not in AD.values() and a not in ['https://www.youtube.com/watch?v=H6znKNSalF8', 'https://github.com/kevinnbass/chip-rules-record/tree/main/figures/that_was_always_the_thesis_four_from_bidens_white_house']: bad('address '+a)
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
