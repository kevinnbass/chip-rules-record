"""Check the tables, the page, the card and all pixels. --papers FOLDER looks up every quotation and number on its saved page."""
import argparse
import csv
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
TITLE = 'Joe Biden lost the chip war with China the day it began'
# net profit in yuan (归属于上市公司股东的净利润), for LIMITS.md: year, saved file, page
PROFIT = {'2019': ('188,564,219.09', 'AMEC_ar2021.pdf', 13), '2022': ('1,169,792,388.77', 'AMEC_ar2022.pdf', 20), '2025': ('2,111,472,990.43', 'AMEC_ar2025.pdf', 25)}

# Lam Research's sales to China in thousands of dollars, for point 9 of README.md: page 170 of the PDF, business years to June 25, 2023 and June 26, 2022
LAM = {'2023': '4,462,663', '2022': '5,411,502'}


def need(ok, what):
    if not ok:
        raise ValueError(what)


def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def flat(t):
    return re.sub(r'\s+', '', html.unescape(t).replace('’', "'"))


def pages_of(cell):
    a = [int(n) for n in re.findall(r'\d+', cell)]
    return range(a[0], a[1]+1) if ' to ' in cell else a


def paper(folder, name, page, seen={}):
    """the words of one page of a PDF, or of a whole web page, without spaces"""
    if (name, page) not in seen:
        if name.endswith('.pdf'):
            raw = subprocess.run(['pdftotext', '-layout', '-f', str(page), '-l', str(page), str(folder/name), '-'], capture_output=True, check=True).stdout.decode('utf-8')
        else:
            raw = re.sub(r'<[^>]+>|\[\[Page \d+\]\]', '', (folder/name).read_text(encoding='utf-8', errors='replace'))
        seen[name, page] = flat(raw)
    return seen[name, page]


def check(args):
    sales, team, six, words = [draw_card.table(n) for n in ('sales_2019_to_2025', 'the_core_team_2022_and_2025', 'still_on_the_core_team_by_year', 'the_words')]
    page, limits, alt = [(ROOT/n).read_text(encoding='utf-8') for n in ('README.md', 'LIMITS.md', 'ALT.txt')]
    need([r['year'] for r in sales] == [str(y) for y in range(2019, 2026)], 'the years')
    value = {r['year']: float(r['sales in yuan (营业收入)'].replace(',', '')) for r in sales}
    for r in sales:
        need(f"{value[r['year']]/1e9:.2f}" == r['billion yuan'], 'rounded: '+r['year'])
        need(f"| {r['year']} | {r['billion yuan']} |" in page and f"{r['year']} {r['billion yuan']}" in alt, 'sales on the page or in ALT: '+r['year'])
    need(f"{value['2022']/value['2019']:.1f}" == '2.4' and f"{value['2025']/value['2022']:.1f}" == '2.6', 'the two growth numbers')
    for n in ('2.4 times', '2.6 times'):
        need(n in alt and n in page, n)
    profit = {y: float(v[0].replace(',', '')) for y, v in PROFIT.items()}
    need(f"grew {profit['2022']/profit['2019']:.1f} times from 2019 to 2022 and {profit['2025']/profit['2022']:.1f} times from 2022 to 2025" in limits, 'the profit in LIMITS.md')
    lam = {y: f"${float(v.replace(',', ''))/1e6:.2f} billion" for y, v in LAM.items()}
    need(f"{lam['2022']} in its business year 2022, the last before the rule, and {lam['2023']} in 2023" in page, "Lam's sales to China in README.md")
    old = [r for r in team if r["AMEC's report for"] == '2022']
    new = [r for r in team if r["AMEC's report for"] == '2025']
    need(len(old) == 6 and all(r['citizenship as listed'] == 'American' and '美国国籍' in r['the words of the report'] for r in old), 'six of six')
    need(len(new) == 8 and not any('American' in r['citizenship as listed'] or '美国' in r['the words of the report'] for r in new), 'none of eight')
    kinds = [r['citizenship as listed'] for r in new]
    need((kinds.count('Chinese'), kinds.count('Singaporean'), len(kinds)) == (5, 2, 8), 'five, two and one')
    left = {r['end of']: r['of the six, still on the core team'] for r in six}
    need(left == {'2021': '6', '2022': '6', '2023': '3', '2024': '1', '2025': '1'}, 'who was still on the team')
    need(all(f'{y} {n}' in alt for y, n in left.items()), 'the team in ALT')
    need(page.startswith('# '+TITLE+'\n') and alt.startswith('Title: '+TITLE+'.') and len(alt) < 1100, 'headline or ALT')
    said = [flat(r['the words']) for r in words]
    for quoted in re.findall(r'"([^"]+)"', page.split('](CARD.png)', 1)[1]):
        need(len(quoted) < 25 or any(flat(quoted) in w for w in said), 'the page quotes what is in no table: '+quoted[:60])
    with (ROOT/'sources.tsv').open(encoding='utf-8', newline='') as f:
        for r in csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE):
            if r['address'].startswith('tables/'):
                need(digest(ROOT/r['address']) == r['sha256'], r['file'])
            elif args.papers:
                need(digest(args.papers/r['file']) == r['sha256'], r['file'])
    if args.papers:
        n = 0
        for rows, key in ((sales, 'sales in yuan (营业收入)'), (team, 'the words of the report'), (words, 'the words')):
            for r in rows:
                pages = pages_of(r['page']) if r['saved file'].endswith('.pdf') else [0]
                need(any(flat(r[key]) in paper(args.papers, r['saved file'], p) for p in pages), r['saved file']+' page '+r['page']+': '+r[key][:60])
                n += 1
        for y, (v, name, p) in PROFIT.items():
            need(v in paper(args.papers, name, p), 'the profit of '+y)
            n += 1
        need('China$'+LAM['2023']+'$'+LAM['2022'] in paper(args.papers, 'lam_annual_report_2023.pdf', 170), "Lam's sales to China")
        n += 2
        # the pages of 2021 and 2022 carry each of the six as American
        for r in six[:2]:
            need(all(any(flat(o['the words of the report']) in paper(args.papers, r['saved file'], p) for p in pages_of(r['page'])) for o in old), 'the six on the pages of '+r['end of'])
        # a second way: the four quarters add up to the year
        for name, p, y in (('AMEC_ar2022.pdf', 22, '2022'), ('AMEC_ar2025.pdf', 26, '2025')):
            m = re.search(r'营业收入((?:\d{1,3}(?:,\d{3})+\.\d\d){4})', paper(args.papers, name, p))
            need(m and round(sum(float(v.replace(',', '')) for v in re.findall(r'\d{1,3}(?:,\d{3})+\.\d\d', m[1])), 2) == value[y], 'the quarters of '+y)
        # control: the same report does mark an American where there is one
        need('1964年生，美国国籍' in paper(args.papers, 'AMEC_ar2025.pdf', 83), 'the control')
        # none of the three notices names the United States' rule
        for name, last in (('AMEC_core_20230825.pdf', 6), ('AMEC_vp_20240921.pdf', 3), ('AMEC_plan_20260109.pdf', 4)):
            t = ''.join(paper(args.papers, name, p) for p in range(1, last+1))
            need('中微公司' in t and not any(w in t for w in ('出口管制', '许可证', '美国商务部', '美国法', 'BIS')), 'a rule in '+name)
        print(n, 'quotations and numbers found on their pages; the quarters add up; no notice names the rule.')
    for link in re.findall(r'\]\((?!https?:)([^)#]+)[^)]*\)', page+limits):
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
    except (ValueError, KeyError) as exc:
        sys.exit('count: FAIL — '+str(exc))
