"""Draws CARD.png and two previews: two papers of one day, the essay between them, what the lead over China is for, where Heritage and Anthropic agree, and Heritage Action's lobbying reports."""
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

    Q = {r['id']: r for r in table('the_words')}
    G, R = table('where_they_agree'), table('heritage_action_lobbying')
    flat = lambda s: ' '.join(s.replace('’', "'").replace('“', '"').replace('”', '"').split())

    def said(i, s):
        for part in s.split(' ... '):
            need(flat(part.strip()) in flat(Q[i]['words']), i+': '+part)
        return s

    def crop(name, x, y, width):
        with Image.open(ROOT/'build/crops'/name) as c:
            c = c.convert('RGB')
            h = round(c.height*width/c.width)
            c = c.resize((width-6, h-6), Image.Resampling.LANCZOS)
        d.rectangle((x, y, x+width, y+h), fill='#bdb6a6')
        im.paste(c, (x+3, y+3))
        return y+h

    t(L, 190, 'Heritage’s economists mock Anthropic’s', 196, 600, serif=True, width=RR-L)
    z = t(L, 384, 'plan. ', 196, 600, serif=True)
    t(L+z, 384, 'Its lobbyists push part of it.', 196, 600, RUST, serif=True, width=RR-L-z)
    t(L, 492, 'The plan: slow AI down at home, with a big lead over China. Heritage Action, the Heritage Foundation’s sister group, does the lobbying.', 56, 450, SEC, width=RR-L)
    d.line((L, 536, RR, 536), fill=INK, width=4)
    need({Q[k]['day'] for k in ('T1', 'T2', 'H1', 'H2', 'H3')} == {'2026-09-24'}, 'one day')
    y = 626
    t(L, y, '1  One day, two papers: September 24, 2026', 72, 780)
    half = 1660
    t(L, y+94, 'Two Heritage economists on Anthropic’s plan', 56, 700)
    t(L+half+80, y+94, 'Heritage Action to Congress, on the defense bill', 56, 700)
    a = crop('townhall.png', L, y+130, half)
    b = crop('action.png', L+half+80, y+130, half)
    y = max(a, b)+60
    d.line((L, y, RR, y), fill=INK, width=4)
    y += 90
    t(L, y, '2  Why the chips? From the plan that they mock', 72, 780)
    w = 2080
    e = crop('amodei.png', L, y+44, w)
    x = L+w+70
    t(x, y+96, 'Dario Amodei, CEO of Anthropic', 54, 760, width=RR-x)
    t(x, y+164, '“We Must Pace the Frontier”, Sept. 2026', 50, 500, SEC, width=RR-x)
    z = para(x, y+250, '“'+said('A7', 'we’ve always understood that they would be essential to any pacing.')+'”', 60, RR-x, 480, mark='essential to any pacing.”')
    d.line((x, z-10, RR, z-10), fill=RULE, width=3)
    t(x, z+66, 'And on November 30, 2026', 54, 760, width=RR-x)
    z = para(x, z+150, '“'+said('A4', 'I urge Congress to pass the bipartisan MATCH , AI OVERWATCH , and Chip Security acts').replace(' ,', ',')+' ...”', 60, RR-x, 480, mark='MATCH, AI OVERWATCH, and Chip Security')
    y = max(e, z)+50
    d.line((L, y, RR, y), fill=INK, width=4)
    y += 90
    t(L, y, '3  What is the lead over China for?', 72, 780)
    for x, big, who, i, s, m, c in ((L, 'To stay ahead', 'Heritage Action, June 2, 2026', 'H5', 'These bills are crucial to protect our national security and secure America’s lead in AI technology.', 'secure America’s lead in AI technology.”', INK),
                                 (L+half+80, 'To spend a part of it on going slower', 'Dario Amodei, November 30, 2026', 'A3', 'giving us a larger “buffer” that we can partially spend on building more slowly and carefully', 'we can partially spend on building more slowly and carefully', RUST)):
        t(x, y+110, big, 84, 640, c, serif=True, width=half)
        t(x, y+184, who, 50, 500, SEC)
        said(i, s)
        q = '“'+s+'”' if i == 'H5' else '“... '+s+' ...”'
        z = para(x, y+270, q, 64, half, 480, mark=m)
    y += 270+2*82+10
    d.line((L, y, RR, y), fill=INK, width=4)
    y += 90
    t(L, y, '4  They agree on China. They fight over the brakes.', 72, 780)
    t(1900, y+84, 'Heritage', 56, 760, a='m')
    t(2900, y+84, 'Anthropic’s CEO', 56, 760, RUST, a='m')
    y += 116
    WHO = ('both groups', 'think tank', 'two of its economists', 'two of its economists')
    for r, wh in zip(G, WHO):
        d.line((L, y, RR, y), fill=RULE, width=3)
        t(L, y+72, r['question'], 56, 620, width=1300)
        for cx, v, sub in ((1900, r['Heritage'], wh), (2900, r['Anthropic'], '')):
            col = '#2f6b4a' if v == 'yes' else RUST
            need(v in ('yes', 'no'), 'a mark')
            t(cx-20 if sub else cx, y+74, v.upper(), 62, 800, col, a='r' if sub else 'm')
            if sub:
                t(cx+14, y+72, sub, 52, 550, INK)
        y += 104
    d.line((L, y, RR, y), fill=INK, width=4)
    y += 90
    t(L, y, '5  Heritage Action asked for the bills before the plan was out', 72, 780, width=RR-L)
    F = table('heritage_action_asked_first')
    need([r['day'] for r in F[1:]] == ['2026-06-02', '2026-08-27', '2026-09', '2026-09-24', '2026-09-24', '2026-11-30', '2026-12-21'] and R[6]['chip bills it names'] == 'Remote Access Security Act', 'the days')
    STOPS = (('2024', INK, 'Heritage Action', 'lobbies on a bill on', 'renting chips to China'), ('June 2', INK, 'Heritage Action', 'campaigns for', 'the three bills'), ('August 27', INK, 'Heritage Action', 'and two others write', 'to the Speaker'),
             ('September', RUST, 'Amodei', 'publishes the plan', 'to slow down'), ('September 24', INK, 'Both, one day', 'economists: a moat', 'Action: keep the bills'), ('November 30', RUST, 'Amodei', 'asks for the three', 'bills by name'), ('December 21', INK, 'The House', 'passes a changed', 'version, 331 to 0'))
    step = (RR-L)/len(STOPS)
    d.line((L+20, y+76, RR-60, y+76), fill='#bdb6a6', width=8)
    for k, (day, c, a, b1, b2) in enumerate(STOPS):
        x = L+k*step
        d.ellipse((x+4, y+54, x+48, y+98), fill=c)
        t(x, y+166, day, 58, 780, c, width=step-20)
        t(x, y+232, a, 50, 650, width=step-20)
        t(x, y+294, b1, 48, 450, SEC, width=step-20)
        t(x, y+352, b2, 48, 450, SEC, width=step-20)
    y += 396
    d.line((L, y, RR, y), fill=INK, width=4)
    for s, wt, c in (('The column is signed by the two economists, not by the Foundation. We found no paper that says that Heritage wants the slowdown. It isn’t against all rules: in the summer', 480, SEC),
                     ('of 2025 the Foundation fought the halt on state AI laws (in March it had asked Congress to override state rules on large models), and it wants a duty of care where AI', 480, SEC),
                     ('reaches children. No gift from Anthropic or an AI safety donor to Heritage was found, but most of its donors can’t be seen by name.', 480, SEC),
                     ('Sources   Townhall; heritageaction.com; heritage.org, annual report 2025, comment of March 2025, policy book of May 2026; darioamodei.com; lda.gov; Congressional Record.', 450, MUTE)):
        y += 66
        t(L, y, s, 48, wt, c, width=RR-L)
    return im.crop((0, 0, W, int(y+60)))


def pictures():
    p = draw()
    yield 'CARD.png', p
    for w in (390, 1000):
        yield f'preview{w}.png', p.resize((w, round(p.height*w/W)), Image.Resampling.LANCZOS)


if __name__ == '__main__' and '--write' in sys.argv:
    for n, p in pictures():
        p.save(ROOT/n)
