"""Draws CARD.png and two previews: a man's own words on what follows the chip controls, a bill, and what the public answered."""
import csv, sys
from collections import Counter
from functools import lru_cache
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
ROOT = Path(__file__).resolve().parent.parent
W, H, L, R = 3000, 3750, 86, 2914
paper, ink, sec, muted, rule = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0'
rust, yellow, soft = '#9a3e20', '#ffeb89', '#efeadf'


def table(n):
    with (ROOT/'tables'/(n+'.tsv')).open(encoding='utf8') as f:
        return list(csv.DictReader(f, delimiter='\t'))


def need(ok, what):
    if not ok:
        raise ValueError(what)


@lru_cache(None)
def font(n, w, serif):
    f = ImageFont.truetype(ROOT/'build/fonts'/('newsreader.woff2' if serif else 'inter.woff2'), n)
    f.set_variation_by_axes([w, 48] if serif else [24, w])
    return f


def draw():
    im = Image.new('RGB', (W, H), paper)
    g = ImageDraw.Draw(im)
    boxes = []
    words = ' '.join(r['words'] for r in table('the_words'))

    def text(x, y, s, n, w=550, c=ink, serif=False, align='l', limit=None):
        while True:
            f = font(n, w, serif)
            b = g.textbbox((x, y), s, font=f, anchor=align+'s')
            if not limit or b[2]-b[0] <= limit:
                break
            n -= 1
        need(n >= 40 and b[0] >= 0 and b[1] >= 0 and b[2] <= W and b[3] <= H, 'text bounds '+s+str(n))
        for o in boxes:
            need(b[2] <= o[0] or b[0] >= o[2] or b[3] <= o[1] or b[1] >= o[3], 'overlap '+s)
        boxes.append(b)
        g.text((x, y), s, font=f, anchor=align+'s', fill=c)
        return b

    def line(y, c=ink, width=4):
        g.line((L, y, R, y), fill=c, width=width)

    def quote(x, y, s, n, wide, mark=(), gap=1.22):
        """a quotation, checked against the table, set word by word, the marked part on yellow"""
        need(s in words, 'not in the table: '+s)
        f = font(n, 520, True)
        s = '“'+s+'”'
        hot = [(s.index(m), s.index(m)+len(m)) for m in mark]
        lines, at = [[]], 0
        cur = 0
        for w in s.split(' '):
            i = s.index(w, at)
            at = i+len(w)
            z = g.textlength(w, font=f)
            if cur and cur+z > wide:
                lines.append([])
                cur = 0
            lines[-1].append((w, cur, z, any(a <= i < b or a < i+len(w) <= b for a, b in hot)))
            cur += z+g.textlength(' ', font=f)
        for k, l in enumerate(lines):
            yy = y+round(k*n*gap)
            for a, (w, xx, z, h) in enumerate(l):
                if h:
                    to = l[a+1][1] if a+1 < len(l) and l[a+1][3] else xx+z+4
                    g.rectangle((x+xx-4, yy-round(n*.8), x+to, yy+round(n*.27)), fill=yellow)
            box = (x, yy-round(n*.6), x+l[-1][1]+l[-1][2], yy)
            for o in boxes:
                need(box[2] <= o[0] or box[0] >= o[2] or box[3] <= o[1] or box[1] >= o[3], 'overlap '+l[0][0])
            boxes.append(box)
            for w, xx, z, h in l:
                g.text((x+xx, yy), w, font=f, anchor='ls', fill=ink)
        return y+round((len(lines)-1)*n*gap)
    text(L, 160, 'The chip controls were step one.', 160, 650, ink, True, limit=R-L)
    text(L, 326, 'Open-source AI is step two.', 160, 650, rust, True, limit=R-L)
    text(L, 410, 'Chris McGuire helped write Biden’s chip controls. Open models are AI that anybody can download. This is what McGuire says.', 50, 500, sec, limit=R-L)
    line(446)
    # the question
    y = 536
    text(L, y, 'A podcast of the Council on Foreign Relations, March 25, 2026', 50, 700)
    text(L, y+84, 'The host', 46, 640, sec)
    e = quote(470, y+84, 'it seems to me that an important US objective, which has never been embraced really by either the Biden team or the current one, would be to get serious about limiting open source. I guess the threshold question is, do you agree with that?', 58, R-470-10, ('get serious about limiting open source',))
    text(L, e+112, 'McGuire', 46, 640, rust)
    quote(470, e+118, 'I do.', 110, 700, ('I do.',))
    text(860, e+108, '... and then, a few minutes later:', 48, 520, sec)
    # two steps
    y = e+176
    mid = 1524
    h = 760
    g.rounded_rectangle((L, y, mid-24, y+h), 26, fill=soft)
    g.rounded_rectangle((mid+24, y, R, y+h), 26, fill='#f3e3d8')
    text(L+44, y+92, 'Step one: China', 72, 740)
    text(mid+68, y+92, 'Step two: America', 72, 740, rust)
    a = quote(L+44, y+190, 'the first step is making sure that we maintain the lead and that the countries also that are developing those open source models struggle to do so.', 66, mid-24-L-88, ('the first step',))
    need(a < y+440, 'step one too long')
    b = quote(mid+68, y+190, 'if we believe this is actually such a big international security issue and also domestic security issue, then we should have our own laws to regulate that domestically.', 66, R-mid-112, ('if we believe', 'we should have our own laws to regulate that domestically.'))
    need(b < y+h-20, 'step two too long')
    text(L+44, y+510, 'What is the lead good for? (July 31)', 46, 640, sec)
    quote(L+44, y+584, 'it buys the United States the time and space it needs to develop smart regulations that do not hinder innovation', 56, mid-24-L-88, ('the time and space it needs to develop smart regulations',))
    text(mid+68, y+584, 'What is “that”? Open source.', 46, 640, sec)
    y += h+100
    text(L, y, 'How it goes on', 72, 730)
    text(R, y, 'The bill: Rep. Rob Menendez, H.R. 11453. A commission of five, three votes are enough.', 47, 520, sec, align='r')
    rows = [('May 14', 'McGuire on X', 'If the United States is (correctly) concerned about non-state actors obtaining powerful models, at some point the United States must restrict what AI capabilities can and cannot be open-sourced.', ('(correctly)', 'must restrict'), ink),
            ('July 31', 'McGuire, the Council', 'export controls that prohibit U.S. AI chips globally from being used to run Chinese models', ('prohibit U.S. AI chips globally from being used to run Chinese models',), ink),
            ('October 16', 'McGuire on X, on safety tests', 'open-weight models are exempt right now. But it’s only a matter of time until that changes. It is total nonsense to require US models to go through safety testing, but let Chinese models be completely unregulated.', ('only a matter of time',), ink),
            ('December 15', 'House bill, in an emergency', 'temporarily suspending deployment or distribution of model weights', ('suspending', 'distribution of model weights'), rust)]
    y += 40
    for when, who, s, mark, c in rows:
        g.line((L, y, R, y), fill=rule, width=3)
        text(L, y+62, when, 52, 720, c)
        text(L, y+112, who, 42, 520, sec, limit=560)
        z = quote(700, y+66, s, 58, R-700, mark)
        if when == 'July 31':
            text(700, z+78, 'These rules', 46, 520, sec)
            z = quote(975, z+78, 'would not apply to U.S. open-weight models', 58, R-975, ('would not apply to U.S. open-weight models',))
        y = max(y+138, z+42)
    y += 6
    line(y)
    # the public
    C = Counter(r['answer'] for r in table('the_334_comments') if r['from'] == 'a person' or r['from'] == 'person')
    n = sum(C.values())
    free, limit = C['leave them open'], C['a binding limit']
    need((n, free, limit) == (243, 169, 19), 'comments '+str(C))
    text(L, y+90, f'And the public? Of {n} people who wrote, {free} said: leave them open. {limit}: a limit.', 72, 730, limit=R-L)
    text(L, y+150, 'The Commerce Department asked in 2024 about limits on powerful open models. One dot is one person’s comment.', 47, 520, sec, limit=R-L)
    x0, y0, step, r, per = L+16, y+206, 34.6, 13, 81
    order = [ink]*free+['#b9b4a8']*(n-free-limit)+[rust]*limit
    for i, c in enumerate(order):
        x, yy = x0+(i % per)*step, y0+(i//per)*36
        g.ellipse((x-r, yy-r, x+r, yy+r), fill=c)
    y = y0+3*36+34
    for x, c, s in ((L, ink, f'leave them open: {free}'), (L+760, '#b9b4a8', f'no clear side, or wait: {n-free-limit}'), (L+1680, rust, f'a binding limit: {limit}')):
        g.ellipse((x, y-28, x+26, y-2), fill=c)
        text(x+42, y, s, 48, 660, rust if c == rust else ink)
    y += 44
    line(y)
    text(L, y+58, 'McGuire doesn’t call it a ban: “nobody in Washington is currently pushing to ban open-weight models” (July 31).', 48, 640, limit=R-L)
    text(L, y+112, 'He expects “the same pre-release safety regulations as closed frontier models.” The bill bars “a categorical ban” in its part on testing.', 45, 520, sec, limit=R-L)
    text(L, y+162, 'Sources   Council on Foreign Relations; X; H.R. 11453, sections 204 and 302; docket NTIA-2023-0009, every comment read twice.', 43, 500, muted, limit=R-L)
    end = y+190
    need(end <= H, 'too high '+str(end))
    print('end', end) if '--write' in sys.argv else None
    return im.crop((0, 0, W, end))


def pictures():
    im = draw()
    yield 'CARD.png', im
    for w in (390, 1000):
        yield f'preview{w}.png', im.resize((w, round(im.height*w/W)), Image.Resampling.LANCZOS)


if __name__ == '__main__':
    if '--write' in sys.argv:
        for n, i in pictures():
            i.save(ROOT/n)
