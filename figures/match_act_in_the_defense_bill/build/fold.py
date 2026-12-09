"""Fold a saved text into one searchable string, keeping where each piece came from.

Matching rule (the same for every text): lowercase, curly quotes straightened, then only a-z and 0-9 kept.
So spacing, line breaks, hyphens at line ends, punctuation and the doubled `` '' quotes of the
Congressional Record do not matter; every letter and digit does.

Three kinds of source file:
  html      a bill or Congressional Record page as served (govinfo.gov): script and style dropped,
            tags removed, entities decoded; a place is "line N" of the text left after that.
  billpdf   the House file: its text layer as made by `pdftotext -layout` (poppler); only the
            numbered lines of the bill are kept (a line of 20 to 40 spaces, a line number, a space,
            the text), so page heads, footers and stamps drop out; a place is "pPAGE:LINE", the PDF
            page and the bill's printed line number.
  pdf       any other PDF: its `pdftotext -layout` text layer, less the printed line number at the start of a line
            (5 or more spaces, 1 or 2 digits, then spaces or the line's end) and less the page furniture of a House
            draft (lines that begin "VerDate", "g:\\" or "G:\\", and the date stamp line "Month D, YYYY (H:MM"),
            so a sentence broken by a page end is joined; a place is "line N" of the text layer. Its scope `raw`
            is the text layer whole, furniture included (for the date stamp).
The raw text layer of the House file (stamps included) is also folded whole, for the date stamp.
"""
import bisect
import html as _html
import re


def norm(s):
    s = s.replace('‘', "'").replace('’', "'").replace('“', '"').replace('”', '"').lower()
    return re.sub(r'[^a-z0-9]', '', s)


class Folded:
    """A folded text: .n is the string; .place(i) names where offset i came from."""

    def __init__(self, n, starts, labels):
        self.n, self.starts, self.labels = n, starts, labels

    def place(self, i):
        return self.labels[bisect.bisect_right(self.starts, i) - 1]

    def find(self, q, lo=0, hi=None):
        hi = len(self.n) if hi is None else hi
        j = self.n.find(q, lo) if q else -1
        return j if 0 <= j and j + len(q) <= hi else -1


def _by_lines(lines):
    parts, starts, labels, pos = [], [], [], 0
    for label, text in lines:
        k = norm(text)
        if not k:
            continue
        starts.append(pos); labels.append(label); parts.append(k); pos += len(k)
    return Folded(''.join(parts), starts, labels)


def html_text(raw):
    t = re.sub(r'(?is)<(script|style)\b.*?</\1>', '', raw)
    t = re.sub(r'(?s)<[^>]+>', '', t)
    return _html.unescape(t)


def fold_html(raw):
    return _by_lines((f'line {i}', ln) for i, ln in enumerate(html_text(raw).split('\n'), 1))


FURNITURE = re.compile(r'^\s*(VerDate |[gG]:\\|[A-Z][a-z]+ \d{1,2}, \d{4} \(\d{1,2}:\d{2})')


def fold_pdf_layer(text, strip_numbers=True, drop_furniture=False):
    lines = text.split('\n')
    if strip_numbers:
        lines = [re.sub(r'^\s{5,}\d{1,2}(\s+|$)', '', ln) for ln in lines]
    if drop_furniture:
        lines = ['' if FURNITURE.match(ln) else ln for ln in lines]
    return _by_lines((f'line {i}', ln) for i, ln in enumerate(lines, 1))


def fold_bill_layer(text):
    out = []
    for p, page in enumerate(text.split('\f'), 1):
        for ln in page.split('\n'):
            m = re.match(r'^\s{20,40}(\d{1,2})\s(.*)$', ln)
            if m:
                out.append((f'p{p}:{int(m.group(1))}', m.group(2)))
    return _by_lines(out)


def section_span(f, num, nxt):
    """Offsets [a, z) of a section of the House file: from its heading "SEC. num." to the heading "SEC. nxt."."""
    a = f.n.find(norm(f'SEC. {num}.'))
    z = f.n.find(norm(f'SEC. {nxt}.'), a + 1) if a >= 0 else -1
    if a < 0 or z < 0 or f.n.count(norm(f'SEC. {num}.')) != 1:
        raise SystemExit(f'fold: section {num} not found once in the folded House text')
    return a, z


def sub_span(f, a, z, start, end):
    """Offsets [la, lz) inside [a, z): from the first `start` to the first `end` after it; each found once in [a, z)."""
    ns, ne = norm(start), norm(end)
    la = f.find(ns, a, z)
    lz = f.find(ne, la + 1, z) if la >= 0 else -1
    if la < 0 or lz < 0 or f.find(ns, la + 1, z) >= 0 or f.find(ne, lz + 1, z) >= 0:
        raise SystemExit(f'fold: "{start}" or "{end}" not found once in its section')
    return la, lz


def find_end(f, words, j, hi):
    """The offset just past the last fragment of `words` found from offset j (as find_words found them)."""
    k = j
    for fr in [norm(x) for x in words.split(' ... ') if norm(x)]:
        k = f.find(fr, k, hi) + len(fr)
    return k


def find_words(f, words, lo=0, hi=None, gap=400):
    """Find a quotation given as fragments joined by ' ... ', in order, each within `gap` folded characters of
    the one before. Returns the offset of the first fragment, or -1."""
    frags = [norm(x) for x in words.split(' ... ') if norm(x)]
    if not frags:
        return -1
    hi = len(f.n) if hi is None else hi
    start = lo
    while True:
        j = f.find(frags[0], start, hi)
        if j < 0:
            return -1
        k, ok = j + len(frags[0]), True
        for fr in frags[1:]:
            m = f.find(fr, k, hi)
            if m < 0 or m - k > gap:
                ok = False
                break
            k = m + len(fr)
        if ok:
            return j
        start = j + 1
