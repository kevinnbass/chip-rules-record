"""Plant one fault at a time in a copy of this folder and show that the checks refuse each.

    python3 -I -B build/selftest.py --tmp DIR

DIR is an empty folder for the copies. Each plant changes the copy's record and its drawn elements together (so the
check that a drawn string equals its record cannot be the only one that catches it), or the drawn elements alone, or
claims.tsv; check_figure.py or check_claims.py must then fail. The unplanted copy must pass.
Last line "selftest: PASS (n of n planted faults caught)" or "selftest: FAIL".
"""
import argparse
import io
import os
import shutil
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import check_claims  # noqa: E402
import check_figure  # noqa: E402
import common  # noqa: E402


def edit(path, col_id, idv, col, fn):
    lines = open(path, encoding='utf-8').read().split('\n')
    head = lines[0].split('\t')
    i, j = head.index(col_id), head.index(col)
    hit = 0
    for k in range(1, len(lines)):
        f = lines[k].split('\t')
        if len(f) == len(head) and f[i] == idv:
            f[j] = fn(f[j])
            lines[k] = '\t'.join(f)
            hit += 1
    assert hit == 1, (path, idv, col)
    open(path, 'w', encoding='utf-8').write('\n'.join(lines))


def both(sid, fn):
    """Change a string in the record and as drawn."""
    def go(d):
        edit(os.path.join(d, 'record/strings.tsv'), 'string_id', sid, 'text', fn)
        edit(os.path.join(d, 'elements.tsv'), 'element_id', sid, 'text', fn)
    return go


def drawn(eid, col, fn):
    return lambda d: edit(os.path.join(d, 'elements.tsv'), 'element_id', eid, col, fn)


def swap_rows(d):
    p = os.path.join(d, 'elements.tsv')
    lines = open(p, encoding='utf-8').read().split('\n')
    head = lines[0].split('\t')
    bi, ii = head.index('box'), head.index('element_id')
    a = next(k for k, ln in enumerate(lines) if ln.split('\t')[0] == 'h02-name')
    b = next(k for k, ln in enumerate(lines) if ln.split('\t')[0] == 'h03-name')
    fa, fb = lines[a].split('\t'), lines[b].split('\t')
    fa[bi], fb[bi] = fb[bi], fa[bi]
    assert fa[ii] == 'h02-name'
    lines[a], lines[b] = '\t'.join(fa), '\t'.join(fb)
    open(p, 'w', encoding='utf-8').write('\n'.join(lines))


def add_line(d):
    with open(os.path.join(d, 'elements.tsv'), 'a', encoding='utf-8') as fh:
        fh.write('extra\tsub-head\tThe biggest holders of Anthropic.\tP-heading\t100,100,200,150\tThe biggest holders of Anthropic.\t64\n')


def drop_line(d):
    p = os.path.join(d, 'elements.tsv')
    lines = [ln for ln in open(p, encoding='utf-8').read().split('\n') if not ln.startswith('lt-quote\t')]
    open(p, 'w', encoding='utf-8').write('\n'.join(lines))


def bar_on_star(d):
    with open(os.path.join(d, 'elements.tsv'), 'a', encoding='utf-8') as fh:
        fh.write('h09-bar\tbar\tless than 1%\tR-05 N-star\t1770,2000,1790,2060\t\t\n')


def claim(fn):
    return lambda d: edit(os.path.join(d, 'claims.tsv'), 'claim_id', 'C02', 'statement', fn)


