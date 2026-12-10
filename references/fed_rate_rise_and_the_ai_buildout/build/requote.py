"""Find every quotation of POST.txt, and the page's words of every row of references.tsv, again, and check the post's two
sentences on the market against tables/kalshi_daily.tsv.

    python3 -I -B build/requote.py                  looks in passages/
    python3 -I -B build/requote.py --sources DIR    also looks in the sources as you have downloaded them

DIR holds one file per source, named by its source id in sources.tsv: <source_id>.html, .pdf, .json or .txt.
For each source: "found", "NOT FOUND" or "file absent"; its sha256 is compared with sources.tsv and, where they differ,
the page has changed since it was saved, and the words are still looked for. The table is made again from the two files of
daily prices and compared. How texts are read and compared: build/pagetext.py.

Exit code: 0 all found; 1 something not found, or a table out of step with POST.txt; 2 a wrong command;
3 nothing not found, but one or more source files absent from DIR.
"""
import argparse
import datetime
import hashlib
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import pagetext  # noqa: E402

ENTRY = Path(__file__).resolve().parent.parent
EXTS = ('.html', '.htm', '.pdf', '.json', '.txt')
KINDS = ('quotation', 'fact', 'his statement')
TABLE = 'kalshi-daily'  # the passage id that stands for a line of tables/kalshi_daily.tsv
TABLE_FILE = 'tables/kalshi_daily.tsv'
TABLE_SOURCE = {'kalshi-hike-daily': 'hike', 'kalshi-hold-daily': 'hold'}
TABLE_HEAD = ['day_eastern', 'day_end_utc'] + [f'{k}_{c}' for k in ('hike', 'hold') for c in ('bid', 'ask', 'mid')]
MONTHS = 'January February March April May June July August September October November December'.split()


def num(x):
    return f'{x:.1f}'.rstrip('0').rstrip('.')


def cents(candle):
    """(bid, ask, midpoint) in cents at a day's end, from one day of the exchange's data."""
    b, a = (round(float(candle[k]['close_dollars']) * 100, 4) for k in ('yes_bid', 'yes_ask'))
    return [num(b), num(a), num((a + b) / 2)]


def market(d):
    """What is wrong with the table, or with the post's two sentences on the market against it; and lines to print."""
    bad, say = [], []
    t = rows(d[TABLE_FILE])
    if list(t[0]) != TABLE_HEAD:
        return [f'{TABLE_FILE}: other columns than expected'], say
    days = [r['day_eastern'] for r in t]
    for a, b in zip(days, days[1:]):
        if datetime.date.fromisoformat(b) - datetime.date.fromisoformat(a) != datetime.timedelta(days=1):
            bad.append(f'{TABLE_FILE}: the days do not follow one another at {b}')
    for r in t:
        for k in ('hike', 'hold'):
            if r[k + '_mid'] != num((float(r[k + '_bid']) + float(r[k + '_ask'])) / 2):
                bad.append(f'{TABLE_FILE}: {r["day_eastern"]}: {k}_mid is not the middle of bid and ask')
    post, year = d['POST.txt'], days[-1][:4]
    m = re.search(r'a hike ahead of a hold since (%s) (\d+)' % '|'.join(MONTHS), post)
    p = re.search(r'it stood near (\d+)%', post)
    if not m or not p:
        return bad + ['POST.txt: the two sentences on the market are not found'], say
    day = f'{year}-{MONTHS.index(m.group(1)) + 1:02d}-{int(m.group(2)):02d}'
    ahead = {r['day_eastern']: float(r['hike_mid']) > float(r['hold_mid']) for r in t}
    late = [x for x in days if x >= day and not ahead[x]]
    before = (datetime.date.fromisoformat(day) - datetime.timedelta(days=1)).isoformat()
    if late or day not in ahead:
        bad.append(f'{TABLE_FILE}: the hike was not ahead at the end of {late[:1] or day}')
    if ahead.get(before, True):
        bad.append(f'{TABLE_FILE}: the hike was already ahead at the end of {before}')
    say.append(f'market: hike ahead of hold at the end of {day} and of each of the {len([x for x in days if x > day])} days after it; not at the end of {before}')
    near = {r['day_eastern']: r for r in t}
    for x in WEEKEND:
        r = near.get(x)
        if not r or not float(r['hike_bid']) <= float(p.group(1)) <= float(r['hike_ask']):
            bad.append(f'{TABLE_FILE}: {p.group(1)} is not between bid and ask at the end of {x}')
        else:
            say.append(f'market: the hike at the end of {x}: {r["hike_bid"]} bid, {r["hike_ask"]} asked; the post says near {p.group(1)}')
    return bad, say


WEEKEND = ('2026-12-05', '2026-12-06')  # the weekend before the decision of Wednesday, December 9, 2026


def rows(text):
    lines = [x for x in text.split('\n') if x]
    head = lines[0].split('\t')
    out = []
    for x in lines[1:]:
        cells = x.split('\t')
        if len(cells) != len(head):
            raise ValueError(f'a line with {len(cells)} cells under {len(head)} columns: {x[:80]}')
        out.append(dict(zip(head, cells)))
    return out


