"""Check the numbers, the quotations, the page and all image pixels. With --papers FOLDER every number and quotation is looked up in its saved paper."""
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
ROOT = Path(__file__).resolve().parent.parent
import rules


def need(ok, what):
    if not ok:
        raise ValueError(what)


def rows(p):
    with p.open(encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f, delimiter='\t'))


def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def plain(s):
    s = re.sub(r'(?s)<script.*?</script>|<style.*?</style>', ' ', s)
    s = html.unescape(re.sub('<[^>]*>', ' ', s)).replace('’', "'").replace('‘', "'").replace('“', '"').replace('”', '"')
    return re.sub(r'\s+', '', s)


def check(args):
    numbers, words, sources = [rows(ROOT/'tables'/n) for n in ('numbers.tsv', 'words.tsv')]+[rows(ROOT/'sources.tsv')]
    page, limits, alt = [(ROOT/n).read_text(encoding='utf-8') for n in ('README.md', 'LIMITS.md', 'ALT.txt')]
    value = {r['name']: float(r['value'].replace(',', '')) for r in numbers}
    for line in rules.facts(value, need):
        print(line)
    for r in numbers:
        need(r['value'] in page, 'number not on the page: '+r['name'])
    for r in words:
        need(plain(r['words']) in plain(page), 'words not on the page: '+r['key'])
    need(limits.startswith('# What this page does not show\n') and len(alt) < 1000, 'limits or alt')
    if args.papers:
        text = {}
        for r in sources:
            need(digest(args.papers/r['file']) == r['sha256'], 'another file: '+r['file'])
            f = args.papers/r['file']
            if f.suffix == '.pdf':
                f = f.with_suffix('.txt')
            text[r['file']] = plain(f.read_text(encoding='utf-8', errors='replace'))
        for r in numbers:
            need(plain(r['line in the paper']) in text[r['file']], 'number not in its paper: '+r['name'])
        keys = {r['key'] for r in words}
        for r in words:
            if r.get('translation of'):
                need(r['translation of'] in keys, 'translation without its original: '+r['key'])
            else:
                need(plain(r['words']) in text[r['file']], 'words not in their paper: '+r['key'])
        print(f'{len(numbers)} numbers and {len(words)} quotations stand in their papers.')
    for link in re.findall(r'\]\((?!https:)([^)#]+)[^)]*\)', page+limits):
        need((ROOT/link).exists() or link.startswith('../'), 'local link '+link)
    import cardlib
    import draw_card
    for name, im in cardlib.pictures(draw_card.draw):
        with Image.open(ROOT/name) as saved:
            need(saved.size == im.size and ImageChops.difference(saved.convert('RGB'), im).getbbox() is None, 'Image differs: '+name)
    for line in (ROOT/'MANIFEST.sha256').read_text().splitlines():
        h, n = line.split('  ', 1)
        need(digest(ROOT/n) == h, n)
    print('Card, previews and manifest match.')
    print('count: PASS')


if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('--check', action='store_true')
    p.add_argument('--papers', type=Path)
    try:
        check(p.parse_args())
    except (ValueError, KeyError) as exc:
        sys.exit('count: FAIL, '+str(exc))
