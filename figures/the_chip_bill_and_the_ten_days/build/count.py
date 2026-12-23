"""python3 -IB build/count.py --check   counts the ten days anew from the status files and holds the page against the tables."""
import csv, hashlib, html, re
from datetime import date, timedelta
from pathlib import Path
P = Path(__file__).resolve().parents[1]; NQ = 40
def rd(n):
    with open(P / n, encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
def ok(c, w):
    if not c: raise SystemExit('count: FAIL ' + w)
S, Q, D, V = {r['source_id']: r for r in rd('sources.tsv')}, rd('tables/quotations.tsv'), rd('tables/ten_days.tsv'), rd('tables/vetoes.tsv')
R, L = (P / 'README.md').read_text(encoding='utf-8'), (P / 'LIMITS.md').read_text(encoding='utf-8')
for i, s in S.items():
    ok('](' + s['address'] + ')' in R + L, 'address of ' + i)
    if s['file']: ok(hashlib.sha256((P / s['file']).read_bytes()).hexdigest() == s['sha256'], 'file of ' + i)
raw = {i: (P / s['file']).read_text(encoding='utf-8', errors='replace') for i, s in S.items() if s['file']}
flat = {i: re.sub(r'\s+', ' ', html.unescape(re.sub('<[^>]+>', ' ', re.sub(r'(?s)<(script|style).*?</\1>', ' ', t)))) for i, t in raw.items()}
acts = lambda i: [(re.search('<actionDate>([^<]+)', m).group(1), html.unescape(re.search('<text>([^<]*)', m).group(1))) for m in re.findall(r'(?s)<item>\s*<actionDate>.*?</item>', raw[i]) if '<text>' in m]
on = lambda i, w: sorted({d for d, t in acts(i) if t.startswith(w)})
def ten(p):
    d, n, out = date.fromisoformat(p), 0, [(p, '0')]
    while n < 10:
        d += timedelta(1); n += d.weekday() != 6; out.append((d.isoformat(), '' if d.weekday() == 6 else str(n)))
    return out
day = lambda s: (lambda d: '{} {}, {}'.format(d.strftime('%B'), d.day, d.year))(date.fromisoformat(s))
# the rule of the day after
for i, a, name in (('S4', '2016-12-02', 'Iran Sanctions Extension Act, H.R. 6297'), ('S22', '2026-06-29', 'housing bill, H.R. 6644')):
    z = ten(a)[-1][0]; y = (date.fromisoformat(z) + timedelta(1)).isoformat()
    ok(on(i, 'Presented to President') == [a] and on(i, 'Became Public Law') == [y] and not on(i, 'Signed by President') and '| [{}]({}) | {} | {} | {} | '.format(name, S[i]['address'], day(a), day(z), day(y)) in R, 'the law without a signature ' + i)
H = [(r['day'], r['number']) for r in D if r['case'] == 'housing bill, H.R. 6644']; ok(H == ten('2026-06-29'), 'the ten days of the housing bill')
wd = lambda s: date.fromisoformat(s).strftime('%A'); ok([wd('2026-06-29'), wd('2026-07-10'), wd('2026-07-11')] == [wd('2026-12-21'), wd('2027-01-01'), wd('2027-01-02')] == ['Monday', 'Friday', 'Saturday'] and 'The chip bill has the same days of the week.' in R and '2026-07-09' < '2026-07-10' < '2026-07-13' and 'The tenth day fell in between. By the clock that break was longer than three days, with a Sunday in it.' in R and (date(2026, 7, 13) - date(2026, 7, 9)).days == 4 and any(date(2026, 7, x).weekday() == 6 for x in (10, 11, 12)), 'the summer')
# the chip bill
p = on('S1', 'Presented to President'); ok(p == ['2026-12-21'] and not on('S1', 'Signed by President') and not on('S1', 'Vetoed by President') and not on('S1', 'Became Public Law'), 'the days in the status file ' + str(p))
chip = [(r['day'], r['number']) for r in D if r['case'].startswith('chip bill')]; ok(chip == ten('2026-12-21') and chip[-1][0] == '2027-01-01' and not any(r['veto'] for r in D if r['case'].startswith('chip bill')), 'the ten days of the chip bill')
for d, n in chip: ok('| {} | {} | {} |'.format(date.fromisoformat(d).strftime('%A'), day(d), 'the bill gets to him' if n == '0' else n or 'Sunday, not counted') in R, 'the row of ' + d)
ok(date(2027, 1, 2).weekday() == 5 and '| Saturday | January 2, 2027 | law, if he has done nothing |' in R and "If President Trump vetoes the chip bill on New Year's Day, the Senate has 15 minutes on its calendar to overrule him." in R.splitlines()[0] and 'becomes law on January 2.' in R.splitlines()[0], 'the day of the law')
ok(on('S1', 'Passed House') == p and 'It got to him on the day the House passed it.' in R, 'the same day')
LATE = rd('tables/if_it_had_come_later.tsv'); ok([(x['presented'], x['tenth_day'], x['before_this_congress_ends']) for x in LATE] == [(d, ten(d)[-1][0], 'yes' if ten(d)[-1][0] < '2027-01-03' else 'no') for d in ('2026-12-21', '2026-12-22', '2026-12-23')], 'the days if it had come later')
for x in LATE: ok('| {}, {} | {}, {} | {} |'.format(date.fromisoformat(x['presented']).strftime('%A'), day(x['presented']), date.fromisoformat(x['tenth_day']).strftime('%A'), day(x['tenth_day']), x['before_this_congress_ends']) in R, 'the row of ' + x['presented'])
ok('Two days later, and the tenth day would have come after the end of this Congress.' in R, 'two days later')
ok(on('S1', 'Passed Senate') == ['2026-12-20'] and on('S1', 'Passed House') == ['2026-12-21'] and any('331 - 0' in t for _, t in acts('S1')), 'the two votes')
# the two vetoes
ok(len(V) == 2 and len(D) == len(chip) + len(H) + sum(len(ten(v['presented'])) for v in V), 'the tables')
for v, i in zip(V, ('S2', 'S3')):
    a = acts(i); ok(on(i, 'Presented to President') == [v['presented']] and on(i, 'Vetoed by President') == [v['vetoed']] == [ten(v['presented'])[-1][0]], 'the veto of ' + v['case'])
    ok([(r['day'], r['number'], r['veto']) for r in D if r['case'] == v['case']] == [(d, n, v['vetoed']) for d, n in ten(v['presented'])], 'the ten days of ' + v['case'])
    for k, w in (('house', 'Passed House over veto'), ('senate', 'Passed Senate over veto')): ok(on(i, w) == [v[k + '_overruled']] and any(t.startswith(w) and v[k + '_vote'].replace(' to ', ' - ') in t for _, t in a), 'the vote in the ' + k + ' on ' + v['case'])
    n = (max(date.fromisoformat(v['house_overruled']), date.fromisoformat(v['senate_overruled'])) - date.fromisoformat(v['vetoed'])).days; ok(str(n) == v['days_until_overruled'], 'the days until ' + v['case'])
    ok('| [{}]({}) | {} | {} | the tenth | {}, {} | {}, {} | {} |'.format(v['case'], S[i]['address'], day(v['presented']), day(v['vetoed']), day(v['house_overruled']), v['house_vote'], day(v['senate_overruled']), v['senate_vote'], n) in R, 'the row of ' + v['case'])
# the quotations
ok(len({q['id'] for q in Q}) == len(Q) == NQ, 'the ids'); k = 0; str_ = lambda s: s.replace('\u2019', "'").replace('\u2018', "'")
for q in Q:
    if S[q['source_id']]['file']: ok(str_(q['words']) in str_(flat[q['source_id']]), q['id'] + ' is not in its source'); k += 1
    ok(str_(q['words']) in R, q['id'] + ' is not in README.md')
rest = '\n'.join(l for l in (R + '\n' + L).splitlines() if not l.startswith('!['))
for w in sorted((str_(q['words']) for q in Q), key=len, reverse=True): rest = rest.replace('"' + w + '"', '').replace(w, '')
ok('"' not in rest, 'a quotation that the table has not: ' + rest[max(0, rest.find('"') - 40):rest.find('"') + 60]); ok(not re.search('(?m)^> *\\S', rest), 'a block quotation that the table has not')
M = rd('tables/senate_meetings.tsv'); say = {'07:00': '7 a.m.', '13:00': '1 p.m.', '12:00': '12 noon', '11:45': '11:45 a.m.'}
ok('They are December 21, 24, 28 and 31' in R and 'December 21, at 10 a.m.' in flat['S8'] and [m['day'] for m in M] == ['2026-12-24', '2026-12-28', '2026-12-31', '2027-01-03'], 'the days of the Senate')
for m in M: d = date.fromisoformat(m['day']); ok('{}, {} {}, at {}'.format(d.strftime('%A'), d.strftime('%B'), d.day, say.get(m['time'], 'no such hour')) in flat['S8'], 'the meeting of ' + m['day'])
ok(M[-1]['time'] == '11:45' and 12 * 60 - (11 * 60 + 45) == 15 and all(x in flat['S11'] for x in ('December 24th at 7:00am', 'December 28th at 1:00pm', 'December 31st at 12:00 Noon', 'January 3rd at 11:45am')), 'the last meeting')
ok(R.splitlines()[2].startswith("![A veto on New Year's Day leaves the Senate 15 minutes. A calendar from December 21 to January 3, ten days filled, the tenth is January 1. If he does nothing, it is law on January 2.") and R.splitlines()[2].endswith('the defense bill of 2020 and the Epstein bill of 2026, and a housing bill that became law in July without his signature.](CARD.png)') and V[0]['senate_overruled'] == '2021-01-01' and "the Senate overruled him on New Year's Day. This time New Year's Day is the tenth day." in R, 'the picture line and New Year')
ok('15 minutes' in R.splitlines()[0] and 'From 11:45 AM to noon are 15 minutes.' in R, 'the minutes')
from datetime import datetime
ok(datetime(2027, 1, 3, 11, 45) - datetime(2026, 12, 31, 12, 0) == timedelta(3) - timedelta(minutes=15) and 'from December 31 at noon to January 3 at 11:45 AM. That is 15 minutes less than three days.' in R, 'the length of the break')
for x in re.findall(r'\]\((?!http)([^)#]+)\)', R + L): ok(x == 'CARD.png' or x.startswith('../') or (P / x).exists(), 'link ' + x)
print(k, 'quotations found in the saved pages,', len(Q) - k, 'to be read at the newspapers, three times ten days counted'); print('count: PASS')
