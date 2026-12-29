"""Draws CARD.png and two previews: the four points on Anthropic's list and where each one stands, the 324 bills with AI in the title as dots, four quotations, and the calendar."""
import collections
import csv
import sys
from functools import lru_cache
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
ROOT = Path(__file__).resolve().parent.parent
W, H, L, RR = 3600, 5200, 100, 3500
PAPER, INK, SEC, MUTE, RULE, RUST, BLUE, PALE, MARK = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#b23a14', '#2b4a6f', '#d8d2c4', '#f6df8e'
STAGE = (('law', RUST), ('passed one chamber', BLUE), ('committee said yes', '#8fa6bd'), ('filed', PALE))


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

    P, S, B, Q, N = table('the_four_points'), table('where_the_four_stand'), table('ai_bills_of_this_congress'), table('what_the_chips_are_for'), table('what_is_on_the_calendar')
    count = collections.Counter(r['how far'] for r in B)
    need((len(B), [count[k] for k, _ in STAGE]) == (324, [1, 12, 26, 285]), 'the 324')
    need([r['bill'] for r in B if r['how far'] == 'law'] == ['S. 146'], 'the one law')
    need([(r['bill'], r['day of that step']) for r in S] == [('H.R. 9925', '2026-07-23'), ('H.R. 9363, a federal center that tests AI, by voluntary agreement', '2026-06-25'), ('S. 6088', '2026-12-21'), ('H.R. 3029, standards for the screening of DNA orders', '2026-07-20')], 'the four bills')
    t(L, 190, 'Anthropic’s list had 4 points.', 208, 600, serif=True, width=RR-L)
    t(L, 384, 'Chip controls passed. Three to go.', 208, 600, RUST, serif=True, width=RR-L)
    t(L, 492, 'The list stands in the announcement of its first $20 million for a political group, Feb. 12, 2026. The other three are rules for AI at home.', 56, 450, SEC, width=RR-L)
    d.line((L, 536, RR, 536), fill=INK, width=4)
    # the four points
    y = 620
    t(L, y, 'The list, word for word', 62, 780)
    t(2330, y, 'Where it stands', 62, 780)
    y += 36
    STATUS = [(('H.R. 9925: in committee', 'since July 23, 2026'), 'Law in California, New York and Illinois'),
              (('H.R. 9363, a center to test AI: a', 'committee’s yes, 29 to 0, in June'), 'No state can do this one'),
              (('Passed both houses,', 'Dec. 20 and 21, 2026'), '331 to 0 in the House. With the President since Dec. 21'),
              (('H.R. 3029, DNA screening', 'standards: passed the House in July'), 'S. 3741, a duty for the sellers: out of committee')]
    for k, (p, s) in enumerate(zip(P, STATUS)):
        hot = p['about_chips'] == 'yes'
        need(hot == (k == 2), 'the third')
        h = 292
        if hot:
            d.rectangle((L-20, y, RR+20, y+h), fill='#f7e9e2')
        d.line((L, y, RR, y), fill=RULE, width=3)
        t(L, y+h/2+58, str(k+1), 160, 600, RUST if hot else '#b9b2a2', serif=True)
        n = 1
        words = '“'+p['words']+'”'
        while True:
            probe, line = [], ''
            for z in words.split():
                if d.textlength((line+' '+z).strip(), font=font(62, 620 if hot else 440, True)) > 1820:
                    probe.append(line)
                    line = z
                else:
                    line = (line+' '+z).strip()
            n = len(probe)+1
            break
        para(250, y+h/2-(n-1)*40+18, words, 62, 1820, 620 if hot else 440)
        bx, by = 2150, y+h/2-56
        if hot:
            d.rectangle((bx, by, bx+112, by+112), fill=RUST)
            d.line((bx+24, by+60, bx+48, by+84, bx+90, by+30), fill=PAPER, width=16, joint='curve')
        else:
            d.rectangle((bx, by, bx+112, by+112), outline=SEC, width=8)
        t(2330, y+h/2-46, s[0][0], 56, 700, RUST if hot else INK, width=RR-2330)
        t(2330, y+h/2+22, s[0][1], 56, 700, RUST if hot else INK, width=RR-2330)
        t(2330, y+h/2+94, s[1], 52, 500, SEC, width=RR-2330)
        y += h
    # 324 dots
    d.line((L, y+20, RR, y+20), fill=INK, width=4)
    y += 110
    t(L, y, '324 bills of this Congress have AI, chatbots or deepfakes in the title. One became law.', 72, 780, width=RR-L)
    y += 44
    cols, pitch, r = 36, 62, 22
    order = [c for k, c in STAGE for _ in range(count[k])]
    for i, c in enumerate(order):
        cx, cy = L+30+(i % cols)*pitch, y+36+(i//cols)*pitch
        q = r+6 if c == RUST else r
        d.ellipse((cx-q, cy-q, cx+q, cy+q), fill=c)
    LEG = ('1 became law: S. 146, on intimate', '12 passed one chamber', '26 got the yes of a full committee', '285 got no yes of a full committee')
    ly = y+52
    for (k, c), s in zip(STAGE, LEG):
        need(s.split()[0] == str(count[k]), 'legend')
        d.ellipse((2400, ly-40, 2446, ly+6), fill=c)
        t(2475, ly, s, 54, 650, RUST if k == 'law' else INK, width=RR-2475)
        ly += 74
        if k == 'law':
            t(2475, ly-10, 'pictures posted without consent', 54, 650, RUST)
            ly += 68
    d.ellipse((2400, ly+10, 2446, ly+56), outline=RUST, width=12)
    t(2475, ly+50, 'Not one of the 324: the chip bill, S. 6088.', 54, 650, width=RR-2475)
    t(2475, ly+118, 'Filed Dec. 20, through both houses Dec. 21', 54, 650, width=RR-2475)
    y += 36+(len(order)-1)//cols*pitch+60
    # the words
    d.line((L, y, RR, y), fill=INK, width=4)
    y += 90
    t(L, y, 'What comes after the chips: four who wanted the controls', 72, 780, width=RR-L)
    y += 40
    SAY = [('Dario Amodei, CEO of Anthropic', 'January 2026', '“The race between AI companies within democracies can then be handled under the umbrella of a common legal framework ... Anthropic has advocated very hard for this path, by pushing for chip export controls and judicious regulation of AI ...”', 'chip export controls and judicious regulation of AI'),
           ('Chris McGuire, Biden’s National Security Council', 'Sept. 24, 2026', '“... critical breathing room to take the second necessary step to create the conditions for a negotiated agreement with China: imposing some regulations on the development of U.S. frontier AI systems.”', 'imposing some regulations on the development of U.S. frontier AI systems.”'),
           ('Ben Buchanan, Biden’s AI adviser, now advises Anthropic', 'Nov. 18, 2026', '“... that reduces the arms race incentives that would make it hard to slow American companies down and regulate American companies.”', 'slow American companies down and regulate American companies.”'),
           ('Rep. Gregory Meeks, closing for the Democrats', 'Dec. 21, 2026', '“By passing this bill, Congress removes the but-China justification for inaction. I believe this package would create a foundation for Congress to pursue commonsense AI regulations.”', 'a foundation for Congress to pursue commonsense AI regulations.”')]
    for k, (who, day, s, m) in enumerate(SAY):
        for part in s.strip('“”').split('...'):
            need(part.strip(' .').replace('’', "'") in Q[k]['words'].replace('’', "'") and Q[k]['who'].split()[-1] in who, 'words of '+who)
        x = L if k % 2 == 0 else 1860
        if k % 2 == 0:
            y0 = y
        t(x, y0+66, who, 54, 760, width=1290)
        t(x+1640, y0+66, day, 48, 500, SEC, a='r')
        end = para(x, y0+150, s, 64, 1640, 480, mark=m)
        y = max(y, end)
        if k == 1:
            d.line((L, y-10, RR, y-10), fill=RULE, width=3)
    # calendar
    y += 0
    d.line((L, y, RR, y), fill=INK, width=4)
    need([r['day'] for r in N] == ['2027-01-03', 'early in 2027', '2027-02-09'], 'calendar')
    y += 84
    t(L, y, 'Next', 72, 780, RUST)
    for x, day, a, b in ((420, 'Jan. 3, 2027', 'the new Congress', 'begins'), (1230, 'early in 2027', 'the House votes on an AI Bill', 'of Rights, says its next Speaker'), (2400, 'Feb. 9, 2027', 'the heads of five AI companies are', 'called to a House committee')):
        t(x, y, day, 64, 760, RUST)
        t(x, y+72, a, 52, 500, INK)
        t(x, y+136, b, 52, 500, INK)
    y += 190
    d.line((L, y, RR, y), fill=INK, width=4)
    for s, w, c in (('Anthropic announced $20 million for Public First Action on Feb. 12, 2026, and another $20 million on July 21. It says that its money can’t be used', 650, INK), ('to influence elections.', 650, INK),
                    ('The list has no order. Amodei wrote in January 2026: first the chips, then a legal framework at home. No paper shows that Congress followed a plan. Buchanan would', 480, SEC),
                    ('control the chips even without strong AI. Others in the debate spoke of China’s military, smuggling and the race. The bills named are examples, not all.', 480, SEC),
                    ('S. 6088 was made out of older bills, filed from April 2025 to August 2026.', 480, SEC),
                    ('Sources   Anthropic; govinfo.gov, all 17,706 House and Senate bills to Dec. 28, 2026; Congressional Record, H8133; cfr.org; NPR; darioamodei.com; the states’ laws.', 450, MUTE)):
        y += 66
        t(L, y, s, 48, w, c, width=RR-L)
    return im.crop((0, 0, W, int(y+60)))


def pictures():
    p = draw()
    yield 'CARD.png', p
    for w in (390, 1000):
        yield f'preview{w}.png', p.resize((w, round(p.height*w/W)), Image.Resampling.LANCZOS)


if __name__ == '__main__' and '--write' in sys.argv:
    for n, p in pictures():
        p.save(ROOT/n)
