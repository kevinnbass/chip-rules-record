"""Find every cell's and fact's words again in the texts, downloaded from their public addresses.

    python3 -I -B build/requote.py --sources DIR

DIR holds one file per source of sources.tsv, named as its column `save_as` gives. The PDFs are read through
`pdftotext -layout` (poppler; the copy read here was made with pdftotext 26.01.0), the only outside program used.
For each source the sha256 of the file is compared with the one recorded (a page fetched later may differ: that
is reported, and the words are still looked for). Then, for each row of record/cells.tsv and record/facts.tsv:
  found / filled / section / quote (of a page): the words (fragments joined by " ... ", in order) are found in the source, inside its
    scope, at the place recorded;
  absent: none of the terms (joined by " | ") is found inside the scope, and the control words are found
    there, at the place recorded; in the House file the control words must run across a line break, so that the
    search is shown to find words broken across lines;
  post: the post with the id in `value` is in the file, its text holds the words, and its time is the one given;
  quote: the same as post, for a cell that prints the post's own words;
  author: the same post, and the name of its author as saved is the words;
  pages: the file has the number of pages in `value`;
  names: each of the names (joined by " | ") is on the page;
  numbers: in the table of namings, the bills of that column's act named in reports of that side (scope: in-house, or
    outside firm) are exactly those of `value`, and the words are among the words as filed; the place lists the filings,
    bill number by bill number;
  count: the words stand in the scope exactly as many times as `value` says; the place is the first of them;
  post_absent: none of the terms (joined by " | ") is in the text of that post, and the control words are.
Scopes: `whole`; `markup` (a page with its tags kept, for the address a link carries); `raw` (the House file's whole
text layer, page stamps included); `sec10321`, `sec10323` (a section of the House file, from its heading to the next
section's); `subtitleA` (sections 10301 to 10306, from the heading of section 10301 to the heading of section 10311);
`titleCIII` (sections 10301 to 10323, from the heading of section 10301 to the heading of section 10401).
Exit 0 and a last line "requote: PASS" only when every row holds.
"""
import argparse
import csv
import hashlib
import json
import os
import re
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fold  # noqa: E402

ACTS = {'A': ('H.R. 6875', 'S. 4456'), 'B': ('H.R. 3447', 'S. 1705'), 'C': ('H.R. 8170', 'S. 4281')}
NAMING = ['bill', 'quarter', 'filer_as_filed', 'side', 'filing_uuid', 'activity', 'issue_code', 'how_named', 'words_as_filed', 'filing_page']
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def read_tsv(path):
    with open(path, encoding='utf-8', newline='') as fh:
        return list(csv.DictReader(fh, delimiter='\t', quoting=csv.QUOTE_NONE))


def pdf_layer(path):
    r = subprocess.run(['pdftotext', '-layout', path, '-'], capture_output=True)
    if r.returncode != 0:
        raise SystemExit(f'requote: pdftotext failed on {path} (exit {r.returncode})')
    return r.stdout.decode('utf-8')


class Texts:
    def __init__(self, sources_dir, entry=HERE):
        self.dir, self.entry = sources_dir, entry
        self.src = {r['source_id']: r for r in read_tsv(os.path.join(entry, 'sources.tsv'))}
        self.cache, self.sha_lines = {}, []

    def _load(self, sid):
        if sid in self.cache:
            return self.cache[sid]
        row = self.src[sid]
        path = os.path.join(self.dir, row['save_as'])
        data = open(path, 'rb').read()
        got = hashlib.sha256(data).hexdigest()
        self.sha_lines.append(f"{sid}: sha256 {'as recorded' if got == row['sha256'] else 'DIFFERS from the one recorded (' + got + ')'}")
        kind = row['kind']
        if kind == 'html':
            t = data.decode('utf-8', errors='replace')
            out = {'whole': fold.fold_html(t), 'markup': fold.fold_markup(t)}
        elif kind == 'billpdf':
            layer = pdf_layer(path)
            bill = fold.fold_bill_layer(layer)
            out = {'whole': bill, 'raw': fold.fold_pdf_layer(layer), 'sec10321': bill, 'sec10323': bill, 'subtitleA': bill, 'titleCIII': bill}
            out['pages'] = layer.count('\f')
            out['span'] = {'sec10321': fold.section_span(bill, 10321, 10322), 'sec10323': fold.section_span(bill, 10323, 10324),
                           'subtitleA': fold.section_span(bill, 10301, 10311), 'titleCIII': fold.section_span(bill, 10301, 10401)}
        elif kind == 'pdf':
            out = {'whole': fold.fold_pdf_layer(pdf_layer(path), strip_numbers=True)}
        elif kind == 'tsv':
            out = {'rows': read_tsv(path)}
        elif kind == 'post':
            out = {'json': json.loads(data.decode('utf-8'))}
        else:
            raise SystemExit(f'requote: unknown kind {kind} for {sid}')
        self.cache[sid] = out
        return out

    def scope(self, sid, scope):
        t = self._load(sid)
        f = t[scope]
        lo, hi = t.get('span', {}).get(scope, (0, len(f.n)))
        return f, lo, hi


def _posts(obj):
    if isinstance(obj, dict):
        if 'id' in obj and 'text' in obj and 'created_timestamp' in obj:
            yield obj
        for v in obj.values():
            yield from _posts(v)
    elif isinstance(obj, list):
        for v in obj:
            yield from _posts(v)


