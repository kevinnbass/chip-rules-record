"""python3 -IB build/count.py --check   finds every quotation from the bill on its page, measures the sections, and holds the page against the tables."""
import csv, hashlib, re
from pathlib import Path
P = Path(__file__).resolve().parents[1]
rd = lambda n: list(csv.DictReader(open(P / n, encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE))
Q, T, WD, J, K, S = rd('tables/quotations.tsv'), rd('tables/sections.tsv'), rd('tables/words_in_section_6.tsv'), rd('tables/letter_of_june_17.tsv'), rd('tables/letter_of_june_10.tsv'), {r['source_id']: r for r in rd('sources.tsv')}
R, L = [(P / n).read_text(encoding='utf-8') for n in ('README.md', 'LIMITS.md')]
def ok(c, w):
    if not c: raise SystemExit('count: FAIL ' + w)
def sections(raw):
    """the lines of each section of S. 6088, without the page heads and what stands before section 1"""
    out, cur = {}, None
    for l in raw.replace('\f', '\n').split('\n'):
        if not l.strip() or re.fullmatch(r'\s*S\. 6088(\u2014\d+)?\s*', l): continue
        m = re.match(r'\s*SEC(?:TION|\.) +(\d)\. +[A-Z ]', l)
        if m: cur = m.group(1); out[cur] = []
        if 'Speaker of the House of Representatives.' in l and cur == '7': break
        if cur: out[cur].append(l)
    return out
def one(lines): return re.sub(r'\s+', ' ', re.sub(r'(\w)-\n\s*(\w)', r'\1\2', '\n'.join(lines)))
def measure(raw):
    s = sections(raw); return {k: (len(one(v).split()), len(re.sub('[^A-Za-z]', '', one(v))), len(v)) for k, v in s.items()}
def words(t): return re.findall(r"[a-z0-9'-]+", t.lower().replace('\u2019', "'"))
def shared(raw, old, n=6):
    """share of the words of section 6 that stand in the older bill in runs of n words or more"""
    a, b = words(one(sections(raw)['6'])), words(re.sub(r'\s+', ' ', re.sub(r'(\w-)\n\s*(\w)', r'\1\2', old)))
    g = {tuple(b[i:i + n]) for i in range(len(b) - n + 1)}; hit = [False] * len(a)
    for i in range(len(a) - n + 1):
        if tuple(a[i:i + n]) in g: hit[i:i + n] = [True] * n
    return sum(hit), len(a)
ok(hashlib.sha256((P / 'bill/S6088_enrolled.pdf').read_bytes()).hexdigest() == S['S1']['sha256'], 'the PDF of the bill')
raw = (P / 'bill/S6088_enrolled.txt').read_text(encoding='utf-8'); old = (P / 'bill/HR8283_introduced.txt').read_text(encoding='utf-8')
B = [one(p.split('\n')) for p in raw.split('\f') if p.strip()]; ok(len(B) == 36, '36 pages')
bare = lambda s: re.sub('["\'\u2018\u2019\u201c\u201d]', '', s); plain = lambda s: s.replace('\u2019', "'").replace('\u2018', "'").replace('\u201c', '"').replace('\u201d', '"')
n = 0
for q in Q:
    w = q['words']; ok(q['source_id'] in S, 'source of ' + q['id'])
    if q['source_id'] == 'S1': ok(bare(w) in bare(B[int(q['page']) - 1]), q['id'] + ' is not on page ' + q['page']); n += 1; ok((P / 'pages/S6088_page_{:02d}.png'.format(int(q['page']))).is_file(), 'picture of page ' + q['page'])
    if q['source_id'] == 'S3': ok(w in re.sub(r'\s+', ' ', re.sub(r'(\w-)\n\s*(\w)', r'\1\2', old)), q['id'] + ' is not in the older bill')
    if 'page' in q['where_used']: ok(plain(w) in plain(R), q['id'] + ' is not in README.md')
    if 'limits' in q['where_used']: ok(plain(w) in plain(L), q['id'] + ' is not in LIMITS.md')
M = measure(raw); tot = [sum(v[i] for v in M.values()) for i in range(3)]; pc = lambda a, b: '{:.1f}%'.format(100 * a / b)
ok(list(M) == [t['section'] for t in T] == list('1234567'), 'the seven sections')
for t in T:
    m = M[t['section']]; sh = [pc(m[i], tot[i]) for i in range(3)]
    ok([str(x) for x in m] == [t['words'], t['letters'], t['lines']] and sh == [t['share_of_words'], t['share_of_letters'], t['share_of_lines']], 'the measures of section ' + t['section'])
    pages = t['first_page'] + ' to ' + t['last_page'] if t['first_page'] != t['last_page'] else t['first_page']
    ok('| {} | {} | {} | {:,} | {} | {} | {} |'.format(t['section'], t['about'], pages, m[0], *sh) in R, 'the row of section ' + t['section'])
    ok(re.search(r'SEC(TION|\.) +' + t['section'] + r'\.', B[int(t['first_page']) - 1]), 'the first page of section ' + t['section'])
six = [M['6'][i] / tot[i] for i in range(3)]; ok(all(0.245 < x < 0.255 for x in six) and 'It has {} of the bill'.format(pc(M['6'][0], tot[0])) in R, 'a quarter, by all three measures')
ok(all(M['6'][i] == max(v[i] for v in M.values()) for i in (0, 1)) and M['4'][2] == max(v[2] for v in M.values()), 'the longest section')
s6, al = one(sections(raw)['6']), one(sum(sections(raw).values(), []))
for w in WD:
    x = w['word'].replace('-', '-?')  # one() takes out a hyphen at the end of a line
    a, b = len(re.findall(x, s6, re.I)), len(re.findall(x, al, re.I)); ok((str(a), str(b)) == (w['in_section_6'], w['in_the_whole_bill']) and '| {} | {} | {} |'.format(w['word'], a, b) in R, 'the word ' + w['word'])
by = {w['word']: w for w in WD}; ok(by['integrated circuit']['in_section_6'] == '0' and int(by['integrated circuit']['in_the_whole_bill']) > 100 and 'stands in it {} times'.format(by['closed-source']['in_section_6']) in R, 'the words in the text')
k, m = shared(raw, old); ok('{} of the words of section 6 stand in it as introduced'.format(pc(k, m)) in R, 'the older bill')
D = (P / 'bill/House_debate_December_21.txt').read_text(encoding='utf-8'); ok('The file has {:,} words'.format(len(D.split())) in R, 'the words of the debate')
ok(not re.search(r'(?i)open[- ](source|weight|model)', D) and len(re.findall('(?i)closed-source', D)) == 1, 'open and closed in the debate')
for q in Q:
    if q['source_id'] == 'S11': ok(q['words'] in D, q['id'] + ' is not in the debate')
ok(sum(q['source_id'] == 'S11' and 'again' not in q['where_used'] for q in Q) == 5 and 'Five members spoke of the copying' in R, 'five members')
ok(len(K) == 3 and 'S. 6088 has something on all three' in R, 'the three of June 10')
for k3 in K: ok('| ' + ' | '.join(k3.values()) + ' |' in R, 'number ' + k3['number'] + ' of June 10')
older = re.sub(r'\s+', ' ', old); ok(not re.search('(?i)antitrust', al) and not re.search('(?i)antitrust|smuggl|integrated circuit|semiconductor', older), 'words that the bills do not have')
ok(re.search('(?i)smuggl', one(sections(raw)['4'])) and re.search(r'(?i)remote(?:ly)? access', one(sections(raw)['2'])), 'the loopholes in sections 2 and 4')
for x in ('Extraction Attackers List', 'Entity List', 'Sanctions'): ok(x in s6 or x.lower() in s6.lower(), x + ' in section 6'); ok(x.lower() in older.lower(), x + ' in the older bill')
ok(len(J) == 5, 'the five of June 17')
for j in J: ok('| {} | {} | {} |'.format(j['number_in_the_letter'], j['asked_for'], j['in_s_6088']) in R, 'number ' + j['number_in_the_letter'])
for i, s in S.items(): ok(i == 'S1' or '](' + s['address'] + ')' in R, 'address of ' + i)
for x in re.findall(r'\]\((?!http)([^)#]+)\)', R + L): ok(x == 'CARD.png' or x.startswith('../') or (P / x).exists(), 'link ' + x)
print(n, 'quotations from the bill found on their pages,', len(Q) - n, 'from other papers, section 6 has', ', '.join(pc(M['6'][i], tot[i]) for i in range(3)), 'of words, letters and lines'); print('count: PASS')
