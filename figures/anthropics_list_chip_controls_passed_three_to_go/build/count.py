"""Check the tables, the page, the card and all pixels. --papers FOLDER looks up the quotations, --bills FOLDER counts the 324 titles again out of the government's two bulk files."""
import argparse
import collections
import csv
import hashlib
import html
import re
import sys
import xml.etree.ElementTree as ET
import zipfile
from pathlib import Path
from PIL import Image, ImageChops

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import draw_card
ROOT = Path(__file__).resolve().parent.parent
AI = re.compile(r"(?i)(?<![a-z0-9])(?:a\.?\s?i(?![a-z0-9])(?!\s*/\s*a\.?n)|artificial(?:ly)?[\s\u2013\u2014-]+intelligen(?:ce|t)|gen(?:erative)?[ -]?ai|(?:machine|deep)[\s-]+learning|neural[\s-]+networks?|(?:large[\s-]+language|foundation|frontier)[\s-]+models?|llms?|chat[ -]?bots?|deep[ -]?fakes?|synthetic[ -]+media|digital[ -]+replicas?)(?![a-z0-9])")


def need(ok, what):
    if not ok:
        raise ValueError(what)


def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def plain(p):
    t = p.read_text(encoding='utf-8', errors='replace')
    t = html.unescape(re.sub('<[^>]*>', ' ', re.sub(r'(?is)<(script|style)[^>]*>.*?</\1>', ' ', t)))
    return ' '.join(t.replace('\u2019', "'").replace('\u201c', '"').replace('\u201d', '"').split())


def again(folder):
    out = {}
    for kind, name in (('hr', 'H.R. '), ('s', 'S. ')):
        with zipfile.ZipFile(folder/f'BILLSTATUS-119-{kind}.zip') as z:
            for n in z.namelist():
                b = ET.fromstring(z.read(n)).find('bill')
                if not any(AI.search(html.unescape(q.text)) for q in b.findall('titles/item/title')+b.findall('title') if q.text):
                    continue
                a = [(q.findtext('type', ''), q.findtext('text', '')) for q in b.findall('actions/item')]
                has = lambda p, ty=None: any(re.search(p, x) and ty in (None, y) for y, x in a)
                law = has('Became Public Law', 'BecameLaw')
                one = has(r'Passed/agreed to in (?:House|Senate)|^Passed (?:House|Senate)')
                yes = has(r'(?i)^(?:committee on .*?\. )?(?:ordered to be reported|reported (?:by|with|\()|original measure reported)')
                out[name+b.findtext('number')] = 'law' if law else 'passed one chamber' if one else 'committee said yes' if yes else 'filed'
    return out


