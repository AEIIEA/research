#!/usr/bin/env python3
"""Check that each look of a note has the author's words, all of them, in order. Standard library only.

  python3 -I compare_words.py SOURCE_HTML ADDITIONS_JSON OUT_FOLDER REPORT_MD
  python3 -I compare_words.py selftest SOURCE_HTML ADDITIONS_JSON OUT_FOLDER REPORT_MD

It reads the author's page itself, with its own reader (it shares no code with build_looks.py), and takes
the words of pages p1 to p9 in order. A word is a run of letters and digits; capital letters count;
punctuation, spaces and line ends do not. From those words and the rules below it works out, word for word,
what each look must contain, and compares that with what the look does contain:

  the PDF        note.traditional.pdf    read with pdftotext from the PDF itself, page by page
  the plain copy note.md
  the web page   note.web.html           also compared byte for byte once the marked added blocks are out
  (and note.traditional.html, the page the PDF is printed from, as a help in finding where a fault is)

The only differences it accepts (every other one is listed with its words and place, and the exit code is 1):

  ADDED    words that stand in ADDITIONS_JSON, each in its one place; section and subsection numbers;
           page numbers and the mock-up mark at the foot of each PDF page; a table's heading row printed
           again where the table runs over a page; in the plain copy, the block of facts at the top,
           Figure 1 given as numbers (worked out here from the drawing), and the run's label at the start
           of each row of the turn table
  DROPPED  the running header and the footer of each of the nine pages (but the first page's footer line
           with the draft's status is kept); the word "By" before the author's name; the lead word of the
           scope paragraph when a heading takes its place; in the plain copy, the lettering inside the
           drawing; the four filter buttons, the count line and the link back to the top of the web page's
           evidence section
  MOVED    the status line, up into the title block; the opening line and the paragraphs after it, up
           into the Summary; each page's small line, from above its heading to below it; Figure 1's
           title, from above the drawing to below it

The web page's added blocks are read more strictly than a page of text, because a block can put words in
front of a reader without holding them as text:

  - words in aria-label, title, alt and placeholder count as words, and must stand in ADDITIONS_JSON;
  - an added style may not write text: a "content" that is not empty is a fault, and so is a link to
    another file (url, @import);
  - an added script must be one this check knows by its SHA-256 (KNOWN_SCRIPTS below). A script can write
    any word, and this check cannot follow what a script does. So a changed script fails until a person
    has read it and put its fingerprint here.

What it cannot see: a change that touches only punctuation or spacing. The web page is also compared byte
for byte, so there even that is caught. It does not look at colours; check_contrast.py does.
"""
import collections, difflib, hashlib, json, os, re, shutil, subprocess, sys, tempfile, unicodedata
from html.parser import HTMLParser

PAGES = ["p%d" % n for n in range(1, 10)]
VOID = {"br", "meta", "link", "img", "hr", "input"}
ADD_START, ADD_END = "<!-- looks:added:start -->", "<!-- looks:added:end -->"
WORD = re.compile(r"[^\W_]+")

# The scripts the web look may add, each by the SHA-256 of the whole block from <script> to </script>.
# Read the script before adding its fingerprint: it must put no word in front of a reader.
KNOWN_SCRIPTS = {
    "2ed07f0892e16fb6b222d3a6b59a8f1e13daf022b9a0887318f842efd18f3789":
        "sets the theme the reader chose, makes the dark and light switch work, and makes the two boxes "
        "under the author's name open and close; holds no word a reader sees (read 21 Dec 2026)",
}
READ_OUT = ("aria-label", "aria-description", "aria-placeholder", "aria-valuetext", "aria-roledescription",
            "title", "alt", "placeholder", "label")
Tok = collections.namedtuple("Tok", "w page zone block table run para")


def words(text):
    return WORD.findall(unicodedata.normalize("NFKC", text))


# ---------------------------------------------------------------- reading a page

