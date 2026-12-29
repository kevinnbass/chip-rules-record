"""Check the eight things, the days, the quotations, the page, the papers and all image pixels."""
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


def equal(a, b, what):
    if a != b:
        raise ValueError(f'{what}: {str(a)[:160]} / {str(b)[:160]}')


def rows(n):
    with (ROOT/'tables'/(n+'.tsv')).open(encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))


def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def check(args):
    from datetime import date
    T, B, N = rows('eight_things'), rows('before_the_essay'), rows('the_waiting_period')
    equal([r['day'] for r in T], ['2026-12-07']*5+['2026-12-08']*3, 'the days')
    equal((date(2026, 12, 8)-date(2026, 11, 30)).days, 8, 'eight days')
    equal([r['number'] for r in T if '(principle '+r['number']+' in my essay)' in r['Amodei on X, December 8, 2026']], ['1', '2', '3', '4'], 'the principles in the post on X')
    equal([r['day'] for r in B], sorted(r['day'] for r in B), 'the order')
    equal([r['days'] for r in N], ['14', '60 to 90', '____'], 'the wait')
    K = rows('blank_in_sb_27')
    equal((len(K), sum('____' in r['words'] for r in K)), (4, 4), 'the blanks')
    page, limits, alt = [(ROOT/x).read_text(encoding='utf-8') for x in ('README.md', 'LIMITS.md', 'ALT.txt')]
    equal(page.splitlines()[0], '# Anthropic\u2019s CEO asked for eight things. Eight days later: eight for eight.', 'headline')
    equal((limits.startswith('# What this page does not show\n'), len(alt) < 1000), (True, True), 'limits, alt')
    for r in rows_of(ROOT/'sources.tsv'):
        if r['address'].startswith('tables/'):
            equal(digest(ROOT/r['address']), r['sha256'], r['file'])
        elif args.papers and r['file']:
            equal(digest(args.papers/r['file']), r['sha256'], r['file'])
    if args.papers:
        def read(f):
            s = html.unescape(re.sub(r'<[^>]+>', ' ', re.sub(r'(?s)<(script|style).*?</\1>', '', (args.papers/f).read_text(encoding='utf-8', errors='replace'))))
            return re.sub(r' ,', ',', ' '.join(s.replace('*', '').replace('\u2019', "'").replace('\u201c', '"').replace('\u201d', '"').split()))
        import subprocess
        E = read('essay_part2.txt')
        n = lambda w: ' '.join(w.replace('\u2019', "'").replace('\u201c', '"').replace('\u201d', '"').split())
        L = {'California AB 1': read('AB1.txt'), 'California SB 27': read('SB27.txt')}
        L['defense bill, House text'] = ' '.join(subprocess.run(['pdftotext', '-f', '3780', '-l', '3900', str(args.papers/'NDAA27_HR_xml.pdf'), '-'], capture_output=True, text=True).stdout.replace('\u2019', "'").replace('\u2018', "'").replace('\u201c', '"').replace('\u201d', '"').split())
        L['defense bill, House text'] = re.sub(r'(?<=[a-z])- (?=[a-z])', '', re.sub(r'(?<=[a-z,;]) \d{1,2} (?=[a-z])', ' ', L['defense bill, House text']))
        for r in T:
            equal(n(r['the essay, November 30, 2026']) in E, True, 'the essay, '+r['number'])
            w = n(r["the bill's words"])
            t = L[r['the bill']]
            equal(w in t or w.replace('"', "'") in t or re.sub(r'\W', '', w) in re.sub(r'\W|\d', '', t), True, 'the bill, '+r['number'])
            equal(n(r['Amodei on X, December 8, 2026']) in read('amodei_x_dec8.txt'), True, 'X, '+r['number'])
        equal(read('SB27.txt').count('____'), 4, 'the blanks in SB 27')
        equal((len(re.findall(r'\$_+', read('AB1.txt'))), len(re.findall('_+ percent', read('AB1.txt'))), 'any use of covered computing power other than serving customers, safety and security' in read('SB27.txt')), (2, 2, True), 'the blanks in AB 1, the meaning of research and development')
        for r in K:
            equal(n(r['words']) in L['California SB 27'], True, r['number'])
        w = read('senate_amendment_6691_20260714.txt')
        equal(['SEC. 6040. MULTILATERAL ALIGNMENT OF CONTROLS ON SEMICONDUCTOR MANUFACTURING EQUIPMENT' in w, 'SEC. 6243. LICENSE REQUIREMENT FOR EXPORTS OF COVERED INTEGRATED CIRCUITS TO COUNTRIES OF CONCERN' in w, 'SEC. 6081. SHORT TITLE. This subtitle may be cited as the' in w], [True]*3, 'the three acts in the amendment of July')
        for r in N:
            equal(n(r['words']) in E+L['California SB 27'], True, r['who'])
        equal('<time dateTime="2026-11-30">' in (args.papers/'essay_part2.html').read_text(encoding='utf-8', errors='replace'), True, 'the day of the essay')
        for f, w in [('cbs_transcript.txt', 'just is there a definite link between things that you say in your essays and the way the lobbyists who work for you operate in Washington, DC? - Yes.'), ('cbs_transcript.txt', 'two bills came out in California that included many of the elements of-- that I used in that essay.'),
                ('80k_beckstead.txt', "A lot of that has been a conversation that's been going on for months."), ('80k_beckstead.txt', "sounds like Anthropic and OpenAI, and maybe the other companies, weren't consulted at this stage of the drafting"),
                ('amodei_x_dec8.txt', 'too early for us to take a position on them'), ('amodei_x_dec8.txt', "We'll be engaging with legislators directly over the coming weeks"), ('essay_part2.txt', 'at least 5 central elements'), ('essay_part2.txt', 'as an experiment'),
                ('essay_part2.txt', 'limiting the amount of compute that can be used for AI capabilities R&D'), ('essay_part2.txt', 'as part of the National Defense Authorization Act'), ('cbs_transcript.txt', 'But fundamentally, we like the idea behind these bills.'),
                ('80k_beckstead.txt', 'I know OpenAI and Anthropic published their feedback and included support for the embedded evaluators'), ('govops_report_20261116.txt', 'November 16, 2026'), ('govops_report_20261116.txt', 'must have full access to the people and information they need'),
                ('govops_report_20261116.txt', 'should have authority to cap the development and use of RSI'), ('govops_report_20261116.txt', 'capable of shutting down models in case of emergency'),
                ('ca_ab1_release.html', "incorporating recommendations from Governor Newsom's landmark AI Safety Report"), ('ca_ab1_release.html', 'sponsored by Encode AI, Secure AI Project, and California State Attorney General Bonta'), ('ca_sb27_release.html', 'sponsored by Attorney General Rob Bonta, Encode AI, and the Secure AI Project'),
                ('sff_2025.html', 'Speculation: ($520,000)\u2020 Secure AI Project, Inc. General support'), ('anthropic_20210528.txt', 'The Series A round was led by Jaan Tallinn'), ('BILLSTATUS-119s6088.xml', '2026-12-21')]:
            equal(w in read(f), True, f+': '+w)
        equal(('waiting period' in read('govops_report_20261116.txt').lower(), 'Jaan Tallinn Secure AI Project Main' in read('sff_2025.html')), (False, True), 'the report has no waiting period, the funder of the award')
        equal([w in read('BILLS-119s6088enr.htm').upper() for w in ('CHIP SECURITY', 'IMMERSION', 'INTEGRATED CIRCUIT')], [True]*3, 'the chip bill of its own')
        with (args.papers/'namings_three_acts.tsv').open(encoding='utf-8', newline='') as f:
            equal({r['bill'] for r in csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE) if r['filing_uuid'].startswith('812e5787')} >= {'H.R. 6875', 'S. 1705', 'H.R. 8170'}, True, 'the lobbying report')
        print('Papers match.')
    for link in re.findall(r'\]\((?!https:)([^)#]+)[^)]*\)', page+limits):
        equal((ROOT/link).is_file(), True, 'local link '+link)
    import draw_card
    for name, im in draw_card.pictures():
        with Image.open(ROOT/name) as saved:
            equal(saved.size == im.size and ImageChops.difference(saved.convert('RGB'), im).getbbox() is None, True, 'image '+name)
    for line in (ROOT/'MANIFEST.sha256').read_text().splitlines():
        h, f = line.split('  ', 1)
        equal(digest(ROOT/f), h, f)
    print('Eight of eight, in eight days; four of the five rules matched by Amodei on X.')
    print('Card, previews and manifest match.')
    print('count: PASS')


def rows_of(p):
    with p.open(encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))


if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('--check', action='store_true')
    p.add_argument('--papers', type=Path)
    try:
        check(p.parse_args())
    except (ValueError, KeyError, AttributeError) as exc:
        sys.exit('count: FAIL — '+str(exc))
