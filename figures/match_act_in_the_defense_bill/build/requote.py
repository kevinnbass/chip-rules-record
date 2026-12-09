"""Find every cell's and fact's words again in the texts, downloaded from their public addresses.

    python3 -I -B build/requote.py --sources DIR

DIR holds one file per source of sources.tsv, named as its column `save_as` gives. The PDFs are read through
`pdftotext -layout` (poppler; the copy read here was made with pdftotext 26.01.0), the only outside program used.
For each source the sha256 of the file is compared with the one recorded (a page fetched later may differ: that
is reported, and the words are still looked for). Then, for each row of record/cells.tsv and record/facts.tsv:
  found / filled / number / word: the words (fragments joined by " ... ", in order) are found in the source, inside its
    scope, at the place recorded;
  absent / hollow: none of the terms (joined by " | ") is found inside the scope, and the control words are found
    there, at the place recorded; in the House file the control words must run across a line break, so that the
    search is shown to find words broken across lines;
  post: the post with the id in `value` is in the file, its text holds the words, and its time is the one given;
  author: the same post, and the name of its author as saved is the words.
Scopes: `whole`; `raw` (the House file's whole text layer, page stamps included); `sec10323` (section 10323 of the
House file, from its heading to the heading of section 10324); `sec10323_list` (inside section 10323, the list of
what key chokepoint equipment includes, from "(ii) includes" to the heading "(3) CONSIDERATION").
Exit 0 and a last line "requote: PASS" only when every row holds.
"""
import argparse
import csv
import hashlib
import json
import os
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fold  # noqa: E402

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
            out = {'whole': fold.fold_html(data.decode('utf-8', errors='replace'))}
        elif kind == 'billpdf':
            layer = pdf_layer(path)
            bill = fold.fold_bill_layer(layer)
            out = {'whole': bill, 'raw': fold.fold_pdf_layer(layer, strip_numbers=False), 'sec10323': bill,
                   'sec10323_list': bill}
            a, z = fold.section_span(bill, 10323, 10324)
            la, lz = fold.sub_span(bill, a, z, '(ii) includes', '(3) CONSIDERATION')
            out['span'] = {'sec10323': (a, z), 'sec10323_list': (la, lz)}
        elif kind == 'pdf':
            layer = pdf_layer(path)
            out = {'whole': fold.fold_pdf_layer(layer, drop_furniture=True),
                   'raw': fold.fold_pdf_layer(layer, strip_numbers=False)}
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
    if kind in ('post', 'author'):
        pid, ts = row['value'].split('@')
        js = texts._load(sid)['json']
        for p in _posts(js):
            if str(p['id']) == pid:
                if kind == 'author':
                    if row['words'] != p.get('author', {}).get('name'):
                        return False, '', '', 'author name is not the words'
                elif fold.norm(row['words']) not in fold.norm(p['text']):
                    return False, '', '', 'words not in the post text'
                if str(p['created_timestamp']) != ts:
                    return False, '', '', f"time {p['created_timestamp']} is not {ts}"
                return True, f'post {pid}', '', ''
        return False, '', '', f'post {pid} not in the file'
    f, lo, hi = texts.scope(sid, scope)
    if kind in ('found', 'filled', 'number', 'word'):
        j = fold.find_words(f, row['words'], lo, hi)
        if j < 0:
            return False, '', '', 'words not found in scope'
        return True, f.place(j), '', ''
    if kind in ('absent', 'hollow'):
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
            if ok and kind not in ('post', 'author') and place != r['place']:
                ok, why = False, f"found at {place}, recorded {r['place']}"
            if ok and kind in ('absent', 'hollow') and cplace != r['control_place']:
                ok, why = False, f"control at {cplace}, recorded {r['control_place']}"
            if not ok:
                bad.append(f'{table} {r[key]}: {why}')
            counts.setdefault(table, {}).setdefault(kind, 0)
            counts[table][kind] += ok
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
