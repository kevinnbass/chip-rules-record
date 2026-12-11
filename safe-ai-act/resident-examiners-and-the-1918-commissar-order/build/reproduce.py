#!/usr/bin/env python3
"""Rebuilds the card and elements.tsv into OUT_DIR and compares each with the sha256 in MANIFEST.sha256.
Usage: python3 -I -B build/reproduce.py OUT_DIR   (OUT_DIR: an empty or new folder). Prints one line per file and a verdict."""
import os, sys, subprocess, hashlib
ENTRY = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if len(sys.argv) != 2:
    raise SystemExit("usage: reproduce.py OUT_DIR")
out = os.path.abspath(sys.argv[1])
want = {}
for line in open(os.path.join(ENTRY, "MANIFEST.sha256"), encoding="utf-8"):
    h, n, path = line.rstrip("\n").split("  ", 2)
    want[path] = h
subprocess.run([sys.executable, "-I", "-B", os.path.join(ENTRY, "build", "build_card.py"), out], check=True, stdout=subprocess.DEVNULL)
bad = 0
for f in ("card.png", "elements.tsv"):
    got = hashlib.sha256(open(os.path.join(out, f), "rb").read()).hexdigest()
    same = got == want.get(f)
    bad += not same
    print("%s %s" % (f, "same bytes as MANIFEST.sha256" if same else "DIFFERS (%s)" % got))
print("reproduce: %s" % ("byte for byte" if not bad else "%d file(s) differ" % bad))
sys.exit(1 if bad else 0)
