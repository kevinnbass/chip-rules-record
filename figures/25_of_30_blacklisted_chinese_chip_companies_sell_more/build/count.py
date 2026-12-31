"""count.py --check [--papers FOLDER]: counts the 30 companies again, compares page, tables and pixels, and with the saved papers every number and quotation."""
import argparse, csv, hashlib, html, re, sys
from pathlib import Path
from PIL import Image, ImageChops

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
ROOT = Path(__file__).resolve().parent.parent
CODE = {'Orbita': '300053', 'Sugon': '603019', 'Hygon': '688041', 'SMIC': '688981', 'Goke': '300672', 'Jingjia': '300474', 'Cambricon': '688256', 'Loongson': '688047', 'Centec': '688702', 'Moore Threads': '688795', 'Naura': '002371', 'Piotech': '688072', 'ACM Shanghai': '688082', 'Hwatsing': '688120', 'Skyverse': '688361', 'Kingsemi': '688037', 'E-Town': '688729', 'Huafeng': '688200', 'PNC': '603690', 'Nata': '300346', 'Empyrean': '301269', 'Wingtech': '600745'}
OTHER = {('BDStar', 0): ('bdstar_ar2023.txt', '4,082,214,536.44 3,816,077,696.79'), ('BDStar', 1): ('bdstar_ar2025.txt', '2,212,602,876.49 1,498,314,842.99'), ('Sinopack', 0): ('sinopack_prospectus.txt', '35,356.67 59,041.79 40,702.80 34,323.73'), ('Sinopack', 1): ('sinopack_ar2025.txt', '2,878,069,759.31 2,648,495,638.64'), ('Intellifusion', 0): ('intellifusion_prospectus.txt', '42,633.77 23,041.15 13,306.83'), ('Intellifusion', 1): ('intellifusion_ar2025.txt', '1,339,284,102.97 917,371,920.91'), ('Phytium', 0): ('greatwall_ar2020.txt', '1,272,447,967.10'), ('Phytium', 1): ('greatwall_ar2025.txt', '2,534,020,165.30'), ('Hygon', 0): ('hygon_yicai.html', '4825.14万元'), ('Moore Threads', 0): ('moore_ithome.html', '4608.8 万元'), ('SJ Semiconductor', 0): ('smic_ar2020_hk.txt', '216,803 115,127'), ('SJ Semiconductor', 1): ('sj_pe.html', '65.21亿元'), ('Huawei', 0): ('huawei_2018.html', '721.2 billion'), ('Huawei', 1): ('huawei_ar2025.html', '880.9 billion'), ('YMTC', 0): ('ymtc_prospectus.txt', '1,874,380.21'), ('YMTC', 1): ('ymtc_prospectus.txt', '6,318,462.42'), ('Biren', 0): ('biren_ar2025.txt', '499 62,030 336,803 1,034,614'), ('Biren', 1): ('biren_ar2025.txt', '1,034,614')}
RULE = {'Orbita': ('fr2022_aug', 'Zhuhai Orbita Control Systems'), 'BDStar': ('fr2024_may', 'Beijing BDStar Navigation Co., Ltd'), 'Sinopack': ('fr2018_aug', 'Hebei Sinopack Electronics'), 'Intellifusion': ('fr2020_june', 'Intellifusion'), 'Phytium': ('fr2021_phytium', 'Tianjin Phytium Information Technology'), 'Huawei': ('fr2019_huawei', 'Huawei Technologies Co., Ltd'), 'Sugon': ('fr2019_sugon_hygon', 'Sugon'), 'Hygon': ('fr2019_sugon_hygon', 'Higon'), 'SMIC': ('fr2020_smic', 'Semiconductor Manufacturing International Corporation'), 'SJ Semiconductor': ('fr2020_smic', 'SJ Semiconductor'), 'Goke': ('fr2021_nov', 'Hunan Goke Microelectronics'), 'Jingjia': ('fr2021_dec', 'Changsha Jingjia Microelectronics'), 'YMTC': ('fr2022_ymtc', 'Yangtze Memory Technologies Co., Ltd'), 'Cambricon': ('fr2022_ymtc', 'Cambricon Technologies Corporation'), 'Loongson': ('fr2023_loongson', 'Loongson Technology'), 'Centec': ('fr2023_loongson', 'Suzhou Centec Communications'), 'Moore Threads': ('fr2023_biren_moore', 'Moore Thread Intelligent Technology (Beijing)'), 'Biren': ('fr2023_biren_moore', 'Shanghai Biren Intelligent Technology')}
RULE24 = {'Naura': 'Naura Technology Group', 'Piotech': 'Piotech;', 'ACM Shanghai': 'ACM Research (Shanghai)', 'Hwatsing': 'Hwa Tsing Technology Co., Ltd', 'Skyverse': 'Skyverse Technology', 'Kingsemi': 'Kingsemi', 'E-Town': 'Beijing E-Town Semiconductor', 'Huafeng': 'Beijing Huafeng Test & Control', 'PNC': 'Shanghai Zhichun Purification', 'Nata': 'Jiangsu Nata Optoelectronic', 'Empyrean': 'Beijing Huada Jiutian', 'Wingtech': 'Wingtech Technology'}

FIGURE = {'BDStar': (4082.2145, 2212.6029), 'Sinopack': (343.2373, 2878.0698), 'Intellifusion': (230.4115, 1339.2841), 'Phytium': (1272.4480, 2534.0202), 'Hygon': (48.2514, 14376.889), 'Moore Threads': (46.088, 1505.525), 'YMTC': (18743.8021, 63184.6242), 'Huawei': (721200, 880900), 'Biren': (0.499, 1034.614), 'SJ Semiconductor': (795.342, 6521.442)}  # million yuan


