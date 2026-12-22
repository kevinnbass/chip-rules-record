"""python3 -IB build/count.py --check   holds the page against its tables."""
import csv,re
from pathlib import Path
P=Path(__file__).resolve().parents[1];rd=lambda n:list(csv.DictReader(open(P/'tables'/f'{n}.tsv',encoding='utf-8'),delimiter='\t',quoting=csv.QUOTE_NONE));S,B,E,N=map(rd,('the_statements','what_they_said_before','others_of_the_same_white_house','read_on_the_sound'));R=(P/'README.md').read_text(encoding='utf-8');L=(P/'LIMITS.md').read_text(encoding='utf-8');A={r['source_id']:r for r in csv.DictReader(open(P/'sources.tsv',encoding='utf-8'),delimiter='\t',quoting=csv.QUOTE_NONE)}
def ok(c,w):
    if not c:raise SystemExit('count: FAIL '+w)
four=list(dict.fromkeys(s['who'] for s in S));ok(four==['Jake Sullivan','Thomas Wright','Ben Buchanan','Chris McGuire'] and [s['date'] for s in S]==sorted(s['date'] for s in S),'the four in order');ok((S[0]['date'],S[-1]['date'])==('2026-10-08','2026-12-02') and 'Between October 8 and December 2, 2026 four people' in R,'the dates')
ok(re.findall(r'^> (.*)$',R,re.M)==[s['words'] for s in S],'the statements word for word');ok(all(f"**{w}**, " in R for w in four) and all(s['post_in_bidens_white_house'] in R for s in S),'posts')
mon={'09':'September','10':'October','11':'November','12':'December','01':'January'};day=lambda d:f"{mon[d[5:7]]} {int(d[8:])}, {d[:4]}"
for s in S:ok(day(s['date'])+', [' in R and A[s['source']]['address'] in R,'date or address of '+s['who'])
for b in B[:5]:ok(f"\n| {day(b['date'])}, {b['when']} | {b['who']} | \"{b['words']}\" ([source]({A[b['source']]['address']})) |\n" in R,'before, '+b['who'])
heard=lambda who,w:any(n['speaker']==who and w in n['words_as_heard'] for n in N)
ok(len(N)==10 and all(heard(s['who'],w) for s in S for w in s['words'].split(' ... ')),'a statement that was not heard');ok(all(heard(b['who'],b['words']) for b in B[3:]),'the same answer as heard');i=[k for k,n in enumerate(N) if n['words_as_heard'].endswith('That was always the thesis.')][0];ok('"'+' '.join(n['words_as_heard'] for n in N[i-2:i+1])+'"' in R and N[i-2]['to']==N[i-1]['from'] and f"from {N[i-2]['from'][:7]}".replace('1:15:27','1:15:28') in R,'the whole passage')
ok(f'"{B[5]["words"]}"' in R and f'"{B[3]["words"]}"' in L,'McGuire');ok(len(four)+len(E)==7 and 'Seven people who worked in that White House' in R and 'Seven people are not everybody' in L and all(e['who'] in R for e in E),'seven people')
print(len(four),'people,',len(S),'passages');print('count: PASS')