class Scan(HTMLParser):
    """Walks an HTML file and keeps every visible word of p1..p9 and of the index section,
    with the place it stood in: page, kind of place (zone), which block of the page, which table."""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.stack = []                 # (tag, classes, id)
        self.toks = []
        self.page = None
        self.sec_at = None              # where the open section sits in the stack
        self.block = 0
        self.blocks = {}                # (page, block number) -> (tag, classes)
        self.table = 0
        self.footspan = -1
        self.lead = False               # inside the bold lead word of the first page's scope paragraph
        self.block_has_words = False
        self.run = None
        self.para = 0                   # paragraphs of the index section, counted
        self.in_para = 0                # the one that is open now, or 0
        self.turn_paras = set()         # index paragraphs that hold a turn reference
        self.rects, self.circles, self.labels = [], [], []   # the drawing
        self.pending_label = None
        self.all_words = []             # every visible word of the whole body, for a plain page

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        cls = set((a.get("class") or "").split())
        if tag == "section" and self.page is None and a.get("id") in PAGES + ["index"]:
            self.page, self.sec_at, self.footspan = a.get("id"), len(self.stack), -1
        elif self.page is not None:
            depth = len(self.stack) - self.sec_at          # 1 = child of the section
            top = self.stack[self.sec_at + 1][0] if depth >= 2 else None
            new_block = (self.page == "index" and depth == 1) or (self.page != "index" and depth == 2 and top == "main")
            if new_block and tag not in VOID:
                self.block += 1
                self.blocks[(self.page, self.block)] = (tag, cls)
                self.block_has_words = False
            if tag == "table":
                self.table += 1
            if top == "footer" and tag == "span" and depth == 2:
                self.footspan += 1
            kind = self.blocks.get((self.page, self.block), (None, set()))
            if tag == "b" and not self.block_has_words and self.page == "p1" and kind[0] == "p" and "source" in kind[1]:
                self.lead = True
            if self.page == "index":
                if tag == "details":
                    self.run = a.get("id")
                if tag == "p":
                    self.para += 1
                    self.in_para = self.para
                if tag == "span" and "mono" in cls and self.in_para:
                    self.turn_paras.add(self.in_para)
        if tag == "rect":
            self.rects.append((float(a["x"]), float(a["y"]), float(a["width"]), float(a["height"]), a.get("fill")))
        elif tag == "circle":
            self.circles.append((float(a["cx"]), float(a["cy"])))
        elif tag == "text" and a.get("text-anchor") == "start":
            self.pending_label = float(a["y"])
        if tag not in VOID:
            self.stack.append((tag, cls, a.get("id")))

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)
        if tag not in VOID:
            self.handle_endtag(tag)

    def handle_endtag(self, tag):
        for i in range(len(self.stack) - 1, -1, -1):
            if self.stack[i][0] == tag:
                del self.stack[i:]
                break
        else:
            return
        if tag == "b":
            self.lead = False
        if tag == "p":
            self.in_para = 0
        if tag == "details":
            self.run = None
        if self.page is not None and len(self.stack) <= self.sec_at:
            self.page = self.sec_at = None

    def has(self, tag=None, cls=None, ident=None):
        return any((tag is None or t == tag) and (cls is None or cls in c) and (ident is None or i == ident)
                   for t, c, i in self.stack[(self.sec_at or 0):])

    def zone(self):
        tags = [t for t, _, _ in self.stack]
        if "script" in tags or "style" in tags or ("svg" in tags and "title" in tags) or "head" in tags:
            return None                                  # not visible
        if self.page is None:
            return "outside"
        if "svg" in tags:
            return "svg"
        if self.page == "index":
            if self.blocks.get((self.page, self.block), ("",))[0] == "a":
                return "navlink"                         # the link back to the top, at the foot of the section
            return "filters" if self.has(ident="filters") else "status" if self.has(ident="status") else "index"
        top = self.stack[self.sec_at + 1][0] if len(self.stack) > self.sec_at + 1 else None
        if top == "header":
            return "header"
        if top == "footer":
            return "footer%d" % self.footspan
        if self.has(cls="eyebrow"):
            return "eyebrow"
        for tag, name in (("h1", "title"), ("h2", "h2"), ("h3", "h3"), ("figcaption", "figcaption"), ("thead", "thead")):
            if self.has(tag):
                return name
        if self.has("p", "byline"):
            return "byline"
        if self.has("p", "deck"):
            return "deck"
        if self.has("figure"):
            return "guide" if self.has(cls="guide") else "figtitle" if self.has(cls="cap") else "body"
        return "scopelead" if self.lead else "body"

    def handle_data(self, data):
        z = self.zone()
        if z is None:
            return
        ws = words(data)
        self.all_words += ws
        if self.pending_label is not None and z == "svg" and data.strip():
            self.labels.append((self.pending_label, data.strip()))
            self.pending_label = None
        if z == "outside":
            return
        in_table = self.table if any(t == "table" for t, _, _ in self.stack) else 0
        for w in ws:
            self.toks.append(Tok(w, self.page, z, self.block, in_table, self.run, self.in_para if self.page == "index" else 0))
        if ws:
            self.block_has_words = True


class AddedScan(HTMLParser):
    """Reads one added block of the web page. Keeps, in order, every word a reader can meet: text, and the
    attributes a browser shows or reads out. Keeps each style and each script whole, to be judged apart."""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.words, self.styles, self.scripts, self.faults = [], [], [], []
        self.inside = None
        self.buf = []

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag in ("style", "script"):
            self.inside, self.buf = tag, []
            if tag == "script" and (a.get("src") is not None or len(a) > 0):
                self.faults.append("an added script with attributes (%s); only a plain <script> is known" % ", ".join(sorted(a)))
            return
        for k, v in attrs:
            if k in READ_OUT and v:
                self.words += words(v)
            if k == "style" and v:
                self.styles.append(v)
            if k.startswith("on"):
                self.faults.append("an added element with a script in its %s attribute" % k)
        if tag in ("iframe", "object", "embed", "img", "link", "meta", "input", "textarea", "select", "svg", "template", "slot"):
            self.faults.append("an added <%s>; the rules for added blocks do not cover it" % tag)
        if tag == "details":
            self.faults.append("an added <details>; the page's own filter buttons hide and count every <details>")

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)
        if tag in ("style", "script"):
            self.handle_endtag(tag)

    def handle_endtag(self, tag):
        if tag == self.inside:
            (self.styles if tag == "style" else self.scripts).append("".join(self.buf))
            self.inside = None

    def handle_data(self, data):
        if self.inside:
            self.buf.append(data)
        else:
            self.words += words(data)


def style_faults(css):
    """An added style may colour and place things. It may not write text or fetch a file."""
    out = []
    plain = re.sub(r"/\*.*?\*/", "", css, flags=re.S)
    for m in re.finditer(r"(?<![\w-])content\s*:\s*([^;}]*)", plain, flags=re.I):
        v = m.group(1).strip()
        if v not in ('""', "''", "none", "normal"):
            out.append(("a style that writes text: content:%s" % v[:60], max(1, len(words(v)))))
    for m in re.finditer(r"url\s*\(|@import|\\[0-9a-fA-F]|expression\s*\(", plain, flags=re.I):
        out.append(("a style that fetches a file or hides a character: %s" % plain[m.start():m.start() + 40], 1))
    return out


