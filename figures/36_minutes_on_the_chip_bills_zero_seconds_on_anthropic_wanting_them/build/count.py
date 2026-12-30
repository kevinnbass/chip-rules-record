"""Check tables, page, card and pixels. --papers FOLDER finds every passage and sentence again and measures the time again."""
import argparse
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
TITLE = '36 minutes on the chip bills. Zero seconds on Anthropic wanting them.'
SEC, ASK = 'seconds on the bill', 'seconds on Anthropic or OpenAI wanting it'
NAMES = re.compile(r'\banthropic|\bamodei|\bclaude\b|\bopen ?-?ai\b|\baltman', re.I)
CHIP = re.compile(r'\bchips?\b|semiconductor|export control', re.I)
# minutes with an AI company and a chip word outside the passages, each read by eye: none is about who wanted the bills
READ = {('FOXNEWSW_20261221_230000', 7), ('FOXNEWSW_20261222_230000', 5), ('KPIX_20261222_023000', 11)}


def need(ok, what):
    if not ok:
        raise ValueError(what)


def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def flat(t):
    return re.sub(r'[^a-z0-9$%]', '', html.unescape(t).lower())


def check(args):
    S, L, P, Q = [draw_card.table(n) for n in ('the_six_shows', 'the_39_shows', 'the_passages_on_the_bill', 'the_sentences')]
    page, alt = [(ROOT/n).read_text(encoding='utf-8') for n in ('README.md', 'ALT.txt')]
    need((len(S), len(L), len(P), len(Q)) == (6, 39, 39, 11), f'rows {len(S), len(L), len(P), len(Q)}')
    need(page.startswith('# '+TITLE+'\n') and alt.startswith('Title: '+TITLE), 'headline or ALT')
    total = sum(int(r['seconds']) for r in P)
    need(total == sum(int(r[SEC]) for r in L) == sum(int(r[SEC]) for r in S) and round(total/60) == 36 and f'{total:,} seconds' in page, 'the sum')
    need(all(r[ASK] == '0' for r in S+L), 'a zero')
    for r in S:
        m = f'{int(r[SEC])/60:.1f}'
        need(f"| {r['show']} | {r['nights with a show']} | {m} | 0 |" in page and m+' minutes' in alt, r['show'])
    need('At least eight other groups' in page and 'At least eight other groups' in alt and '39 broadcasts' in page and '39 broadcasts' in alt, 'eight or 39')
    said = [flat(r['the words']) for r in Q]
    for name, words in (('the page', page), ('the description', alt)):
        for quoted in re.findall(r'"([^"]+)"', words):
            need(any(flat(quoted) in w for w in said), name+' quotes what is in no table: '+quoted[:60])
    with (ROOT/'sources.tsv').open(encoding='utf-8', newline='') as f:
        for r in csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE):
            if r['address'].startswith('tables/'):
                need(digest(ROOT/r['address']) == r['sha256'], r['file'])
            elif args.papers:
                need(digest(args.papers/r['file']) == r['sha256'], r['file'])
    if args.papers:
        cap = {}
        for r in L:
            i = r['recording'].rsplit('/', 1)[1]
            cap[i] = [x.split('\t', 1)[1] for x in (args.papers/'captions'/(i+'.tsv')).read_text(encoding='utf-8').splitlines()]
            words = ' '.join(cap[i])
            need(len(words.split()) == int(r['words in the captions']) and len(re.findall(r'\banthropic', words, re.I)) == int(r['times Anthropic is named']), 'counted again: '+i)
        inside = {}
        for r in P:
            i, a, b = re.search(r'details/([^/]+)/start/(\d+)/end/(\d+)', r['hear it']).groups()
            a, b, M, sec = int(a)//60, int(b)//60-1, cap[i], 0
            x = M[a].index(r['first words'])
            y = M[b].index(r['last words'], x if a == b else 0)+len(r['last words'])
            for k in range(a, b+1):
                t = M[k][x if k == a else 0:y if k == b else None]
                sec += 60*len(t.split())/len(M[k].split())
                inside[(i, k)] = inside.get((i, k), '')+' '+t
            need(round(sec) == int(r['seconds']), f"the time of {r['night']} {r['show']}: {sec:.1f}")
        hits = {(i, k) for (i, k), t in inside.items() if NAMES.search(t)}
        need(hits and all(i.startswith('KGO_20261224_233000') and k in (8, 9, 10) for i, k in hits), f'an AI company in a passage on the bills: {hits}')
        near = {('_'.join(i.split('_')[:3]), k) for i, M in cap.items() for k, t in enumerate(M) if NAMES.search(t) and CHIP.search(t)}
        near -= {('_'.join(i.split('_')[:3]), k) for i, k in hits}
        print('minutes with an AI company and a chip word outside the passages:', sorted(near))
        need(near == READ, 'such a minute was not read')
        for r in Q:
            need(flat(r['the words']) in flat((args.papers/r['saved file']).read_text(encoding='utf-8', errors='replace')), r['key'])
        with (args.papers/'what_24_companies_and_groups_said.tsv').open(encoding='utf-8', newline='') as f:
            yes = {}
            for r in csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE):
                yes.setdefault(r['name'], []).append(r['side'])
        three = {n for n, v in yes.items() if v == ['yes']*3}
        need(len(yes) == 24 and len(three-{'Anthropic', 'OpenAI'}) == 8 and {'Anthropic', 'OpenAI', 'Heritage Action'} <= three, f'who asked for all three: {sorted(three)}')
        need(not re.search(r'heritage action|american compass|institute for progress|foundation for american innovation|fdd action|responsible innovation|ai policy network|alliance for secure ai', ' '.join(' '.join(M) for M in cap.values()), re.I), 'one of the eight groups was named')
        everything = ' '.join(' '.join(M) for M in cap.values())
        need(everything.count('nvidia') > 20 and len(re.findall('lobb', everything)) >= 4 and 'anthropic wrote the chip bill' not in everything, 'a control')
        print(len(P), 'passages found and timed again,', len(Q), 'sentences found, controls as expected.')
    for link in re.findall(r'\]\((?!https?:)([^)#]+)[^)]*\)', page):
        need((ROOT/link).is_file(), 'local link '+link)
    for n, im in draw_card.pictures():
        with Image.open(ROOT/n) as saved:
            need(saved.size == im.size and ImageChops.difference(saved.convert('RGB'), im).getbbox() is None, 'Image differs: '+n)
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
    except (ValueError, KeyError, IndexError) as exc:
        sys.exit('count: FAIL — '+str(exc))
