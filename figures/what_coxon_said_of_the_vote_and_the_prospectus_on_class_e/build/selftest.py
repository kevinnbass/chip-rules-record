"""Plant faults in copies of this folder and check that each is caught for its own reason.

    python3 -I -B build/selftest.py --out DIR --sources SOURCES

DIR must not exist yet. Each fault of PLANTS is written into its own copy and the check named runs on it; a fault is
caught only when the check fails and a PROBLEM line names the row planted in. A crash is not a fault caught. Then an
unchanged copy must pass every check. Last line "selftest: PASS (n of n planted faults caught)".
"""
import argparse
import os
import shutil
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import check_claims  # noqa: E402
import check_figure  # noqa: E402
import common  # noqa: E402
import requote  # noqa: E402

E, S, F, C = 'elements.tsv', 'record/strings.tsv', 'record/facts.tsv', 'claims.tsv'
# file, row, old words, new words, check
PLANTS = [
    (E, 'headline', 'one Class E share', 'two Class E shares', 'figure'), (E, 'left-head', 'COXON SAID', 'COXON PROVED', 'figure'),
    (E, 'left-sub', 'Dec. 4', 'Dec. 5', 'figure'), (E, 'left-who', 'four months', 'six weeks', 'figure'),
    (E, 'left-lead', 'at 19:18', 'at 19:28', 'figure'), (E, 'left-quote', 'to charity', 'to politics', 'figure'),
    (E, 'left-quote-highlight-1', 'the more vote you have', 'the more votes you have', 'figure'), (E, 'right-head', 'PROSPECTUS', 'CHARTER', 'figure'),
    (E, 'right-sub', 'Nov. 18', 'Nov. 19', 'figure'), (E, 'r1-lead', 'employees', 'founders', 'figure'),
    (E, 'r1-page', 'Page 259', 'Page 258', 'figure'), (E, 'r1-quote', 'has pledged to donate', 'has donated', 'figure'),
    (E, 'r1-quote-highlight-1', 'pledged to donate', 'pledged to give', 'figure'), (E, 'r1-other', 'six months', 'three months', 'figure'),
    (E, 'r2-lead', 'covers', 'excludes', 'figure'), (E, 'r2-page', 'Page 258', 'Page 259', 'figure'),
    (E, 'r2-quote', 'does not concur', 'does concur', 'figure'), (E, 'r2-quote-highlight-1', 'except on certain specified matters', 'on all matters', 'figure'),
    (E, 'foot', '\t34', '\t12', 'figure'), (E, 'r2-quote', '\t68', '\t40', 'figure'),
    (S, 'r1-quote', 'such employee', 'each employee', 'figure'), (S, 'r2-quote', 'will not have', 'will have', 'figure'), (S, 'r2-page', 'Page 258', 'Page 257', 'figure'),
    (C, 'C04', 'six months', 'three months', 'claims'), (C, 'C03', 'four months', 'five months', 'claims'),
    (C, 'C05', 'P-matters', 'P-nothing', 'claims'), (C, 'C12', 'no shares of', 'ten shares of', 'claims'), (C, 'C17', '15 days', '30 days', 'claims'),
    (F, 'J-vote', 'to charity', 'to politics', 'requote'), (F, 'J-vote', 'cue 0:19:18', 'cue 0:19:07', 'requote'),
    (F, 'P-pledged', '\t259\t', '\t258\t', 'requote'), (F, 'P-matters', 'line 23312', 'line 23313', 'requote'),
    (F, 'I-four', 'four months', 'six weeks', 'requote'), (F, 'P-timing', 'will be determined after', 'was determined before', 'requote'),
]


def plant(path, row, old, new):
    lines = open(path, encoding='utf-8').read().split('\n')
    hits = [i for i, ln in enumerate(lines) if ln.startswith(row + '\t')]
    if len(hits) != 1 or old not in lines[hits[0]]:
        raise SystemExit(f'selftest: cannot plant in {row}: {old}')
    lines[hits[0]] = lines[hits[0]].replace(old, new, 1)
    open(path, 'w', encoding='utf-8').write('\n'.join(lines))


def run(kind, root, sources):
    lines = []
    try:
        ok = (check_figure.check(root, out=lines.append) if kind == 'figure' else check_claims.check(root, out=lines.append)
              if kind == 'claims' else requote.check(sources, root, out=lines.append))
    except Exception as e:
        return None, [f'CRASH {type(e).__name__}: {e}']
    return ok, lines


def main(out, sources):
    os.makedirs(out)
    copy = lambda d: shutil.copytree(common.ENTRY, d, ignore=shutil.ignore_patterns('__pycache__', 'rebuilt*', 'downloads', 'selftest_out'))  # noqa: E731
    caught = 0
    for n, (f, row, old, new, kind) in enumerate(PLANTS, 1):
        root = os.path.join(out, f'plant{n}')
        copy(root)
        for p in (root, os.path.join(root, 'record'), os.path.join(root, f)):  # the copy of a read-only folder is read-only
            os.chmod(p, os.stat(p).st_mode | 0o200)
        plant(os.path.join(root, f), row, old, new)
        ok, lines = run(kind, root, sources)
        named = [ln for ln in lines if ln.startswith('PROBLEM ' + row + ':')]
        good = ok is False and bool(named)
        caught += good
        print(f'plant {n} {"caught" if good else "NOT CAUGHT"}: {f} {row}: {old.strip()} -> {new.strip()}')
    copy(os.path.join(out, 'clean'))
    clean = all(run(k, os.path.join(out, 'clean'), sources)[0] is True for k in ('figure', 'claims', 'requote'))
    print('clean copy: ' + ('every check passes' if clean else 'A CHECK FAILS'))
    ok = clean and caught == len(PLANTS)
    print(f'selftest: {"PASS" if ok else "FAIL"} ({caught} of {len(PLANTS)} planted faults caught)')
    return ok


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--out', required=True)
    ap.add_argument('--sources', required=True)
    a = ap.parse_args()
    sys.exit(0 if main(a.out, a.sources) else 1)
