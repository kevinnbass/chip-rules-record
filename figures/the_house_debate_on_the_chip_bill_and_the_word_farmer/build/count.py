"""Check the tables, the page, the card and all pixels. --papers FOLDER looks up every quotation in its saved paper and counts the debate again."""
import argparse
import csv
import hashlib
import html
import re
import sys
import xml.etree.ElementTree as X
from collections import Counter
from pathlib import Path
from PIL import Image, ImageChops

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import draw_card
ROOT = Path(__file__).resolve().parent.parent
OFF = ('rulename', 'half', 'near', 'billask', 'dead', 'farmbill', 'farmbillwhat')
ZERO = ('food', 'farmers', 'soybeans', 'soy bean, in two words', 'agriculture', 'ranchers', 'growers', 'rural', 'corn, wheat, grain or crops', 'retaliation', 'countermeasures')


def need(ok, what):
    if not ok:
        raise ValueError(what)


def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def flat(t):
    return re.sub(r'[^a-z0-9$]', '', html.unescape(t).lower())


def check(args):
    W, E, M, V, S = [draw_card.table(n) for n in ('words_in_the_debate', 'every_word', 'by_member', 'the_vote', 'the_sentences')]
    page, limits, alt = [(ROOT/n).read_text(encoding='utf-8') for n in ('README.md', 'LIMITS.md', 'ALT.txt')]
    n = {r['what']: int(r['times']) for r in W}
    every = {r['word']: int(r['times']) for r in E}
    need((len(W), len(M), len(V), len(S)) == (22, 16, 3, 34), 'a row is missing')
    need(all(n[z] == 0 for z in ZERO), 'a word that should be zero')
    need(not [w for w in every if 'farm' in w or 'soy' in w or 'agricult' in w], 'a farm word in the list of every word')
    need(n['China'] == every['china'] == sum(int(r['China']) for r in M) == 72 and n['Nvidia'] == every['nvidia'] == 18, 'China or Nvidia, counted two ways')
    need(n['smuggling'] == sum(v for w, v in every.items() if 'smuggl' in w) == 17, 'smuggling, counted two ways')
    need(all(r['farm'] == r['soy'] == '0' for r in M) and Counter(r['spoken or handed in'] for r in M) == {'spoken': 14, 'handed in': 2} and Counter(r['voted'] for r in M) == {'yes': 14, 'did not vote': 1, 'delegate, has no vote': 1}, 'the members')
    need([sum(int(r[c]) for r in V) for c in ('yes', 'no', 'did not vote')] == [331, 0, 101], 'the vote')
    need(page.startswith("# Trump: the chip bill hurts farmers. The House debate hadn't mentioned them\n") and len(alt) < 1700, 'headline or ALT')
    head, body = page.split('](CARD.png)', 1)
    need(all(f"| {r['what']} | {r['times']} |" in body for r in W), 'a word on the page')
    need(all(f"| {r['member']} | {r['party']}, {r['state']} | {r['spoken or handed in']} | {r['voted']} | {r['China']} | {r['farm']} | {r['soy']} |" in body for r in M), 'a member on the page')
    need(all(f"| {r['party']} | {r['yes']} | {r['no']} | {r['did not vote']} |" in body for r in V), 'the vote on the page')
    need(all(f"{r['what']} {r['times']}" in x for r in W if r['on the card'] == 'yes' for x in (head, alt)), 'a word in the description')
    need(all(r['its words'] in body for r in S if r['key'] not in OFF), 'a passage is wrong below the picture')
    need(all('376 to 43 on December 11' in x for x in (page, limits, alt)), 'the farm bill')
    need('six days before he wrote it' in alt and 'Six days later' in body and 'six days after the debate' in limits, 'the order of the days')
    need('more than 700,000 tons' in limits and 'more than 700,000 tons' in alt, 'the tons')
    with (ROOT/'sources.tsv').open(encoding='utf-8', newline='') as f:
        for r in csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE):
            if r['address'].startswith('tables/'):
                need(digest(ROOT/r['address']) == r['sha256'], r['file'])
            elif args.papers:
                need(digest(args.papers/r['file']) == r['sha256'], r['file'])
    if args.papers:
        text = lambda f: (args.papers/f).read_text(encoding='utf-8-sig', errors='replace')
        for r in S:
            need(flat(r['its words']) in flat(text(r['saved file'])), r['saved file']+': '+r['its words'][:60])
        need(flat('a soybean farmer nobody wrote about') not in flat(text('CREC_H8119.txt')), 'the control')
        raw = text('CREC_H8119.txt')
        deb = raw[raw.index('General Leave'):]
        joined = re.sub(r'\s+', ' ', re.sub(r'(?<=[a-z])-\n\s*(?=[a-z])', '', re.sub(r'\[\[Page H\d+\]\]|\{time\}\s+\d+', ' ', deb)))
        for r in W:
            need(len(re.findall(r['pattern searched, capitals ignored'], joined, re.I)) == int(r['times']), 'counted again: '+r['what'])
        solid = re.sub(r'[^a-z]', '', raw.lower())  # second way: all letters in one string, the bill too
        need((solid.count('farmer'), solid.count('soybean'), solid.count('rural'), solid.count('smuggl')) == (0, 0, 0, 20), 'the second way')
        need('affiliate' not in text('S6088enr.txt').lower() and 'affiliate' in text('FR_ext26.htm.txt').lower(), 'the rule in the bill')
        for who, words in (('MEEKS', 'not a bargaining chip'), ('GUTHRIE', 'downstream effects of the bill'), ('MAST', 'or Grand Theft Auto VI'), ('BAUMGARTNER', 'between Athens and Sparta')):
            at = joined.index(words)
            need(re.findall(r'(?:Mr|Ms|Mrs)\. ([A-Z]{4,})\. ', joined[:at])[-1] == who, 'who said it: '+who)
        votes = Counter((v.find('legislator').get('party'), v.findtext('vote')) for v in X.fromstring(text('roll382.xml').encode()).iter('recorded-vote'))
        need(all([votes[(r['party'][0], k)] for k in ('Yea', 'Nay', 'Not Voting')] == [int(r[c]) for c in ('yes', 'no', 'did not vote')] for r in V), 'the roll call')
        others = [p for p in sorted(args.papers.glob('CREC-2026-12-*.htm'))]+[args.papers/'SEN_S6844.htm.txt']
        need(len(others) == 8 and not any(re.search(r'farmer|soy ?bean', p.read_text(errors='replace'), re.I) for p in others), 'the other places in the Record')
        print(len(S), 'quotations found in their papers, the debate and the roll call counted again.')
    for link in re.findall(r'\]\((?!https?:)([^)#]+)[^)]*\)', page+limits):
        need((ROOT/link).is_file(), 'local link '+link)
    for name, im in draw_card.pictures():
        with Image.open(ROOT/name) as saved:
            need(saved.size == im.size and ImageChops.difference(saved.convert('RGB'), im).getbbox() is None, 'Image differs: '+name)
    for line in (ROOT/'MANIFEST.sha256').read_text().splitlines():
        a, name = line.split('  ', 1)
        need(digest(ROOT/name) == a, name)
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
