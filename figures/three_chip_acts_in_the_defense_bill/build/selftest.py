"""Plant faults in copies of this folder and check that each is caught for its own reason.

    python3 -I -B build/selftest.py --out DIR [--sources DIR]

DIR must not exist yet. For each planted fault of the list below, this folder is copied to DIR/plant<n>, the fault
is written into the copy, and the check named runs on the copy; a fault counts as caught only when a PROBLEM line
of that check names what was planted. Then an unchanged copy must pass every check. With --sources the three faults
that need the texts (an altered quotation, a name said absent that the text holds, a changed count) run too.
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


def sub_line(path, match, old, new):
    lines = open(path, encoding='utf-8').read().split('\n')
    hits = [i for i, ln in enumerate(lines) if ln.startswith(match)]
    if len(hits) != 1 or old not in lines[hits[0]]:
        raise SystemExit(f'selftest: cannot plant in {path}: {match}')
    lines[hits[0]] = lines[hits[0]].replace(old, new, 1)
    open(path, 'w', encoding='utf-8').write('\n'.join(lines))


PLANTS = [
    ('a wrong mark in the record: R2-C filled -> hollow', 'record/cells.tsv', 'R2-C\t', '\tfilled\t', '\thollow\t', 'card', 'R2-C'),
    ('a wrong mark on the card: the element of R1-B filled -> hollow', 'elements.tsv', None, None, None, 'card', 'R1-B'),
    ('a quotation with one word changed (urge -> order) in the sub-line', 'record/strings.tsv', 'subline\t', 'I urge Congress', 'I order Congress', 'card', 'subline'),
    ('a section number changed: R5-A 10321 -> 10322', 'record/cells.tsv', 'R5-A\t', '\tSec. 10321\t', '\tSec. 10322\t', 'card', 'R5-A'),
    ('a quotation with one word changed (package -> parcel) in cell R6-B', 'record/cells.tsv', 'R6-B\t', '"included in the export control package', '"included in the export control parcel', 'card', 'R6-B'),
    ('a bill number changed: R3-B S. 1705 -> S. 1706', 'record/cells.tsv', 'R3-B\t', '\tS. 1705\t', '\tS. 1706\t', 'card', 'R3-B'),
    ('two numbers under one run of quarters: R4-A without its quarters by number', 'record/cells.tsv', 'R4-A\t', '\tH.R. 6875: Q1 to Q3; S. 4456: Q2 and Q3\t', '\tH.R. 6875, S. 4456\t', 'card', 'R4-A'),
    ('a quarter too many: R3-C S. 4281 Q3 -> Q2 and Q3', 'record/cells.tsv', 'R3-C\t', 'S. 4281: Q3\t', 'S. 4281: Q2 and Q3\t', 'card', 'R3-C'),
    ('dots put inside the quotation of cell R6-C', 'record/cells.tsv', 'R6-C\t', '"is in the draft National Defense', '"is in ... National Defense', 'card', 'R6-C'),
    ('a quotation with one word changed in the long post (bipartisan -> partisan)', 'claims.tsv', 'L09\t', 'the bipartisan MATCH', 'the partisan MATCH', 'claims', 'L09'),
]
SOURCE_PLANTS = [
    ('a count changed: J-6875 5 -> 6', 'record/facts.tsv', 'J-6875\t', '\t5\t', '\t6\t', 'requote', 'J-6875'),
    ('a quotation altered in a cell: R1-B "urge" -> "beg"', 'record/cells.tsv', 'R1-B\t', 'I urge Congress', 'I beg Congress', 'requote', 'R1-B'),
    ('a name said absent that the text holds: H-noname-A terms -> "Chip Security Act"', 'record/facts.tsv', 'H-noname-A\t', '\toverwatch\t', '\tChip Security Act\t', 'requote', 'H-noname-A'),
]


KEEP = {'figure.png', 'elements.tsv', 'claims.tsv', 'record', 'sources.tsv', 'build', 'REPRODUCE.md', 'AUDIT.md',
        'LIMITS.md', 'MANIFEST.sha256'}


def copy_entry(entry, root):
    shutil.copytree(entry, root, ignore=lambda d, names: [n for n in names if (os.path.abspath(d) == os.path.abspath(entry)
                    and n not in KEEP) or n == '__pycache__'])


def run(kind, root, sources):
    lines = []
    if kind == 'card':
        ok = check_card.check(root, out=lines.append)
    elif kind == 'claims':
        ok = check_claims.check(root, out=lines.append)
    else:
        import requote
        ok = requote.check(sources, root, out=lines.append)
    return ok, lines


def main(out, sources):
    entry = common.ENTRY
    os.makedirs(out)
    plants = PLANTS + (SOURCE_PLANTS if sources else [])
    caught = 0
    for n, (what, f, match, old, new, kind, tag) in enumerate(plants, 1):
        root = os.path.join(out, f'plant{n}')
        copy_entry(entry, root)
        path = os.path.join(root, f)
        if f == 'elements.tsv':
            rows = open(path, encoding='utf-8').read().split('\n')
            k = [i for i, ln in enumerate(rows) if ln.split('\t')[3:4] == [tag]]
            rows[k[0]] = rows[k[0]].replace('\tfilled\t', '\thollow\t')
            open(path, 'w', encoding='utf-8').write('\n'.join(rows))
        else:
            sub_line(path, match, old, new)
        ok, lines = run(kind, root, sources)
        named = [ln for ln in lines if ln.startswith('PROBLEM') and tag in ln]
        if not ok and named:
            caught += 1
            print(f'plant {n} caught: {what} ({named[0][8:]})')
        else:
            print(f'plant {n} NOT CAUGHT: {what}')
    root = os.path.join(out, 'clean')
    copy_entry(entry, root)
    clean = all(run(k, root, sources)[0] for k in (['card', 'claims'] + (['requote'] if sources else [])))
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
