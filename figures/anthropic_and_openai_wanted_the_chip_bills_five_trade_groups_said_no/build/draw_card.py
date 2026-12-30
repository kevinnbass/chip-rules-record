"""Draws CARD.png and two previews: what 24 companies and groups said about the three chip bills, why the two AI companies want them, the letter against them, and who lobbied on all three."""
import collections
import csv
import sys
from functools import lru_cache
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
ROOT = Path(__file__).resolve().parent.parent
W, H, L, RR = 3600, 5200, 100, 3500
PAPER, INK, SEC, MUTE, RULE, RUST, BLUE, PALE, MARK = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#b23a14', '#2b4a6f', '#d8d2c4', '#f6df8e'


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

    R, M = table('what_24_companies_and_groups_said'), table('iti_members_may_and_october')
    need(len(R) == 72 and sum(r['May 5, 2026'] == 'yes' for r in M) == 80 and [r['member on the list of ITI'] for r in M if r['October 2, 2026'] == 'no'] == ['Anthropic'], 'the tables')
    c = collections.Counter(r['side'] for r in R)
    need((c['yes'], c['no']) == (35, 20), 'the sides')

    def crop(name, x, y, width):
        y = int(y)
        with Image.open(ROOT/'build/crops'/name) as z:
            z = z.convert('RGB')
            h = round(z.height*width/z.width)
            z = z.resize((width-6, h-6), Image.Resampling.LANCZOS)
        d.rectangle((x, y, x+width, y+h), fill='#bdb6a6')
        im.paste(z, (x+3, y+3))
        return y+h

    t(L, 190, 'Anthropic and OpenAI wanted the chip bills.', 196, 600, serif=True, width=RR-L)
    t(L, 384, 'Five trade groups said no.', 196, 600, RUST, serif=True)
    t(L, 492, 'Three bills to keep AI chips and the machines that make them from China. In December the House passed a changed version, with more in it, 331 to 0.', 56, 450, SEC, width=RR-L)
    d.line((L, 536, RR, 536), fill=INK, width=4)
    y = 624
    t(L, y, '1  What each one said, on which day', 64, 780)
    X3, wd = (1330, 1620, 1910), 270
    y += 72
    for x, a, b in zip(X3, ('Chip sales', 'Tracking', 'Machines'), ('OVERWATCH', 'Chip Security', 'MATCH')):
        t(x+wd//2-5, y, a, 50, 720, INK, a='m')
        t(x+wd//2-5, y+50, b, 40, 500, SEC, a='m')
    y += 84
    COL = {'yes': BLUE, 'no': RUST, 'in between': '#d9b46a'}
    MON = ('Jan.', 'Feb.', 'March', 'April', 'May', 'June', 'July', 'Aug.', 'Sept.', 'Oct.', 'Nov.', 'Dec.')
    HEAD = {'asked for all three': 'Asked for all three', 'asked for some': 'Asked for some', 'said no': 'Said no', 'in between': 'In between'}
    top, last = y, ''
    for k in range(0, 72, 3):
        trio = R[k:k+3]
        need(len({r['name'] for r in trio}) == 1, 'three cells')
        if trio[0]['group on the card'] != last:
            last = trio[0]['group on the card']
            y += 66 if k else 44
            t(L, y, HEAD[last]+': '+str(sum(r['group on the card'] == last for r in R)//3), 60, 780, {'asked for all three': BLUE, 'asked for some': BLUE, 'said no': RUST, 'in between': '#8a6414'}[last])
            y += 18
        bold = trio[0]['name'] in ('Anthropic', 'OpenAI')
        name = {'Semiconductor Industry Association': 'Semiconductor Industry Assn.', 'Consumer Technology Association': 'Consumer Technology Assn.', 'Foundation for American Innovation': 'Foundation for American Innov.', 'Americans for Responsible Innovation': 'Americans for Responsible Innov.'}.get(trio[0]['name'], trio[0]['name'])
        z = t(L, y+54, name, 52, 800 if bold else 560, width=870)
        t(L+z+22, y+54, trio[0]['what it is'], 42, 450, MUTE, width=X3[0]-30-L-z-22)
        for x, r in zip(X3, trio):
            if r['side'] == 'no yes or no found':
                t(x+wd//2, y+54, '–', 52, 500, MUTE, a='m')
                continue
            d.rectangle((x, y+6, x+wd-10, y+72), fill=COL[r['side']])
            p = r['day'].split('-')
            lab = MON[int(p[1])-1]+(' '+str(int(p[2])) if len(p) == 3 else '')+('' if p[0] == '2026' else ', '+p[0][2:] if len(p) == 3 else '')
            lab = lab.replace(', 25', ' ’25')
            t(x+(wd-10)//2, y+55, lab, 42, 700, '#ffffff' if r['side'] != 'in between' else INK, a='m')
        y += 78
    y += 60
    x = L
    for s, k in (('yes', 'yes'), ('no', 'no'), ('for a part, or wants changes', 'in between')):
        d.rectangle((x, y-38, x+56, y+6), fill=COL[k])
        x += 76+t(x+76, y, s, 44, 550)+50
    t(x, y, '–  no yes or no found', 44, 550, SEC, width=2190-x)
    low = y+50
    x, rw = 2290, RR-2290
    y = 624
    d.line((2235, 580, 2235, low), fill=RULE, width=4)
    t(x, y, '2  Why do AI companies want it?', 64, 780, width=rw)
    y = para(x, y+110, 'To stay ahead of China. And to have time to slow down.', 84, rw, 600, RUST, lh=1.12)
    t(x, y+30, 'OpenAI, November 20, 2026', 50, 700)
    y = crop('openai.png', x, y+56, rw)
    t(x, y+96, 'Anthropic’s CEO, November 30, 2026', 50, 700)
    y = crop('amodei.png', x, y+122, rw)+70
    d.line((x, y, RR, y), fill=INK, width=4)
    t(x, y+90, '3  Why did trade groups say no?', 64, 780, width=rw)
    y = para(x, y+200, 'Tracking chips “would undermine American companies at a pivotal moment in America’s competition with China.”', 68, rw, 480, mark='would undermine American companies'.replace('would', '“would'))
    t(x, y+10, 'ITI, CCIA, CTA, TIA and USCIB, September 3, 2026', 46, 500, SEC, width=rw)
    y += 70
    d.line((x, y, RR, y), fill=INK, width=4)
    t(x, y+90, '4  Anthropic quit its lobby over this', 64, 780, width=rw)
    t(x, y+156, 'ITI, one of the five: its 80 members in May', 48, 500, SEC, width=rw)
    y += 196
    step = rw/20
    for k, r in enumerate([r for r in M if r['May 5, 2026'] == 'yes']):
        cx, cy = x+step*(k % 20)+step/2, y+step*(k//20)+step/2
        if r['October 2, 2026'] == 'yes':
            d.ellipse((cx-20, cy-20, cx+20, cy+20), fill='#a9a294')
        else:
            d.ellipse((cx-25, cy-25, cx+25, cy+25), fill=RUST)
    y += int(4*step)+70
    t(x, y, 'By October one of them was gone: Anthropic.', 54, 760, RUST, width=rw)
    y = para(x, y+74, 'It left “because of the broad consensus position of the ITI membership” that the three bills “should not advance in the NDAA”.', 50, rw, 480)
    t(x, y, 'ITI to Axios, September 8, 2026', 46, 500, SEC, width=rw)
    y += 40
    need(y < low+20, 'right column too long')
    y = low+20
    d.line((L, y, RR, y), fill=INK, width=4)
    t(L, y+80, 'The letter of the five trade groups, September 3, 2026, page 2', 54, 760)
    y = crop('iti.png', L, y+110, RR-L)+40
    for s, wt, col in (('The day is that of the words quoted on the page, not of the first time. All of it is about the older bills, before the final text came out on Dec. 20. Only the chip makers’ group spoke after it.', 450, SEC),
                     ('The five said no to adding the bills to the defense bill, and yes to rules with allies. A lobby’s word isn’t each member’s: OpenAI is on ITI’s list, too. ASML’s no is in Reuters’ words.', 450, SEC),
                     ('Sources: AI OVERWATCH Act, Chip Security Act, MATCH Act; the words of each one, by day and address, on the page; ITI’s lists of members, May 5 and Oct. 2, 2026; Axios, Sept. 8, 2026.', 450, MUTE)):
        y += 64
        t(L, y, s, 48, wt, col, width=RR-L)
    return im.crop((0, 0, W, int(y+56)))


def pictures():
    p = draw()
    yield 'CARD.png', p
    for w in (390, 1000):
        yield f'preview{w}.png', p.resize((w, round(p.height*w/W)), Image.Resampling.LANCZOS)


if __name__ == '__main__' and '--write' in sys.argv:
    for n, p in pictures():
        p.save(ROOT/n)
