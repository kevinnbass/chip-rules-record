#!/usr/bin/env python3
"""Tests that every quotation stands on the page word for word.
  python3 build/count.py --check                     exit 1 when something has changed
  python3 build/count.py --check amodei=FILE ...     also looks the words up in a copy that you saved yourself
Python 3, standard library only."""
import csv, html, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tsv(p):
    with open(p, encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
QUO = tsv(f'{ROOT}/sources/quotations.tsv')
def words(n): return next(q['exact_words'] for q in QUO if q['order'] == str(n))
def plain(s):
    s = html.unescape(re.sub(r'<[^>]+>', ' ', s))
    return ' '.join(re.sub(r"[^\w' ]+", ' ', s.lower().replace('\u2019', "'").replace('\xa0', ' ')).split())
def main(files):
    bad = 0
    with open(f'{ROOT}/README.md', encoding='utf-8') as f: page = f.read()
    with open(f'{ROOT}/ALT.txt', encoding='utf-8') as f: alt = f.read()
    for q in QUO:
        ok = q['exact_words'] in page; bad += not ok; print('OK ' if ok else 'BAD', 'on the page:', q['who'])
    for n in (1, 2):
        ok = words(n) in alt; bad += not ok; print('OK ' if ok else 'BAD', 'in the words for the card:', n)
    for k, p in files:
        with open(p, encoding='utf-8', errors='replace') as f: t = plain(f.read())
        for q in QUO:
            if q['source_key'] == k: ok = plain(q['exact_words']) in t; bad += not ok; print('OK ' if ok else 'BAD', 'in your copy:', q['who'])
    print('ALL OK' if not bad else f'{bad} BAD'); return bad > 0
if __name__ == '__main__': sys.exit(main([x.split('=', 1) for x in sys.argv[1:] if '=' in x]))
