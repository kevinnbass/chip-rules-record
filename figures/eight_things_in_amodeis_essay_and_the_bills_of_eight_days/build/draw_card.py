"""Draws CARD.png and two previews: eight things in Dario Amodei's essay of November 30, 2026 beside the words of the bills of the next eight days."""
import csv
import sys
from functools import lru_cache
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
ROOT = Path(__file__).resolve().parent.parent
W, H, L, RR = 3600, 5000, 100, 3500
PAPER, INK, SEC, MUTE, RULE, RUST, BLUE = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#b23a14', '#2b4a6f'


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

    def crop(x, y, name, wd, c=RULE):
        k = Image.open(ROOT/'images'/name).convert('RGB')
        k = k.resize((wd-52, round(k.height*(wd-52)/k.width)), Image.Resampling.LANCZOS)
        d.rectangle((x, y, x+wd, y+k.height+44), fill='#ffffff', outline=c, width=5)
        im.paste(k, (x+26, y+22))
        return y+k.height+44
    T, B, N = table('eight_things'), table('before_the_essay'), table('the_waiting_period')
    need((len(T), [r['the bill'].split()[0] for r in T]) == (8, ['California']*5+['defense']*3), 'the eight')
    need([r['days'] for r in N] == ['14', '60 to 90', '____'], 'the wait')
    t(L, 190, 'Anthropic’s CEO asked for eight things.', 200, 600, serif=True, width=RR-L)
    t(L, 390, 'Eight days later: eight for eight.', 200, 600, RUST, serif=True, width=RR-L)
    d.line((L, 450, RR, 450), fill=INK, width=4)
    t(L, 536, '60 Minutes: “... is there a definite link between things that you say in your essays and the way the lobbyists', 56, 500, SEC, width=RR-L-560)
    t(L, 610, 'who work for you operate in Washington, DC?”', 56, 500, SEC, width=RR-L-560)
    t(RR, 612, '“Yes.”', 170, 700, RUST, a='r', serif=True)
    d.line((L, 660, RR, 660), fill=INK, width=4)
    # the eight rows
    X1, X2, X3 = 250, 1900, 3170
    y = 760
    t(X1, y, 'The essay, November 30, 2026', 64, 780)
    t(X2, y, 'The bills', 64, 780)
    said = ['Companies should be required to complete risk assessments', 'The government should have the ability to block', 'employee-like access to embedded evaluators', 'set at perhaps 60 to 90 days initially',
            'moderate the rate at which AI capabilities advance', 'AI OVERWATCH', 'Chip Security', 'MATCH']
    law = ['Assess the frontier model for catastrophic risks', 'Cease research, development, assessment, use, or release', 'assign one or more embedded evaluators', 'during the first ____ days',
           'Limit the level or rate of advancement', 'shall require a license for the export', 'may be cited as the “Chip Security Act”', 'all deep ultraviolet immersion photolithography machines']
    y += 40
    for k, r in enumerate(T):
        c = RUST if k < 5 else BLUE
        if k in (0, 5):
            y += 26 if k else 0
            d.rectangle((L, y, RR, y+84), fill=c)
            t(L+30, y+60, ('Five rules for AI companies', 'Three chip bills for Congress')[k > 0], 54, 760, '#ffffff')
            t(X2, y+60, ('California, December 7', 'The House’s defense bill, December 8')[k > 0], 54, 760, '#ffffff')
            y += 84
        need(said[k] in r['the essay, November 30, 2026'] and law[k] in r["the bill's words"], 'words of row '+str(k+1))
        t(L+30, y+104, r['number'], 100, 800, c)
        t(X1, y+66, r['what'][0].upper()+r['what'][1:] if k != 5 else 'The AI OVERWATCH Act', 56, 760)
        if k < 5:
            t(X1, y+126, '“'+said[k]+'”', 48, 480, SEC, width=X2-X1-60)
        else:
            t(X1, y+126, ('who gets America’s best AI chips', 'chips must show where they are', 'the machines that make chips')[k-5], 48, 480, SEC, width=X2-X1-60)
        t(X2, y+66, '“'+law[k].replace('“', '‘').replace('”', '’')+'”', 52, 620, width=X3-X2-40)
        t(X2, y+126, r['the bill'].replace('California ', '').replace('defense bill, House text', 'section')+(', section ' if k < 5 else ' ')+r['section']+(', an emergency order' if k == 1 else ''), 44, 480, MUTE)
        p = r['Amodei on X, December 8, 2026']
        if p:
            n = p.split('(principle ')[1][0]
            need(n == r['number'], 'the number in the post on X')
            t(RR-20, y+66, '“principle '+n+' in', 46, 650, c, a='r')
            t(RR-20, y+122, 'my essay”', 46, 650, c, a='r')
        elif k == 4:
            t(RR-20, y+66, 'not in the', 46, 500, MUTE, a='r')
            t(RR-20, y+122, 'post on X', 46, 500, MUTE, a='r')
        else:
            t(RR-20, y+94, 'a version of it', 46, 500, MUTE, a='r')
        y += 160
        d.line((L, y, RR, y), fill=RULE, width=3)
    t(RR-20, 740, 'Amodei on X, Dec. 8', 46, 650, SEC, a='r')
    y += 50
    y = crop(L, y, 'essay_three_bills.png', RR-L, BLUE)+60
    d.line((L, y, RR, y), fill=INK, width=4)
    # left: how old the chip bills were; right: the wait
    mid = 1960
    t(L, y+92, 'The essay didn’t start it', 66, 760)
    from datetime import date
    D = [date.fromisoformat(r['day']) for r in B]
    a0, a1 = date(2025, 4, 1), date(2026, 12, 31)
    px = lambda q: L+20+(mid-L-180)*(q-a0).days/(a1-a0).days
    for k, lab in enumerate(('Chip Security', 'AI OVERWATCH', 'MATCH')):
        yy = y+210+k*105
        d.line((px(D[k]), yy, px(D[7]), yy), fill=BLUE, width=16)
        d.ellipse((px(D[k])-20, yy-20, px(D[k])+20, yy+20), fill=BLUE)
        t(px(D[k])+34 if k < 2 else px(D[k])-34, yy-34 if k < 2 else yy+16, lab+', filed '+D[k].strftime('%b. %Y').replace('May.', 'May'), 46, 600, BLUE, a='l' if k < 2 else 'r')
    d.line((px(D[6]), y+150, px(D[6]), y+455), fill=RUST, width=8)
    t(px(D[6])+20, y+510, 'the essay', 48, 700, RUST, a='r')
    t(L, y+510, 'All three on Anthropic’s lobbying reports since spring 2026', 46, 500, SEC, width=px(D[6])-L-260)
    need((B[4]['day'], B[5]['day'], len(B)) == ('2026-07-14', '2026-11-16', 8), 'before the essay')
    t(L, y+576, 'All three together in a Senate amendment since July 14, 2026', 46, 500, SEC, width=mid-L-90)
    t(L, y+680, 'California’s own report asked for outside checkers and a cap on Nov. 16', 46, 700, INK, width=mid-L-90)
    d.line((mid-60, y+40, mid-60, y+700), fill=RULE, width=4)
    t(mid, y+92, 'Still blank in California’s bill: the wait and the brake', 66, 760, width=RR-mid)
    for k, (lab, v) in enumerate((('Anthropic’s own trial', 14), ('The essay wants, at first', 60), ('The bill, days', None), ('The bill, computing cap', '%'))):
        yy = y+200+k*104
        t(mid, yy, lab, 50, 600, SEC)
        x0, u = mid+640, 7
        if v in (14, 60):
            d.rectangle((x0, yy-46, x0+v*u, yy+14), fill=RUST)
            if v == 60:
                d.rectangle((x0+60*u, yy-46, x0+90*u, yy+14), fill='#dc9c85')
            t(x0+(v if v < 60 else 90)*u+24, yy, '14 days' if v < 60 else '60–90', 54, 800)
        else:
            d.rectangle((x0, yy-46, x0+90*u, yy+14), outline=RUST, width=5)
            t(x0+90*u+24, yy, '____'+(v or ''), 54, 800)
    t(mid, y+614, 'Amodei: “We’ll be engaging with legislators directly over the coming weeks”', 48, 500, SEC, width=RR-mid)
    t(mid, y+680, 'and on 60 Minutes: “fundamentally, we like the idea behind these bills”', 48, 700, INK, width=RR-mid)
    y += 740
    d.line((L, y, RR, y), fill=INK, width=4)
    for k, s in enumerate(('No paper shows that Anthropic wrote these bills or that the essay caused them. Amodei wrote that it’s “too early for us to take a position” on California’s bills,',
                           'which would bind Anthropic, too. The Secure AI Project sponsors both, and the money of Jaan Tallinn, who led Anthropic’s first funding round, is behind an award',
                           'of $520,000 to it. The chip bills are versions of the acts in the essay. Both houses passed them later, in a bill of their own. OpenAI backs them and evaluators, too.')):
        t(L, y+68+k*62, s, 50, 500, SEC, width=RR-L)
    t(L, y+266, 'Sources   The essay; CBS News, December 13, 2026; Amodei on X; AB 1 and SB 27 as introduced; House text of Dec. 8, 2026; lda.gov; Survival and Flourishing Fund. The mark is ours.', 44, 450, MUTE, width=RR-L)
    return im.crop((0, 0, W, int(y+312)))


def pictures():
    im = draw()
    yield 'CARD.png', im
    for w in (390, 1000):
        yield f'preview{w}.png', im.resize((w, round(im.height*w/W)), Image.Resampling.LANCZOS)


if __name__ == '__main__' and '--write' in sys.argv:
    for n, p in pictures():
        p.save(ROOT/n)
        print(n, p.size)
