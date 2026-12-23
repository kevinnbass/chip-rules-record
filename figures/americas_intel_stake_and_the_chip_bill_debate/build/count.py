"""python3 -IB build/count.py --check [--saved FOLDER]   counts the debate anew, works out shares, values and days, and holds the page against the tables."""
import csv, html, re, sys
from pathlib import Path
P = Path(__file__).resolve().parents[1]
def rd(n):
    with open(P / n, encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
def ok(c, w):
    if not c: raise SystemExit('count: FAIL ' + w)
R, L = (P / 'README.md').read_text(encoding='utf-8'), (P / 'LIMITS.md').read_text(encoding='utf-8'); T = R.splitlines()[0]
# the debate
D = rd('data/debate.tsv'); ok({d['typeface'] for d in D} == {'spoken', 'handed in'} and [d['page'] for d in D] == sorted(d['page'] for d in D), 'the lines of the debate')
def text(kind):
    s = ''
    for d in D:
        if d['typeface'] == kind: s = s[:-1] + d['words'] if s.endswith('-') else s + ' ' + d['words']
    return re.sub(r'\s+', ' ', s).strip()
SP, HI = text('spoken'), text('handed in')
W = {'Nvidia': r'\bnvidia\b', 'Intel': r'\bintel\b', 'cost': r'\w*cost\w*', 'taxpayer': r'taxpayer\w*', 'stock': r'stock\w*', 'shareholder': r'shareholder\w*', 'equity': r'\bequity\b', 'semiconductor': r'semiconductor\w*', 'Lutnick': r'\blutnick\b', 'China': r'\bchina\b'}
w = rd('tables/words_in_the_debate.tsv'); ok([r['word'] for r in w] == list(W), 'the words')
for r in w:
    n = [len(re.findall(W[r['word']], t, re.I)) for t in (SP, HI)]; ok([str(x) for x in n] == [r['spoken'], r['handed_in']], 'the count of ' + r['word'] + ' ' + str(n)); ok('| {} | {} | {} |'.format(r['word'], *n) in R, 'the row of ' + r['word'])
c = {r['word']: (r['spoken'], r['handed_in']) for r in w}; ok(c['Nvidia'] == ('18', '0') and c['Intel'] == ('0', '0') and c['cost'] == ('0', '0') and int(c['semiconductor'][0]) > 0 and int(c['Lutnick'][0]) > 0, 'eighteen and none')
ok('{:,} spoken words and {:,} that two members handed in'.format(len(SP.split()), len(HI.split())) in R and len({d['speaker'] for d in D if d['typeface'] == 'handed in'}) == 2, 'the number of words')
pl = rd('tables/nvidia_18_places.tsv'); at = [(d['page'], d['column'], d['line'], d['speaker']) for d in D for _ in re.findall('nvidia', d['words'], re.I)]
ok(len(pl) == 18 and [(p['page'], p['column'], p['line'], p['speaker']) for p in pl] == at and [int(p['number']) for p in pl] == list(range(1, 19)), 'the 18 places')
for p in pl: ok('nvidia' in p['line_as_printed'].lower() and [d['words'] for d in D if (d['page'], d['column'], d['line']) == (p['page'], p['column'], p['line'])] == [p['line_as_printed']] and '| {} | {} | {} | {} | {} |'.format(p['number'], p['page'], p['column'], p['line'], p['speaker']) in R, 'place ' + p['number'])
ok('by {} members.'.format(len({p['speaker'] for p in pl})) in R, 'the members')
# the vote
x = (P / 'data/roll382.xml').read_text(encoding='utf-8'); tot = re.search(r'(?s)<totals-by-vote>.*?<yea-total>(\d+)</yea-total>.*?<nay-total>(\d+)', x)
ok(tot and tot.groups() == ('331', '0') and '4:33 PM' in x and '<action-date>21-Dec-2026' in x and re.search(r'(?s)unaccented-name="Guthrie".*?<vote>([^<]+)', x).group(1) in ('Yea', 'Aye') and '331 to 0' in R and 'He voted yes' in R, 'the roll call')
# the shares
s = [int(r['shares']) for r in rd('tables/shares.tsv')]; ok(s == [433323000, 158740000, 132000000, 301323000] and s[0] - s[2] == s[3] and s[2] < s[1], 'the shares')
for n in (s[0], s[2], s[3]): ok('| {:,} |'.format(n) in R, 'the row of {:,}'.format(n))
# the prices and the values
X = rd('data/intel_closing_prices.tsv'); C = {r['day']: float(r['close_in_dollars']) for r in X}; ok(len(C) == len(X) and list(C) == sorted(C) and list(C)[-2:] == ['2026-12-21', '2026-12-22'], 'the days')
V = rd('tables/value_of_the_stake.tsv'); ok([(r['basis'], int(r['shares']), r['day']) for r in V] == [(b, n, d) for b, n in (("America's own", s[3]), ('with the escrow', s[0])) for d in list(C)[-2:]], 'the table of the values')
for r in V: ok(float(r['close_in_dollars']) == C[r['day']] and int(r['value_in_dollars']) == round(int(r['shares']) * C[r['day']]), 'the value of ' + r['day'])
v = [int(r['value_in_dollars']) for r in V]; bn, mn = (lambda n: '${:.1f} billion'.format(n / 1e9)), (lambda n: '${:,.0f} million'.format(n / 1e6))
ok('| Monday, December 21, half an hour before the vote | ${:.2f} | {} | {} |'.format(C['2026-12-21'], bn(v[0]), bn(v[2])) in R and '| Tuesday, December 22 | ${:.2f} | {} | {} |'.format(C['2026-12-22'], bn(v[1]), bn(v[3])) in R, 'the rows of the values')
ok('| the difference | $2.33 | {} | {} |'.format(mn(v[0] - v[1]), mn(v[2] - v[3])) in R and round(C['2026-12-21'] - C['2026-12-22'], 2) == 2.33 and 'about {} of Intel'.format(bn(v[0])) in T and mn(v[0] - v[1]) == '$702 million', 'the difference')
ok('Papers that count all 433 million shares get {} at the vote and {} less a day later.'.format(bn(v[2]), bn(v[2] - v[3])) in L, 'the count of the papers')
# how ordinary the day was
d = list(C); m = [round((C[b] / C[a] - 1) * 100, 2) for a, b in zip(d, d[1:])]; last, before = m[-1], m[:-1]
ok('on {} of the {} trading days before it, back to June 24, it moved as much or more, up or down, and on {} of them it fell as much or more.'.format(sum(abs(y) >= abs(last) for y in before), len(before), sum(y <= last for y in before)) in L and d[1] == '2026-06-24', 'the ordinary day')
f = lambda a: round((1 - C['2026-12-21'] / C[a]) * 100)
ok('closed at ${:.2f} and on June 30 at ${:.2f}. By the day of the vote it had lost {} percent since September and {} percent since June'.format(C['2026-09-24'], C['2026-06-30'], f('2026-09-24'), f('2026-06-30')) in L and C['2026-12-21'] * 2 < C['2026-09-24'], 'more than half since September')
ok('fell from ${:.2f} to ${:.2f}'.format(C['2026-10-29'], C['2026-10-30']) in L and C['2026-10-30'] < .75 * C['2026-10-29'], 'October 30')
ch = rd('tables/chip_stocks_dec_22.tsv'); ok(len(ch) == 8 and float(ch[-1]['close_dec_21']) == C['2026-12-21'] and float(ch[-1]['close_dec_22']) == C['2026-12-22'], 'the chip stocks')
for r in ch:
    a, b = float(r['close_dec_21']), float(r['close_dec_22']); ok('{:.1f}'.format((b / a - 1) * 100) == r['percent'] and b < a and '| {} | {:,.2f} | {:,.2f} | {} percent |'.format(r['name'], a, b, r['percent']) in R, 'the row of ' + r['name'])
k = rd('tables/clock_dec_21.tsv'); ok([r['eastern_time'] for r in k] == ['11:01 AM', '11:43 AM', '4:00 PM', '4:33 PM'] and 'closes at 4 PM Eastern, and the vote is down for 4:33 PM' in R and 'for forty minutes on December 21, 2026' in R, 'the clock')
# the sources and the quotations
S, Q = {r['source_id']: r for r in rd('sources.tsv')}, rd('tables/quotations.tsv')
for i, r in S.items(): ok('](' + r['address'] + ')' in R + L, 'the address of ' + i); ok(re.fullmatch('[0-9a-f]{64}', r['sha256']), 'the hash of ' + i)
u = lambda t: re.sub(r'\s+([,.;”])', r'\1', t.replace('\u2019', "'").replace('\u2018', "'")); n = 0; ok(len(Q) == 16 == len({q['id'] for q in Q}), 'the ids')
saved = Path(sys.argv[sys.argv.index('--saved') + 1]) if '--saved' in sys.argv else None
for q in Q:
    ok(u(q['words']) in u(R + L), q['id'] + ' is not on the page')
    if q['source_id'] == 'S1': ok(u(q['words']) in u(SP + ' ' + HI), q['id'] + ' is not in the debate'); n += 1
    elif saved: t = (saved / (q['source_id'] + '.htm')).read_text(encoding='utf-8', errors='replace'); ok(u(q['words']) in u(re.sub(r'\s+', ' ', html.unescape(re.sub('<[^>]+>', ' ', re.sub(r'(?s)<(script|style).*?</\1>', ' ', t))))), q['id'] + ' is not in its source'); n += 1
for name, page in (('README', R), ('LIMITS', L)):
    rest = '\n'.join(l for l in page.splitlines() if not l.startswith('![')); rest = u(rest)
    for q in sorted(Q, key=lambda q: -len(q['words'])): rest = rest.replace('"' + u(q['words']) + '"', '').replace('> ' + u(q['words']), '')
    ok('"' not in rest and not re.search(r'(?m)^> *\S', rest), 'a quotation that the table has not, ' + name + ': ' + rest[max(0, rest.find('"') - 60):rest.find('"') + 80])
for a in re.findall(r'\]\((?!http)([^)#]+)\)', R + L): ok(a == 'CARD.png' or (P / a).exists(), 'link ' + a)
print(c['Nvidia'][0], 'times Nvidia, 0 times Intel in', len(SP.split()), 'spoken words;', '{:,}'.format(s[3]), 'shares,', bn(v[0]), 'and', mn(v[0] - v[1]), 'less;', n, 'of', len(Q), 'quotations found in the sources'); print('count: PASS')
