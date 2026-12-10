"""Plant faults in copies of this folder and check that each is caught for its own reason.

    python3 -I -B build/selftest.py --out DIR [--sources DIR]

DIR must not exist yet. For each planted fault of the list PLANTS below, this folder is copied to DIR/plant<n>, the
fault is written into the copy, and the check named runs on the copy; a fault counts as caught only when the check
fails and one of its PROBLEM lines names the row planted in. A check that crashes counts as not caught. Then an
unchanged copy must pass every check. With --sources the faults of SOURCE_PLANTS, which need the sources, run too.
Last line "selftest: PASS (n of n planted faults caught)".
"""
import argparse
import os
import shutil
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import check_card  # noqa: E402
import check_claims  # noqa: E402
import common  # noqa: E402
import requote  # noqa: E402

# (what is planted, file, line that starts with, old words, new words, check, row a PROBLEM line must name)
PLANTS = [
    ('a mark changed in the record: S3A filled -> hollow', 'record/cells.tsv', 'S3A\t', '\tfilled\t', '\thollow\t', 'card', 'S3A'),
    ('a wrong word drawn on the card: S2-what "may receive" -> "must receive"', 'elements.tsv', 'S2-what\t', 'nonprofits may receive', 'nonprofits must receive', 'card', 'S2-what'),
    ('a quotation altered in the record: S4 "sole right" -> "full right"', 'record/cells.tsv', 'S4\t', 'shall have the sole right', 'shall have the full right', 'card', 'S4'),
    ('a station out of order: station 2 drawn below station 4', 'elements.tsv', 'station-2\t', None, '110,2400,194,2484', 'card', 'stations out of order'),
    ('a number the card prints changed: N2 553,441,297 -> 553,441,298', 'record/cells.tsv', 'N2\t', '\t553,441,297\t', '\t553,441,298\t', 'card', 'N2'),
    ('a refused word in a string: S4-who "THE CEO holds the vote" -> "THE CEO controls the vote"', 'record/strings.tsv', 'S4-who\t', 'THE CEO holds the vote', 'THE CEO controls the vote', 'card', 'S4-who'),
    ('a section changed: S5 sec. 2(gg) -> sec. 2(ff)', 'record/cells.tsv', 'S5\t', 'sec. 2(gg)', 'sec. 2(ff)', 'card', 'S5'),
    ('a quotation altered in the long text: L24 "sole right" -> "full right"', 'claims.tsv', 'L24\t', 'the sole right', 'the full right', 'claims', 'L24'),
    ('a number changed in the long text: L47 553,441,297 -> 553,441,298', 'claims.tsv', 'L47\t', '553,441,297', '553,441,298', 'claims', 'L47'),
    ('a quotation set too small to read: S3A-quote 39 px -> 34 px', 'elements.tsv', 'S3A-quote\t', '\t39', '\t34', 'card', 'S3A-quote'),
    ('a claim resting on a row that does not exist: C02 S4 -> S9', 'claims.tsv', 'C02\t', '\tS4 ', '\tS9 ', 'claims', 'C02'),
]
SOURCE_PLANTS = [
    ('a quotation altered against its source: S2 "approved by the Administrator" -> "approved by the Company"', 'record/cells.tsv', 'S2\t', 'approved by the Administrator', 'approved by the Company', 'requote', 'S2'),
    ('an absence that the source contradicts: L-noproxy term "irrevocable" -> "Matching Donation"', 'record/facts.tsv', 'L-noproxy\t', '| irrevocable\t', '| Matching Donation\t', 'requote', 'L-noproxy'),
    ('a name added to a set of names: Z-daffy + "Example Foundation"', 'record/facts.tsv', 'Z-daffy\t', '\tDaffy Charitable Fund\t', '\tDaffy Charitable Fund | Example Foundation\t', 'requote', 'Z-daffy'),
    ('a number changed against its source: N1 $2.1 billion -> $2.2 billion', 'record/cells.tsv', 'N1\t', '\t$2.1 billion\t', '\t$2.2 billion\t', 'requote', 'N1'),
]
KEEP = {'figure.png', 'elements.tsv', 'claims.tsv', 'record', 'sources.tsv', 'build', 'passages', 'REPRODUCE.md',
        'AUDIT.md', 'LIMITS.md', 'MANIFEST.sha256'}


def sub_line(path, match, old, new):
    lines = open(path, encoding='utf-8').read().split('\n')
    hits = [i for i, ln in enumerate(lines) if ln.startswith(match)]
    if len(hits) != 1 or (old is not None and old not in lines[hits[0]]):
        raise SystemExit(f'selftest: cannot plant in {path}: {match}')
    if old is None:  # the box of an element (column 5 of elements.tsv) is replaced whole
        cols = lines[hits[0]].split('\t')
        cols[4] = new
        lines[hits[0]] = '\t'.join(cols)
    else:
        lines[hits[0]] = lines[hits[0]].replace(old, new, 1)
    open(path, 'w', encoding='utf-8').write('\n'.join(lines))


def copy_entry(entry, root):
    shutil.copytree(entry, root, ignore=lambda d, names: [n for n in names if (os.path.abspath(d) == os.path.abspath(entry)
                    and n not in KEEP) or n == '__pycache__'])


def run(kind, root, sources):
    lines = []
    try:
        if kind == 'card':
            ok = check_card.check(root, out=lines.append)
        elif kind == 'claims':
            ok = check_claims.check(root, out=lines.append)
        else:
            ok = requote.check(sources, root, out=lines.append)
    except Exception as e:  # a crash is not a fault caught
        return None, [f'CRASH {type(e).__name__}: {e}']
    return ok, lines


def main(out, sources):
    entry = common.ENTRY
    os.makedirs(out)
    plants = PLANTS + (SOURCE_PLANTS if sources else [])
    caught = 0
    for n, (what, f, match, old, new, kind, tag) in enumerate(plants, 1):
        root = os.path.join(out, f'plant{n}')
        copy_entry(entry, root)
        sub_line(os.path.join(root, f), match, old, new)
        ok, lines = run(kind, root, sources)
        named = [ln for ln in lines if ln.startswith('PROBLEM') and tag in ln]
        if ok is False and named:
            caught += 1
            print(f'plant {n} caught: {what} ({named[0][8:]})')
        else:
            print(f'plant {n} NOT CAUGHT: {what}' + (f' ({lines[0]})' if ok is None else ''))
    root = os.path.join(out, 'clean')
    copy_entry(entry, root)
    clean = all(run(k, root, sources)[0] is True for k in (['card', 'claims'] + (['requote'] if sources else [])))
    print('clean copy: ' + ('every check passes' if clean else 'A CHECK FAILS'))
    ok = clean and caught == len(plants)
    print(f'selftest: PASS ({caught} of {len(plants)} planted faults caught)' if ok
          else f'selftest: FAIL ({caught} of {len(plants)} planted faults caught; clean copy {"passes" if clean else "fails"})')
    return ok


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--out', required=True)
    ap.add_argument('--sources')
    a = ap.parse_args()
    sys.exit(0 if main(a.out, a.sources) else 1)