def load(entry=ENTRY):
    """The entry's text files, {name: text}."""
    names = ['POST.txt', 'POST.meta.tsv', 'references.tsv', 'sources.tsv', 'LIMITS.md', TABLE_FILE]
    d = {n: (entry / n).read_bytes().decode('utf-8') for n in names}
    for p in sorted((entry / 'passages').glob('*.txt')):
        d['passages/' + p.name] = p.read_text(encoding='utf-8')
    return d


def sentences(post):
    """POST.txt's sentences, in order. A sentence ends at . ? or ! (and a closing quotation mark after it) before a
    space or a line end (the full stop of a shortened month, as in Nov. 20, does not), or with its paragraph. A sentence followed in its paragraph by one that opens with a quotation mark is that
    quotation's lead-in: the two are one. A quotation brought in by a colon or a comma is in its sentence already."""
    out = []
    for para in [p.strip() for p in post.split('\n') if p.strip()]:
        parts = re.findall(r'.+?(?:(?<!\bNov)[.?!]"?(?=\s|$)|$)', para)
        parts = [p.strip() for p in parts]
        i = 0
        while i < len(parts):
            s = parts[i]
            while i + 1 < len(parts) and parts[i + 1].startswith('"'):
                i += 1
                s += ' ' + parts[i]
            out.append(s)
            i += 1
    return out


def quotations(text):
    return [q.strip() for q in re.findall(r'"([^"]+)"', text)]


def segments(passage):
    """(header {name: value}, [(PDF page or None, the page's own words)]). In the body a line that is only a bracket is
    ours (a page marker, or [...] for words left out) and parts the words."""
    head, body = passage.split('\n\n', 1)
    h = dict(x.split(': ', 1) for x in head.split('\n'))
    segs, page, cur = [], None, []
    for line in body.split('\n') + ['[end]']:
        m = re.fullmatch(r'\[([^\]]*)\]', line.strip())
        if m:
            if pagetext.squeeze(' '.join(cur)):
                segs.append((page, pagetext.squeeze(' '.join(cur))))
            cur = []
            p = re.match(r'PDF page (\d+)', m.group(1))
            if p:
                page = int(p.group(1))
        else:
            cur.append(line)
    return h, segs


def cells(row):
    """A row's references: [(passage id, source id, place, the page's own words)]."""
    if not row['passage_id']:
        return []
    parts = [row[k].split(' | ') for k in ('passage_id', 'source_id', 'place', 'page_words')]
    if len({len(p) for p in parts}) != 1:
        raise ValueError(f'row {row["n"]}: cells of different lengths')
    return list(zip(*parts))


