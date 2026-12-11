#!/usr/bin/env python3
"""Writes or checks MANIFEST.sha256 (sha256, bytes, path of every file of the entry but ENTRY.md and the manifest).
Every file counts, a compiled-Python cache folder included: a file the manifest does not list is a mismatch.
Usage: python3 -I -B build/manifest.py write | check"""
import os, sys, hashlib
ENTRY = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKIP = {"MANIFEST.sha256", "ENTRY.md"}


def files():
    out = []
    for d, ds, fs in os.walk(ENTRY):
        ds.sort()
        for f in sorted(fs):
            rel = os.path.relpath(os.path.join(d, f), ENTRY)
            if rel not in SKIP:
                out.append(rel)
    return sorted(out)


def line(rel):
    b = open(os.path.join(ENTRY, rel), "rb").read()
    return "%s  %d  %s" % (hashlib.sha256(b).hexdigest(), len(b), rel)


mode = sys.argv[1] if len(sys.argv) > 1 else ""
if mode == "write":
    ls = [line(r) for r in files()]
    open(os.path.join(ENTRY, "MANIFEST.sha256"), "w", encoding="utf-8").write("\n".join(ls) + "\n")
    print("manifest written: %d files" % len(ls))
elif mode == "check":
    listed = [l.rstrip("\n") for l in open(os.path.join(ENTRY, "MANIFEST.sha256"), encoding="utf-8") if l.strip()]
    now = [line(r) for r in files()]
    bad = sorted(set(listed) ^ set(now))
    for b in bad:
        print("MISMATCH", b)
    print("manifest check: %d files listed, %d mismatches" % (len(listed), len(bad)))
    sys.exit(1 if bad else 0)
else:
    raise SystemExit("usage: manifest.py write|check")
