"""Draws CARD.png out of tables/the_four_points.tsv, tables/the_ten_months.tsv, tables/essay.tsv, tables/the_votes.tsv, tables/twenty_clients.tsv and tables/quotations.tsv, with the fonts in build/fonts.
python3 -IB build/draw_card.py          draws the card again and compares every pixel with CARD.png, the last line is "card: PASS"
python3 -IB build/draw_card.py --write  writes CARD.png"""
import sys
from datetime import date
from pathlib import Path
O = Path(__file__).resolve().parent.parent
PAPER, INK, SEC, MUT, HAIR, ACC, ACCT, GREY = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#cfc9ba'
MARK = '#f6df8e'
W, H = 3600, 4130
mx = 110
HEAD = ["Anthropic's list had 4 points.", 'Congress passed one. Three to go.']
SUB = 'The list stands in the announcement of its first $20 million for a political group.'
SHOWN = 'Supporting smart export controls on AI chips'
OPEN = 'rules for AI at home'
DAYS = [('2026-02-12', 'Feb. 12', ['Anthropic announces', '"$20 million to Public', 'First Action", with', 'the list']),
        ('2026-07-17', 'July 17', ["The group's $15 million", 'project praises', 'Republicans for the three', 'chip bills, among others']),
        ('2026-07-20', 'July 20', ["Anthropic's lobbying", 'report for the spring', 'has all three']),
        ('2026-07-21', 'July 21', ['Anthropic announces', '"another $20 million"', 'for the group']),
        ('2026-11-30', 'Nov. 30', ["Anthropic's CEO asks", 'Congress for the', 'three, by name']),
        ('2026-12-21', 'Dec. 21', ['The House passes', 'the three as one bill,', '331 to 0'])]
LEG = [60, 36, 60, 84, 40, 72]
FIXED = "Anthropic announced $20 million for Public First Action on Feb. 12, 2026, and another $20 million on July 21. It says that its money can't be used to influence elections. No filing says whose money paid for the ads."
AMODEI = ('a larger "buffer" that', 'we can partially spend on building more slowly and carefully')
MEEKS = 'By passing this bill, Congress removes the but-China justification for inaction.'
FOOT = "The group and its founders give China as the reason for chip controls, not a slowdown. 19 other clients lobbied on the three bills, too, most of them chip and computer companies and their trade groups. A lobbying report names a bill and not the side. Meeks speaks for Meeks, and the speech says nothing about Anthropic. The three bills were rewritten into one, S. 6088. \"Rules for AI at home\" are our words for the other three points."
SOURCES = 'Sources: Anthropic, Feb. 12 and July 21; Public First Action, July 17; lda.gov; Dario Amodei; Congressional Record, H8133; S. 6088.'


def table(name):
    lines = [x.split('\t') for x in (O / 'tables' / name).read_text(encoding='utf-8').rstrip('\n').split('\n')]
    return [dict(zip(lines[0], x)) for x in lines[1:]]


def numbers():
    """the four points, after every word and number of the card has been held against the tables"""
    P = table('the_four_points.tsv')
    if len(P) != 4 or [r['about_chips'] for r in P] != ['no', 'no', 'yes', 'no'] or not P[2]['words'].startswith(SHOWN):
        raise ValueError('not four points with the chips as the third')
    M = table('the_ten_months.tsv')
    if [r['day'] for r in M] != [d[0] for d in DAYS]:
        raise ValueError('not the six days')
    if '$20 million to Public First Action' not in M[0]['words'] or 'an additional $20 million' not in M[3]['words'] or any(b not in M[1]['words'] for b in ('AI OVERWATCH Act', 'Chip Security Act', 'MATCH Act')):
        raise ValueError('not the words of the days')
    if any(x not in table('essay.tsv')[0]['words'] for x in (' '.join(AMODEI),)):
        raise ValueError('not the words of the essay')
    if (MEEKS, 'Rep. Gregory Meeks') not in [(r['words'], r['who']) for r in table('quotations.tsv')]:
        raise ValueError('not the words of the Record')
    v = table('the_votes.tsv')[1]
    if (v['yes'], v['no'], v['day']) != ('331', '0', '2026-12-21'):
        raise ValueError('not 331 to 0')
    k = [r['kind'] for r in table('twenty_clients.tsv')]
    if len(k) - 1 != 19 or sum(x in ('chip or computer company', 'trade group of such companies') for x in k) != 13:
        raise ValueError('not 19 others, 13 of them in the business')
    return [r['words'] for r in P]


