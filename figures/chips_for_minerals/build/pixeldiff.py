"""Measure how far a rebuilt figure is from the figure held in this folder.

  python3 -I build/pixeldiff.py <rebuilt.png> <held figure.png>
Prints three measures and the verdict:
  mad      mean absolute difference per channel, 0-255
  changed  share of pixels whose largest channel difference is more than 48
  corr64   correlation of the two pictures in grey at 64 x 64 (1.000 = the same picture)
Tolerance (for a machine whose browser or fonts draw text a pixel differently): same size, mad <= 3.0,
changed <= 0.04, corr64 >= 0.9995. A picture with one block of 1/64 of its area painted over must fall outside it
(the repository's test ladder checks that it does). Exit 0 within tolerance, 1 outside it.
"""
import sys

import numpy as np
from PIL import Image

TOL = dict(mad=3.0, changed=0.04, corr64=0.9995)


def main():
    a = Image.open(sys.argv[1]).convert("RGB")
    b = Image.open(sys.argv[2]).convert("RGB")
    if a.size != b.size:
        print(f"OUTSIDE tolerance: sizes differ {a.size} {b.size}")
        return 1
    A = np.asarray(a, dtype=np.int16)
    B = np.asarray(b, dtype=np.int16)
    d = np.abs(A - B)
    mad = float(d.mean())
    changed = float((d.max(axis=2) > 48).mean())
    ga = np.asarray(a.convert("L").resize((64, 64), Image.BILINEAR), dtype=np.float64).ravel()
    gb = np.asarray(b.convert("L").resize((64, 64), Image.BILINEAR), dtype=np.float64).ravel()
    corr = 1.0 if np.array_equal(ga, gb) else float(np.corrcoef(ga, gb)[0, 1])
    ok = mad <= TOL["mad"] and changed <= TOL["changed"] and corr >= TOL["corr64"]
    print(f"{'within' if ok else 'OUTSIDE'} tolerance: mad {mad:.3f} changed {changed:.5f} corr64 {corr:.5f}")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
