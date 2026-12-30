"""Check the tables, the page, the card and all pixels. --papers FOLDER looks up every quotation in its saved paper."""
import argparse
import csv
import datetime
import hashlib
import html
import re
import sys
from pathlib import Path
from PIL import Image, ImageChops

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import draw_card
ROOT = Path(__file__).resolve().parent.parent
DU, EN = 'the words in Dutch', 'translated from Dutch'
DAYS = ['2026-08-19', '2026-10-23', '2026-11-26', '2026-12-24', '2027-01-18']
LARGE = ['Soon it will be as if the curtain is pulled shut on my world again', 'When I put them on, my world changes', 'hundreds of women were secretly filmed', 'to a significant degree the result of its own choices',
         'a weighty legitimate interest', 'too great a risk of disputes over enforcement', 'for now not considered workable']


def need(ok, what):
    if not ok:
        raise ValueError(what)


def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def flat(t):
    return re.sub(r'[^a-z0-9]', '', html.unescape(t).lower())


def check(args):
    Y, J, Q, F, A, S = [draw_card.table(n) for n in ('yvon_boerman', 'what_the_judge_wrote', 'paragraph_4_47', 'five_dates', 'what_speaks_against', 'said_about_the_ruling')]
    page, limits, alt = [(ROOT/n).read_text(encoding='utf-8') for n in ('README.md', 'LIMITS.md', 'ALT.txt')]
    need((len(Y), len(J), len(Q), len(F), len(A), len(S)) == (10, 10, 2, 5, 12, 5), 'a row is missing')
    body = page.split('](CARD.png)', 1)[1]
    need(page.startswith("# Her glasses tell her what's there. The sales ban made no exception.\n") and len(alt) < 1300, 'headline or ALT')
    need([r['day'] for r in F] == DAYS, 'a day in the table')
    need(all(f'{datetime.date.fromisoformat(x):%B} {int(x[-2:])}, {x[:4]}' in body for x in DAYS), 'a day on the page')
    need('Dec. 24, 2026' in alt and 'Dec. 28, 2026' in alt, 'a day in ALT')
    need(all(r[k] in body for r in Y+J+Q for k in (DU, EN)), 'a passage is wrong on the page')
    need(all(r['its words'] in body for r in A+S) and all(r['in English'] in body for r in S), 'a passage against it is wrong on the page')
    words = ' '.join(r[EN] for r in Y+J+Q)
    need(all(x in words for x in LARGE), 'a large quotation is not in the tables')
    need(all(x in alt for x in LARGE), 'a quotation in ALT')
    need(all('owners keep their glasses' in x for x in (alt, (ROOT/'build/draw_card.py').read_text(encoding='utf-8'))) and "doesn't take Boerman's glasses" in body, 'that owners keep their glasses')
    with (ROOT/'sources.tsv').open(encoding='utf-8', newline='') as f:
        for r in csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE):
            if r['address'].startswith('tables/'):
                need(digest(ROOT/r['address']) == r['sha256'], r['file'])
            elif args.papers:
                need(digest(args.papers/r['file']) == r['sha256'], r['file'])
    if args.papers:
        rows = Y+J+Q+F+A+S
        text = {r['saved file']: flat((args.papers/r['saved file']).read_text(encoding='utf-8')) for r in rows}
        for r in rows:
            q = flat(r.get(DU) or r.get('its words') or r['the words'])
            need(q in text[r['saved file']] and q+'zz' not in text[r['saved file']], r['saved file']+': '+q[:60])
        raw = (args.papers/'vonnis_nl.txt').read_text(encoding='utf-8').split('\f')
        need('4.47.' in raw[17] and 'Dit vonnis is gewezen' in raw[24] and re.search(r'^\s+23\s*$', raw[24], re.M), 'page 16 of 23')
        print(len(rows), 'passages found in their papers; paragraph 4.47 stands on page 16 of 23.')
    for link in re.findall(r'\]\((?!https?:)([^)#]+)[^)]*\)', page+limits):
        need((ROOT/link).is_file(), 'local link '+link)
    for name, im in draw_card.pictures():
        with Image.open(ROOT/name) as saved:
            need(saved.size == im.size and ImageChops.difference(saved.convert('RGB'), im).getbbox() is None, 'Image differs: '+name)
    for line in (ROOT/'MANIFEST.sha256').read_text().splitlines():
        a, n = line.split('  ', 1)
        need(digest(ROOT/n) == a, n)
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