def draw():
    from PIL import Image, ImageDraw, ImageFont
    points = numbers()
    im = Image.new('RGB', (W, H), PAPER)
    D = ImageDraw.Draw(im)

    def font(name, size, weight):
        f = ImageFont.truetype(str(O / 'build' / 'fonts' / name), size)
        v = []
        for q in f.get_variation_axes():
            n = q['name'].decode() if isinstance(q['name'], bytes) else q['name']
            v.append(weight if 'eight' in n else min(max(size, q['minimum']), q['maximum']))
        f.set_variation_by_axes(v)
        return f

    serif = lambda s: font('newsreader.woff2', s, 640)
    sans = lambda s, w: font('inter.woff2', s, w)

    def para(x, y, t, f, width, fill, lh):
        out, cur = [], ''
        for z in t.split():
            k = (cur + ' ' + z).strip()
            if D.textlength(k, font=f) > width:
                out.append(cur)
                cur = z
            else:
                cur = k
        for line in out + [cur]:
            D.text((x, y), line, font=f, fill=fill)
            y += lh
        return y

    def lines(s, f, width):
        """the words of s in lines no wider than width, as (word, x) lists"""
        out, cur, x = [], [], 0
        for z in s.split():
            w = D.textlength(z + ' ', font=f)
            if cur and x + D.textlength(z, font=f) > width:
                out.append(cur)
                cur, x = [], 0
            cur.append((z, x))
            x += w
        return out + [cur]

    D.text((mx, 80), 'FEBRUARY TO DECEMBER 2026', font=sans(58, 600), fill=MUT)
    D.line((mx, 172, W - mx, 172), fill=HAIR, width=4)
    D.text((mx, 196), HEAD[0], font=serif(174), fill=INK)
    D.text((mx, 388), HEAD[1], font=serif(212), fill=ACCT)
    D.text((mx, 655), SUB, font=sans(62, 400), fill=SEC)
    # ---- panel 1, the four points
    y = 780
    D.line((mx, y, W - mx, y), fill=INK, width=5)
    D.text((mx, y + 28), "1  The list, word for word, in Anthropic's announcement of Feb. 12, 2026", font=sans(66, 700), fill=INK)
    y += 142
    f, big = font('newsreader.woff2', 78, 440), font('newsreader.woff2', 78, 640)
    for i, s in enumerate(points):
        hot = i == 2
        g = big if hot else f
        L = lines('"' + s + '"', g, 2240)
        h = max(98 * len(L) + 84, 290)
        top = y + (h - 98 * len(L)) / 2 + 2
        n = str(i + 1)
        D.text((mx + 60 - D.textlength(n, font=serif(150)) / 2, y + h / 2 - 88), n, font=serif(150), fill=ACCT if hot else GREY)
        for k, row in enumerate(L):
            a = mx + 190
            if hot:
                end = row[-1][1] + D.textlength(row[-1][0], font=g)
                D.rectangle((a - 14, top + 98 * k + 6, a + end + 14, top + 98 * k + 98), fill=MARK)
            for z, x in row:
                D.text((a + x, top + 98 * k), z, font=g, fill=INK)
        bx, by = 2610, y + (h - 150) / 2
        if hot:
            D.rectangle((bx, by, bx + 150, by + 150), fill=ACC)
            D.line((bx + 32, by + 80, bx + 64, by + 112, bx + 120, by + 40), fill=PAPER, width=22, joint='curve')
            D.text((bx + 190, by - 34), 'Chip bill passed', font=sans(70, 700), fill=ACCT)
            D.text((bx + 190, by + 50), 'Dec. 21, 2026,', font=sans(56, 600), fill=INK)
            D.text((bx + 190, by + 118), '331 to 0 in the House', font=sans(56, 600), fill=INK)
        else:
            D.rectangle((bx, by, bx + 150, by + 150), outline=SEC, width=10)
            D.text((bx + 190, by + 40), OPEN, font=sans(56, 600), fill=SEC)
        y += h
        if i < 3:
            D.line((mx, y, W - mx, y), fill=HAIR, width=4)
    # ---- panel 2, the ten months
    y += 24
    D.line((mx, y, W - mx, y), fill=INK, width=5)
    D.text((mx, y + 28), '2  Ten months', font=sans(66, 700), fill=INK)
    ly = y + 222
    at = lambda d: mx + 40 + (W - 2 * mx - 80) * (date.fromisoformat(d) - date(2026, 2, 1)).days / 333
    D.line((at('2026-02-01'), ly, at('2026-12-31'), ly), fill=SEC, width=8)
    for m in range(2, 13):
        x = at(f'2026-{m:02d}-01')
        D.line((x, ly - 16, x, ly + 16), fill=SEC, width=4)
        D.text((x + 8, ly - 76), date(2026, m, 1).strftime('%b'), font=sans(46, 400), fill=MUT)
    cw = (W - 2 * mx) / 6
    ty = ly + 130
    for i, (d, name, L) in enumerate(DAYS):
        c = SEC if i == 1 else ACC
        x, cx = at(d), mx + cw * i + 24
        D.line((x, ly, x, ly + LEG[i], cx, ly + LEG[i], cx, ty + 6), fill=c, width=6, joint='curve')
        D.ellipse((x - 19, ly - 19, x + 19, ly + 19), fill=c, outline=PAPER, width=4)
        D.text((mx + cw * i, ty + 12), name, font=serif(84), fill=INK if i == 1 else ACCT)
        for k, s in enumerate(L):
            D.text((mx + cw * i, ty + 118 + 56 * k), s, font=sans(46, 400), fill=INK)
    y = para(mx, ty + 118 + 56 * 4 + 26, FIXED, sans(46, 600), W - 2 * mx, SEC, 60) + 30
    # ---- panel 3, why chips
    D.line((mx, y, W - mx, y), fill=INK, width=5)
    D.text((mx, y + 28), '3  Why chips?', font=sans(66, 700), fill=INK)
    half = (W - 2 * mx - 120) / 2
    ends = []
    for x, s, who, c in ((mx, '"\u2026 ' + ' '.join(AMODEI) + ' \u2026"', 'Dario Amodei, the CEO of Anthropic, Nov. 30, 2026, on what export controls and better security bring', ACCT),
                         (mx + half + 120, '"' + MEEKS + '"', 'Rep. Gregory Meeks, Democrat of New York, on the floor of the House, Dec. 21, 2026', INK)):
        z = para(x, y + 138, s, serif(104), half, c, 112) + 24
        ends.append(para(x, z, who, sans(50, 600), half, SEC, 62))
    D.line((W / 2, y + 150, W / 2, max(ends)), fill=HAIR, width=4)
    # ---- the foot
    y = max(ends) + 34
    D.line((mx, y, W - mx, y), fill=INK, width=5)
    y = para(mx, y + 26, FOOT, sans(46, 400), W - 2 * mx, MUT, 59) + 8
    y = para(mx, y, SOURCES, sans(46, 600), W - 2 * mx, SEC, 59)
    print('the text ends at', y, 'of', H)
    if y >= H - 30:
        raise ValueError(f'the card is too long: {y}')
    return im


def difference(im):
    """how many pixels of CARD.png are not as drawn"""
    from PIL import Image, ImageChops
    with Image.open(O / 'CARD.png') as f:
        old = f.convert('RGB')
    if old.size != im.size:
        return im.size[0] * im.size[1]
    d = ImageChops.difference(old, im)
    if not d.getbbox():
        return 0
    r, g, b = d.split()
    return im.size[0] * im.size[1] - ImageChops.lighter(ImageChops.lighter(r, g), b).histogram()[0]


if __name__ == '__main__':
    card = draw()
    if '--write' in sys.argv:
        card.save(O / 'CARD.png')
        print('card written')
    else:
        n = difference(card)
        print(n, 'pixels differ')
        print('card: FAIL' if n else 'card: PASS')
        sys.exit(1 if n else 0)
