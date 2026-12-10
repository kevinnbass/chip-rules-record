"""Find every cell's and fact's words again in the downloaded sources.

    python3 -I -B build/requote.py --sources DIR

DIR holds each source of sources.tsv under the name its column save_as gives. For each file the sha256 is compared
with sources.tsv (a copy fetched later may differ; the words are still looked for). Each page is read as
build/fold.py says. For each cell: its words are found in its scope, at the place recorded, and its number stands in
them. For each fact: kind "found", the words are found at the place recorded; kind "absent", none of the terms
(joined by " | ") is in the page, and the control words are, at the place recorded; kind "nameset", the names the
page prints that end in Fund, Foundation, Trust, Charitable, Charity, Institute, Center, Centre, Philanthropy,
Giving, Society or Initiative are exactly the names recorded, and the control name is among them.
Last line "requote: PASS" or "requote: FAIL".
"""
import argparse
import collections
import hashlib
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common  # noqa: E402
import fold  # noqa: E402

NAME_RX = r'((?:[A-Z][A-Za-z&.\-]+ ){1,6}(?:Fund|Foundation|Trust|Charitable|Charity|Institute|Center|Centre|Philanthropy|Giving|Society|Initiative))\b'


def main(srcdir, entry=common.ENTRY, out=print):
    rec = common.load(entry)
    sources = {r['source_id']: r for r in common.read_tsv(os.path.join(entry, 'sources.tsv'))}
    bad, folded, raw = [], {}, {}
    for sid in sorted(sources):
        p = os.path.join(srcdir, sources[sid]['save_as'])
        if not os.path.exists(p):
            out(f'{sid}: MISSING ({p})')
            bad.append(f'{sid} missing')
            continue
        b = open(p, 'rb').read()
        same = hashlib.sha256(b).hexdigest() == sources[sid]['sha256']
        out(f'{sid}: sha256 {"as recorded" if same else "DIFFERS from the copy read (the words are still looked for)"}')
        raw[sid] = b.decode('utf-8', errors='replace')
        folded[sid] = fold.fold_html(raw[sid])
    if bad:
        out('requote: FAIL')
        return False
    kinds = collections.Counter()
    for cid, c in rec['cells'].items():
        kinds[c['mark']] += 1
        if not c['words']:
            continue
        f = folded[c['source_id']]
        a, z = fold.span(f, c['scope'])
        j = fold.find_words(f, c['words'], a, z)
        if j < 0:
            bad.append(f'record/cells.tsv {cid}: words not found in scope')
        elif f.place(j) != c['place']:
            bad.append(f'record/cells.tsv {cid}: found at {f.place(j)}, recorded {c["place"]}')
        if c['value'] and fold.norm(c['value']) not in fold.norm(c['words']):
            bad.append(f'record/cells.tsv {cid}: number {c["value"]} not in its words')
    for fid, x in rec['facts'].items():
        kinds['fact ' + x['kind']] += 1
        f = folded[x['source_id']]
        if x['kind'] == 'found':
            j = fold.find_words(f, x['words'])
            if j < 0:
                bad.append(f'record/facts.tsv {fid}: words not found')
            elif f.place(j) != x['place']:
                bad.append(f'record/facts.tsv {fid}: found at {f.place(j)}, recorded {x["place"]}')
        elif x['kind'] == 'absent':
            for t in x['words'].split(' | '):
                if fold.norm(t) in f.n:
                    bad.append(f'record/facts.tsv {fid}: term found: {t}')
            j = fold.find_words(f, x['control_words'])
            if j < 0 or f.place(j) != x['control_place']:
                bad.append(f'record/facts.tsv {fid}: control words not found at {x["control_place"]}')
        elif x['kind'] == 'nameset':
            t = ' '.join(fold.html_text(raw[x['source_id']]).split())
            got = ' | '.join(sorted(set(m.group(1).strip() for m in re.finditer(NAME_RX, t))))
            if got != x['value']:
                bad.append(f'record/facts.tsv {fid}: names found differ from those recorded')
            if x['control_words'] not in got:
                bad.append(f'record/facts.tsv {fid}: control name not found')
        else:
            bad.append(f'record/facts.tsv {fid}: unknown kind {x["kind"]}')
    out('record/cells.tsv: ' + ', '.join(f'{k} {v}' for k, v in sorted(kinds.items()) if not k.startswith('fact')) + ' as recorded' if not any('cells.tsv' in b for b in bad) else 'record/cells.tsv: PROBLEMS')
    out('record/facts.tsv: ' + ', '.join(f'{k[5:]} {v}' for k, v in sorted(kinds.items()) if k.startswith('fact')) + ' as recorded' if not any('facts.tsv' in b for b in bad) else 'record/facts.tsv: PROBLEMS')
    for b in bad:
        out('PROBLEM ' + b)
    out('requote: PASS' if not bad else 'requote: FAIL')
    return not bad


check = main


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--sources', required=True)
    sys.exit(0 if main(ap.parse_args().sources) else 1)
