"""Rebuild the card from this folder alone and compare it with the one held here.

    python3 -I -B build/reproduce.py --out DIR --fonts FONTDIR

Runs build/draw.py into DIR (a folder that must not hold a figure yet), which draws both views of the card; for each,
compares the rebuilt elements file with the one held here byte for byte and the rebuilt picture with the held one (byte
for byte, or else within the tolerance below), then runs build/check_figure.py on the rebuilt view; then
build/check_claims.py.
Tolerance when the bytes differ (another font rasteriser): the same size, a mean absolute difference per channel of
at most 3.0 and at most 4% of pixels changed by more than 48 in a channel; the rebuild then says so.
Last line "reproduce: PASS" or "reproduce: FAIL (...)".
"""
import argparse
import os
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import check_figure  # noqa: E402
import check_claims  # noqa: E402
import common  # noqa: E402


def pixel_compare(a, b):
    from PIL import Image, ImageChops
    ia, ib = Image.open(a).convert('RGB'), Image.open(b).convert('RGB')
    if ia.size != ib.size:
        return False, f'size {ib.size} is not {ia.size}'
    diff = ImageChops.difference(ia, ib)
    hist = diff.histogram()
    n = ia.size[0] * ia.size[1]
    mean = sum(sum(i * c for i, c in enumerate(hist[k * 256:(k + 1) * 256])) for k in range(3)) / (3 * n)
    big = ImageChops.lighter(ImageChops.lighter(*diff.split()[:2]), diff.split()[2]).point(lambda v: 255 if v > 48 else 0)
    share = big.histogram()[255] / n
    ok = mean <= 3.0 and share <= 0.04
    return ok, f'mean difference {mean:.3f}, {100 * share:.2f}% of pixels changed by more than 48'


def main(out, fonts):
    entry = common.ENTRY
    r = subprocess.run([sys.executable, '-I', '-B', os.path.join(entry, 'build/draw.py'), '--out', out, '--fonts', fonts])
    if r.returncode != 0:
        print(f'reproduce: FAIL (draw.py exit {r.returncode})')
        return False
    bad = []
    for view, (fig, els) in common.VIEWS.items():
        if open(os.path.join(out, els), 'rb').read() == open(os.path.join(entry, els), 'rb').read():
            print(f'{els}: same bytes')
        else:
            print(f'{els}: DIFFERS')
            bad.append(f'{els} differs')
        a, b = os.path.join(entry, fig), os.path.join(out, fig)
        if open(a, 'rb').read() == open(b, 'rb').read():
            print(f'{fig}: same bytes as the held figure')
        else:
            ok, why = pixel_compare(a, b)
            print(f"{fig}: not the same bytes; {why}; {'within' if ok else 'OUTSIDE'} the tolerance")
            if not ok:
                bad.append(f'{fig} outside the tolerance')
        if not check_figure.check(entry, os.path.join(out, els), os.path.join(out, fig), out=lambda s, v=view: print(f'view {v}: {s}')):
            bad.append(f'check_figure failed on view {view}')
    if not check_claims.check(entry):
        bad.append('claims failed')
    print('reproduce: PASS' if not bad else f'reproduce: FAIL ({"; ".join(bad)})')
    return not bad


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--out', required=True)
    ap.add_argument('--fonts', required=True)
    a = ap.parse_args()
    sys.exit(0 if main(a.out, a.fonts) else 1)
