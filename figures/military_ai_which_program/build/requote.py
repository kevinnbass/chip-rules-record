"""Find every word the record quotes again in the saved page it names.

  python3 -I -B build/requote.py --saved <folder> [--plant]
  python3 -I -B build/requote.py --saved-map <tsv of source_id, text_path> [--plant]
Fetch each address of sources.tsv into one folder first, saving it as <source_id>.<ext>; for a PDF also save its
text layer as <source_id>.txt (for example with pdftotext -layout), which is then read instead. HTML is read with its
tags removed (the data of JSON script blocks is kept; other scripts and styles are dropped). Each piece of a record row's `words` (pieces are separated by ' ¦ ') must be found after quotes,
dashes, case and spacing are normalised (spacing ignored entirely for Chinese text). With --plant, a copy of every
piece with one word changed must NOT be found. A page fetched today may differ from the copy read (its sha256 is
reported beside the one sources.tsv gives). Last line: "requote: PASS (...)" or "requote: FAIL (...)".
"""
import argparse
import csv
import hashlib
import html
import re
import sys
from pathlib import Path

ENTRY = Path(__file__).resolve().parent.parent
TR = str.maketrans({"‘": "'", "’": "'", "“": '"', "”": '"', "–": "-", "—": "-",
                    "−": "-", " ": " ", " ": " ", " ": " "})


def norm(s):
    return " ".join(s.translate(TR).replace("``", '"').replace("''", '"').casefold().split())


def tight(s):
    return re.sub(r"\s+", "", norm(s))


def read(path):
    with open(path, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f, delimiter="\t", quoting=csv.QUOTE_NONE))


def page_text(path):
    raw = Path(path).read_bytes()
    t = raw.decode("utf-8", errors="replace")
    if path.suffix.lower() in (".html", ".htm") or "<html" in t[:2000].lower():
        t = re.sub(r"(?is)<script\b[^>]*type=\"application/(?:ld\+)?json\"[^>]*>(.*?)</script>", r" \1 ", t)
        t = re.sub(r"(?is)<(script|style)\b.*?</\1>", " ", t)
        t = html.unescape(re.sub(r"<[^>]+>", " ", t))
    return t


def plant(piece):
    w = re.findall(r"[A-Za-z]{4,}", piece)
    if w:
        return piece.replace(w[0], w[0][::-1] + "x", 1)
    return piece + "乙乙" if re.search(r"[一-鿿]", piece) else piece + " 7777"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--saved")
    ap.add_argument("--saved-map")
    ap.add_argument("--plant", action="store_true")
    a = ap.parse_args()
    sources = {r["source_id"]: r for r in read(ENTRY / "sources.tsv")}
    paths = {}
    if a.saved_map:
        paths = {r["source_id"]: Path(r["text_path"]) for r in read(a.saved_map)}
    elif a.saved:
        for p in sorted(Path(a.saved).iterdir()):
            sid = p.stem
            if sid in sources and (sid not in paths or p.suffix == ".txt"):
                paths[sid] = p
    found = missing = planted_found = 0
    texts = {}
    for r in read(ENTRY / "record/rows.tsv"):
        sid = r["source_id"]
        if sid not in paths:
            print(f"NOT FOUND {r['row_id']}: no saved copy of {sid}")
            missing += 1
            continue
        if sid not in texts:
            t = page_text(paths[sid])
            texts[sid] = (norm(t), tight(t))
            print(f"read {sid}: sha256 {hashlib.sha256(paths[sid].read_bytes()).hexdigest()[:16]} "
                  f"(sources.tsv gives {sources[sid]['sha256_of_saved_copy'][:16]} for the copy first read)")
        n, t2 = texts[sid]
        for piece in r["words"].split(" ¦ "):
            if norm(piece) in n or tight(piece) in t2:
                found += 1
            else:
                missing += 1
                print(f"NOT FOUND {r['row_id']} in {sid}: {piece[:100]!r}")
            if a.plant:
                p = plant(piece)
                if norm(p) in n or tight(p) in t2:
                    planted_found += 1
                    print(f"PLANT FOUND {r['row_id']}: {p[:100]!r}")
    ok = missing == 0 and planted_found == 0
    tail = f"; {planted_found} changed copies found (must be 0)" if a.plant else ""
    print(f"requote: {'PASS' if ok else 'FAIL'} ({found} pieces found, {missing} not found{tail})")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