def locate(texts, row):
    """Return (ok, place, control_place, why) for one row of cells.tsv or facts.tsv."""
    kind = row.get('mark') or row.get('kind')
    sid, scope = row['source_id'], row['scope']
    if kind in ('post', 'author', 'quote', 'post_absent'):
        pid, ts = (row.get('post') or row['value']).split('@')
        js = texts._load(sid)['json']
        for p in _posts(js):
            if str(p['id']) == pid:
                body = fold.Folded(fold.norm(p['text']), [0], [f'post {pid}'])
                if kind == 'author':
                    if row['words'] != p.get('author', {}).get('name'):
                        return False, '', '', 'author name is not the words'
                elif kind == 'post_absent':
                    for term in row['words'].split(' | '):
                        if fold.find_words(body, term) >= 0:
                            return False, '', '', f'term found in the post: {term}'
                    if fold.find_words(body, row['control_words']) < 0:
                        return False, '', '', 'control words not in the post'
                elif fold.find_words(body, row['words']) < 0:
                    return False, '', '', 'words not in the post text'
                if str(p['created_timestamp']) != ts:
                    return False, '', '', f"time {p['created_timestamp']} is not {ts}"
                return (True, '', f'post {pid}', '') if kind == 'post_absent' else (True, f'post {pid}', '', '')
        return False, '', '', f'post {pid} not in the file'
    if kind == 'numbers':
        rows = [r for r in texts._load(sid)['rows'] if r['side'] == scope and r['bill'] in ACTS[row['column']]]
        got = sorted({r['bill'] for r in rows})
        if got != sorted(re.findall(r'(?:H\.R\.|S\.) \d+', row['value'])):
            return False, '', '', f'the table gives {got} for {scope}'
        if not any(fold.norm(row['words']) in fold.norm(r['words_as_filed']) for r in rows):
            return False, '', '', 'words not in the words as filed'
        place = []
        for b in re.findall(r'(?:H\.R\.|S\.) \d+', row['value']):
            at = sorted({(r['quarter'], r['filing_uuid']) for r in rows if r['bill'] == b})
            place.append(f'{b}: ' + '; '.join(f'{q} {u}' for q, u in at))
        return True, ' | '.join(place), '', ''
    if kind == 'pages':
        n = texts._load(sid)['pages']
        return (True, f'{n} pages', '', '') if str(n) == row['value'] else (False, '', '', f'the file has {n} pages')
    f, lo, hi = texts.scope(sid, scope)
    if kind == 'count':
        q = fold.norm(row['words'])
        n = f.n.count(q, lo, hi)
        if str(n) != row['value']:
            return False, '', '', f'the words stand {n} times, not {row["value"]}'
        return True, f.place(f.find(q, lo, hi)), '', ''
    if kind == 'names':
        at = [f.find(fold.norm(t), lo, hi) for t in row['words'].split(' | ')]
        return (True, f.place(at[0]), '', '') if min(at) >= 0 else (False, '', '', 'a name is not on the page')
    if kind in ('found', 'filled', 'section'):
        j = fold.find_words(f, row['words'], lo, hi)
        if j < 0:
            return False, '', '', 'words not found in scope'
        return True, f.place(j), '', ''
    if kind == 'absent':
        for term in row['words'].split(' | '):
            if fold.find_words(f, term, lo, hi) >= 0:
                return False, '', '', f'term found in scope: {term}'
        j = fold.find_words(f, row['control_words'], lo, hi)
        if j < 0:
            return False, '', '', 'control words not found in scope'
        if texts.src[sid]['kind'] == 'billpdf':
            k = fold.find_end(f, row['control_words'], j, hi)
            if f.place(j) == f.place(k - 1):
                return False, '', '', 'control words do not span a line break (a negative on the House text needs one)'
        return True, '', f.place(j), ''
    return False, '', '', f'unknown kind {kind}'


def check(sources_dir, entry=HERE, out=print):
    texts = Texts(sources_dir, entry)
    bad, counts = [], {}
    for table, key in (('record/cells.tsv', 'cell_id'), ('record/facts.tsv', 'fact_id')):
        rows = read_tsv(os.path.join(entry, table))
        for r in rows:
            ok, place, cplace, why = locate(texts, r)
            kind = r.get('mark') or r.get('kind')
            if ok and kind not in ('absent', 'post_absent') and place != r['place']:
                ok, why = False, f"found at {place}, recorded {r['place']}"
            if ok and kind in ('absent', 'post_absent') and cplace != r['control_place']:
                ok, why = False, f"control at {cplace}, recorded {r['control_place']}"
            if not ok:
                bad.append(f'{table} {r[key]}: {why}')
            counts.setdefault(table, {}).setdefault(kind, 0)
            counts[table][kind] += ok
    held = read_tsv(os.path.join(entry, 'record/namings_three_acts.tsv'))
    want = [r for r in texts._load('mb1-namings')['rows'] if any(r['bill'] in n for n in ACTS.values())]
    key = lambda r: tuple(r[k] for k in NAMING)  # noqa: E731
    if sorted(map(key, held)) != sorted(map(key, want)):
        bad.append('record/namings_three_acts.tsv is not the rows of the published table')
    out(f'record/namings_three_acts.tsv: {len(held)} rows, as in the published table' if not bad else 'record/namings_three_acts.tsv: read')
    for ln in sorted(texts.sha_lines):
        out(ln)
    for table, c in counts.items():
        out(f"{table}: " + ', '.join(f'{k} {v}' for k, v in sorted(c.items())) + ' as recorded')
    for b in bad:
        out('PROBLEM ' + b)
    out('requote: PASS' if not bad else f'requote: FAIL ({len(bad)} problems)')
    return not bad


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--sources', required=True)
    a = ap.parse_args()
    sys.exit(0 if check(a.sources) else 1)