def check(d, sources=None, out=lambda s: None):
    """Problems found (empty when all is well), and the number of source files absent."""
    bad, absent = [], 0
    meta = {r['key']: r['value'] for r in rows(d['POST.meta.tsv'])}
    refs, src = rows(d['references.tsv']), {r['source_id']: r for r in rows(d['sources.tsv'])}
    post = d['POST.txt']

    # 1. the post and its sentences
    got = hashlib.sha256(post.encode('utf-8')).hexdigest()
    if got != meta['sha256']:
        bad.append('POST.txt: its sha256 is not the one POST.meta.tsv records')
    sents = sentences(post)
    if ' '.join(sents).split() != post.split():
        bad.append('POST.txt: the split into sentences loses words')
    if [r['sentence'] for r in refs] != sents or [r['n'] for r in refs] != [str(i + 1) for i in range(len(sents))]:
        missing = [s for s in sents if [r['sentence'] for r in refs].count(s) != sents.count(s)]
        bad.append(f'references.tsv: not exactly one row per sentence, in order ({len(refs)} rows, {len(sents)} sentences): {missing[:1]}')
    out(f'POST.txt: {len(sents)} sentences, {len(refs)} rows in references.tsv')

    # 2. in passages/
    pas = {k[len('passages/'):-4]: segments(v) for k, v in d.items() if k.startswith('passages/')}
    body = {p: ' '.join(x for _, x in segs) for p, (_, segs) in pas.items()}
    psrc = {p: h['source'] for p, (h, _) in pas.items()}
    used = set()
    table = {r['day_eastern']: r for r in rows(d[TABLE_FILE])}
    for p, (h, segs) in pas.items():
        if h['source'] not in src:
            bad.append(f'passages/{p}.txt: source {h["source"]} is not in sources.tsv')
        elif h['address'] != src[h['source']]['address']:
            bad.append(f'passages/{p}.txt: its address is not the one in sources.tsv')
    n = 0
    for r in refs:
        if r['kind'] not in KINDS:
            bad.append(f'row {r["n"]}: unknown kind {r["kind"]}')
        cs = cells(r)
        if bool(cs) == (r['kind'] == 'his statement'):
            bad.append(f'row {r["n"]}: kind "{r["kind"]}" with {len(cs)} references')
        for pid, sid, place, words in cs:
            used.add(pid)
            if pid == TABLE:
                for w in words.split(' ... '):
                    n += 1
                    dd, *kv = w.split(' ')
                    if sid not in TABLE_SOURCE or any(not k.startswith(TABLE_SOURCE[sid] + '_') or table.get(dd, {}).get(k) != v for k, v in zip(kv[::2], kv[1::2])):
                        bad.append(f'row {r["n"]}: NOT FOUND in {TABLE_FILE}: {w}')
                continue
            if psrc.get(pid) != sid:
                bad.append(f'row {r["n"]}: passage {pid} is not a passage of {sid}')
                continue
            for w in words.split(' ... '):
                n += 1
                if pagetext.fold(w) not in pagetext.fold(body[pid]):
                    bad.append(f'row {r["n"]}: NOT FOUND in passages/{pid}.txt: {w}')
            pp = [int(x) for x in re.findall(r'PDF page (\d+)', place)]
            for w in words.split(' ... ') if pp else []:
                if not any(pagetext.fold(w) in pagetext.fold(x) for pg, x in pas[pid][1] if pg in pp):
                    bad.append(f'row {r["n"]}: not on {place} in passages/{pid}.txt: {w}')
        for q in quotations(r['sentence']) if r['kind'] == 'quotation' else []:
            if not any(pagetext.fold(q) in pagetext.fold(w) for _, _, _, w in cs):
                bad.append(f'row {r["n"]}: the quotation is not in the row\'s page words: {q}')
    qs = quotations(post)
    for q in qs:
        hit = [p for p in body if pagetext.fold(q) in pagetext.fold(body[p])]
        out(f'  quotation {"found" if hit else "NOT FOUND"} in {hit[0] + ".txt" if hit else "passages/"}: {q[:60]}')
        if not hit:
            bad.append(f'POST.txt: quotation NOT FOUND in passages/: {q}')
    out(f'passages/: {len(qs)} quotations of the post and {n} runs of page words looked for in {len(pas)} passages')
    for q in quotations(d['LIMITS.md']):
        if not any(pagetext.fold(q) in pagetext.fold(t) for t in list(body.values()) + [post]):
            bad.append(f'LIMITS.md: quotation NOT FOUND in passages/ or POST.txt: {q}')
    for p in pas:
        if p not in used and f'`{p}`' not in d['LIMITS.md']:
            bad.append(f'passages/{p}.txt: no row and no limit rests on it')

    b, say = market(d)
    bad += b
    for s in say:
        out(s)

    # 3. in the sources
    if sources is not None:
        for sid in src:
            f = next((Path(sources) / (sid + e) for e in EXTS if (Path(sources) / (sid + e)).exists()), None)
            pages = pagetext.page_texts(f) if f else None
            if pages is None:
                out(f'  {sid}: file absent' + (' as text (make it with: pdftotext, see REPRODUCE.md)' if f else ''))
                absent += 1
                continue
            same = hashlib.sha256(f.read_bytes()).hexdigest() == src[sid]['sha256']
            whole = ' '.join(pages)
            folded = pagetext.fold(whole)
            ws = [w for r in refs for p, s, _, words in cells(r) if s == sid and p != TABLE for w in words.split(' ... ')]
            lost = [w for w in ws if pagetext.fold(w) not in folded]
            for p, (h, segs) in pas.items():
                if h['source'] == sid:
                    for pg, x in segs:
                        ws.append(x)
                        t = folded if pg is None or pg > len(pages) or len(pages) == 1 else pagetext.fold(pages[pg - 1])
                        if pagetext.fold(x) not in t:
                            lost.append(f'(passage {p}) {x[:70]}')
            if sid in TABLE_SOURCE:
                k, got = TABLE_SOURCE[sid], {}
                for c in json.loads(f.read_bytes())['candlesticks']:
                    at = datetime.datetime.fromtimestamp(c['end_period_ts'], datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
                    got[at] = cents(c)
                for r in table.values():
                    ws.append(r)
                    if got.get(r['day_end_utc']) != [r[f'{k}_{c}'] for c in ('bid', 'ask', 'mid')]:
                        lost.append(f'({TABLE_FILE}) the {k} prices of {r["day_eastern"]}')
            out(f'  {sid}: {"found" if not lost else "NOT FOUND"} ({len(ws) - len(lost)} of {len(ws)}); sha256 '
                + ('as recorded' if same else 'differs: the page has changed since it was saved'))
            bad += [f'{sid}: NOT FOUND in {f.name}: {w}' for w in lost]
        out(f'sources: {len(src)} listed, {absent} absent')
    return bad, absent


def main(argv=None):
    ap = argparse.ArgumentParser(description='Find every quotation again.')
    ap.add_argument('--sources', metavar='DIR', help='folder of downloaded sources')
    a = ap.parse_args(argv)
    if a.sources and not Path(a.sources).is_dir():
        print('no such folder:', a.sources)
        return 2
    bad, absent = check(load(), a.sources, print)
    for b in bad:
        print('PROBLEM', b)
    print('requote: FAIL' if bad else 'requote: PASS' + (f' ({absent} source files absent)' if absent else ''))
    return 1 if bad else (3 if absent else 0)


if __name__ == '__main__':
    sys.exit(main())