PLANTS = [
    ('a share count with one digit changed', both('h02-shares', lambda t: t.replace('240,794,662', '240,794,663'))),
    ('a votes cell changed, its bar unchanged', both('h02-votes', lambda t: '1.7%')),
    ('a bar 10 px too long', drawn('h01-bar', 'box', lambda b: ','.join(str(int(v) + (10 if i == 2 else 0)) for i, v in enumerate(b.split(','))))),
    ('two holder rows in the wrong order', swap_rows),
    ('a string drawn that is in no record', add_line),
    ('a string of the record not drawn', drop_line),
    ('a page number that is not its fact\'s', both('fl-page', lambda t: 'Page 298')),
    ('a refused word: economic', both('sub', lambda t: t + ' No economic rights.')),
    ('a refused word: voted by', both('cof-head', lambda t: t.replace('The seven co-founders,', 'The share is voted by the seven co-founders,'))),
    ('a refused word: the 80% pledge', both('headline', lambda t: t + ' After the 80% pledge.')),
    ('a word of intent', both('sub', lambda t: t + ' Anthropic intends this.')),
    ('a pronoun for a person', both('h08-name', lambda t: t + ' and his trusts')),
    ('a percentage the filing does not print', both('headline', lambda t: t.replace('1.6%', '11.2%'))),
    ('a quotation with one word changed', both('fl-quote', lambda t: t.replace('fixed 50.1%', 'firm 50.1%'))),
    ('an offered cell changed', both('h02-offered', lambda t: '3,378,379')),
    ('a bar beside an asterisk cell', bar_on_star),
    ('a row set at 50 px', drawn('h05-name', 'size_px', lambda t: '50')),
    ('a date broken across lines', drawn('foot', 'lines', lambda t: t.replace('September 30, 2026', 'September 30, / 2026', 1))),
    ('a name that rests on another row', lambda d: (edit(os.path.join(d, 'record/strings.tsv'), 'string_id', 'h03-name', 'rests_on', lambda t: 'R-13'),
                                                    edit(os.path.join(d, 'elements.tsv'), 'element_id', 'h03-name', 'rests_on', lambda t: 'R-13'))),
    ('a cell of the table record that is not the page\'s', lambda d: edit(os.path.join(d, 'record/ownership_rows.tsv'), 'row_no', '13', 'after_votes_pct', lambda t: '1.7%')),
    ('a claim with a number in none of its facts', claim(lambda t: t.replace('50.1%', '51%'))),
    ('a claim with a pronoun', claim(lambda t: t + ' He votes it.')),
    ('a claim with a refused word', claim(lambda t: t + ' It was designed to keep control.')),
]


def run(d):
    buf = io.StringIO()
    ok = check_figure.check(d, out=lambda s: buf.write(s + '\n')) and check_claims.check(d, out=lambda s: buf.write(s + '\n'))
    return ok


def writable_copy(src, dst):
    """Copy a folder of the entry into the scratch folder as writable files and folders (the entry may be read-only)."""
    shutil.copytree(src, dst, copy_function=shutil.copyfile)
    for root, dirs, files in os.walk(dst):
        for x in dirs + files:
            os.chmod(os.path.join(root, x), 0o755 if x in dirs else 0o644)
    os.chmod(dst, 0o755)


def main(tmp):
    entry = common.ENTRY
    keep = ['record', 'figure.png', 'elements.tsv', 'claims.tsv']
    caught, n = 0, 0
    base = os.path.join(tmp, 'base')
    os.makedirs(base)
    for k in keep:
        (writable_copy if os.path.isdir(os.path.join(entry, k)) else shutil.copyfile)(os.path.join(entry, k), os.path.join(base, k))
    if not run(base):
        print('PROBLEM the unplanted copy does not pass')
        print('selftest: FAIL')
        return False
    for i, (what, plant) in enumerate(PLANTS, 1):
        d = os.path.join(tmp, f'plant{i:02d}')
        writable_copy(base, d)
        plant(d)
        n += 1
        if run(d):
            print(f'NOT CAUGHT: {what}')
        else:
            caught += 1
            print(f'caught: {what}')
    ok = caught == n
    print(f'selftest: PASS ({caught} of {n} planted faults caught)' if ok else f'selftest: FAIL ({caught} of {n})')
    return ok


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--tmp', required=True)
    sys.exit(0 if main(ap.parse_args().tmp) else 1)