def scan(text):
    s = Scan()
    s.feed(text)
    s.close()
    return s


def figure_numbers(s):
    """Figure 1 as numbers, worked out here from the drawing: for each row of squares, how many there are,
    how many are in the second colour, and which hold a white dot."""
    fills = collections.Counter(r[4] for r in s.rects)
    main = fills.most_common(1)[0][0]
    ys = sorted({r[1] for r in s.rects})
    labels = [t for _, t in sorted(s.labels)]
    if len(labels) != len(ys):
        raise SystemExit("the drawing has %d rows of squares and %d row labels" % (len(ys), len(labels)))
    rows = []
    for y, label in zip(ys, labels):
        row = sorted(r for r in s.rects if r[1] == y)
        stops = sorted(i + 1 for i, r in enumerate(row) for cx, cy in s.circles
                       if r[0] <= cx <= r[0] + r[2] and r[1] <= cy <= r[1] + r[3])
        rows.append((label, len(row), sum(1 for r in row if r[4] != main), stops))
    return rows


# ---------------------------------------------------------------- what each look must contain

class Expected:
    """The words a look must have, in order. Each word carries where it came from: a number is the place of
    a word of the author's page; a text is the name of the rule that adds the word."""

    def __init__(self, src, add):
        self.src, self.add = src, add
        self.seq = []                                   # (word, origin)
        self.used = set()
        self.dropped = collections.OrderedDict()        # rule -> list of source places
        self.moved = collections.OrderedDict()          # rule -> number of words
        self.added = collections.OrderedDict()          # rule -> number of words

    def put(self, text, rule):
        ws = words(str(text))
        self.seq += [(w, rule) for w in ws]
        self.added[rule] = self.added.get(rule, 0) + len(ws)

    def take(self, places, moved=None):
        for i in places:
            if i in self.used:
                raise SystemExit("a word of the page was asked for twice: place %d" % i)
            self.used.add(i)
            self.seq.append((self.src.toks[i].w, i))
        if moved:
            self.moved[moved] = self.moved.get(moved, 0) + len(places)

    def drop(self, places, rule):
        self.used.update(places)
        self.dropped.setdefault(rule, []).extend(places)

    def sel(self, page, zone=None, block=None):
        return [i for i, t in enumerate(self.src.toks) if t.page == page and (zone is None or t.zone == zone)
                and (block is None or t.block == block)]


