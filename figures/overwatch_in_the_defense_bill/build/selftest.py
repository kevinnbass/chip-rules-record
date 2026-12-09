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
    ('a wrong mark on the card: the element of R6-C filled -> hollow', 'elements.tsv', None, None, None, 'card', 'R6-C'),
    ('his quotation with one word changed (best -> top) in string T03', 'record/strings.tsv', 'T03\t', 'our best chips', 'our top chips', 'card', 'T03'),
    ('a number changed in claim M19 (15 -> 16 days)', 'claims.tsv', 'M19\t', 'Not fewer than 15 days', 'Not fewer than 16 days', 'claims', 'M19'),
    ('a number cell changed: R5-D 15 -> 30', 'record/cells.tsv', 'R5-D\t', '\t15\t', '\t30\t', 'card', 'R5-D'),
    ('a class string loses the fact of one text: T35 without F-class-R3-B', 'record/strings.tsv', 'T35\t', ' F-class-R3-B', '', 'card', 'T35'),
]
SOURCE_PLANTS = [
    ('a quotation altered in a cell: R7-D "50 percent" -> "60 percent"', 'record/cells.tsv', 'R7-D\t', 'not more than 50 percent', 'not more than 60 percent', 'requote', 'R7-D'),
    ('a hollow mark over words the text holds: R6-D terms "testing lab" -> "general license"', 'record/cells.tsv', 'R6-D\t', '\ttesting lab\t', '\tgeneral license\t', 'requote', 'R6-D'),
    ('the parent words cut from the class of row 3 in section 10321 (fact F-class-R3-D)', 'record/facts.tsv', 'F-class-R3-D\t', ', or the ultimate parent company of which is headquartered in,', '', 'requote', 'F-class-R3-D'),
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
