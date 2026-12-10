"""Plant faults and show that build/requote.py catches each one.

    python3 -I -B build/selftest.py                  faults planted in the tables and passages
    python3 -I -B build/selftest.py --sources DIR    also in the sources as you have downloaded them

Nothing is written: each fault is planted in a copy held in memory. Exit code: 0 the untouched entry is clean and every
fault was caught; 1 otherwise; 2 a wrong command.
"""
import argparse
import hashlib
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import pagetext  # noqa: E402
import requote  # noqa: E402


def swap(d, name, old, new):
    if old not in d[name]:
        raise ValueError(f'the words to change are not in {name}: {old}')
    return {**d, name: d[name].replace(old, new)}


def rehash(d):
    """Record the changed post's own sha256, so that only the words can give the fault away."""
    meta = {r['key']: r['value'] for r in requote.rows(d['POST.meta.tsv'])}
    return swap(d, 'POST.meta.tsv', meta['sha256'], hashlib.sha256(d['POST.txt'].encode()).hexdigest())


def plants(d):
    a, b = 'the most critical infrastructure is our cognitive infrastructure', 'the most critical infrastructure is our digital infrastructure'
    x = rehash(swap(d, 'POST.txt', a, b))
    yield 'one word of one quotation changed in the post and in its row', swap(x, 'references.tsv', a, b), 'NOT FOUND'
    yield 'one word of the post changed', swap(d, 'POST.txt', 'July 13, 2021', 'July 14, 2021'), 'sha256'
    yield 'a sentence added to the post', rehash({**d, 'POST.txt': d['POST.txt'] + '\n\nOne more sentence.'}), 'one row per sentence'
    lines = d['references.tsv'].split('\n')
    yield 'a row taken out of references.tsv', {**d, 'references.tsv': '\n'.join(lines[:8] + lines[9:])}, 'one row per sentence'
    yield "one word of a row's page words changed", swap(
        d, 'references.tsv', 'Until mid-2022, CISA, through', 'Until mid-2023, CISA, through'), 'NOT FOUND'
    yield 'one word of a passage changed', swap(d, 'passages/usaid-email.txt', 'misinformation correction', 'misinformation collection'), 'NOT FOUND'
    yield 'a word of a quotation in LIMITS.md changed', swap(d, 'LIMITS.md', 'One could argue', 'One must argue'), 'LIMITS.md'
    yield 'a fact left without a reference', swap(d, 'references.tsv', '\tfact\t', '\this statement\t'), 'his statement'


def main(argv=None):
    ap = argparse.ArgumentParser(description='Plant faults.')
    ap.add_argument('--sources', metavar='DIR', help='folder of downloaded sources')
    a = ap.parse_args(argv)
    if a.sources and not Path(a.sources).is_dir():
        print('no such folder:', a.sources)
        return 2
    d, ok, n = requote.load(), True, 0
    bad, _ = requote.check(d, a.sources)
    print('untouched entry:', 'clean' if not bad else f'PROBLEM {bad[0]}')
    ok = not bad
    for what, planted, expect in plants(d):
        n += 1
        hits = [b for b in requote.check(planted)[0] if expect in b]
        print(f'fault {n} {"caught" if hits else "MISSED"}: {what}')
        ok = ok and bool(hits)
    if a.sources:
        n += 1
        old = pagetext.page_texts
        pagetext.page_texts = lambda p: [t.replace('cognitive infrastructure', 'digital infrastructure') for t in old(p)] if old(p) else None
        hits = [b for b in requote.check(d, a.sources)[0] if b.startswith('thehill-20211110: NOT FOUND')]
        pagetext.page_texts = old
        print(f'fault {n} {"caught" if hits else "MISSED"}: one word changed in a downloaded source')
        ok = ok and bool(hits)
    print('selftest: PASS' if ok else 'selftest: FAIL')
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main())
