"""Draws CARD.png and two previews: the layoff notices of FormFactor and Lam Research in Livermore, California, October 2022 to May 2023."""
import datetime
import csv
import sys
from functools import lru_cache
from pathlib import Path
from PIL import Image, ImageChops, ImageDraw, ImageFont
ROOT = Path(__file__).resolve().parent.parent
W, H, L, RR = 3600, 5200, 100, 3500
PAPER, INK, SEC, MUTE, RULE, RUST, GREEN, PALE, MARK = '#faf9f5', '#141413', '#4a4843', '#6b675f', '#cfc8b8', '#b23a14', '#2f6b4a', '#e2a78f', '#f6df8e'


def table(n):
    with (ROOT/'tables'/(n+'.tsv')).open(encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))


def need(ok, what):
    if not ok:
        raise ValueError(what)


@lru_cache(None)
def font(s, w=550, serif=False):
    f = ImageFont.truetype(str(ROOT/'build/fonts'/('newsreader.woff2' if serif else 'inter.woff2')), s)
    f.set_variation_by_axes([w, 48] if serif else [26, w])
    return f


def draw():
    im = Image.new('RGB', (W, H), PAPER)
    d = ImageDraw.Draw(im)

    def t(x, y, s, size=54, w=550, c=INK, a='l', serif=False, width=None):
        while width and d.textlength(s, font=font(size, w, serif)) > width:
            size -= 1
        need(size >= 40, 'too small: '+s)
        d.text((x, y), s, fill=c, font=font(size, w, serif), anchor=a+'s')
        return d.textlength(s, font=font(size, w, serif))

    def para(x, y, s, size, width, w=450, c=INK, lh=1.28, serif=True, mark=''):
        """words in lines no wider than width; the words of mark stand on yellow"""
        words, f, line, lines = s.split(), font(size, w, serif), [], []
        a = b = -1
        if mark:
            m = mark.split()
            hits = [i for i in range(len(words)) if words[i:i+len(m)] == m]
            need(len(hits) == 1, 'mark: '+mark)
            a, b = hits[0], hits[0]+len(m)
        for i, z in enumerate(words):
            if line and d.textlength(' '.join(words[line[0]:i+1]), font=f) > width:
                lines.append(line)
                line = []
            line.append(i)
        for line in lines+[line]:
            on = [i for i in line if a <= i < b]
            if on:
                x1 = x+d.textlength(' '.join(words[line[0]:on[0]])+(' ' if on[0] > line[0] else ''), font=f)
                x2 = x+d.textlength(' '.join(words[line[0]:on[-1]+1]), font=f)
                d.rectangle((x1-8, y-size*.86, x2+8, y+size*.28), fill=MARK)
            d.text((x, y), ' '.join(words[i] for i in line), fill=c, font=f, anchor='ls')
            y += size*lh
        return y

    F, C, V, G = table('the_four_notices'), table('china_share_by_year'), table('the_words'), table('government_days')
    need([int(r['jobs']) for r in F] == [52, 164, 200, 155] and [r['iso day'] for r in F[:2]] == ['2022-10-25']*2, 'the four notices')
    total, first = sum(int(r['jobs']) for r in F), sum(int(r['jobs']) for r in F[:2])
    gap = int(F[0]['days after October 7, 2022'])
    need((total, first, gap) == (571, 216, 18), 'the sums')
    words = [r['words'] for r in V]

    say = dict((r['who'], r['words']) for r in V)

    t(L, 190, f'Layoff notices for {first} in Livermore,', 212, 600, RUST, serif=True, width=RR-L)
    t(L, 400, f'{gap} days after the chip rules.', 212, 600, serif=True, width=RR-L)
    t(L, 500, 'A California town with companies that make chip machines and the cards that test chips. Notices from two addresses, October 2022 to May 2023.', 58, 450, SEC, width=RR-L)
    d.line((L, 545, RR, 545), fill=INK, width=4)
    t(L, 638, f'1    {total} jobs on layoff notices at two addresses in seven months', 72, 780)
    t(RR, 638, 'A bar’s height is its number of jobs.', 54, 450, SEC, a='r')

    # the time line
    base, zero, per, hi = 1476, datetime.date(2022, 10, 1), (RR-L-60)/243, 2.75
    X = lambda iso: L+30+(datetime.date.fromisoformat(iso)-zero).days*per
    rule, grant = X(G[0]['iso day']), X(G[1]['iso day'])
    d.line((L, base, RR, base), fill=INK, width=5)
    for iso, name in (('2022-10-01', 'Oct.'), ('2022-11-01', 'Nov.'), ('2022-12-01', 'Dec.'), ('2023-01-01', 'Jan. 2023'), ('2023-02-01', 'Feb.'), ('2023-03-01', 'March'), ('2023-04-01', 'April'), ('2023-05-01', 'May'), ('2023-06-01', '')):
        x = X(iso)
        d.line((x, base, x, base+22), fill=MUTE, width=3)
        if name:
            t(x+X('2022-10-16')-X('2022-10-01'), base+70, name, 52, 500, MUTE, 'm')
    d.line((rule, 690, rule, base), fill=INK, width=7)
    t(rule+30, 742, 'Oct. 7, 2022: the Biden administration’s new rules limit the sale of chips and chip machines to China.', 62, 780, width=RR-rule-30)
    bar = 40
    x = X(F[0]['iso day'])
    y1 = base-int(F[1]['jobs'])*hi
    y2 = y1-int(F[0]['jobs'])*hi
    d.rectangle((x-bar, y1, x+bar, base-3), fill=PALE)
    d.rectangle((x-bar, y2, x+bar, y1-7), fill=RUST)
    d.line((rule+6, y2-34, x, y2-34), fill=INK, width=4)
    for a, s in ((rule+8, 1), (x, -1)):
        d.line((a, y2-34, a+s*20, y2-46), fill=INK, width=4)
        d.line((a, y2-34, a+s*20, y2-22), fill=INK, width=4)
    t((rule+x)/2, y2-56, f'{gap} days', 58, 780, a='m')
    tx = x+bar+44
    t(tx, y2-6, 'Oct. 25, at FormFactor’s address', 62, 780)
    t(tx, y2+138, F[0]['jobs'], 164, 600, RUST, serif=True)
    n = d.textlength(F[1]['jobs'], font=font(164, 600, True))
    t(tx+n+34, y2+74, 'of FormFactor’s own workers,', 58, 540)
    t(tx+n+34, y2+138, 'in effect on Oct. 28', 58, 540)
    t(tx, y2+318, F[1]['jobs'], 164, 600, '#c4735a', serif=True)
    t(tx+n+34, y2+254, 'workers of a staffing agency', 58, 540)
    t(tx+n+34, y2+318, 'there, in effect the same day', 58, 540)
    x, top = X(F[2]['iso day']), base-int(F[2]['jobs'])*hi
    d.rectangle((x-bar, top, x+bar, base-3), fill=RUST)
    t(x+bar+40, top+44, 'Jan. 31: Lam Research', 62, 780)
    t(x+bar+40, top+194, F[2]['jobs'], 164, 600, RUST, serif=True)
    for i, s in enumerate(('It makes chip machines. For its', 'weaker sales it put memory chips', 'first, then the China rules.')):
        t(x+bar+40, top+274+i*66, s, 58, 520)
    x, top = X(F[3]['iso day']), base-int(F[3]['jobs'])*hi
    d.rectangle((x-bar, top, x+bar, base-3), fill=RUST)
    t(x-bar-40, top+44, 'May 25: Lam', 62, 780, a='r')
    t(x-bar-40, top+194, F[3]['jobs'], 164, 600, RUST, 'r', serif=True)
    # below the line: the government
    d.line((grant, base, grant, base+296), fill=GREEN, width=9)
    t(grant+30, base+158, 'Oct. 28: the 52 layoffs take effect, and the state signs an $18 million grant for FormFactor', 62, 780, GREEN, width=RR-grant-30)
    t(grant+30, base+228, 'It’s for 539 more full-time jobs in California by 2026 than in 2021. A state committee approved it on', 60, 560, GREEN, width=RR-grant-30)
    t(grant+30, base+296, 'Nov. 17. At the end of 2025 FormFactor still carried all of it as not yet earned.', 60, 560, GREEN, width=RR-grant-30)

    # the words of the CEO
    y = base+346
    d.line((L, y, RR, y), fill=INK, width=4)
    t(L, y+94, '2  A slump and the China rules, both at once, said the CEO', 72, 780)
    q = '“We’re in the middle of a pretty substantial DRAM downturn … And then on top of that, we’ve got these new China restrictions.”'
    both = say['Mike Slessor, CEO of FormFactor, on the call, on both at once']
    need(all(z.replace('’', "'") in both for z in q[1:-1].split(' … ')), 'both at once')
    y = para(L, y+206, q, 104, RR-L+4, 560, lh=1.2, mark='on top of that, we’ve got these new China restrictions.”')
    t(L, y-26, 'Mike Slessor of FormFactor in a transcript of the call, Oct. 26, 2022. DRAM is the memory in computers and phones.', 58, 450, SEC, width=RR-L)
    top, x2, half = y+10, 1850, 1600
    t(L, top+66, 'For the layoffs he named the slump', 62, 780)
    q = '“a response by our customers to cyclical declines in their businesses especially in consumer-driven segments like client PC and mobile”'
    need(q[1:-1] in say['Mike Slessor, CEO of FormFactor, on the call, on the layoffs'], 'the layoffs')
    e1 = para(L, top+150, q, 66, half, 520, lh=1.2)
    t(L, e1+2, 'FormFactor’s sales had already fallen 11.3 percent', 58, 520, SEC)
    t(L, e1+68, 'in the quarter before the rules.', 58, 520, SEC)
    need('a decrease of 11.3%' in say['FormFactor, its own release, on the quarter before the rules'], 'the quarter before')
    t(x2, top+66, 'For the drop in sales, the rules first', 62, 780)
    q = '“the biggest impact, which is the impact of the October 7 China regulations. This is between $10 million and $15 million sequentially.”'
    need(q[1:-1] in words[0], 'the CEO')
    e2 = para(x2, top+150, q, 66, RR-x2, 520, lh=1.2)
    t(x2, e2+2, 'The forecast that day: sales down $25 million in one quarter. The rest:', 58, 520, SEC, width=RR-x2)
    t(x2, e2+68, 'weaker demand, but half of the drop in memory was the rules, too.', 58, 520, SEC, width=RR-x2)
    need('approximately half of the reduction in DRAM' in say['Mike Slessor, CEO of FormFactor, on the call, on test cards for memory chips'], 'half')
    y = max(e1, e2)+68
    d.line((x2-50, top+16, x2-50, y+10), fill=RULE, width=3)

    # the register
    y += 46
    d.line((L, y, RR, y), fill=INK, width=4)
    t(L, y+90, '3  The two notices in the state’s register, one address', 72, 780)
    y += 106
    pics = []
    for name in ('row_formfactor.png', 'row_agency.png'):
        with Image.open(ROOT/'build/crops'/name) as z:
            k = (RR-L-8)/z.width
            z = z.crop((0, 0, z.width, 92)) if 'formfactor' in name else z
            pics.append(z.convert('RGB').resize((RR-L-8, round(z.height*k)), Image.Resampling.LANCZOS))
    for a, s in ((112, 'Notice'), (612, 'Takes effect'), (1090, 'Company'), (2595, 'Jobs'), (2790, 'Address')):
        t(L+4+a*k, y+54, s, 50, 650, SEC)
    y += 74
    tall = sum(z.height+4 for z in pics)+4
    d.rectangle((L, y, RR, y+tall), fill='#8d877b')
    for i, z in enumerate(pics):
        z = ImageChops.multiply(z, Image.new('RGB', z.size, MARK if i == 0 else '#fbf1cc'))
        im.paste(z, (L+4, int(y)+4+i*(pics[0].height+4)))
    y += tall
    t(L, y+66, 'Not in our count: Jabil, a contract manufacturer in town, gave notice for 123 a day earlier, a temporary closure. The chipmakers', 56, 450, SEC, width=RR-L)
    t(L, y+130, 'Infineon and Onsemi gave notice of closures elsewhere in California before the rules began. The register gives no reasons.', 56, 450, SEC, width=RR-L)
    O = table('other_chip_companies_2022')
    need([r['company, as printed'].split()[0] for r in O if r['before or after October 7, 2022'] == 'before'] == ['Infineon', 'Onsemi'], 'before the rules')

    # two columns at the foot
    y += 162
    d.line((L, y, RR, y), fill=INK, width=4)
    top = y
    t(L, y+90, '4  China buys less from FormFactor', 70, 780)
    t(L, y+158, 'China’s share of its sales, in percent', 58, 450, SEC, width=half)
    b, step = y+456, 1640/6
    for i, r in enumerate(C):
        v = float(r["China's share of sales, percent"])
        x, h = L+i*step, v*7.9
        d.rectangle((x+20, b-h, x+step-40, b), fill=INK)
        t(x+step/2-10, b-h-16, r["China's share of sales, percent"], 62, 760, a='m')
        t(x+step/2-10, b+60, r['year'], 54, 500, SEC, 'm')
    d.line((L, b, L+1640, b), fill=INK, width=4)
    need([(r['year'], r['all sales, million dollars']) for r in C if r['year'] in ('2021', '2025')] == [('2021', '769.7'), ('2025', '785.0')], 'sales')
    t(L, b+134, 'In 2024 it agreed to sell its China operations. Its total', 58, 450, SEC, width=1660)
    t(L, b+198, 'sales recovered: $770 million in 2021, $785 million in 2025.', 58, 450, SEC, width=1660)
    d.line((x2-50, top+40, x2-50, b+198), fill=RULE, width=3)
    t(x2, y+90, '5  The new chip bill never mentions jobs', 70, 780, width=RR-x2)
    B = {r['letters searched, also inside longer words']: int(r['times in the whole bill']) for r in table('words_in_the_bill')}
    need(all(B[w] == 0 for w in ('job', 'worker', 'workforce', 'layoff')) and B['china'] > 0, 'the bill and jobs')
    t(x2, y+158, 'S. 6088, passed by Congress on Dec. 21, 2026, orders limits on', 58, 450, SEC, width=RR-x2)
    q = '“all key chokepoint semiconductor manufacturing equipment produced by United States companies”'
    need(q[1:-1] in words[8], 'the bill')
    e = para(x2, y+240, q, 68, RR-x2, 520, lh=1.2)
    t(x2, e+2, 'for China. It also orders a report on what limits do to', 58, 450, SEC, width=RR-x2)
    q = '“the revenue and global market share of United States companies”'
    need(q[1:-1] in say['Congress, S. 6088, section 5, on what the report must cover'], 'the report')
    e = para(x2, e+84, q, 68, RR-x2, 520, lh=1.2, mark=q)
    t(x2, e+2, 'It doesn’t name test cards like FormFactor’s.', 58, 450, SEC, width=RR-x2)
    y = max(b+198, e+2)+42
    d.line((L, y, RR, y), fill=INK, width=4)
    for s, wt, col in (('These are jobs on notices, not people counted as gone. No paper here says that the rules alone cost these jobs.', 700, INK),
                     ('Lam’s sales to China came back in its next fiscal year. FormFactor’s grant can be taken back if the jobs don’t come.', 450, SEC),
                     ('Sources: California’s WARN report 2022/23; FormFactor call, release and annual reports; Lam annual reports; grant agreement and minutes; S. 6088.', 450, MUTE)):
        y += 70
        t(L, y, s, 58, wt, col, width=RR-L)
    return im.crop((0, 0, W, int(y+50)))


def pictures():
    p = draw()
    yield 'CARD.png', p
    for w in (390, 1000):
        yield f'preview{w}.png', p.resize((w, round(p.height*w/W)), Image.Resampling.LANCZOS)


if __name__ == '__main__' and '--write' in sys.argv:
    for n, p in pictures():
        p.save(ROOT/n)
