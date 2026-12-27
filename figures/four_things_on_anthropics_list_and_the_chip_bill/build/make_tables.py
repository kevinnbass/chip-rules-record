"""Writes the tables of this page again out of the saved papers. IT NEEDS THE PAPERS, which are not in this folder
(the register's raw answers print street addresses and telephone numbers). sources.tsv gives the public address of each.
python3 -IB build/make_tables.py --papers FOLDER OUT      writes the tables into the folder OUT
build/count.py --papers FOLDER does the same in memory and compares every cell."""
import html, json, re, sys
from datetime import date
from pathlib import Path

# the three bills, by number or by name, in the words of a report
BILL = {'AI OVERWATCH Act': r'(?<!\d)6875(?!\d)|(?<!\d)4456(?!\d)|overwatch',
        'Chip Security Act': r'(?<!\d)3447(?!\d)|(?<!\d)1705(?!\d)|chips? security act',
        'MATCH Act': r'(?<!\d)8170(?!\d)|(?<!\d)4281(?!\d)|\bmatch act'}
COL = {'AI OVERWATCH Act': 'overwatch', 'Chip Security Act': 'chip_security', 'MATCH Act': 'match'}
QN = {'first_quarter': 'January to March', 'second_quarter': 'April to June', 'third_quarter': 'July to September'}
FEB = 'https://www.anthropic.com/news/donate-public-first-action'
PRINT = lambda u: f'https://lda.gov/filings/public/filing/{u}/print/'
# WHO IS WHAT. This list is ours, made by hand from the names and from the clients' own descriptions in the register.
COMPANY, TRADE, OTHER, STEWART, LAB = 'chip or computer company', 'trade group of such companies', 'other group or firm', "client of the firm where Chris Stewart lobbies", 'Anthropic'
KIND = {'AMAZON': ('Amazon', COMPANY), 'DELL': ('Dell', COMPANY), 'INTEL': ('Intel', COMPANY), 'LENOVO': ('Lenovo', COMPANY), 'SK AMERICAS': ('SK Americas', COMPANY),
        'SYNOPSYS': ('Synopsys', COMPANY), 'TEXAS INSTRUMENTS': ('Texas Instruments', COMPANY),
        'COMPUTER & COMMUNICATIONS': ('Computer & Communications Industry Association', TRADE), 'CONSUMER TECHNOLOGY': ('Consumer Technology Association', TRADE),
        'INFORMATION TECHNOLOGY INDUSTRY': ('Information Technology Industry Council', TRADE), 'SEMI': ('SEMI', TRADE), 'SEMICONDUCTOR INDUSTRY': ('Semiconductor Industry Association', TRADE),
        'SOFTWARE & INFORMATION': ('Software & Information Industry Association', TRADE),
        'FDD ACTION': ('FDD Action', OTHER), 'HERITAGE ACTION': ('Heritage Action for America', OTHER), 'AMERICAN SECURITY FUND': ('American Security Fund', OTHER), '7P CONSULTING': ('7P Consulting', OTHER),
        'AI POLICY NETWORK': ('AI Policy Network', STEWART), 'ALLIANCE FOR SECURE AI': ('Alliance for Secure AI Action', STEWART), 'ANTHROPIC': ('Anthropic', LAB)}
ORDER = [COMPANY, TRADE, OTHER, STEWART, LAB]
one = lambda t: re.sub(r'\s+', ' ', t or '').strip()


def who(name):
    n = re.sub(r'^THE ', '', name.upper())
    hit = [k for k in KIND if n == k or n.startswith(k + ' ') or n.startswith(k + ',') or n.startswith(k + '.')]
    return KIND[max(hit, key=len)] if hit else None


def load(P, pattern):
    out = {}
    for f in sorted(P.glob(pattern)):
        for r in json.loads(f.read_text(encoding='utf-8'))['results']:
            out[r['filing_uuid']] = r
    return out


def words(r):
    """the place in the report where each of the three bills stands, or -"""
    t = one(' '.join(a['description'] or '' for a in r['lobbying_activities']))
    out = {}
    for b, p in BILL.items():
        m = re.search(p, t, re.I)
        if not m:
            out[b] = '-'
            continue
        i, j = max(0, m.start() - 30), min(len(t), m.end() + 30)
        while i > 0 and t[i - 1] != ' ':
            i -= 1
        while j < len(t) and t[j] != ' ':
            j += 1
        out[b] = t[i:j].strip()
    return out


def text(p):
    t = one(html.unescape(re.sub(r'<[^>]+>', ' ', re.sub(r'(?is)<(script|style)\b.*?</\1>', ' ', p.read_text(encoding='utf-8')))))
    return re.sub(r' ([,.;])', r'\1', t)


