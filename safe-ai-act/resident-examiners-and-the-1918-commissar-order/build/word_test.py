#!/usr/bin/env python3
"""Scans EVERY file of a folder (default: this entry), this script included, for refused strings: local paths,
names of the folders the work was made in, a person's first name and working words. Text files are read as text;
every other file (images, fonts) is read byte by byte, so a path stored inside a binary file is found too. A folder
of compiled Python (a cache folder) or a compiled file anywhere in the folder is a hit of its own. Each count must be 0.
The refused patterns are put together from pieces below, so that no refused string stands in this file's own text.
Usage: python3 -I -B build/word_test.py [DIR]
       python3 -I -B build/word_test.py --control WORK_DIR   (WORK_DIR: a new folder; plants four faults in copies
       made there and shows that each is caught: a local path in a text file, a refused word in a copy of this
       script, a local path inside a copy of an image, and a compiled-Python cache folder)"""
import os, sys, re, shutil

ENTRY = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def j(*parts):
    return "".join(parts)


B = r"\b"
REFUSED = [
    j("/ho", "me/"), j("/m", "nt/"), j("/t", "mp/"), j("Down", "loads"), j("x_pa", "youts"), j("scratch", "pad"),
    j("lane_", "scratch"), j("XP", "AY"), j("dra", "fts/"), j("commis", "sars-r", r"\d"), j("R-", "0", r"\d"),
    j(B, "[0-9a-f]{8}", "-", "[0-9a-f]{4}", "-", "[0-9a-f]{4}"), j(B, "bc85", "9765", B),
    j(B, "super", "visor", B), j(B, "de", "sk", B), j(B, "la", "nes?", B), j(B, "Cla", "ude", B), j(B, "Op", "us", B),
    j(B, "Cod", "ex", B), j(B, "G", "PT", B), j(B, "Fab", "le", B), j("first", " line"), j("his", " side"),
    j(B, "oppo", "nents?", B), j(B, "tar", "gets?", B), j(B, "book", "marks?", B), j("long", " post"),
    j(B, "Kev", "in", B), j(B, "rou", "nd ?", r"\d"), j("BRI", "EF", r"\.md"), j("REPORT", "_DRAFT"),
    j("FOR_THE_", "SUPER"), j(B, "his", " frame", B),
    j(B, "rou", "nds?", B, r"(?!\(|,pad=)"), j(B, "bri", "efs?", B), j("the ", "la", "ne"),
]
TEXT = (".tsv", ".md", ".py", ".txt", ".sha256")
CACHE_DIR = j("__py", "cache__")
COMPILED = (j(".p", "yc"), j(".p", "yo"))


def scan(root):
    counts = {p: 0 for p in REFUSED}
    counts["compiled Python"] = 0
    hits = []
    nfiles = 0
    for d, ds, fs in os.walk(root):
        ds.sort()
        for x in ds:
            if x == CACHE_DIR:
                counts["compiled Python"] += 1
                hits.append("%s: a compiled-Python cache folder" % os.path.relpath(os.path.join(d, x), root))
        for f in sorted(fs):
            path = os.path.join(d, f)
            rel = os.path.relpath(path, root)
            nfiles += 1
            if f.endswith(COMPILED):
                counts["compiled Python"] += 1
                hits.append("%s: a compiled Python file" % rel)
            raw = open(path, "rb").read()
            t = raw.decode("utf-8", errors="replace") if f.endswith(TEXT) else raw.decode("latin-1")
            for p in REFUSED:
                n = len(re.findall(p, t, flags=re.I))
                if n:
                    counts[p] += n
                    hits.append("%s: pattern %d x%d" % (rel, REFUSED.index(p) + 1, n))
    return counts, hits, nfiles


def control(work):
    os.makedirs(work, exist_ok=True)
    caught = []
    # 1. a local path planted in a copy of a text file
    a = os.path.join(work, "c1"); os.makedirs(a, exist_ok=True)
    shutil.copy(os.path.join(ENTRY, "LIMITS.md"), os.path.join(a, "LIMITS.md"))
    with open(os.path.join(a, "LIMITS.md"), "a", encoding="utf-8") as fh:
        fh.write("\nplanted: " + "/" + "ho" + "me/someone/file.txt\n")
    caught.append(("local path in a text file", sum(scan(a)[0].values()) > 0))
    # 2. a refused word planted in a copy of this very script: the script scans itself
    b = os.path.join(work, "c2"); os.makedirs(b, exist_ok=True)
    src = open(os.path.abspath(__file__), encoding="utf-8").read()
    open(os.path.join(b, "word_test.py"), "w", encoding="utf-8").write(src + "\n# planted: the " + "super" + "visor\n")
    clean = os.path.join(work, "c2clean"); os.makedirs(clean, exist_ok=True)
    shutil.copy(os.path.abspath(__file__), os.path.join(clean, "word_test.py"))
    caught.append(("refused word in a copy of this script (the clean copy reads 0)",
                   sum(scan(b)[0].values()) > 0 and sum(scan(clean)[0].values()) == 0))
    # 3. a local path stored inside a binary file (a copy of the card with bytes added)
    c = os.path.join(work, "c3"); os.makedirs(c, exist_ok=True)
    data = open(os.path.join(ENTRY, "card.png"), "rb").read() + ("/" + "ho" + "me/someone/x.py").encode()
    open(os.path.join(c, "card.png"), "wb").write(data)
    caught.append(("local path inside a binary file", sum(scan(c)[0].values()) > 0))
    # 4. a compiled-Python cache folder holding a compiled file
    e = os.path.join(work, "c4", "build", CACHE_DIR); os.makedirs(e, exist_ok=True)
    open(os.path.join(e, "check_card.cpython-314" + COMPILED[0]), "wb").write(b"\x00\x01\x02\x03")
    caught.append(("compiled-Python cache folder", scan(os.path.join(work, "c4"))[0]["compiled Python"] > 0))
    for name, ok in caught:
        print("control %s: %s" % (name, "caught" if ok else "NOT CAUGHT"))
    n = sum(1 for _, ok in caught if ok)
    print("word test control: %d of %d planted faults caught" % (n, len(caught)))
    return n == len(caught)


def main():
    if len(sys.argv) > 2 and sys.argv[1] == "--control":
        sys.exit(0 if control(sys.argv[2]) else 1)
    root = sys.argv[1] if len(sys.argv) > 1 else ENTRY
    c, h, nf = scan(root)
    for i, p in enumerate(REFUSED):
        print("pattern %d\t%d" % (i + 1, c[p]))
    print("compiled Python\t%d" % c["compiled Python"])
    for x in h:
        print("HIT", x)
    print("word test: %d files, %d hits" % (nf, sum(c.values())))
    sys.exit(1 if sum(c.values()) else 0)


if __name__ == "__main__":
    main()
