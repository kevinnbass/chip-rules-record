"""python3 -IB build/count.py --check   finds the quotations from the letter and the two bills on their pages, counts the words of the letter, and holds the page against the tables."""
import csv, hashlib, re
from datetime import date
from pathlib import Path
P = Path(__file__).resolve().parents[1]
def rd(n):
    with open(P / n, encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
Q, T, WL, S = rd('tables/quotations.tsv'), rd('tables/three_wishes.tsv'), rd('tables/words_in_the_letter.tsv'), {r['source_id']: r for r in rd('sources.tsv')}
txt = lambda n: (P / n).read_text(encoding='utf-8')
R, L = txt('README.md'), txt('LIMITS.md')
def ok(c, w):
    if not c: raise SystemExit('count: FAIL ' + w)
one = lambda t: re.sub(r'\s+', ' ', re.sub(r'(\w)-\n\s*(\w)', r'\1\2', t))
hyph = lambda t: re.sub(r'\s+', ' ', re.sub(r'(\w-)\n\s*(\w)', r'\1\2', t))
bare = lambda s: re.sub('["\'`\u2018\u2019\u201c\u201d-]', '', s); plain = lambda s: s.replace('\u2019', "'").replace('\u2018', "'").replace('\u201c', '"').replace('\u201d', '"')
pages = lambda n: [p for p in txt(n).split('\f') if p.strip()]
B, Z, OLD = pages('bill/S6088_enrolled.txt'), pages('letter/letter_June_10_2026.txt'), txt('bill/HR8283_introduced.txt')
ok(len(B) == 36 and len(Z) == 3, '36 pages of the bill, three of the letter')
for i, f in (('S1', 'bill/S6088_enrolled.pdf'), ('S2', 'letter/letter_June_10_2026.pdf')): ok(hashlib.sha256((P / f).read_bytes()).hexdigest() == S[i]['sha256'], 'the PDF of ' + i)
ok(len({q['id'] for q in Q}) == len(Q) == 23, 'the ids'); n = 0
for q in Q:
    w, s = bare(q['words']), q['source_id']; ok(s in S, 'source of ' + q['id'])
    if s == 'S1': ok(w in bare(one(B[int(q['page']) - 1])) and (P / 'pages/S6088_page_{:02d}.png'.format(int(q['page']))).is_file(), q['id'] + ' is not on page ' + q['page'] + ' of the bill'); n += 1
    if s == 'S2': ok(w in bare(one(Z[int(q['page']) - 1])) and (P / 'pages/letter_page_{}.png'.format(q['page'])).is_file(), q['id'] + ' is not on page ' + q['page'] + ' of the letter'); n += 1
    if s == 'S3': ok(w in bare(hyph(OLD)), q['id'] + ' is not in H.R. 8283'); n += 1
    ok(plain(q['words']) in R, q['id'] + ' is not in README.md')
# every passage in quotation marks in a table or a sentence is made of the table's words
rest = '\n'.join(l for l in R.splitlines() if not l.startswith('!['))
for w in sorted((plain(q['words']) for q in Q), key=len, reverse=True): rest = rest.replace('"' + w + '"', '').replace(w, '')
ok('"' not in rest, 'a quotation that the table has not: ' + rest[max(0, rest.find('"') - 40):rest.find('"') + 60]); ok(not re.search('(?m)^> *\\S', rest), 'a block quotation that the table has not')
# the letter
full = one('\n'.join(Z)); body = full[full.index('Dear Chairman'):full.index('Sincerely')]
ok('has {:,} words from the greeting'.format(len(body.split())) in R, 'the words of the letter')
PAT = {'safety': r'\bsafety\b', 'safeguards': r'\bsafeguards\b', 'safeguard, as a verb': r'\bsafeguard\b', 'security': r'\bsecurity\b', 'antitrust': 'antitrust', 'chips': r'\bchips\b', 'distillation': r'\bdistillation\b'}
ok({w['word'] for w in WL} == set(PAT), 'the counted words')
for w in WL: ok(len(re.findall('(?i)' + PAT[w['word']], full)) == int(w['times']) and '| {} | {} |'.format(w['word'], w['times']) in R, 'the word ' + w['word'])
ok({w['word']: w['times'] for w in WL}['safety'] == '0' and not re.search('(?i)safety', full), 'safety is not in the letter')
z3 = one(Z[2]); ok(all(x + ', Congress' in z3 for x in ('First', 'Second', 'Third')) and 'Fourth' not in z3, 'three wishes')
# the two bills
bill, old = one('\n'.join(B)), one(OLD); ok(not re.search('(?i)antitrust|anti-trust', bill + old), 'antitrust stands in neither bill'); ok(not re.search('(?i)smuggl|integrated circuit|semiconductor|cloud computing', old), 'nothing on access to chips in H.R. 8283')
ok([t['asked_for'] for t in T] == ['Information sharing', 'Loopholes for chips', 'Penalties'] and [t['on_the_card'] for t in T] == ['Only with the government', 'Pages 3 and 16', 'Pages 30 and 31'] and all(set(t['pages_on_the_card'].split(', ')) <= set(t['pages'].split(', ')) for t in T) and [t['in_s_6088'] for t in T] == ['Half', 'Something', 'Something'] and [t['in_h_r_8283_of_april_15'] for t in T] == ['There', 'Not there', 'There'], 'the three wishes')
need = {'1': {'Q07'}, '2': {'Q08', 'Q09', 'Q10', 'Q11'}, '3': {'Q12', 'Q13'}}; pg = {q['id']: q['page'] for q in Q}
for t in T: ok(set(t['pages'].split(', ')) == {pg[i] for i in need[t['number']]} and '### {}. {}'.format(t['number'], t['asked_for']) in R, 'the pages of wish ' + t['number'])
ok((date(2026, 6, 10) - date(2026, 4, 15)).days == 56 and '56 days later' in R and 'eight weeks' in R and 'eight weeks' in L, 'the days')
for i, s in S.items(): ok('](' + s['address'] + ')' in R, 'address of ' + i)
for x in re.findall(r'\]\((?!http)([^)#]+)\)', R + L): ok(x == 'CARD.png' or x.startswith('../') or (P / x).exists(), 'link ' + x)
print(n, 'quotations found on their pages,', len(Q) - n, 'to be read at their addresses,', len(body.split()), 'words in the letter, safety 0 times'); print('count: PASS')
