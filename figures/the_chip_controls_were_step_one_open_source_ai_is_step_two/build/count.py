"""Check the comments, the quotations, the page and all image pixels."""
import argparse
import csv
import hashlib
import re
import sys
from collections import Counter
from pathlib import Path
from PIL import Image, ImageChops

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
ROOT = Path(__file__).resolve().parent.parent
T = ROOT/'tables'


def need(ok, what):
    if not ok:
        raise ValueError(what)


def rows(p):
    with p.open(encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f, delimiter='\t'))


def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def plain(s):
    return ' '.join(re.sub('<[^>]*>', ' ', s).replace('’', "'").replace('&#x27;', "'").replace('&rsquo;', "'").split())


def check(args):
    words, comments = rows(T/'the_words.tsv'), rows(T/'the_334_comments.tsv')
    kind = lambda r: r['from'].split(':')[0]
    c = Counter((kind(r), r['answer']) for r in comments)
    need(len(comments) == 331 and len({r['number'] for r in comments}) == 331, 'comments '+str(len(comments)))
    order = ('leave them open', 'a binding limit', 'wait, or be ready for limits', 'no clear side')
    need([[c[k, a] for a in order] for k in ('person', 'group', 'company')] == [[169, 19, 6, 49], [13, 11, 2, 17], [19, 4, 7, 12]], 'answers '+str(c))
    page, limits, alt = [(ROOT/n).read_text(encoding='utf-8') for n in ('README.md', 'LIMITS.md', 'ALT.txt')]
    need(page.startswith('# The chip controls were step one. Open-source AI is step two.\n') and limits.startswith('# What this page does not show\n') and len(alt) < 1000, 'page, limits or alt')
    said = plain(page)
    for r in words:
        if r['day'] < '2026-09' or r['day'] == '2026-10-16':
            need(plain(r['words']).rstrip('.').removeprefix('However, ').removeprefix('No, ') in said or r['words'].startswith('if you'), 'not on the page: '+r['words'][:50])
    if args.papers:
        for r in words:
            need(plain(r['words']) in plain((args.papers/r['file']).read_text(encoding='utf-8', errors='replace')), 'not in its paper: '+r['words'][:50])
        for r in rows(ROOT/'sources.tsv'):
            if not r['address'].startswith('tables/'):
                need(digest(args.papers/r['file']) == r['sha256'], r['file'])
        print('Every quotation stands in its paper.')
    for r in rows(ROOT/'sources.tsv'):
        if r['address'].startswith('tables/'):
            need(digest(T/r['file']) == r['sha256'], r['file'])
    for link in re.findall(r'\]\((?!https:)([^)#]+)[^)]*\)', page+limits):
        need((ROOT/link).is_file(), 'local link '+link)
    import draw_card
    for name, im in draw_card.pictures():
        with Image.open(ROOT/name) as saved:
            need(saved.size == im.size and ImageChops.difference(saved.convert('RGB'), im).getbbox() is None, 'Image differs: '+name)
    for line in (ROOT/'MANIFEST.sha256').read_text().splitlines():
        h, n = line.split('  ', 1)
        need(digest(ROOT/n) == h, n)
    print('331 different comments, 243 from people: 169 for open models, 19 for a binding limit.')
    print('Card, previews and manifest match.')
    print('count: PASS')


if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('--check', action='store_true')
    p.add_argument('--papers', type=Path)
    try:
        check(p.parse_args())
    except (ValueError, KeyError) as exc:
        sys.exit('count: FAIL — '+str(exc))
