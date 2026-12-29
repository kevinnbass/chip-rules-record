"""Counts the tables again and holds the page and the card against them.  python3 -IB build/count.py --check"""
import re, sys, hashlib
from datetime import date
from PIL import Image, ImageChops
from collections import Counter
from pathlib import Path
O = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(O / 'build'))
import draw_card, derive
F = []


def ok(x, w):
    if not x:
        F.append(w)


def rows(n):
    L = [l.split('\t') for l in (O / n).read_text(encoding='utf-8').rstrip('\n').split('\n')]
    ok(all(len(r) == len(L[0]) for r in L), n + ': a line with too few or too many cells')
    return [dict(zip(L[0], r)) for r in L[1:]]


SAYS = 'times_it_says_artificial_intelligence'
fed, st, alll, wait, cnt, both, out, sam = (rows('tables/' + n + '.tsv') for n in (
    'congress_10_laws', 'states_249_laws', 'every_federal_law_read', 'passed_by_congress_not_yet_law', 'states_count', 'both_ways', 'left_out', 'sample_opened_at_the_states'))
src = rows('sources.tsv')
T, LI, ALT = ((O / n).read_text(encoding='utf-8') for n in ('README.md', 'LIMITS.md', 'ALT.txt'))
plain = lambda t: t.translate({0x2019: "'", 0x201c: '"', 0x201d: '"'})
nf, ns = len(fed), len(st)
title = f'Congress made {nf} AI laws. The states made {ns}.'
# Congress, a second way: out of every law read
again = {re.sub(r'\W', '', r['bill']).upper(): int(r[SAYS]) for r in alll if int(r[SAYS]) > 0}
ok(again == {re.sub(r'\W', '', r['bill']).upper(): int(r[SAYS]) for r in fed}, 'the federal laws are not those among all laws read that say the words')
nums = sorted(int(r['public_law'].split('-')[1]) for r in alll if r['public_law'].startswith('119-'))
ok(nums == list(range(1, 165)) and len(alll) == 167, 'a public law is missing from those read')
for r in fed:
    ok((int(r['characters']) >= 150000) == (r['giant_act'] == 'yes'), 'giant: ' + r['bill'])
    ok(f"| [{r['name']}]({r['paper']}) | {r['bill']} | {r['became_law']} | {r[SAYS]} | {r['giant_act']} |" in T, 'not on the page: ' + r['bill'])
for r in fed + st:
    lo,hi = ('2025-01-01','2026-12-25') if r in st else ('2025-01-03','2026-12-28')
    ok(int(r[SAYS]) >= 1 and lo <= date.fromisoformat(r['became_law']).isoformat() <= hi, 'words or day: ' + r['bill'])
# the states
keys = [(r['state'], r['bill'], r['became_law'][:4]) for r in st]
ok(len(set(keys)) == ns, 'a state law twice')
twins = {(r['state'], b, r['became_law'][:4]) for r in st for b in r['same_law_in_the_other_chamber'].split(', ') if b}
ok(not twins & set(keys), 'the same law counted in both chambers')
ok(not {(r['place'], r['bill']) for r in out} & {k[:2] for k in keys}, 'a law that was left out is counted')
c = Counter(r['state'] for r in st)
ok({r['place']: int(r['laws']) for r in cnt} == c and len(cnt) == 47 and 'All 47 places' in T, 'the count by state')
for r in cnt[:10]:
    ok(f"| {r['place']} | {r['laws']} |" in T, 'not on the page: ' + r['place'])
small = lambda R: sum(r['giant_act'] == 'no' for r in R)
ok([(r['congress'], r['states']) for r in both] == [(str(nf), str(ns)), (str(small(fed)), str(small(st)))], 'both ways')
for r in both:
    ok(f"| {r['congress']} | {r['states']} |" in T, 'both ways, on the page')
once = lambda R: sum(r[SAYS] == '1' for r in R)
ok(f'{once(st)} of the {ns} state laws and {once(fed)} of the {nf} federal ones say it exactly once' in LI, 'how many say it once')
# waiting bills
ok(len(wait) == 10 and any(r['bill'] == 'S. 6088' for r in wait) and not {r['bill'] for r in wait} & {r['bill'] for r in fed}, 'the waiting bills')
ok(f'If all ten become law, Congress has {nf + len(wait)}.' in T, 'the sum with the waiting bills')
for r in wait:
    ok(f"| [{r['bill']}]({r['paper']}) | {r['sent_to_the_president']} |" in T, 'not on the page: ' + r['bill'])
o = [r for r in sam if r['opened'] == 'yes']
ok(all(int(r[SAYS]) > 0 for r in o) and f'{len(sam)} laws sampled for a second check at the states, {len(o)} opened, and all {len(o)} say' in T, 'the sample')
other = rows('tables/every_other_enrolled_text_read.tsv')
bare = lambda b: re.sub(r'\W', '', b).upper()
ok(len(other) == len({r['bill'] for r in other}) == 223 and {bare(r['bill']): r[SAYS] for r in other if r[SAYS] != '0'} == {bare(r['bill']): r[SAYS] for r in wait}, 'the waiting bills are not those among all enrolled texts that say the words')
ok(f'{len(other) - 1 + len(alll)} texts of this Congress' in T and f'We read the other {len(other) - 1}, too' in T, 'the number of enrolled texts')
ok(not {bare(r['bill']) for r in other} & {bare(r['bill']) for r in alll}, 'a law among the other texts')
# page, card, addresses
ok(T.startswith(f'# {title}\n\n![{ALT.strip()}](CARD.png)'), 'the title or the words under the picture')
ok(draw_card.numbers() == (nf, ns) and ' '.join(draw_card.HEAD).format(nf, ns) == title and ALT.startswith(title), 'the title of the card')
for path,body in derive.files():
    ok(path.read_text()==body, 'recomputed '+path.name+' differs from the saved table')
