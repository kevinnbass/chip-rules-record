"""Check the tables, the page, the card and all pixels. --papers FOLDER counts the register again and looks up every quotation in its saved paper."""
import argparse
import csv
import datetime
import hashlib
import html
import re
import subprocess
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
    t = html.unescape(re.sub(r'<[^>]+>', ' ', t)).replace('\u2019', "'").replace('\ufb01', 'fi').replace('\u200b', '')
    return re.sub(r'[^a-z0-9$%.]', '', re.sub(r'\s*Lam Research Corporation 2023 10-K \d+\s*', ' ', t).lower())


def words_of(p):
    if p.suffix == '.pdf':
        return subprocess.run(['pdftotext', '-layout', str(p), '-'], capture_output=True, text=True, check=True).stdout
    return p.read_text(encoding='utf-8', errors='replace')


def check(args):
    A, F, C, V, G = [draw_card.table(n) for n in ('all_13_livermore_notices', 'the_four_notices', 'china_share_by_year', 'the_words', 'government_days')]
    need(len(A) == 13 and [r['employees'] for r in A if r['on the card'] == 'yes'] == [r['jobs'] for r in F] == ['52', '164', '200', '155'], 'the four notices')
    need(sum(int(r['jobs']) for r in F) == 571 and sum(int(r['jobs']) for r in F[:2]) == 216, 'the sums')
    rule = datetime.date.fromisoformat(G[0]['iso day'])
    need(all((datetime.date.fromisoformat(r['iso day'])-rule).days == int(r['days after October 7, 2022']) for r in F) and F[0]['days after October 7, 2022'] == '18', 'the days')
    need(F[0]['takes effect'] == G[1]['day'], 'the day of the 52 and of the agreement')
    O, N, H = [draw_card.table(n) for n in ('other_chip_companies_2022', 'formfactor_two_closings_2026', 'words_in_the_bill')]
    sums = {}
    for r in O:
        k = r['company, as printed'].split()[0]
        sums[k] = sums.get(k, 0)+int(r['employees'])
        need((r['iso day'] < '2022-10-07') == (r['before or after October 7, 2022'] == 'before'), 'before or after')
    need(sums == {'Infineon': 375, 'Onsemi': 88, 'Seagate': 84, 'Western': 251, 'Intel': 377, 'Qualcomm': 153, 'GlobalFoundries': 50}, 'other chip companies')
    need([r['employees'] for r in N] == ['113', '107'], 'the two closings')
    need([r['times in the whole bill'] for r in H] == ['0']*5+['1', '1', '9', '3'], 'the words in the bill')
    page, limits, alt = [(ROOT/n).read_text(encoding='utf-8') for n in ('README.md', 'LIMITS.md', 'ALT.txt')]
    need(page.startswith('# Layoff notices for 216 in Livermore, 18 days after the chip rules.\n') and len(alt) < 1000, 'headline or ALT')
    need(all(str(v) in page for v in sums.values()) and 'together 220' in page and 'temporary workers' not in page+alt, 'the page: other companies, closings')
    need(page.index('named a long drop in demand') < page.index('## The four notices') and '1. **The CEO gave another reason for the layoffs themselves.**' in page, 'the reason for the layoffs')
    need(all(r['words'] in page for r in V) and all(r["China's share of sales, percent"] in page and r["China's share of sales, percent"] in alt for r in C), 'the page')
    with (ROOT/'sources.tsv').open(encoding='utf-8', newline='') as f:
        for r in csv.DictReader(f, delimiter='\t'):
            if r['paper'] == 'Table':
                need(digest(ROOT/r['address']) == r['sha256'], r['file'])
            elif args.papers:
                need(digest(args.papers/r['file']) == r['sha256'], r['file'])
    if args.papers:
        P = args.papers
        for r in V:
            need(flat(r['words']) in flat(words_of(P/r['saved file'])), r['saved file']+': '+r['words'][:60])
        need('zzbiggestimpact' not in flat(words_of(P/V[0]['saved file'])), 'control')
        # the register a second time: the words by their place on the page, not by lines of text
        t = subprocess.run(['pdftotext', '-bbox', str(P/'warn-report-for-7-1-2022-to-06-30-2023.pdf'), '-'], capture_output=True, text=True, check=True).stdout
        seen = []
        for n, p in enumerate(t.split('<page ')[1:], 1):
            w = [(float(a), float(b), html.unescape(c)) for a, b, c in re.findall(r'<word xMin="([\d.]+)" yMin="([\d.]+)"[^>]*>([^<]*)</word>', p)]
            for x, y, s in w:
                if s == 'Livermore' and x > 665:
                    row = [(a, c) for a, b, c in sorted(w) if abs(b-y) < 3]
                    seen.append((n, next(c for a, c in row if a < 100), next(c for a, c in row if 540 < a < 583 and c.isdigit())))
        days = {d: i for i, d in enumerate(('Jan.', 'Feb.', 'March', 'April', 'May', 'June', 'July', 'Aug.', 'Sept.', 'Oct.', 'Nov.', 'Dec.'), 1)}

        def us(s):
            m, d, y = s.replace(',', '').split()
            return f'{days[m]:02d}/{int(d):02d}/{y}'
        need(sorted(seen) == sorted((int(r['page of the report']), us(r['day of the notice']), r['employees']) for r in A), 'the register, counted again')
        for name, rows in (('warn-report-for-7-1-2022-to-06-30-2023.pdf', O), ('warn-report-for-7-1-25-to-6-30-26.pdf', N)):
            lines = subprocess.run(['pdftotext', '-raw', str(P/name), '-'], capture_output=True, text=True, check=True).stdout.splitlines()
            for r in rows:
                a = us(r['day of the notice'])
                need(any(l.startswith(a) and r['company, as printed'] in l and re.search(r' '+r['employees']+r' '+r['type'], ' '.join(lines[i:i+3])) for i, l in enumerate(lines)), 'the register: '+r['company, as printed']+' '+r['employees'])
        bill = ' '.join(html.unescape(re.sub(r'<[^>]+>', ' ', (P/'BILLS-119s6088enr.htm').read_text(encoding='utf-8'))).lower().split())
        for r in H:
            need(len(re.findall(r['letters searched, also inside longer words'], bill)) == int(r['times in the whole bill']), 'the bill: '+r['letters searched, also inside longer words'])
        s = words_of(P/'formfactor_annual_reports_sec_notes.txt')
        for r in C:
            for a in r['annual reports that print the share'].split('; '):
                m = re.search('## '+a+r' ScheduleOfRevenue\S+ \d+\n(.*)', s)[1]
                y = [int(z) for z in re.findall(r'December \d+, (\d{4})', m)]
                need(re.findall(r'[\d.]+', re.search(r' China ((?:[\d.]+ ?%? ?)+)', m)[1])[y.index(int(r['year']))] == r["China's share of sales, percent"], 'share of '+r['year'])
            z = [l.split('\t') for l in (P/'formfactor_sales_sec_data.tsv').read_text().splitlines()]
            need({f'{float(v)/1e6:.1f}' for a, d, v in z if d[:4] == r['year']} == {r['all sales, million dollars']}, 'sales of '+r['year'])
        for name, words in (('formfactor_ccgp_agreement.pdf', ('Livermore, Baldwin Park, and Carlsbad, California', 'October 28, 2022 | 15:02 PDT', 'October 27, 2022 | 13:22 PDT', '$18,000,000', '1,525', '539', 'approved by the California Competes Tax Credit Committee')),
                            ('cctc_minutes_20221117.txt', ('Yes: Members Walters, Janis, Walker, Miller, Myers',)),
                            ('fr_2022-21658.htm', ('Effective on October 7, 2022, are the following',)),
                            ('BILLS-119s6088enr.htm', ('Not later than 150 days after the date of the enactment', 'subject to a presumption of denial', 'Not later than 360 days after the date of the enactment', 'disproportionately harm United States industry', 'advanced through silicon via deposition and etch tools')),
                            ('BILLSTATUS-119s6088.xml', ('331 - 0',)), ('lrcx_call_2023jan_roic.html.txt', ('decreased business levels expected this year',)), ('formfactor_q3_2022_release_techoutlook.html.txt', ('chiefly due to the expected reduction in Foundry & Logic probe card demand',)), ('lam_annual_report_2023.txt', ('China, represented approximately 26%, 31%, and 35%',)), ('lam_2024_sales_sec_data.tsv', ('6293990000', '14905386000')),
                            ('formfactor_annual_reports_sec_notes.txt', ('In January 2023, we received $18.0 million in cash', 'the full grant remains deferred', 'to sell its China operations to Grand Junction Semiconductor'))):
            s = flat(words_of(P/name))
            for q in words:
                need(flat(q) in s, name+': '+q)
        print(len(V), 'quotations found in their papers, the register counted a second time.')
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
        sys.exit('count: FAIL: '+str(exc))
