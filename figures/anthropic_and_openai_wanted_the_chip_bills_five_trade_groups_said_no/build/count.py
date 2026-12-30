"""Check the tables, the page, the card and all pixels. --papers FOLDER looks up every quotation in its saved paper."""
import argparse
import collections
import csv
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


def need(ok, what):
    if not ok:
        raise ValueError(what)


def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def flat(t):
    t = html.unescape(t).replace('\u2019', "'").replace('\u2018', "'").replace('\u201c', '"').replace('\u201d', '"').replace('\ufb01', 'fi').replace('\u200b', '')
    return re.sub(r'[^a-z0-9]', '', t.lower())


def check(args):
    R, Y, Q, A = [draw_card.table(n) for n in ('what_24_companies_and_groups_said', 'why_and_why_not', 'clients_by_quarter', 'clients_that_name_all_three')]
    M = draw_card.table('iti_members_may_and_october')
    need(len(M) == 82 and sum(r['May 5, 2026'] == 'yes' for r in M) == 80 and [r['member on the list of ITI'] for r in M if r['October 2, 2026'] == 'no'] == ['Anthropic'], 'the members of ITI')
    need(len(R) == 72 and len({r['name'] for r in R}) == 24, '24 names, three bills')
    g = {r['name']: r['group on the card'] for r in R}
    need(collections.Counter(g.values()) == {'asked for all three': 10, 'asked for some': 3, 'said no': 8, 'in between': 3}, 'the four groups')
    for n, k in g.items():
        s = [r['side'] for r in R if r['name'] == n]
        need({'asked for all three': s == ['yes']*3, 'asked for some': 'yes' in s and 'no' not in s and s != ['yes']*3, 'said no': 'no' in s and 'yes' not in s, 'in between': 'in between' in s and not {'yes', 'no'} & set(s)}[k], 'group of '+n)
    need([int(r['clients that name all three']) for r in Q] == [6, 15, 20] and len(A) == 20, 'the lobby')
    page, limits = [(ROOT/n).read_text(encoding='utf-8') for n in ('README.md', 'LIMITS.md')]
    need(page.startswith('# Anthropic and OpenAI wanted the chip bills. Five trade groups said no.\n') and len((ROOT/'ALT.txt').read_text(encoding='utf-8')) < 1000, 'headline or ALT')
    need(all(r['words'] in page for r in Y), 'the reasons')
    with (ROOT/'sources.tsv').open(encoding='utf-8', newline='') as f:
        listed = list(csv.DictReader(f, delimiter='\t'))
    for r in listed:
        if r['address'].startswith('tables/'):
            need(digest(ROOT/r['address']) == r['sha256'], r['file'])
        elif args.papers:
            need(digest(args.papers/r['file']) == r['sha256'], r['file'])
    if args.papers:
        text, n = {}, 0
        for r in R+Y:
            if r['words']:
                f = r['saved file']
                if f not in text:
                    text[f] = flat((args.papers/(f+'.txt')).read_text(encoding='utf-8', errors='replace'))
                q = flat(r['words'])
                if f == 'huang_dec1':
                    q, text[f] = q.replace('caution', 'cauon'), text[f].replace('2cauon', 'cauon')
                need(q in text[f] and q+'zz' not in text[f], f+': '+r['words'][:60])
                n += 1
        with (args.papers/'reports.tsv').open(encoding='utf-8', newline='') as f:
            C = collections.defaultdict(lambda: collections.defaultdict(set))
            for r in csv.DictReader(f, delimiter='\t'):
                C[r['quarter']][r['client']] |= set(r['bills']) & set('OCM')
        need([sum(len(v) == 3 for v in C[k].values()) for k in '123'] == [6, 15, 20], 'the lobby, counted again')
        for day, name in (('May 5, 2026', 'iti_members_may5.html'), ('October 2, 2026', 'iti_members_oct2.html')):
            t = (args.papers/name).read_text(encoding='utf-8', errors='replace')
            t = {html.unescape(x) for x in re.findall(r'class="fc d-r df fw-l[^"]*" title="([^"]*)"', t[t.index('member-companies__logo-list'):])}
            need(t == {r['member on the list of ITI'] for r in M if r[day] == 'yes'}, 'members of ITI, '+day)
        need('331 - 0' in (args.papers/'BILLSTATUS-119s6088.xml').read_text(encoding='utf-8'), 'the vote')
        print(n, 'quotations found in their papers.')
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