cells,monthly,mentions,quotes,votes,reopened,scope=map(derive.rows,
    ['map','monthly','mentions','passages','votes','reopened','scope'])
ok(len(cells)==len({r['code'] for r in cells})==len({r['state'] for r in cells})==51,'missing or duplicate place')
ok(all(c[r['state']]==int(r['laws']) for r in cells) and sum(int(r['laws']) for r in cells)==ns,'state labels and sum')
ok(len(monthly)==24 and [sum(int(r[k]) for r in monthly) for k in ('states','congress')]==[ns,nf],'monthly totals')
for key,group in [('states',st),('congress',fed)]:
    for row in monthly:
        ok(int(row[key])==sum(r['became_law'].startswith(row['month']) for r in group),key+' '+row['month'])
for r in fed:
    ok(any(x['bill']==r['bill'] and x['mentions']==r[SAYS] and x['giant']==r['giant_act'] for x in mentions),'mentions '+r['bill'])
total=sum(int(r[SAYS]) for r in fed)
ok(len(mentions)==nf and str(total)+' mentions' in T and str(total)+' federal mentions' in ALT,'federal mentions')
ok(scope[0]['giant_threshold']=='150,000' and scope[0]['pending'] in ALT and 'was not yet law' in ALT,'limits and threshold')
ref={r['source_id']:r for r in src}
hashes={r['source_id']:r['sha256'] for r in reopened}
for r in reopened:
    sid=r['source_id']
    if sid not in ('S23','S29','S30'):
        ok(hashes[sid]==ref[sid]['sha256_of_the_saved_file'],'paper '+sid)
headline,detail=draw_card.panel_three(mentions,scope[0]['side'])
ok(headline in T and headline in ALT and nf-small(fed)==sum(r['giant']=='yes' for r in mentions),'giant bills')
defense=next(r for r in fed if 'National Defense Authorization' in r['name'])
ok(detail==f'{defense[SAYS]} of {total} mentions are in the defense act'
   and f'{defense[SAYS]} of {total} federal mentions' in ALT,'defense share')
for row,cutoff in zip(scope,('2026-12-28','2026-12-25')):
    ok(row['cutoff']==cutoff and draw_card.day(cutoff) in LI and draw_card.day(cutoff) in ALT,'cutoff '+row['side'])
ok([r['source_id'] for r in quotes]==['S26','S29','S30','S31'],'state passage order')
ca=quotes[0]
signed=draw_card.day(ca['became_law']).replace('Sep.', 'Sept.')
ok(f"California SB 53, signed {signed}" in ALT and signed in T
   and ca['S33_signing_event'].startswith(ca['became_law']+' BILL: The governor signs SB 53 ('),'SB 53 date')
ok(ca['first'] in T and ca['first'] in ALT and ca['highlight'] in T
   and ca['first'].split('shall ')[1].split(' on its')[0]==ca['highlight'],'SB 53 requirement')
ok('($'+ca['max_civil_penalty_usd']+') per violation.' in ca['second']
   and draw_card.penalty(ca) in T and draw_card.penalty(ca) in ALT,'SB 53 penalty')
ok('What the states wrote' in ALT and 'What the states wrote' in T,'panel four')
for r in quotes:
    sid=r['source_id']
    ok(any(row['state']==r['state'] and row['bill']==r['bill'] and row['became_law']==r['became_law']
           and row['text']==ref[sid]['address'] and
           ((sid=='S26' and hashes[sid]==ref[sid]['sha256_of_the_saved_file'] and hashes[sid] in T
             and row['sha256_of_the_saved_text'] in T)
            or (sid!='S26' and row['sha256_of_the_saved_text']==hashes[sid])) for row in st),'citation '+sid)
h,v=votes
ok(h['years']+'-year' in h['passage'] and v['yeas']+' to '+v['nays'] in T and all(date.fromisoformat(r['day']).strftime('%B %-d, %Y') in T for r in votes),'House and Senate')
AD = {r['address'] for r in src} | {r['paper'] for r in fed + wait}
for a in re.findall(r'\]\(([^)\s]+(?:\([^)]*\))?[^)\s]*)\)', T + LI):
    ok(a in AD if a.startswith('http') else (O / a).exists(), 'address or file: ' + a)
for r in src:
    ok(re.fullmatch('[0-9a-f]{64}|-', r['sha256_of_the_saved_file']), 'hash of ' + r['source_id'])
for entry in (O/'MANIFEST.sha256').read_text().splitlines():
    expected,name=entry.split('  ',1)
    ok(hashlib.sha256((O/name).read_bytes()).hexdigest()==expected,'manifest '+name)
im=draw_card.draw()
ok(im.size[0]==3000 and 3000<=im.size[1]<=3750,'shape')
for width in (390,1000):
    with Image.open(O/f'preview{width}.png') as preview:
        expect=im.resize((width,round(im.height*width/im.width)),Image.Resampling.LANCZOS)
        ok(expect.size==preview.size and not ImageChops.difference(expect,preview).getbbox(),f'preview {width}')
n = draw_card.difference(im)
ok(n == 0, f'the card: {n} pixels differ')
print(nf, 'federal laws,', ns, 'state laws,', len(alll), 'federal laws read,', len(src), 'sources,', n, 'pixels differ')
for x in F[:30]:
    print('FAULT', x)
print('count: FAIL' if F else 'count: PASS')
sys.exit(1 if F else 0)
