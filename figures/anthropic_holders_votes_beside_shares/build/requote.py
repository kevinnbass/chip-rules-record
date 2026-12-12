"""Find every fact's words again in the downloaded sources, and fail to find each with one word changed.

    python3 -I -B build/requote.py --sources DIR

DIR holds each source of sources.tsv under the name its column save_as gives. The sha256 of each file is compared with
sources.tsv (a copy fetched later may differ; the words are still looked for). For each fact: its words stand in the
page at the line recorded; on the prospectus, at the printed page recorded; and the words of the column
control_not_found (the same words, one word or number changed) stand nowhere in the page.
Last line "requote: PASS" or "requote: FAIL".
"""
import argparse
import hashlib
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common  # noqa: E402
import fold  # noqa: E402


def check(srcdir, entry=common.ENTRY, out=print):
    facts = common.read_tsv(os.path.join(entry, 'record/facts.tsv'))
    bad, pages, ends = [], {}, {}
    for s in common.read_tsv(os.path.join(entry, 'sources.tsv')):
        p = os.path.join(srcdir, s['save_as'])
        if not os.path.exists(p):
            out(f'PROBLEM {s["source_id"]}: {s["save_as"]} is not in the folder given')
            out('requote: FAIL')
            return False
        b = open(p, 'rb').read()
        same = hashlib.sha256(b).hexdigest() == s['sha256']
        out(f'{s["source_id"]}: sha256 {"as recorded" if same else "DIFFERS from the copy read (the words are still looked for)"}')
        raw = b.decode('utf-8', errors='replace')
        pages[s['source_id']] = fold.fold_any(raw, s['save_as'])
        ends[s['source_id']] = fold.printed_pages(fold.html_text(raw).split('\n')) if s['source_id'] == 'prospectus' else None
    for f in facts:
        pg = pages[f['source_id']]
        j = fold.find_words(pg, f['words'])
        if j < 0:
            bad.append(f'{f["fact_id"]}: words not found')
            continue
        if pg.place(j) != f['place']:
            bad.append(f'{f["fact_id"]}: found at {pg.place(j)}, recorded {f["place"]}')
        if ends[f['source_id']] is not None and fold.page_of(ends[f['source_id']], int(pg.place(j).split()[1])) != f['page']:
            bad.append(f'{f["fact_id"]}: not on the printed page recorded')
        if fold.norm(f['control_not_found']) == fold.norm(f['words']) or fold.find_words(pg, f['control_not_found']) >= 0:
            bad.append(f'{f["fact_id"]}: its control is the same words, or is found')
    for b in bad:
        out('PROBLEM ' + b)
    out(f'{len(facts)} facts looked for, {len(facts)} altered controls looked for')
    out('requote: PASS' if not bad else 'requote: FAIL')
    return not bad


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--sources', required=True)
    sys.exit(0 if check(ap.parse_args().sources) else 1)