def expected_for(src, add, look, mock):
    """look is 'paper' (the PDF), 'paper-html' (the page it is printed from) or 'plain' (the copy for agents)."""
    E, T = Expected(src, add), src.toks
    plain = look == "plain"
    if mock and look == "paper-html":
        E.put(add["mock_mark"], "the mock-up mark")
    # ---- the title block
    if not plain:
        E.put(add["runhead"], "additions: the line at the head of the first page")
    E.take(E.sel("p1", "title"))
    by = E.sel("p1", "byline")
    if by and T[by[0]].w == "By":
        E.drop(by[:1], 'the word "By" before the author\'s name')
        by = by[1:]
    E.take(by)
    E.put(add["affiliation"], "additions: affiliation")
    E.put(add["dateline"], "additions: date line")
    E.take(E.sel("p1", "footer0"), "the status line, from the first page's footer up to the title block")
    E.put(add["summary"]["heading"], "additions: the heading over the summary")
    deck = E.sel("p1", "deck")
    E.take(deck, "the opening line and the paragraphs after it, up into the summary")
    b = T[deck[0]].block
    for k in range(1, int(add["summary"]["paragraphs_after_the_opening_line"]) + 1):
        if src.blocks.get(("p1", b + k)) != ("p", set()):
            raise SystemExit("page 1: the block %d after the opening line is not a plain paragraph" % k)
        E.take(E.sel("p1", block=b + k), "the opening line and the paragraphs after it, up into the summary")
    for l in add["labels"]:
        E.put(l["name"], "additions: the labels")
        E.put(l["text"], "additions: the labels")
    E.put(add["first_page_foot"], "additions: the note at the foot of the title block")
    # ---- the nine sections
    for page in PAGES:
        n = int(page[1:])
        E.put(n, "section and subsection numbers")
        h2 = E.sel(page, "h2")
        if h2 and words(add["sections"][page]) == [T[i].w for i in h2]:
            E.take(h2)
        else:
            E.put(add["sections"][page], "additions: a section title the page does not have")
            if h2:
                E.drop(h2, "a page's own heading, where the additions file gives another")
        E.take(E.sel(page, "eyebrow"), "each page's small line, from above its heading to below it")
        E.drop(E.sel(page, "header"), "the running header of each page")
        E.drop([i for i in E.sel(page) if T[i].zone.startswith("footer") and i not in E.used], "the footer of each page")
        sub, last_block, last_table = 0, None, 0
        rest = [i for i in E.sel(page) if i not in E.used]
        figure_done = set()
        for i in rest:
            t = T[i]
            if i in E.used:
                continue
            kind = src.blocks.get((page, t.block), (None, set()))
            if t.block != last_block:
                last_block = t.block
                if kind[0] == "h3":
                    sub += 1
                    E.put("%d.%d" % (n, sub), "section and subsection numbers")
                if kind[0] == "p" and "source" in kind[1] and page == "p1" and add.get("scope_heading", "").strip():
                    E.put(add["scope_heading"], "additions: the heading over the scope paragraph")
                if kind[0] == "div" and "stats" in kind[1] and add["table_captions"].get("p1_figures_in_boxes", "").strip():
                    E.put(add["table_captions"]["p1_figures_in_boxes"], "additions: captions for tables that have none")
                if kind[0] == "figure" and t.block not in figure_done:
                    figure_done.add(t.block)
                    svg = E.sel(page, "svg", t.block)
                    if plain:
                        ac = add["agent_copy"]
                        E.put(ac["figure_table_note"], "additions: words round Figure 1 as numbers")
                        for h in ac["figure_table_headers"]:
                            E.put(h, "additions: words round Figure 1 as numbers")
                        for label, turns, after, stops in figure_numbers(src):
                            edge = turns - after
                            E.put("%s %d %d %d %d" % (label, turns, edge, after, turns), "Figure 1 as numbers, worked out by this check from the drawing")
                            for part in ([x for x in stops if x <= edge], [x for x in stops if x > edge]):
                                if part:
                                    E.put(" ".join(str(x) for x in part), "Figure 1 as numbers, worked out by this check from the drawing")
                                else:
                                    E.put(ac["none_word"], "additions: words round Figure 1 as numbers")
                        E.drop(svg, "the lettering inside the drawing (the plain copy gives the drawing as numbers)")
                    else:
                        E.take(svg)
                    E.put(add["figure_key_lead"], "additions: the word before the figure's key")
                    E.take(E.sel(page, "guide", t.block))
                    E.take(E.sel(page, "figtitle", t.block), "Figure 1's title, from above the drawing to below it")
                    E.take(E.sel(page, "figcaption", t.block))
                    left = [j for j in E.sel(page, block=t.block) if j not in E.used]
                    if left:
                        raise SystemExit("the figure holds words this check has no rule for")
                    continue
            if t.table and t.table != last_table:
                last_table = t.table
                before = src.blocks.get((page, t.block - 1), (None, set()))
                key = {"p3": "p3_table", "p6": "p6_table"}.get(page)
                if "cap" not in before[1] and key and add["table_captions"].get(key, "").strip():
                    E.put(add["table_captions"][key], "additions: captions for tables that have none")
            if t.zone == "scopelead" and add.get("scope_heading", "").strip():
                E.drop([i], "the lead word of the scope paragraph, where a heading takes its place")
                continue
            E.take([i])
    left = [i for i, t in enumerate(T) if t.page in PAGES and i not in E.used]
    if left:
        raise SystemExit("words of the page this check has no rule for, first at place %d (%s)" % (left[0], T[left[0]].w))
    if not plain:
        return E
    # ---- the plain copy also carries the web page's evidence section
    ac = add["agent_copy"]
    E.put(ac["index_heading"], "additions: words round the turn table")
    E.put(ac["index_note"], "additions: words round the turn table")
    ix = [i for i, t in enumerate(T) if t.page == "index"]
    E.drop([i for i in ix if T[i].zone == "filters"], "the filter buttons of the web page's evidence section")
    E.drop([i for i in ix if T[i].zone == "status"], "the count line under the filter buttons")
    E.drop([i for i in ix if T[i].zone == "navlink"], "the link back to the top, at the foot of the evidence section")
    E.take([i for i in ix if T[i].zone == "index" and T[i].run is None])
    runs = []
    for i in ix:
        if T[i].run and T[i].run not in runs:
            runs.append(T[i].run)
    for r in runs:
        E.take([i for i in ix if T[i].run == r and T[i].para not in src.turn_paras])
    for h in ac["index_table_headers"]:
        E.put(h, "additions: words round the turn table")
    for r in runs:
        paras = []
        for i in ix:
            if T[i].run == r and T[i].para in src.turn_paras and T[i].para not in paras:
                paras.append(T[i].para)
        for p in paras:
            E.put(r, "the run's label at the start of each row of the turn table")
            E.take([i for i in ix if T[i].run == r and T[i].para == p],
                   "each run's turn references, from under the run into one table")
    left = [i for i in ix if i not in E.used]
    if left:
        raise SystemExit("words of the evidence section this check has no rule for, first: %s" % T[left[0]].w)
    return E


# ---------------------------------------------------------------- what each look does contain

def pdf_pages(pdf):
    r = subprocess.run(["pdftotext", "-raw", "-enc", "UTF-8", pdf, "-"], capture_output=True)
    if r.returncode != 0:
        raise SystemExit("pdftotext could not read the PDF")
    pages = r.stdout.decode("utf-8").split("\f")
    if pages and not pages[-1].strip():
        pages.pop()
    return pages


def pdf_words(page_texts, add):
    """Takes the furniture off the foot of each page (the page number, and the mock-up mark if it is there).
    Returns the words, where each page starts, whether the mark was there, and what was taken off."""
    mark = words(add["mock_mark"])
    out, starts, faults, numbers, marks = [], [], [], 0, 0
    marked = []
    for n, text in enumerate(page_texts, 1):
        ws = words(text)
        if ws and ws[-1] == str(n):
            ws.pop()
            numbers += 1
        else:
            faults.append("PDF page %d does not end with its page number" % n)
        if mark and ws[-len(mark):] == mark:
            del ws[-len(mark):]
            marks += len(mark)
            marked.append(True)
        else:
            marked.append(False)
        starts.append(len(out))
        out += ws
    if any(marked) and not all(marked):
        faults.append("the mock-up mark is on some PDF pages and not on others")
    return out, starts, all(marked) and bool(marked), {"page numbers": numbers, "the mock-up mark on each page": marks}, faults


