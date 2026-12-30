"""Check the tables, the page, the card and all pixels. --papers FOLDER looks up every quotation and counts the lobbying reports again."""
import argparse
import csv
import hashlib
import html
import json
import re
import subprocess
import sys
from pathlib import Path
from PIL import Image, ImageChops

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import draw_card
ROOT = Path(__file__).resolve().parent.parent
BILLS = (('Remote Access Security Act', 'Remote Access Security'), ('Chip Security Act', 'Chip Security'), ('AI OVERWATCH Act', '(?i)AI Overwatch'), ('MATCH Act', 'MATCH'))


def need(ok, what):
    if not ok:
        raise ValueError(what)


def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def flat(t):
    return ' '.join(html.unescape(t).replace('\u2019', "'").replace('\u201c', '"').replace('\u201d', '"').split())


def text(p, page=''):
    if p.suffix == '.pdf':
        return flat(subprocess.run(['pdftotext', *(['-f', page, '-l', page] if page.isdigit() else []), str(p), '-'], capture_output=True, text=True, check=True).stdout)
    t = p.read_text(encoding='utf-8', errors='replace')
    return flat(re.sub('<[^>]*>', ' ', re.sub(r'(?is)<(script|style)[^>]*>.*?</\1>', ' ', t)))


def check(args):
    W, G, R = [draw_card.table(n) for n in ('the_words', 'where_they_agree', 'heritage_action_lobbying')]
    Q = {r['id']: r for r in W}
    need(len(Q) == len(W) == 29, 'the quotations')
    need([(r['Heritage'], r['Anthropic']) for r in G] == [('yes', 'yes'), ('yes', 'yes'), ('no', 'yes'), ('no', 'yes')], 'the four questions')
    need(all(i in Q for r in G for i in (r['words']+' '+r['words of Dario Amodei']).split()), 'a question without its words')
    need({Q[i]['day'] for i in ('T1', 'T2', 'T3', 'T4', 'T5', 'H1', 'H2', 'H3')} == {'2026-09-24'}, 'one day')
    named = [(r['year'], r['quarter'], r['chip bills it names'].count(';')+1) for r in R if r['chip bills it names']]
    money = [int(r['dollars, the whole report']) for r in R]
    need(len(R) == 15 and named == [('2024', '3', 1), ('2024', '4', 1), ('2026', '2', 3), ('2026', '3', 3)] and (min(money), max(money)) == (20000, 260000), 'the lobbying reports')
    page, limits = [(ROOT/n).read_text(encoding='utf-8') for n in ('README.md', 'LIMITS.md')]
    need(page.startswith('# Heritage’s economists mock Anthropic’s plan. Its lobbyists push part of it.\n') and len((ROOT/'ALT.txt').read_text(encoding='utf-8')) < 1000, 'headline or ALT')
    tight = lambda s: re.sub(r'\s+([,.)])', r'\1', flat(s))
    for r in W:
        need(tight(r['words']) in tight(page), 'not on the page: '+r['id'])
    for w in ('The column is signed by its two authors, not by the Foundation', 'You can want the chips kept from China and no slowdown', 'can be seen by the giver’s name', 'Heritage Action asked first', 'That isn’t the first step of the whole plan'):
        need(w in page, w)
    with (ROOT/'sources.tsv').open(encoding='utf-8', newline='') as f:
        listed = list(csv.DictReader(f, delimiter='\t'))
    for r in listed:
        if r['address'].startswith('tables/'):
            need(digest(ROOT/r['address']) == r['sha256'], r['file'])
        elif args.papers:
            need(digest(args.papers/r['file']) == r['sha256'], r['file'])
    if args.papers:
        cache = {}
        for r in W:
            k = (r['paper'], r['page'])
            cache.setdefault(k, text(args.papers/r['paper'], r['page']))
            need(tight(r['words']) in tight(cache[k]), r['id']+': '+r['words'][:60])
        again = []
        for y in ('2023', '2024', '2025', '2026_p1'):
            for r in json.loads((args.papers/f'lda_heritage_action_{y}.json').read_text())['results']:
                s = ' '.join(a.get('description') or '' for a in r['lobbying_activities'])
                again.append((r['filing_document_url'], str(int(float(r['expenses']))), '; '.join(n for n, p in BILLS if re.search(p, s))))
        need(sorted(again) == sorted((r['report'], r['dollars, the whole report'], r['chip bills it names']) for r in R), 'the reports counted again')
        for f, w in (('townhall_20260924.html', 'Peter St. Onge, Ph.D., is senior economist at the Heritage Foundation'),
                     ('BILLSTATUS-119s6088.xml', '331 - 0'), ('BILLSTATUS-119s6088.xml', 'Presented to President'), ('amodei_pace2_20261130.html', 'while also holding the line on export controls'), ('amodei_pace1_202609.html', 'The main steps we can take to defend this gap are:'),
                     ('heritage_action_ndaa_20260924.html', 'Require effective verification mechanisms to prevent advanced American AI chips from being diverted to China.')):
            need(flat(w) in text(args.papers/f), f+': '+w)
        print('Papers match.')
    for link in re.findall(r'\]\((?!https:)([^)#]+)[^)]*\)', page+limits):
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
