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
    a, b = 'as a material source of inflation risk', 'as a minor source of inflation risk'
    x = rehash(swap(d, 'POST.txt', a, b))
    yield 'one word of one quotation changed in the post and in its row', swap(x, 'references.tsv', a, b), 'NOT FOUND'
    yield 'one word of the post changed', swap(d, 'POST.txt', '12 to 0', '11 to 1'), 'sha256'
    yield 'a sentence added to the post', rehash({**d, 'POST.txt': d['POST.txt'] + '\n\nOne more sentence.'}), 'one row per sentence'
    lines = d['references.tsv'].split('\n')
    yield 'a row taken out of references.tsv', {**d, 'references.tsv': '\n'.join(lines[:8] + lines[9:])}, 'one row per sentence'
    yield "one word of a row's page words changed", swap(d, 'references.tsv', 'by a 12-0 vote', 'by a 11-1 vote'), 'NOT FOUND'
    yield 'one word of a passage changed', swap(d, 'passages/cook-dissent.txt', 'curtailing', 'slowing'), 'NOT FOUND'
    yield 'a word of a quotation in LIMITS.md changed', swap(d, 'LIMITS.md', 'limited influence', 'great influence'), 'LIMITS.md'
    yield 'a fact left without a reference', swap(d, 'references.tsv', '\tfact\t', '\this statement\t'), 'his statement'
    t = d[requote.TABLE_FILE].split('\n')
    k = next(i for i, x in enumerate(t) if x.startswith('2026-10-29'))
    c = t[k].split('\t')
    c[2:5] = ['20', '21', '20.5']
    yield "one day's hike price in the market's table set below the hold's", {**d, requote.TABLE_FILE: '\n'.join(t[:k] + ['\t'.join(c)] + t[k + 1:])}, 'not ahead at the end of'
    k = next(i for i, x in enumerate(t) if x.startswith('2026-12-06'))
    c = t[k].split('\t')
    c[2:5] = ['86', '87', '86.5']
    yield "the weekend's price in the market's table changed", {**d, requote.TABLE_FILE: '\n'.join(t[:k] + ['\t'.join(c)] + t[k + 1:])}, 'not between bid and ask'
    yield "the post's date for the market changed", rehash(swap(d, 'POST.txt', 'since September 10', 'since September 9')), 'was not ahead'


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
        pagetext.page_texts = lambda p: [t.replace('curtailing the AI buildout', 'slowing the AI buildout') for t in old(p)] if old(p) else None
        hits = [b for b in requote.check(d, a.sources)[0] if b.startswith('cook-speech-20261120: NOT FOUND')]
        pagetext.page_texts = old
        print(f'fault {n} {"caught" if hits else "MISSED"}: one word changed in a downloaded source')
        ok = ok and bool(hits)
    print('selftest: PASS' if ok else 'selftest: FAIL')
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main())