def md_parts(text):
    """Front matter and body of the plain copy; the body with the addresses of its links taken out."""
    m = re.match(r"---\n(.*?)\n---\n", text, re.S)
    if not m:
        raise SystemExit("the plain copy does not open with a block of facts between two lines of ---")
    body = text[m.end():]
    body = re.sub(r"\]\((?:[^()\s]|\([^()\s]*\))*\)", "]", body)
    return m.group(1), body


# ---------------------------------------------------------------- comparing

def compare(E, actual, page_starts=None, theads=None):
    """Lines up what must be there with what is there. Returns the faults, and the words explained by the
    one rule that depends on where a page ends: a table's heading row printed again."""
    exp = [w for w, _ in E.seq]
    sm = difflib.SequenceMatcher(None, exp, actual, autojunk=False)
    faults, repeated = [], 0
    T = E.src.toks
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == "equal":
            continue
        if tag == "insert" and page_starts and theads:
            ok = False
            for table, head in theads.items():
                if j2 - j1 != len(head):
                    continue
                for ps in page_starts[1:]:
                    near = [E.seq[k][1] for k in (i1 - 1, i1) if 0 <= k < len(E.seq)]
                    in_table = all(isinstance(o, int) and T[o].table == table for o in near)
                    if j1 - len(head) <= ps <= j1 and actual[ps:ps + len(head)] == head and in_table:
                        ok = True
            if ok:
                repeated += j2 - j1
                continue
        where = "at the very start"
        if i1 > 0:
            o = E.seq[i1 - 1][1]
            where = ("after source page %s, block %d" % (T[o].page, T[o].block)) if isinstance(o, int) else "after words added by rule: " + o
        if page_starts:
            where += "; PDF page %d" % (sum(1 for s in page_starts if s <= j1) or 1)
        faults.append({"kind": {"replace": "different words", "delete": "words missing", "insert": "words not accounted for"}[tag],
                       "where": where, "before": " ".join(exp[max(0, i1 - 6):i1]),
                       "expected": " ".join(exp[i1:i2]), "found": " ".join(actual[j1:j2]),
                       "count": max(i2 - i1, j2 - j1)})
    return faults, repeated


def sha(path):
    return hashlib.sha256(open(path, "rb").read()).hexdigest()