def need(ok, what):
    if not ok:
        raise ValueError(what)


def rows(p):
    with p.open(encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f, delimiter='\t'))


def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def plain(s):
    s = re.sub(r'(?s)<(script|style).*?</\1>', ' ', s)
    s = html.unescape(re.sub('<[^>]*>', ' ', s))
    return ' '.join(s.replace('\u2019', "'").replace('\u2018', "'").split())


def read(p):
    b = p.read_bytes()
    return plain(b.decode('gb18030' if p.name.startswith('rep_') else 'utf-8', 'replace'))


def table(R):
    out = ['| Company | Makes | Listed | Base year | Sales then | Sales 2025 | Times |', '| --- | --- | --- | ---: | ---: | ---: | ---: |']
    for r in sorted(R, key=lambda r: -float(r['times'])):
        star = ' \\*' if r['base_is'].startswith('first') else ''
        t = float(r['times'])
        a, b = float(r['sales_base_million_yuan']), float(r['sales_2025_million_yuan'])
        out.append(f"| {r['company']}{star} | {r['makes']} | [{r['listed']}]({r['rule']}) | {r['base_year']} | {a:,.1f} | {b:,.1f} | {'**' if r['bigger'] == 'no' else ''}{t:,.2f}{'**' if r['bigger'] == 'no' else ''} |")
    return '\n'.join(out)


def check(papers):
    R = rows(ROOT/'tables'/'the_30_companies.tsv')
    need(len(R) == 30 == len({r['company'] for r in R}), f'{len(R)} companies')
    up = dn = up2 = 0
    for r in R:
        a, b, c = (float(r[k]) for k in ('sales_base_million_yuan', 'sales_2025_million_yuan', 'sales_listing_year_million_yuan'))
        need(abs(b/a-float(r['times'])) < 0.006*max(1, b/a/100), 'times '+r['company'])
        need((b > a) == (r['bigger'] == 'yes'), 'bigger '+r['company'])
        need(int(r['base_year']) < int(r['listed'][:4]) or r['base_is'].startswith('first'), 'base year '+r['company'])
        up += b > a
        dn += b < a
        up2 += b > c
    need((up, dn, up2) == (25, 5, 25), f'count {up} up, {dn} down, {up2} up against the listing year')
    late = [r for r in R if r['listed'] == '2024-12-02']
    need((len(late), sum(r['bigger'] == 'yes' for r in late)) == (12, 10), 'December 2024')
    m = sorted(float(r['times']) for r in late if 'machines' in r['makes'])
    need(len(m) == 8 and round((m[3]+m[4])/2, 2) == 1.82, 'median of the toolmakers')
    page, limits, alt = [(ROOT/n).read_text(encoding='utf-8') for n in ('README.md', 'LIMITS.md', 'ALT.txt')]
    need(table(R) in page, 'the table on the page differs')
    need(page.startswith('# 25 of 30 blacklisted Chinese chip companies now sell more\n') and limits.startswith('# What this page does not show\n'), 'titles')
    import draw_card
    for r in R:
        need(f"{r['company']} {draw_card.label(float(r['times']))}" in alt, 'ALT '+r['company'])
    if papers:
        for r in R:
            n = r['company']
            f, w = RULE.get(n) or ('fr2024_dec_entities', RULE24[n])
            need(w in plain((papers/(f+'.html')).read_text(encoding='utf-8', errors='replace')).replace('( ', '('), 'not in its rule: '+n)
            own = set()
            if n in CODE:
                for p in papers.glob(f'rep_{CODE[n]}_*.html'):
                    for q in re.finditer(r'营业收入[ （(元)）]*([\d,]{6,}(?:\.\d+)?.{0,110})', read(p)):
                        own |= {float(x.replace(',', '')) for x in re.findall(r'\d{1,3}(?:,\d{3})+(?:\.\d+)?', q.group(1))}
            for k, v in enumerate((float(r['sales_base_million_yuan']), float(r['sales_2025_million_yuan']))):
                if (n, k) in OTHER:
                    f, w = OTHER[n, k]
                    need(w in read(papers/f), f'{n}: {w} not in {f}')
                    if n in FIGURE:
                        need(abs(FIGURE[n][k]-v) < 0.006, f'{n}: {v} differs from its paper')
                else:
                    need(any(abs(g/d-v) < 0.006 for g in own for d in (1e6, 1e3, 1e2)), f'{n}: {v} not in its own report')
        for q in rows(ROOT/'tables'/'the_words.tsv'):
            need(plain(q['words']) in read(papers/q['file']), 'not in its paper: '+q['words'][:50])
        for s in rows(ROOT/'sources.tsv'):
            need(digest(papers/s['file']) == s['sha256'], 'hash '+s['file'])
        print('Every name stands in its rule, every sales number and every quotation in its paper.')
    for link in re.findall(r'\]\((?!https:)([^)#]+)\)', page+limits):
        need((ROOT/link).is_file(), 'local link '+link)
    for name, im in draw_card.pictures():
        with Image.open(ROOT/name) as saved:
            need(saved.size == im.size and ImageChops.difference(saved.convert('RGB'), im).getbbox() is None, 'image differs: '+name)
    for line in (ROOT/'MANIFEST.sha256').read_text().splitlines():
        h, n = line.split('  ', 1)
        need(digest(ROOT/n) == h, 'manifest '+n)
    print(f'{len(R)} companies: {up} up, {dn} down. Against the year of the listing: {up2} up, {len(R)-up2} down.')
    print('count: PASS')


if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('--check', action='store_true')
    p.add_argument('--papers', type=Path)
    a = p.parse_args()
    try:
        check(a.papers)
    except (ValueError, KeyError, OSError) as e:
        sys.exit('count: FAIL: '+str(e))