def check(args):
    B, S, Q, N, LAWS = [draw_card.table(n) for n in ('ai_bills_of_this_congress', 'where_the_four_stand', 'what_the_chips_are_for', 'what_is_on_the_calendar', 'state_laws')]
    count = collections.Counter(r['how far'] for r in B)
    need((len(B), len({r['bill'] for r in B}), count['law'], count['passed one chamber'], count['committee said yes'], count['filed']) == (324, 324, 1, 12, 26, 285), 'the 324')
    need([(r['state'], r['point on the list']) for r in LAWS] == [('California', '1'), ('New York', '1'), ('Illinois', '1'), ('California', '4')], 'state laws')
    need(sum(r['in Congress, for example'] == 'passed both houses' for r in S) == 1, 'one of four')
    if args.bills:
        need(again(args.bills) == {r['bill']: r['how far'] for r in B}, 'the count out of the bulk files')
        print('All titles counted again: 324.')
    with (ROOT/'sources.tsv').open(encoding='utf-8', newline='') as f:
        listed = list(csv.DictReader(f, delimiter='\t'))
    for r in listed:
        if r['address'].startswith('tables/'):
            need(digest(ROOT/r['address']) == r['sha256'], r['file'])
        elif args.papers:
            need(digest(args.papers/r['file']) == r['sha256'], r['file'])
    page = (ROOT/'README.md').read_text(encoding='utf-8')
    limits = (ROOT/'LIMITS.md').read_text(encoding='utf-8')
    need(page.startswith('# Anthropic’s list had 4 points. Chip controls passed. Three to go.\n') and len((ROOT/'ALT.txt').read_text(encoding='utf-8')) < 1000, 'headline or ALT')
    for w in ('Feb. 12, 2026, and another $20 million on July 21. It says that its money can’t be used to influence elections.', 'The list has no order', 'all 17,706'):
        need(w in page, w)
    if args.papers:
        texts = {r['file']: plain(args.papers/r['file']) for r in listed if not r['address'].startswith('tables/')}
        for p in draw_card.table('the_four_points'):
            need(plain_words(p['words']) in texts['anthropic_pfa_20260212.html'], p['words'][:40])
        for r in Q+[r for r in N if r['paper']]:
            for part in r['words'].split('[footnote 46] '):
                need(plain_words(part) in texts[r['paper']], part[:60])
        for r in draw_card.table('the_older_chip_bills'):
            f = r['record'].rsplit('/', 1)[1]
            need(r['filed'] in texts[f] and r['that step, in the words of the record'] in texts[f], r['number'])
        for r, f in zip(LAWS, ('CA_SB53_2025.txt', 'NY_S8828_2026.txt', 'IL_SB315_2026.txt', 'CA_AB1864_2026.txt')):
            bare = re.sub(r' \d{1,2}(?= )| SB0315 Enrolled.*? b(?= )', '', texts[f])
            need(plain_words(r['words']) in texts[f] or plain_words(r['words']) in bare, r['bill'])
        for f, w in (('BILLSTATUS-119s6088.xml', '331 - 0'), ('BILLSTATUS-119s6088.xml', 'Presented to President'), ('BILLSTATUS-119s2938.xml', 'Hearings held'), ('BILLSTATUS-119hr3029.xml', 'Passed/agreed to in House: On motion to suspend the rules and pass the bill, as amended Agreed to by voice vote'), ('BILLSTATUS-119hr9363.xml', 'by the Yeas and Nays: 29 - 0'), ('BILLS-119hr3029rfs.htm', 'risks associated with the use of artificial intelligence'), ('tb-ln-claims-25.txt', 'where you are an advisor'), ('CREC-2026-12-21-PgH8119.htm', 'This package includes the AI OVERWATCH Act, the Chip Security Act, the MATCH Act, the Remote Access Security Act, the BLADE Act'), ('mcguire_cfr_20260924.html', 'imposing some domestic safety regulations'), ('amodei_adolescence_202601.html', 'a path to a slight moderation in AI development'), ('BILLSTATUS-119hr2683.xml', '369 - 22'), ('BILLSTATUS-119s5252.xml', '2026-08-05'), ('BILLSTATUS-119s3741.xml', 'Ordered to be reported with an amendment in the nature of a substitute favorably'),
                     ('BILLSTATUS-119hr9925.xml', 'Referred to the Committee on Energy and Commerce'), ('BILLSTATUS-119s146.xml', 'Became Public Law'), ('adj-opbiden-85.txt', 'I would still say yes unambiguously'), ('anthropic_pfa_20260721.html', 'cannot be used to influence the election'),
                     ('ec_pallone_feb9.html', 'Elon Musk, CEO, SpaceX'), ('tb-ln-claims-25.txt', 'So the table-stakes move is the passing the export controls on China in statute.'), ('CREC-2026-12-21-PgH8119.htm', 'we have been told by this administration and tech billionaires that we cannot regulate the development of artificial intelligence because of China. We were told that if we regulated AI, China will win the AI race.'), ('CREC-2026-12-21-PgH8119.htm', "we can't get safety right if China is racing right behind us")):
            need(w in texts[f], f+': '+w)
        print('Papers match.')
    for link in re.findall(r'\]\((?!https:)([^)#]+)[^)]*\)', page+limits):
        need(link.startswith('../') or (ROOT/link).is_file(), 'local link '+link)
    for name, im in draw_card.pictures():
        with Image.open(ROOT/name) as saved:
            need(saved.size == im.size and ImageChops.difference(saved.convert('RGB'), im).getbbox() is None, 'Image differs: '+name)
    for line in (ROOT/'MANIFEST.sha256').read_text().splitlines():
        a, n = line.split('  ', 1)
        need(digest(ROOT/n) == a, n)
    print('Card, previews and manifest match.')
    print('count: PASS')


def plain_words(s):
    return ' '.join(s.replace('\u2019', "'").replace('\u201c', '"').replace('\u201d', '"').split())


if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('--check', action='store_true')
    p.add_argument('--papers', type=Path)
    p.add_argument('--bills', type=Path)
    try:
        check(p.parse_args())
    except (ValueError, KeyError) as exc:
        sys.exit('count: FAIL — '+str(exc))