def check_all(source, additions, out):
    """Checks every look in the folder. Returns a list of results, one for each look."""
    add = json.load(open(additions, encoding="utf-8"))
    src_text = open(source, encoding="utf-8").read()
    src = scan(src_text)
    T = src.toks
    n_pages = sum(1 for t in T if t.page in PAGES)
    n_index = sum(1 for t in T if t.page == "index")
    theads = {}
    for t in T:
        if t.zone == "thead":
            theads.setdefault(t.table, []).append(t.w)
    results = []

    def result(name, file, E, actual, faults, extra_added=None, notes=None, n_source=n_pages):
        added = collections.OrderedDict(E.added) if E else collections.OrderedDict()
        for k, v in (extra_added or {}).items():
            if v:
                added[k] = added.get(k, 0) + v
        results.append({"name": name, "file": file, "source": n_source, "output": actual,
                        "added": added, "dropped": collections.OrderedDict((k, len(v)) for k, v in (E.dropped.items() if E else [])),
                        "moved": E.moved if E else {}, "faults": faults, "notes": notes or [],
                        "unexplained": sum(f.get("count", 1) for f in faults)})

    # ---- the PDF
    pdf = os.path.join(out, "note.traditional.pdf")
    pages = pdf_pages(pdf)
    actual, starts, mock, furniture, faults = pdf_words(pages, add)
    faults = [{"kind": "page furniture", "where": f, "before": "", "expected": "", "found": "", "count": 1} for f in faults]
    E = expected_for(src, add, "paper", mock)
    f2, repeated = compare(E, actual, starts, theads)
    furniture["a table's heading row printed again where the table runs over a page"] = repeated
    total_pdf_words = len(actual) + furniture["page numbers"] + furniture["the mock-up mark on each page"]
    result("The PDF", "note.traditional.pdf", E, total_pdf_words, faults + f2, furniture,
           ["%d pages; the mock-up mark is %s" % (len(pages), "on every page" if mock else "on no page")])

    # ---- the page the PDF is printed from
    path = os.path.join(out, "note.traditional.html")
    if os.path.isfile(path):
        E = expected_for(src, add, "paper-html", mock)
        got = scan(open(path, encoding="utf-8").read()).all_words
        f, _ = compare(E, got)
        result("The page the PDF is printed from", "note.traditional.html", E, len(got), f)

    # ---- the plain copy
    path = os.path.join(out, "note.md")
    front, body = md_parts(open(path, encoding="utf-8").read())
    E = expected_for(src, add, "plain", mock)
    got = words(body)
    f, _ = compare(E, got)
    notes = []
    has_mark = any(l.startswith("#") and words(l) == words(add["mock_mark"]) for l in front.split("\n"))
    if has_mark != mock:
        f.append({"kind": "mock-up mark", "where": "the block of facts at the top", "before": "", "expected":
                  "the mark" if mock else "no mark", "found": "the mark" if has_mark else "no mark", "count": 1})
    title = " ".join(t.w for t in T if t.zone == "title")
    m = re.search(r'^title: "(.*)"$', front, re.M)
    if not m or words(m.group(1)) != words(title):
        f.append({"kind": "block of facts", "where": "title", "before": "", "expected": title, "found": m.group(1) if m else "", "count": 1})
    for key, name in (("pdf_sha256", "note.traditional.pdf"), ("web_page_sha256", "note.web.html")):
        m = re.search(r"^\s*%s: ([0-9a-f]{64})$" % key, front, re.M)
        real = sha(os.path.join(out, name))
        if not m or m.group(1) != real:
            f.append({"kind": "block of facts", "where": key, "before": "", "expected": real,
                      "found": m.group(1) if m else "none", "count": 1})
        else:
            notes.append("%s in the block of facts is the fingerprint of %s in this folder" % (key, name))
    result("The plain copy", "note.md", E, len(got) + len(words(front)), f,
           {"the block of facts at the top (not part of the note's text)": len(words(front))}, notes, n_pages + n_index)

    # ---- the web page
    path = os.path.join(out, "note.web.html")
    web = open(path, encoding="utf-8").read()
    stripped = re.sub(re.escape(ADD_START) + r".*?" + re.escape(ADD_END), "", web, flags=re.S)
    f, notes = [], []
    if stripped.encode("utf-8") == src_text.encode("utf-8"):
        notes.append("with the marked added blocks taken out, the file is the author's page byte for byte (%d bytes)" % len(src_text.encode("utf-8")))
    else:
        k = next((i for i, (a, b) in enumerate(zip(stripped, src_text)) if a != b), min(len(stripped), len(src_text)))
        f.append({"kind": "bytes differ from the author's page", "where": "character %d" % k, "before": src_text[max(0, k - 40):k],
                  "expected": src_text[k:k + 60], "found": stripped[k:k + 60], "count": 1})
    blocks = re.findall(re.escape(ADD_START) + r"(.*?)" + re.escape(ADD_END), web, flags=re.S)
    w = add["web"]
    Ew = Expected(src, add)
    block_words, n_scripts, n_styles = [], 0, 0
    for bl in blocks:
        A = AddedScan()
        A.feed(bl)
        A.close()
        block_words += A.words
        for msg in A.faults:
            f.append({"kind": "added block", "where": "the web page", "before": "", "expected": "", "found": msg, "count": 1})
        for css in A.styles:
            n_styles += 1
            for msg, n in style_faults(css):
                f.append({"kind": "added style", "where": "the web page", "before": "", "expected": "no text from a style",
                          "found": msg, "count": n})
        for js in A.scripts:
            n_scripts += 1
            h = hashlib.sha256(("<script>" + js + "</script>").encode("utf-8")).hexdigest()
            if h not in KNOWN_SCRIPTS:
                f.append({"kind": "added script", "where": "the web page", "before": "", "expected": "a script this check knows",
                          "found": "a script with SHA-256 %s, which no one has read and listed in KNOWN_SCRIPTS" % h, "count": 1})
    notes.append("the added blocks hold %d style and %d script; the script is one this check knows by its fingerprint; "
                 "no style writes text" % (n_styles, n_scripts) if not any(x["kind"] in ("added style", "added script") for x in f)
                 else "the added blocks hold %d style and %d script" % (n_styles, n_scripts))
    web_mock = any('class="lk-banner"' in bl for bl in blocks)
    if web_mock:
        Ew.put(add["mock_mark"], "the mock-up mark")
    SWITCH = "additions: the dark and light switch, at the top of the page"
    Ew.put(w["theme_switch"]["group_label"], SWITCH)
    for o in w["theme_switch"]["options"]:
        Ew.put(o["label"], SWITCH)
    for fm in w["formats"]:
        Ew.put(fm["label"], "additions: the row of formats")
    Ew.put(w["labels_dropdown_summary"], "additions: the labels drop-down")
    for l in add["labels"]:
        Ew.put(l["name"], "additions: the labels drop-down")
        Ew.put(l["text"], "additions: the labels drop-down")
    Ew.put(w["edition_dropdown_summary"], "additions: the edition drop-down")
    Ew.put(w["edition_dropdown_body"], "additions: the edition drop-down")
    f += compare(Ew, block_words)[0]
    if web_mock != mock:
        f.append({"kind": "mock-up mark", "where": "the web page", "before": "", "expected": "the mark" if mock else "no mark",
                  "found": "the mark" if web_mock else "no mark", "count": 1})
    # the words of p1..p9 as a reader of the web page gets them, against the author's
    wscan = scan(web)
    got = [t.w for t in wscan.toks if t.page in PAGES]
    by_end = max(i for i, t in enumerate(T) if t.zone == "byline")
    inside = [x for x in Ew.seq if x[1] not in ("the mock-up mark", SWITCH)]
    Ew2 = Expected(src, add)
    Ew2.seq = [(t.w, i) for i, t in enumerate(T) if t.page in PAGES and i <= by_end] + inside + \
              [(t.w, i) for i, t in enumerate(T) if t.page in PAGES and i > by_end]
    f += compare(Ew2, got)[0]
    Ew.dropped, Ew.moved = collections.OrderedDict(), {}
    result("The web page", "note.web.html", Ew, len(got) + (len(words(add["mock_mark"])) if web_mock else 0) + Ew.added[SWITCH], f, None,
           notes + ["the row of formats and the two boxes sit directly under the author's name; the switch and the "
                    "mock-up mark sit at the top of the page; nothing is dropped or moved",
                    "the switch's group label is not printed on the page; a screen reader reads it out, so it is counted"])
    return results, {"pages": n_pages, "index": n_index, "mock": mock, "src": src}


