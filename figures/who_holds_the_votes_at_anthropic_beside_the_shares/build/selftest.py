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

E, S, F, C, B = 'elements.tsv', 'record/strings.tsv', 'record/facts.tsv', 'claims.tsv', 'record/blocks.tsv'
# file, row, old words, new words, check
PLANTS = [
    (E, 'headline', '50.1%', '51.1%', 'figure'), (E, 'sub', 'stockholders generally', 'stockholders', 'figure'),
    (E, 'sub', 'Nov. 18', 'Nov. 19', 'figure'), (E, 'head-shares-sub', '13,219,642,276', '13,219,642,267', 'figure'),
    (E, 'whose', 'one vote', 'two votes', 'figure'), (E, 'whose', 'Pages 113, 300', 'Pages 113, 301', 'figure'),
    (E, 'sF-name', '1 share', '2 shares', 'figure'), (E, 'sF-gloss', 'Pages 21, 301', 'Pages 21, 300', 'figure'),
    (E, 'sA-num', '7,583,103,996', '7,583,103,969', 'figure'), (E, 'sN-num', '5,636,538,278', '5,636,538,287', 'figure'),
    (E, 'sN-gloss', '42.6%', '44.5%', 'figure'), (E, 'vF-num', '50.1%', '60.1%', 'figure'), (E, 'vA-num', '49.9%', '39.9%', 'figure'),
    (E, 'vCo', '61.1%', '62.1%', 'figure'), (E, 'vCo', 'Page 114', 'Page 113', 'figure'), (E, 'vN-gloss', 'Page 17', 'Page 18', 'figure'),
    (E, 'T-text', 'a majority of our board', 'the profits of our board', 'figure'), (E, 'T-text', 'Pages 17, 265, 299', 'Pages 17, 266, 299', 'figure'),
    (E, 'E-head', '0 shares', '10 shares', 'figure'),
    (E, 'vCo', ', by beneficial ownership as of Sept. 30, 2026', '', 'figure'), (E, 'vCo', 'Sept. 30', 'Sept. 29', 'figure'),
    (E, 'vF-gloss', 'Covers the election of', 'Elects', 'figure'), (E, 'D-text', '298 to 300', '298 to 302', 'figure'),
    (E, 'E-text', 'to be set after', 'after', 'figure'),
    (E, 'D-text', '"has the right to vote"', '"votes"', 'figure'), (E, 'D-text', "Anthropic's chief executive", 'He', 'figure'),
    (E, 'D-sub', '4,621,120', '4,621,210', 'figure'), (E, 'foot', '\t32\t', '\t12\t', 'figure'), (E, 'D-text', '\t46\t', '\t40\t', 'figure'),
    (E, 'b-sA', '770,890,1150,1544', '770,890,1150,1600', 'figure'), (E, 'b-vF', '1760,890,2120,1461', '1760,890,2120,1500', 'figure'),
    (E, 'b-vCo', '2130,890,2148,1587', '2130,890,2148,1461', 'figure'), (E, 'b-vF', '\t50.1', '\t55.1', 'figure'),
    (E, 'headline-highlight-1', '50.1%', '50.1', 'figure'),
    (S, 'vF-num', '50.1%', '55.1%', 'figure'), (S, 'E-text', 'six months', 'three months', 'figure'),
    (B, 'b-vA', '49.9', '44.9', 'figure'),
    (C, 'C02', 'fixed 50.1%', 'fixed 51.1%', 'claims'), (C, 'C08', '61.1%', '63.1%', 'claims'), (C, 'C12', 'has the right to vote', 'votes', 'claims'),
    (C, 'C33', 'will not be able', 'will be able', 'claims'), (C, 'C36', 'remaining three', 'remaining four', 'claims'),
    (C, 'C14', '4,621,120', '4,621,210', 'claims'), (C, 'C01', 'P-count-N', 'P-count-Z', 'claims'),
    (F, 'P-count-A', '7,583,103,996', '7,583,103,969', 'requote'), (F, 'P-fifty-whole', '\t299\t', '\t298\t', 'requote'),
    (F, 'P-determine', '\t113\t', '\t312\t', 'requote'), (F, 'P-flat', 'regardless of how', 'depending on how', 'requote'),
    (F, 'P-proxy', 'line 27165', 'line 27166', 'requote'), (F, 'P-row', '4,621,120', '4,621,210', 'requote'),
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