def bill(p):
    """the day, the long title and the short titles of a bill as introduced"""
    t = one(html.unescape(re.sub(r'<[^>]+>', '', p.read_text(encoding='utf-8'))))
    d = re.search(r'IN THE (?:HOUSE OF REPRESENTATIVES|SENATE OF THE UNITED STATES) (\w+ \d+, \d{4})', t)[1]
    long = re.search(r'A BILL (To .*?purposes\.|To .*?chips\.|To .*?2018\.) Be it enacted', t)[1]
    m, dd, y = d.replace(',', '').split()
    mon = 'January February March April May June July August September October November December'.split().index(m) + 1
    return date(int(y), mon, int(dd)).isoformat(), long


def tables(P):
    T = {}
    R = load(P, 'chip_*.json') | load(P, 'overwatch_*.json') | load(P, 'match_*.json')
    if any(r['filing_year'] != 2026 for r in R.values()):
        raise ValueError('a report of another year')
    W = {u: words(r) for u, r in R.items()}
    full = {u for u in R if '-' not in W[u].values()}
    names = {R[u]['client']['name'] for u in full}
    if any(who(n) is None for n in names):
        raise ValueError('a client without a kind: ' + str([n for n in names if not who(n)]))
    every = sorted((u for u in R if who(R[u]['client']['name'])), key=lambda u: (ORDER.index(who(R[u]['client']['name'])[1]), who(R[u]['client']['name'])[0].lower(), R[u]['dt_posted']))
    T['reports_of_the_20.tsv'] = (['client', 'filed_by', 'period', 'filed_washington_time', 'all_three', 'overwatch', 'chip_security', 'match', 'address'],
        [[who(R[u]['client']['name'])[0], one(R[u]['registrant']['name']), QN[R[u]['filing_period']], R[u]['dt_posted'][:19].replace('T', ' '), 'yes' if u in full else 'no', *W[u].values(), PRINT(u)] for u in every])
    rows = []
    for name, kind in sorted({who(n) for n in names}, key=lambda x: (ORDER.index(x[1]), x[0].lower())):
        L = [u for u in every if u in full and who(R[u]['client']['name'])[0] == name]
        rows.append([name, kind, str(len(L)), '; '.join(q for q in QN.values() if q in {QN[R[u]['filing_period']] for u in L}), R[L[0]]['dt_posted'][:10], PRINT(L[0])])
    T['twenty_clients.tsv'] = (['client', 'kind', 'reports_with_all_three', 'periods', 'first_filed', 'address_of_the_first'], rows)
    # ---- the list of February 12
    A = load(P, 'lda_anthropic_2026_*.json')
    a2 = [r for r in A.values() if r['filing_period'] == 'second_quarter' and r['registrant']['name'] == 'ANTHROPIC']
    raw = (P / 'anthropic_0212.html').read_text(encoding='utf-8')
    m = re.search(r'The organization will work with Republicans, Democrats, and Independents who share the same policy priorities:</p><ul[^>]*>(.*?)</ul>', raw, re.S)
    L = [one(html.unescape(re.sub(r'<[^>]+>', '', x))).rstrip(';') for x in re.findall(r'<li>(.*?)</li>', m[1], re.S)]
    if len(L) != 4 or [i for i, x in enumerate(L) if 'chip' in x] != [2]:
        raise ValueError('not four points with the chips as the third')
    T['the_four_points.tsv'] = (['point', 'words', 'about_chips', 'address'], [[str(i + 1), x, 'yes' if 'chip' in x else 'no', FEB] for i, x in enumerate(L)])
    # ---- the ten months
    straight = lambda s: s.replace('\u2019', "'").replace('\u201c', '"').replace('\u201d', '"')
    pfa, jul, e = (straight(text(P / n)) for n in ('pfa_july17_live_dec27.html', 'anthropic_0721.html', 'amodei_part2.html'))
    feb = straight(text(P / 'anthropic_0212.html'))
    q0 = 'Anthropic is donating $20 million to Public First Action'
    q3 = 'Their records include authorship, sponsorship, and support of the AI OVERWATCH Act, the Chip Security Act, the GAIN AI Act, the MATCH Act, and the ADVERSARIES Act'
    q5 = "We're contributing an additional $20 million to Public First Action, bringing our total support to $40 million."
    stat = one(re.sub(r'<[^>]+>', ' ', (P / 'BILLSTATUS-119s6088.xml').read_text(encoding='utf-8')))
    v = re.search(r'2026-12-21 16:34:23 (On motion to suspend the rules and pass the bill Agreed to by the Yeas and Nays: \(2/3 required\): (\d+) - (\d+) \(Roll no\. 382\)\.)', stat)
    c = re.search(r'2026-12-20 Passed Senate: (Introduced in the Senate, .*? by Unanimous Consent\.)', stat)
    q = 'Export controls and improved security will increase the lead of the US and its democratic allies, giving us a larger "buffer" that we can partially spend on building more slowly and carefully, and strengthening our hand in negotiations on reducing risks.'
    u = 'I urge Congress to pass the bipartisan MATCH, AI OVERWATCH, and Chip Security acts as part of the National Defense Authorization Act, which would strengthen chip and semiconductor equipment controls.'
    if len(a2) != 1 or '-' in words(a2[0]).values() or q0 not in feb or 'Feb 12, 2026' not in feb or q3 not in pfa or 'Jul 17' not in pfa or q5 not in jul or 'Jul 21, 2026' not in jul or not v or not c:
        raise ValueError('one of the days')
    if q + ' ' + u not in e or 'dateTime="2026-11-30"' not in (P / 'amodei_part2.html').read_text(encoding='utf-8'):
        raise ValueError('the essay')
    ESSAY = 'https://darioamodei.com/post/we-must-pace-the-frontier-part-2'
    T['the_ten_months.tsv'] = (['day', 'who', 'what', 'words', 'address'], [
        ['2026-02-12', 'Anthropic', 'announces $20 million for Public First Action, with the list of four points', q0, FEB],
        ['2026-07-17', 'Public First Action', 'announces a $15 million project, with praise for 12 Republicans', q3, 'https://publicfirstaction.us/news/public-first-action-launches-15-million-conservative-ai-consensus-project'],
        [a2[0]['dt_posted'][:10], 'Anthropic', 'files its lobbying report for April to June, with all three bills', ' / '.join(words(a2[0]).values()), PRINT(a2[0]['filing_uuid'])],
        ['2026-07-21', 'Anthropic', 'announces another $20 million for Public First Action', q5, 'https://www.anthropic.com/news/donation-public-first-action'],
        ['2026-11-30', 'Dario Amodei', 'asks Congress to pass the three bills, by name', u, ESSAY],
        ['2026-12-21', 'the House', 'passes S. 6088, the three bills rewritten into one, 331 to 0', v[1], 'https://www.govinfo.gov/bulkdata/BILLSTATUS/119/s/BILLSTATUS-119s6088.xml']])
    T['anthropics_reports_of_2026.tsv'] = (['filed_by', 'period', 'filed_washington_time', 'overwatch', 'chip_security', 'match', 'address'],
        [[one(r['registrant']['name']), QN[r['filing_period']], r['dt_posted'][:19].replace('T', ' '), *['yes' if v != '-' else 'no' for v in words(r).values()], PRINT(r['filing_uuid'])]
         for r in sorted(A.values(), key=lambda r: (r['registrant']['name'] != 'ANTHROPIC', r['registrant']['name'], r['dt_posted'])) if r['filing_type'] in ('Q1', 'Q2', 'Q3')])
    # ---- the bills
    B = []
    for name, h, s, sec in (('AI OVERWATCH Act', '6875', '4456', '2'), ('Chip Security Act', '3447', '1705', '4'), ('MATCH Act', '8170', '4281', '3')):
        hd, ht = bill(P / f'BILLS-119hr{h}ih.htm')
        sd, st = bill(P / f'BILLS-119s{s}is.htm')
        if ht != st:
            raise ValueError('two titles')
        B.append([name, 'H.R. ' + h, hd, 'S. ' + s, sd, ht, sec])
    T['the_three_bills.tsv'] = (['bill', 'house_number', 'introduced_in_the_house', 'senate_number', 'introduced_in_the_senate', 'what_it_does_in_the_words_of_its_title', 'section_of_s_6088'], B)
    T['the_votes.tsv'] = (['chamber', 'day', 'yes', 'no', 'words_of_the_record'], [['Senate', '2026-12-20', '-', '-', c[1]], ['House', '2026-12-21', v[2], v[3], v[1]]])
    D = []
    for clock, what, w in (('11:01:27', 'the debate begins', 'DEBATE - The House proceeded with forty minutes of debate on S. 6088.'),
                           ('11:43:32', 'the debate is over, the vote is put off', 'At the conclusion of debate, the Yeas and Nays were demanded and ordered.'),
                           ('16:27:08', 'the bill comes up again', 'Considered as unfinished business.'), ('16:34:23', 'the House passes it', v[1])):
        if f'2026-12-21 {clock} {w}' not in stat:
            raise ValueError('the clock of December 21')
        D.append([clock, what, w])
    T['december_21.tsv'] = (['washington_time', 'what', 'words_of_the_record'], D)
    T['essay.tsv'] = (['day', 'who', 'words', 'address'], [['2026-11-30', 'Dario Amodei', x, ESSAY] for x in (q, u)])
    return T


if __name__ == '__main__':
    a = sys.argv[sys.argv.index('--papers') + 1:]
    O = Path(a[1])
    O.mkdir(parents=True, exist_ok=True)
    for n, (h, rows) in tables(Path(a[0])).items():
        if any('\t' in c or '\n' in c or not c for r in rows for c in r) or any(len(r) != len(h) for r in rows):
            raise ValueError('a cell of ' + n)
        (O / n).write_text('\n'.join('\t'.join(r) for r in [h] + rows) + '\n', encoding='utf-8')
        print(n, len(rows))
