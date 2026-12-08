#!/usr/bin/env python3
"""Measure how far a rebuilt figure is from the figure held in this folder.

  python3 -I -B build/pixeldiff.py <rebuilt.png> <reference.png>
Prints three measures and the verdict:
  mad      mean absolute difference per channel, 0-255
  changed  share of pixels whose largest channel difference is more than 48
  corr64   correlation of the two pictures in grey at 64 x 64 (1.00000 = the same picture)
Tolerance: same size, mad <= 3.0, changed <= 0.04, corr64 >= 0.9995. It allows for a different font rasteriser or
browser build; it is never raised to make a build pass. Exit 0 within tolerance, 1 outside it.
"""
import sys

import numpy as np
from PIL import Image

TOL = dict(mad=3.0, changed=0.04, corr64=0.9995)


def main():
    r = Image.open(sys.argv[1]).convert("RGB")
    f = Image.open(sys.argv[2]).convert("RGB")
    if r.size != f.size:
        print(f"pixeldiff: OUTSIDE tolerance (size {r.size[0]} x {r.size[1]} against {f.size[0]} x {f.size[1]})")
        sys.exit(1)
    A = np.asarray(r, dtype=np.int16)
    B = np.asarray(f, dtype=np.int16)
    d = np.abs(A - B)
    mad = float(d.mean())
    changed = float((d.max(axis=2) > 48).mean())
    ga = np.asarray(r.convert("L").resize((64, 64), Image.BILINEAR), dtype=np.float64).ravel()
    gb = np.asarray(f.convert("L").resize((64, 64), Image.BILINEAR), dtype=np.float64).ravel()
    corr = float(np.corrcoef(ga, gb)[0, 1]) if ga.std() and gb.std() else (1.0 if (ga == gb).all() else 0.0)
    ok = mad <= TOL["mad"] and changed <= TOL["changed"] and corr >= TOL["corr64"]
    print(f"pixeldiff: mad {mad:.3f}; changed {changed:.5f}; corr64 {corr:.5f}; "
          + ("IDENTICAL PIXELS" if mad == 0 else ("WITHIN tolerance" if ok else "OUTSIDE tolerance")))
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
