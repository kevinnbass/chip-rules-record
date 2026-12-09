"""Draw the seven cards again and compare them with the ones held.

    python3 -I -B reproduce.py --out DIR --fonts FONTDIR

Runs draw_cards.py into DIR (a folder that must not hold the cards yet), compares each DIR/<page>/card_elements.tsv
with the held <page>/card_elements.tsv byte for byte, and each DIR/<page>/card.png with the held card.png (byte for
byte, or else within the tolerance below), then runs check_cards.py on the rebuilt cards.
Tolerance when the bytes differ (another font rasteriser): the same size, a mean absolute difference per channel of
at most 3.0 and at most 4% of pixels changed by more than 48 in a channel; the rebuild then says so.
Last line "reproduce: PASS (...)" or "reproduce: FAIL (...)".
"""
import argparse
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
CARDS = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import check_cards  # noqa: E402


def pixel_compare(a, b):
    from PIL import Image, ImageChops
    ia, ib = Image.open(a).convert('RGB'), Image.open(b).convert('RGB')
    if ia.size != ib.size:
        return False, f'size {ib.size} is not {ia.size}'
    diff = ImageChops.difference(ia, ib)
    hist = diff.histogram()
    n = ia.size[0] * ia.size[1]
    mean = sum(sum(i * c for i, c in enumerate(hist[k * 256:(k + 1) * 256])) for k in range(3)) / (3 * n)
    r, g, b2 = diff.split()
    big = ImageChops.lighter(ImageChops.lighter(r, g), b2).point(lambda v: 255 if v > 48 else 0)
    share = big.histogram()[255] / n
    return mean <= 3.0 and share <= 0.04, f'mean difference {mean:.3f}, {100 * share:.2f}% of pixels changed by more than 48'


def main(out, fonts):
    r = subprocess.run([sys.executable, '-I', '-B', os.path.join(HERE, 'draw_cards.py'), '--out', out, '--fonts', fonts])
    if r.returncode != 0:
        print(f'reproduce: FAIL (draw_cards.py exit {r.returncode})')
        return False
    rows = check_cards.read_tsv(os.path.join(HERE, 'card_strings.tsv'))
    pages = []
    for x in rows:
        if x['page'] not in pages:
            pages.append(x['page'])
    bad, same = [], 0
    for p in pages:
        el = open(os.path.join(out, p, 'card_elements.tsv'), 'rb').read() == open(os.path.join(CARDS, p, 'card_elements.tsv'), 'rb').read()
        a, b = os.path.join(CARDS, p, 'card.png'), os.path.join(out, p, 'card.png')
        if open(a, 'rb').read() == open(b, 'rb').read():
            png = 'same bytes'
            same += el
        else:
            ok, why = pixel_compare(a, b)
            png = f'not the same bytes; {why}; {"within" if ok else "OUTSIDE"} the tolerance'
            if not ok:
                bad.append(f'{p} card.png')
        if not el:
            bad.append(f'{p} card_elements.tsv')
        print(f'{p}: card_elements.tsv {"same bytes" if el else "DIFFERS"}; card.png {png}')
    _, elements, claims, sizes = check_cards.load(out)
    probs = check_cards.check(rows, elements, claims, sizes)
    for x in probs:
        print('PROBLEM', x)
    print(f'check_cards on the rebuilt cards: {"PASS" if not probs else "FAIL"}')
    if probs:
        bad.append('check_cards')
    if bad:
        print(f'reproduce: FAIL ({"; ".join(bad)})')
        return False
    print(f'reproduce: PASS ({same} of {len(pages)} cards identical to the byte)')
    return True


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--out', required=True)
    ap.add_argument('--fonts', required=True)
    a = ap.parse_args()
    sys.exit(0 if main(a.out, a.fonts) else 1)