# ---------------------------------------------------------------- the report

def write_report(path, results, info, source, extra=""):
    L = ["# Word check of the three looks", "",
         "Source: `%s` (SHA-256 `%s`)." % (os.path.basename(source), sha(source)), "",
         "A word is a run of letters and digits; capitals count; punctuation and spacing do not. "
         "The author's pages p1 to p9 hold **%d** words a reader can see; the screen-only evidence section holds %d more."
         % (info["pages"], info["index"]), ""]
    src = info["src"]
    heads = collections.OrderedDict()
    for t in src.toks:
        if t.zone == "header" or t.zone.startswith("footer"):
            heads.setdefault((t.page, t.zone), []).append(t.w)
    ok_all = all(r["unexplained"] == 0 for r in results)
    L += ["**Result: %s.**" % ("every difference is explained by a rule" if ok_all else "NOT PASSED: there are differences no rule explains"), ""]
    L += ["| Look | Words in source | Words in output | Added by rule | Dropped by rule | Moved by rule | Unexplained |",
          "| --- | --- | --- | --- | --- | --- | --- |"]
    for r in results:
        L.append("| %s (`%s`) | %d | %d | %d | %d | %d | **%d** |" % (r["name"], r["file"], r["source"], r["output"],
                 sum(r["added"].values()), sum(r["dropped"].values()), sum(r["moved"].values()), r["unexplained"]))
    L.append("")
    for r in results:
        L += ["## %s" % r["name"], ""]
        a, d = sum(r["added"].values()), sum(r["dropped"].values())
        L.append("Words in source %d, less %d dropped by rule, plus %d added by rule, makes %d. Words in the output: %d. %s"
                 % (r["source"], d, a, r["source"] - d + a, r["output"],
                    "The sum agrees." if r["source"] - d + a == r["output"] else "The sum does not agree."))
        L.append("")
        for n in r["notes"]:
            L.append("- " + n)
        for title, group in (("Added", r["added"]), ("Dropped", r["dropped"]), ("Moved (same words, another place)", r["moved"])):
            if group:
                L += ["", "%s:" % title, ""] + ["- %d words: %s" % (v, k) for k, v in group.items()]
        L += ["", "Unexplained: **%d**" % r["unexplained"], ""]
        for f in r["faults"][:40]:
            L.append("- %s, %s. After the words \"%s\": expected \"%s\", found \"%s\"." % (f["kind"], f["where"], f["before"], f["expected"], f["found"]))
        if len(r["faults"]) > 40:
            L.append("- and %d more" % (len(r["faults"]) - 40))
        L.append("")
    L += ["## The running headers and footers left out of the paper and the plain copy", ""]
    for (page, zone), ws in heads.items():
        kept = page == "p1" and zone == "footer0"
        L.append("- %s %s: %s%s" % (page, "header" if zone == "header" else "footer", " ".join(ws),
                 " (KEPT: this is the status line, moved to the title block)" if kept else ""))
    L += ["", extra]
    open(path, "w", encoding="utf-8").write("\n".join(L).rstrip("\n") + "\n")


def run_check(source, additions, out, report):
    results, info = check_all(source, additions, out)
    write_report(report, results, info, source)
    for r in results:
        print("%-34s source %5d  output %5d  added %4d  dropped %4d  unexplained %d" %
              (r["name"], r["source"], r["output"], sum(r["added"].values()), sum(r["dropped"].values()), r["unexplained"]))
    bad = sum(r["unexplained"] for r in results)
    print("PASSED" if bad == 0 else "NOT PASSED: %d words no rule explains; see %s" % (bad, report))
    return 0 if bad == 0 else 1


# ---------------------------------------------------------------- the check checked

def in_text(s, k):
    """True when place k of an HTML or Markdown file is in running text, not inside a tag, a link or a style."""
    return s.rfind("<", 0, k) <= s.rfind(">", 0, k) and s.rfind("](", 0, k) <= s.rfind(")", 0, k) \
        and s.rfind("<style", 0, k) <= s.rfind("</style", 0, k) and s.rfind("<svg", 0, k) <= s.rfind("</svg", 0, k)


def change_one_word(s, start):
    for m in re.finditer(r"(?<= )[a-z]{7,}(?= )", s):
        if m.start() > start and in_text(s, m.start()) and m.group(0) != m.group(0)[::-1]:
            return s[:m.start()] + m.group(0)[::-1] + s[m.end():], m.group(0), m.group(0)[::-1]
    raise SystemExit("selftest: found no word to change")


def delete_one_sentence(s, start):
    for m in re.finditer(r"(?<=[.?!] )[A-Z][a-z]+ [^.?!<>|\[\]\n`*&]{30,200}[.?!] (?=[A-Z])", s):
        if m.start() > start and in_text(s, m.start()):
            return s[:m.start()] + s[m.end():], m.group(0).strip()
    raise SystemExit("selftest: found no sentence to delete")


def swap_two_sentences(s, start):
    one = r"[A-Z][a-z]+ [^.?!<>|\[\]\n`*&]{30,200}[.?!] "
    for m in re.finditer(r"(?<=[.?!] )(%s)(%s)(?=[A-Z])" % (one, one), s):
        if m.start() > start and in_text(s, m.start()):
            return s[:m.start()] + m.group(2) + m.group(1) + s[m.end():], m.group(1).strip(), m.group(2).strip()
    raise SystemExit("selftest: found no two sentences to swap")


