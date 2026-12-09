"""Plant faults in copies of this folder and check that each is caught for its own reason.

    python3 -I -B build/selftest.py --out DIR [--sources DIR]

DIR must not exist yet. For each planted fault of the list below, this folder is copied to DIR/plant<n>, the fault
is written into the copy, and the check named runs on the copy; a fault counts as caught only when a PROBLEM line
of that check names what was planted. Then an unchanged copy must pass every check. With --sources the two faults
that need the texts (an altered quotation, a hollow mark over words the text holds) run too.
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
    ('a wrong mark in the record: R1-D hollow -> filled', 'record/cells.tsv', 'R1-D\t', '\thollow\t', '\tfilled\t', 'card', 'R1-D'),
    ('a wrong mark on the card: the element of R2-C filled -> hollow', 'elements.tsv', None, None, None, 'card', 'R2-C'),
    ('his quotation with one word changed (require -> allow) in string T03', 'record/strings.tsv', 'T03\t', 'require geolocation', 'allow geolocation', 'card', 'T03'),
    ('a number changed in a claim (180 -> 190 days)', 'claims.tsv', 'A02\t', '180 days', '190 days', 'claims', 'A02'),
    ('a value changed: R4-D 1 year -> 180 days', 'record/cells.tsv', 'R4-D\t', '\t1 year\t', '\t180 days\t', 'card', 'R4-D'),
    ('a value changed: R5-D may -> shall', 'record/cells.tsv', 'R5-D\t', '\tmay\t', '\tshall\t', 'card', 'R5-D'),
]
SOURCE_PLANTS = [
    ('a quotation altered in a cell: R6-D "any requirements" -> "all requirements"', 'record/cells.tsv', 'R6-D\t', 'any requirements', 'all requirements', 'requote', 'R6-D'),
    ('a hollow mark over words the text holds: R1-D terms "implement location verification" -> "reliable verification"', 'record/cells.tsv', 'R1-D\t', '\timplement location verification\t', '\treliable verification\t', 'requote', 'R1-D'),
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