def selftest(source, additions, out, report):
    here = os.path.dirname(os.path.abspath(__file__))
    tmp = tempfile.mkdtemp(prefix="selftest-", dir=os.path.dirname(os.path.abspath(report)) or ".")
    lines, ok = ["## Self-test: does the check fail when it should?", ""], True
    try:
        results, info = check_all(source, additions, out)
        clean = all(r["unexplained"] == 0 for r in results)
        lines.append("- The looks as built: %s." % ("pass, as they should" if clean else "DO NOT PASS, so the self-test cannot be trusted"))
        ok = ok and clean
        add = json.load(open(additions, encoding="utf-8"))
        cases = [("The plain copy", "note.md", "note.md"), ("The web page", "note.web.html", "note.web.html"),
                 ("The PDF", "note.traditional.html", "note.traditional.pdf")]
        for look, edit_file, _ in cases:
            original = open(os.path.join(out, edit_file), encoding="utf-8").read()
            start = len(original) // 4
            changed, old, new = change_one_word(original, start)
            deleted, sentence = delete_one_sentence(original, start)
            swapped, first, second = swap_two_sentences(original, start)
            # each case: what was done, the altered text, and the words the check's list of faults must name
            # (for two sentences changed round, the check may report either one as out of place)
            for what, text, must_name in (("one word changed (%s to %s)" % (old, new), changed, [[new]]),
                                          ("one sentence deleted (\"%s\")" % sentence, deleted, [words(sentence)[:3]]),
                                          ("two sentences in each other's place (\"%s\" put first)" % second, swapped,
                                           [words(first)[:3], words(second)[:3]])):
                work = os.path.join(tmp, "case")
                shutil.rmtree(work, ignore_errors=True)
                shutil.copytree(out, work)
                open(os.path.join(work, edit_file), "w", encoding="utf-8", newline="").write(text)
                how = ""
                if look == "The PDF":
                    # a real PDF is printed from the altered page, and the check reads that PDF
                    cmd = ["node", os.path.join(here, "make_pdf.js"), os.path.join(work, edit_file),
                           os.path.join(work, "note.traditional.pdf")] + ([add["mock_mark"]] if info["mock"] else [])
                    r = subprocess.run(cmd, capture_output=True, text=True)
                    if r.returncode != 0:
                        lines.append("- %s, %s: the altered PDF could not be printed, so this case was NOT run." % (look, what))
                        ok = False
                        continue
                    how = " (a PDF printed from the altered page, then read with pdftotext)"
                res, _ = check_all(source, additions, work)
                r = next(x for x in res if x["name"] == look)
                seen = " ".join(f["expected"] + " " + f["found"] for f in r["faults"])
                named = any(all(w in words(seen) for w in alt) for alt in must_name)
                caught = r["unexplained"] > 0 and named
                ok = ok and caught
                lines.append("- %s, %s%s: %s. Unexplained words reported: %d." %
                             (look, what, how, "the check FAILS it and names the words, as it should" if caught else
                              "NOT CAUGHT. The check is not to be trusted", r["unexplained"]))
        # ---- the web page's added blocks: four ways to put a word in front of a reader without it being the author's
        web = open(os.path.join(out, "note.web.html"), encoding="utf-8").read()

        def once(text, old_piece, new_piece):
            if text.count(old_piece) != 1:
                raise SystemExit("selftest: expected one %r in the web page, found %d" % (old_piece[:40], text.count(old_piece)))
            return text.replace(old_piece, new_piece)

        label = add["web"]["theme_switch"]["group_label"]
        extra = [("a word put into the switch's markup", once(web, '<button type="button" data-lk-set="auto"',
                                                             '<span>Extra</span><button type="button" data-lk-set="auto"'), "Extra"),
                 ("the switch's read-out label changed (%s to Hidden words)" % label,
                  once(web, 'aria-label="%s"' % label, 'aria-label="Hidden words"'), "Hidden"),
                 ("a word written by the added style (content)", once(web, '.lk-tog::before{content:""', '.lk-tog::before{content:"Extra"'), "Extra"),
                 ("the added script changed by one statement", once(web, "set(s);\nd.addEventListener", "set(s);d.title='Extra';\nd.addEventListener"),
                  "KNOWN_SCRIPTS")]
        for what, text, must in extra:
            work = os.path.join(tmp, "case")
            shutil.rmtree(work, ignore_errors=True)
            shutil.copytree(out, work)
            open(os.path.join(work, "note.web.html"), "w", encoding="utf-8", newline="").write(text)
            res, _ = check_all(source, additions, work)
            r = next(x for x in res if x["name"] == "The web page")
            seen = " ".join(f["expected"] + " " + f["found"] for f in r["faults"])
            caught = r["unexplained"] > 0 and must in seen
            ok = ok and caught
            lines.append("- The web page, %s: %s. Unexplained words reported: %d." %
                         (what, "the check FAILS it and names it, as it should" if caught else
                          "NOT CAUGHT. The check is not to be trusted", r["unexplained"]))
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    lines += ["", "**Self-test result: %s.**" % ("the check passes the looks as built and fails every altered copy" if ok else "FAILED")]
    results, info = check_all(source, additions, out)
    write_report(report, results, info, source, "\n".join(lines))
    print("\n".join(lines))
    return 0 if ok else 1


if __name__ == "__main__":
    a = sys.argv[1:]
    if len(a) == 5 and a[0] == "selftest":
        sys.exit(selftest(*a[1:]))
    if len(a) == 4:
        sys.exit(run_check(*a))
    sys.exit(__doc__)
