#!/usr/bin/env python3
"""Make the three looks of a note from the author's web page. Standard library only.

  python3 -I build_looks.py SOURCE_HTML ADDITIONS_JSON INDEX_CSV RECORDS_CSV OUT --mockup|--final [--no-pdf] [--supplement DIR]

SOURCE_HTML     the author's page: nine <section class="page" id="p1"> ... "p9", and a screen-only id="index"
ADDITIONS_JSON  every word the looks add that the author's page does not have (headings, labels, captions)
INDEX_CSV       the publication index (one row for each edition)
RECORDS_CSV     the note's list of records, with full fingerprints and links
OUT             a folder; it is made if missing

It writes, into OUT:
  note.traditional.html   all nine pages in a traditional paper layout
  note.traditional.pdf    that page printed (needs node with playwright; skipped with --no-pdf)
  note.md                 the plain copy for AI agents: facts first, then the words as Markdown
  note.web.html           the author's page, byte for byte, plus marked blocks: the row of formats and two
                          boxes under the author's name, the dark and light switch, the colours, one script
  build-manifest.json     what was built from what

The rule this script keeps: the author's sentences are never reworded, reordered inside a section, or dropped.
What it does move or leave out is listed in compare_words.py, which checks every word of every output.
Every colour comes from palette.json, which sits beside this script; check_contrast.py checks its pairs.
--mockup puts the mock-up mark on all three outputs. --final puts it on none, and stops if a value in
ADDITIONS_JSON still says TO BE WRITTEN BY THE AUTHOR.
"""
import csv, hashlib, html, json, os, re, subprocess, sys
from html.parser import HTMLParser

PLACEHOLDER = "TO BE WRITTEN BY THE AUTHOR"
VOID = {"br", "meta", "link", "img", "hr", "input"}
ADD_START, ADD_END = "<!-- looks:added:start -->", "<!-- looks:added:end -->"


# ---------------------------------------------------------------- a very small tree of the page

class Node:
    def __init__(self, tag, attrs, parent):
        self.tag, self.attrs, self.parent, self.kids = tag, dict(attrs), parent, []

    def classes(self):
        return set((self.attrs.get("class") or "").split())

    def els(self):
        return [k for k in self.kids if isinstance(k, Node)]

    def text(self):
        return "".join(k if isinstance(k, str) else k.text() for k in self.kids)

    def find_all(self, tag=None, cls=None):
        out = []
        for k in self.els():
            if (tag is None or k.tag == tag) and (cls is None or cls in k.classes()):
                out.append(k)
            out += k.find_all(tag, cls)
        return out


class Tree(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.root = Node("root", {}, None)
        self.cur = self.root

    def handle_starttag(self, tag, attrs):
        n = Node(tag, attrs, self.cur)
        self.cur.kids.append(n)
        if tag not in VOID:
            self.cur = n

    def handle_startendtag(self, tag, attrs):
        self.cur.kids.append(Node(tag, attrs, self.cur))

    def handle_endtag(self, tag):
        n = self.cur
        while n is not None and n.tag != tag:
            n = n.parent
        if n is not None and n.parent is not None:
            self.cur = n.parent

    def handle_data(self, data):
        self.cur.kids.append(data)


def parse(fragment):
    t = Tree()
    t.feed(fragment)
    t.close()
    return t.root


def read_source(path):
    """Returns the whole page as text, the nine pages as trees, the index section as a tree, and the drawing."""
    src = open(path, encoding="utf-8").read()
    m = re.search(r"<svg.*?</svg>", src, re.S)
    svg = m.group(0) if m else ""
    slim = src.replace(svg, "<svgph></svgph>") if svg else src
    pages = {}
    for n in range(1, 10):
        tag = '<section class="page" id="p%d">' % n
        i = slim.index(tag)
        j = slim.index("</section>", i) + len("</section>")
        pages["p%d" % n] = parse(slim[i:j]).els()[0]
    index = None
    k = slim.find('id="index"')
    if k >= 0:
        i = slim.rindex("<section", 0, k)
        j = slim.index("</section>", i) + len("</section>")
        index = parse(slim[i:j]).els()[0]
    return src, pages, index, svg


def part(section, tag):
    for k in section.els():
        if k.tag == tag:
            return k
    return None


def clean(s):
    """One space for any run of spaces, hard spaces and line ends."""
    return re.sub(r"[\s\u00a0]+", " ", s).strip()


def esc(s):
    return html.escape(s, quote=True)


# ---------------------------------------------------------------- the drawing as numbers (for the plain copy)

def figure_rows(svg):
    """One row for each run, read from the drawing itself: how many squares, how many in the second
    colour (after the last audit boundary), and which squares hold a white dot (a length stop)."""
    rects = [(float(x), float(y), fill) for x, y, fill in
             re.findall(r'<rect x="([\d.]+)" y="([\d.]+)"[^>]*fill="([^"]+)"', svg)]
    dots = [(float(x), float(y)) for x, y in re.findall(r'<circle cx="([\d.]+)" cy="([\d.]+)"', svg)]
    labels = re.findall(r'<text x="1" y="([\d.]+)"[^>]*>([^<]+)</text>', svg)
    counts = {}
    for _, _, f in rects:
        counts[f] = counts.get(f, 0) + 1
    main_colour = max(counts, key=counts.get)
    rows = []
    for y in sorted({r[1] for r in rects}):
        row = sorted(r for r in rects if r[1] == y)
        name = min(labels, key=lambda t: abs(float(t[0]) - (y + 12)))[1].strip()
        after = sum(1 for r in row if r[2] != main_colour)
        if any(r[2] != main_colour for r in row[:len(row) - after]):
            sys.exit("Figure 1, %s: the squares in the second colour are not the last ones in the row" % name)
        stops = []
        for dx, dy in dots:
            if abs(dy - (y + 8)) < 1:
                i = min(range(len(row)), key=lambda k: abs(row[k][0] + 7 - dx))
                stops.append(i + 1)
        rows.append({"run": name, "turns": len(row), "after": after, "stops": sorted(stops)})
    return rows


def check_figure_against_supplement(rows, folder):
    """The author's own table, if it is at hand, must say the same as the drawing."""
    path = os.path.join(folder, "runs.csv")
    if not os.path.isfile(path):
        return "the supplement's runs.csv was not given; the drawing was not cross-checked"
    table = {r["run"]: r for r in csv.DictReader(open(path, newline="", encoding="utf-8"))}
    for r in rows:
        t = table[r["run"]]
        want = sorted(int(x) for x in t["length_turns"].split(",") if x.strip())
        if int(t["turns"]) != r["turns"] or int(t["turns_beyond_last_audit"]) != r["after"] or want != r["stops"]:
            sys.exit("Figure 1 and the supplement's runs.csv disagree for %s; nothing written" % r["run"])
    return "the drawing agrees with the supplement's runs.csv for all %d runs" % len(rows)


# ---------------------------------------------------------------- shared reading of a page

def split_caption(text):
    """'Table 1 / Token fields' or 'Table 3. Start times' -> ('Table 1', 'Token fields'). Otherwise no label."""
    t = clean(text)
    m = re.match(r"^((?:Table|Figure) \d+)(?: / |\. )(.*)$", t)
    return (m.group(1), m.group(2)) if m else (None, t)


def first_page_parts(p1, add):
    """Pulls out of page 1 the pieces the title block needs. Returns them and the rest, in order."""
    main = part(p1, "main")
    kids = main.els()
    eyebrow = next(k for k in kids if "eyebrow" in k.classes())
    title = next(k for k in kids if k.tag == "h1")
    byline = next(k for k in kids if "byline" in k.classes())
    deck = next(k for k in kids if "deck" in k.classes())
    after_deck = kids[kids.index(deck) + 1:]
    want = int(add["summary"]["paragraphs_after_the_opening_line"])
    summary = []
    for k in after_deck:
        if len(summary) < want and k.tag == "p" and not k.classes():
            summary.append(k)
        else:
            break
    if len(summary) != want:
        sys.exit("page 1 does not have %d plain paragraphs after its opening line" % want)
    rest = [k for k in kids if k not in (eyebrow, title, byline, deck) and k not in summary]
    status = clean(part(p1, "footer").els()[0].text())      # 'Exploratory draft · v0.6 · 19 Dec 2026'
    return eyebrow, title, byline, deck, summary, rest, status


# ---------------------------------------------------------------- the colours, from palette.json

def read_palette():
    here = os.path.dirname(os.path.abspath(__file__))
    pal = json.load(open(os.path.join(here, "palette.json"), encoding="utf-8"))
    for group in ("light", "dark", "figure", "paper", "mock"):
        for k, v in pal[group].items():
            if not k.startswith("_") and not re.fullmatch(r"#[0-9a-f]{6}", v):
                sys.exit("palette.json: %s.%s is not a colour written as #rrggbb in small letters: %r" % (group, k, v))
    return pal


def figure_css(pal, svg, scope):
    """Rules that give the author's drawing the palette's colours without touching the drawing itself.
    The drawing's own colours stay in its file; a style rule wins over them. Stops on a colour it does not know."""
    known = {k: v for k, v in pal["source_figure_colours"].items() if not k.startswith("_")}
    found = sorted(set(re.findall(r'\b(?:fill|stroke)="([^"]+)"', svg)))
    strangers = [c for c in found if c not in known]
    if strangers or re.search(r'style="', svg):
        sys.exit("the drawing holds a colour palette.json does not list, or an inline style: %s" % ", ".join(strangers))
    fig, rules = pal["figure"], []
    for colour in found:
        role = known[colour]
        rule = "fill:%s" % fig[role]
        if role == "square_after":
            rule += ";stroke:%s;stroke-width:1px" % fig["outline"]
        rules.append('%s svg [fill="%s"]{%s}' % (scope, colour, rule))
    return "".join(rules)


# ---------------------------------------------------------------- look A: the traditional paper

TRAD_CSS = """
@page { size: Letter; margin: 1in 1.05in 1in 1.05in; }
body { font-family: "Liberation Serif", "Times New Roman", Times, serif; font-size: 10.6pt; line-height: 1.38;
       color: @INK@; text-align: justify; hyphens: none; -webkit-hyphens: none; }
.runhead { font-variant: small-caps; letter-spacing: .04em; font-size: 9pt; text-align: center; color: @ACCENT@;
           border-bottom: .5pt solid @ACCENT@; padding-bottom: 4pt; margin-bottom: 20pt; }
h1 { font-size: 19pt; font-weight: normal; text-align: center; line-height: 1.2; margin: 0 0 10pt; }
.author { text-align: center; font-size: 11.5pt; margin: 0; }
.affil { text-align: center; font-style: italic; font-size: 10pt; margin: 2pt 0 0; }
.dateline, .status { text-align: center; font-size: 9.5pt; margin: 5pt 0 0; }
.status { font-variant: small-caps; letter-spacing: .04em; margin-bottom: 14pt; }
.abstract { margin: 0 .55in 12pt; font-size: 9.8pt; }
.abstract h2 { text-align: center; color: @ACCENT@; font-size: 9.8pt; font-variant: small-caps; letter-spacing: .05em; margin: 0 0 4pt; }
.abstract p { margin: 0 0 5pt; }
.labels { margin: 0 .55in 10pt; font-size: 9.3pt; text-align: left; border-top: .5pt solid @ACCENT@;
          border-bottom: .5pt solid @ACCENT@; padding: 5pt 0; }
.labels p { margin: 1pt 0; }
.firstfoot { margin: 0 .55in 4pt; font-size: 8.3pt; text-align: left; line-height: 1.3; }
h2 { font-size: 12pt; margin: 17pt 0 3pt; text-align: left; break-after: avoid; }
h2.plain { font-size: 10.6pt; margin-top: 12pt; }
h3 { font-size: 10.6pt; font-style: italic; margin: 11pt 0 3pt; text-align: left; break-after: avoid; }
.eyebrow { color: @ACCENT@; font-size: 8.8pt; font-variant: small-caps; letter-spacing: .04em; margin: 0 0 7pt; text-align: left; break-after: avoid; }
p { margin: 0 0 6pt; orphans: 2; widows: 2; }
p.note { font-size: 9.6pt; }
p.flow { margin-left: .25in; }
.flowcap { margin-right: .4em; }
a { color: @INK@; text-decoration: underline; text-decoration-thickness: .5pt; text-underline-offset: 1.5pt; }
table a { text-decoration: none; }  /* the owner, 21 Dec: links underlined in the text, plain inside tables */
a.ref { font-size: .88em; white-space: nowrap; }
code, .mono { font-family: "Liberation Mono", "DejaVu Sans Mono", monospace; font-size: .84em; }
blockquote { margin: 7pt .4in; font-size: 10.2pt; break-inside: avoid; }
blockquote p { margin: 0 0 4pt; }
.attr { display: block; text-align: right; font-size: 9pt; margin-top: 2pt; }
.callout { margin: 9pt .4in; border-left: 1.5pt solid @ACCENT@; padding-left: 9pt; break-inside: avoid; }
.callout.long { break-inside: auto; }
.calloutcap { color: @ACCENT@; font-variant: small-caps; letter-spacing: .04em; font-size: 9.3pt; margin-bottom: 2pt; text-align: left; }
table { border-collapse: collapse; margin: 4pt auto 9pt; font-size: 8.9pt; text-align: left; line-height: 1.28; width: 100%; }
table.narrow { width: auto; font-size: 9.8pt; }
thead { display: table-header-group; }
tr { break-inside: avoid; }
th, td { padding: 2.5pt 5pt; vertical-align: top; }
thead th { border-top: 1pt solid @INK@; border-bottom: .5pt solid @INK@; font-weight: normal; font-style: italic; text-align: left; }
tbody tr:last-child td { border-bottom: 1pt solid @INK@; }
table.nums td, table.nums th { text-align: right; white-space: nowrap; } table.nums td:first-child, table.nums th:first-child { text-align: left; }
table.narrow td, table.narrow th { text-align: center; padding: 2.5pt 12pt; }
.tcap { font-size: 9.6pt; text-align: left; margin: 10pt 0 2pt; break-after: avoid; }
.num, .timing { display: block; font-size: .92em; }
figure { margin: 10pt 0; break-inside: avoid; }
figure svg { width: 100%; height: auto; }
figcaption, .key { font-size: 9.3pt; text-align: left; }
.key { margin: 2pt 0; }
.sw { display: inline-block; width: 7pt; height: 8pt; border-radius: 1pt; vertical-align: -1pt; margin-right: 3pt; position: relative; }
.sw.dot::after { content: ""; position: absolute; left: 2pt; top: 2.5pt; width: 3pt; height: 3pt; border-radius: 50%; background: @DOT@; }
p.refitem { padding-left: .3in; text-indent: -.3in; text-align: left; }
.mockbar { background: @MOCKBG@; color: @MOCKFG@; font: bold 9pt "Liberation Sans", Arial, sans-serif; text-align: center;
           padding: 5pt; letter-spacing: .06em; margin-bottom: 14pt; }
@media print { .mockbar { display: none; } }
body, .sw, figure svg { print-color-adjust: exact; -webkit-print-color-adjust: exact; }
"""


def trad_css(pal, svg):
    out = TRAD_CSS
    for mark, value in (("@INK@", pal["paper"]["ink"]), ("@ACCENT@", pal["paper"]["accent"]), ("@DOT@", pal["figure"]["dot"]),
                        ("@MOCKBG@", pal["mock"]["mark_ground"]), ("@MOCKFG@", pal["mock"]["mark_text"])):
        out = out.replace(mark, value)
    return out + figure_css(pal, svg, "figure") + "\n"



class Traditional:
    """Turns the nine pages into one page in a traditional paper layout."""

    def __init__(self, pages, svg, add, mock, pal):
        self.pages, self.svg, self.add, self.mock, self.pal = pages, svg, add, mock, pal
        self.out = []
        self.sec = 0          # section number, one for each source page
        self.sub = 0          # subsection number inside it
        self.caption = None   # a caption waiting for its table

    # ---- inline pieces
    def inl(self, x):
        if isinstance(x, str):
            return esc(x)
        if isinstance(x, list):
            return "".join(self.inl(k) for k in x)
        t, c = x.tag, x.classes()
        inner = self.inl(x.kids)
        if t == "a":
            href = esc(x.attrs.get("href", ""))
            if "rid" in c:
                return '<a class="ref" href="%s">[%s]</a>' % (href, inner)
            return '<a href="%s">%s</a>' % (href, inner)
        if t in ("b", "strong"):
            return "<b>%s</b>" % inner
        if t == "i":
            return "" if "key" in c else "<i>%s</i>" % inner
        if t == "code":
            return "<code>%s</code>" % inner
        if t == "br":
            return "<br>"
        if t == "span" and "id" in c:
            return '<span class="mono">%s</span>' % inner
        if t == "span" and "timing" in c:
            return '<span class="timing">%s</span>' % inner
        if t == "div" and "num" in c:
            return '<span class="num">%s</span>' % inner
        return inner

    # ---- blocks
    def emit(self, s):
        self.out.append(s)

    def heading(self, title_html):
        self.sec += 1
        self.sub = 0
        self.emit("<h2>%d&ensp;%s</h2>" % (self.sec, title_html))

    def table(self, t, caption_html=None, kind=""):
        if caption_html:
            self.emit('<p class="tcap">%s</p>' % caption_html)
        cls = "nums" if "nums" in t.classes() else kind
        self.emit('<table class="%s">' % cls if cls else "<table>")
        for sect in t.els():
            self.emit("<%s>" % sect.tag)
            for tr in sect.els():
                self.emit("<tr>" + "".join("<%s>%s</%s>" % (c.tag, self.inl([k for k in c.kids
                          if not (isinstance(k, Node) and k.tag == "br")]) if c.find_all("span", "timing")
                          else self.inl(c.kids), c.tag) for c in tr.els()) + "</tr>")
            self.emit("</%s>" % sect.tag)
        self.emit("</table>")

    def unnumbered_caption(self, key):
        v = (self.add["table_captions"].get(key) or "").strip()
        return esc(v) if v else None

    def block(self, el, page):
        t, c = el.tag, el.classes()
        if t == "h2":
            self.heading(esc(self.add["sections"][page]))
            return "after-heading"
        if t == "h3":
            self.sub += 1
            self.emit("<h3>%d.%d&ensp;%s</h3>" % (self.sec, self.sub, self.inl(el.kids)))
        elif t == "p":
            if page == "p1" and "source" in c and self.add.get("scope_heading", "").strip():
                # the paragraph's own lead word 'Scope.' gives way to the heading
                kids = list(el.kids)
                if kids and isinstance(kids[0], Node) and kids[0].tag == "b":
                    kids = kids[1:]
                self.emit('<h2 class="plain">%s</h2>' % esc(self.add["scope_heading"]))
                self.emit("<p>%s</p>" % self.inl(kids).lstrip())
            else:
                cls = "note" if c & {"small", "source"} else ""
                self.emit('<p class="%s">%s</p>' % (cls, self.inl(el.kids)) if cls else "<p>%s</p>" % self.inl(el.kids))
        elif t == "blockquote":
            cap = [k for k in el.els() if "cap" in k.classes()]
            body = [k for k in el.kids if k not in cap]
            self.emit("<blockquote>%s%s</blockquote>" % (self.inl(body),
                      "".join('<span class="attr">%s</span>' % self.inl(k.kids) for k in cap)))
        elif t == "div" and "stats" in c:
            cells = [(clean(s.find_all("span", "big")[0].text()),
                      clean("".join(k for k in s.kids if isinstance(k, str)))) for s in el.els()]
            cap, self.caption = self.caption, None
            if cap is None:
                cap = self.unnumbered_caption("p1_figures_in_boxes")
            if cap:
                self.emit('<p class="tcap">%s</p>' % cap)
            # the figure and its label stay together and in the note's order: 9 matching dialogues, 165 turns, ...
            self.emit('<table class="narrow"><tbody><tr>%s</tr></tbody></table>' %
                      "".join("<td><b>%s</b> %s</td>" % (esc(a), esc(b)) for a, b in cells))
        elif t == "div" and "flow" in c:
            cap = [k for k in el.els() if "cap" in k.classes()]
            first = True
            for k in el.els():
                if k in cap:
                    continue
                lead = "".join('<span class="flowcap">%s</span>' % self.inl(x.kids) for x in cap) if first else ""
                self.emit('<p class="flow">%s%s</p>' % (lead, self.inl(k.kids)))
                first = False
        elif t == "div" and "box" in c:
            # a short call-out stays whole on one page; a long one (the full prompt) may run over a page end
            self.emit('<div class="callout%s">' % (" long" if len(clean(el.text())) > 700 else ""))
            for k in el.els():
                if "cap" in k.classes():
                    self.emit('<p class="calloutcap">%s</p>' % self.inl(k.kids))
                else:
                    self.emit("<p>%s</p>" % self.inl(k.kids))
            self.emit("</div>")
        elif t == "div" and "cap" in c:
            label, rest = split_caption(el.text())
            self.caption = ("<b>%s.</b> %s" % (esc(label), esc(rest))) if label else esc(rest)
        elif t == "div" and "scroller" in c:
            for k in el.els():
                self.block(k, page)
        elif t == "table":
            cap, self.caption = self.caption, None
            if cap is None:
                cap = self.unnumbered_caption({"p3": "p3_table", "p6": "p6_table"}.get(page, ""))
            self.table(el, cap)
        elif t == "figure":
            cap = next(k for k in el.els() if "cap" in k.classes())
            guide = next(k for k in el.els() if "guide" in k.classes())
            figc = next(k for k in el.els() if k.tag == "figcaption")
            label, rest = split_caption(cap.text())
            fig = self.pal["figure"]
            keys = []
            for sp in guide.els():
                kc = sp.els()[0].classes() if sp.els() else set()
                style = ("background:%s;outline:.6pt solid %s" % (fig["square_after"], fig["outline"])) if "out" in kc \
                    else "background:%s" % fig["square"]
                keys.append('<span class="sw%s" style="%s"></span>%s' % (" dot" if "dot" in kc else "", style,
                            esc(clean("".join(k for k in sp.kids if isinstance(k, str))))))
            self.emit("<figure>%s" % self.svg)
            self.emit('<p class="key">%s: %s.</p>' % (esc(self.add["figure_key_lead"]), "; ".join(keys)))
            self.emit("<figcaption><b>%s.</b> %s. %s</figcaption></figure>" % (esc(label), esc(rest), self.inl(figc.kids)))
        elif t == "div" and "excerpt" in c:
            self.emit('<blockquote class="excerpt">%s</blockquote>' % "".join("<p>%s</p>" % self.inl(k.kids) for k in el.els()))
        elif t == "div" and "refs" in c:
            for k in el.els():
                if "cap" in k.classes():
                    self.emit('<h2 class="plain">%s</h2>' % self.inl(k.kids))
                else:
                    self.emit('<p class="refitem">%s</p>' % self.inl(k.kids))
        elif t == "div" and "fine" in c:
            for k in el.els():
                self.block(k, page)
        elif t == "div" and "eyebrow" in c:
            pass                                  # placed by the caller, under the heading
        else:
            sys.exit("a part of the page the builder has no rule for: <%s class=%r> on %s" % (t, sorted(c), page))
        return None

    def eyebrow(self, el):
        self.emit('<p class="eyebrow">%s</p>' % self.inl(el.kids))

    def build(self):
        add = self.add
        eyebrow, title, byline, deck, summary, rest, status = first_page_parts(self.pages["p1"], add)
        author = clean(byline.text())
        author = author[3:] if author.startswith("By ") else author       # the word 'By' is left out
        title_text = clean(title.text())
        e = self.emit
        e('<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="author" content="%s">' % esc(author))
        e('<meta name="viewport" content="width=device-width, initial-scale=1"><title>%s</title><style>%s</style></head><body>'
          % (esc(title_text), trad_css(self.pal, self.svg)))
        if self.mock:
            e('<div class="mockbar">%s</div>' % esc(add["mock_mark"]))
        e('<div class="runhead">%s</div>' % esc(add["runhead"]))
        e("<h1>%s</h1>" % self.inl(title.kids))
        e('<p class="author">%s</p><p class="affil">%s</p>' % (esc(author), esc(add["affiliation"])))
        e('<p class="dateline">%s</p><p class="status">%s</p>' % (esc(add["dateline"]), esc(status)))
        e('<div class="abstract"><h2>%s</h2><p>%s</p>%s</div>' % (esc(add["summary"]["heading"]), self.inl(deck.kids),
          "".join("<p>%s</p>" % self.inl(p.kids) for p in summary)))
        e('<div class="labels">%s</div>' % "".join("<p><b>%s:</b> %s</p>" % (esc(l["name"]), esc(l["text"])) for l in add["labels"]))
        e('<div class="firstfoot">%s</div>' % esc(add["first_page_foot"]))
        self.heading(esc(add["sections"]["p1"]))
        self.eyebrow(eyebrow)
        for el in rest:
            self.block(el, "p1")
        for n in range(2, 10):
            page = "p%d" % n
            kids = part(self.pages[page], "main").els()
            eb = [k for k in kids if "eyebrow" in k.classes()]
            for el in kids:
                if self.block(el, page) == "after-heading":
                    for x in eb:
                        self.eyebrow(x)
        e("</body></html>")
        return "\n".join(self.out) + "\n"


# ---------------------------------------------------------------- look C: the plain copy for agents

class Plain:
    """The same order as the traditional paper, as Markdown, with a block of facts first."""

    def __init__(self, pages, index, svg, add, mock, facts, fig_note):
        self.pages, self.index, self.svg, self.add, self.mock = pages, index, svg, add, mock
        self.facts, self.fig_note = facts, fig_note
        self.out = []
        self.sec = self.sub = 0
        self.caption = None

    def t(self, s):
        """Text for Markdown: marks that Markdown would read as formatting are escaped."""
        s = s.replace("\\", "\\\\")
        for ch in "*_|`":
            s = s.replace(ch, "\\" + ch)
        return s

    def inl(self, x, cell=False):
        if isinstance(x, str):
            return self.t(re.sub(r"[\s\u00a0]+", " ", x))
        if isinstance(x, list):
            return "".join(self.inl(k, cell) for k in x)
        tg, c = x.tag, x.classes()
        if tg == "code" or (tg == "span" and "id" in c):
            return "`%s`" % clean(x.text())
        inner = self.inl(x.kids, cell)
        if tg == "a":
            href = x.attrs.get("href", "")
            return "[%s](%s)" % (inner.strip(), href) if href and inner.strip() else inner
        if tg in ("b", "strong"):
            return self.wrap(inner, "**")
        if tg == "i":
            return "" if "key" in c else self.wrap(inner, "*")
        if tg == "br":
            return " · " if cell else "  \n"
        if tg == "div" and "num" in c:
            return " " + inner
        return inner

    def wrap(self, inner, mark):
        core = inner.strip()
        if not core:
            return inner
        return inner[:len(inner) - len(inner.lstrip())] + mark + core + mark + inner[len(inner.rstrip()):]

    def para(self, s):
        s = re.sub(r" {2,}(?!\n)", " ", s).strip()
        if s:
            self.out.append(s)
            self.out.append("")

    def heading(self, title):
        self.sec += 1
        self.sub = 0
        self.para("## %d %s" % (self.sec, self.t(title)))

    def md_table(self, head, rows):
        row = lambda cells: "| " + " | ".join(re.sub(r"\s+", " ", c).strip() or " " for c in cells) + " |"
        lines = [row(head), "|" + "|".join(" --- " for _ in head) + "|"] + [row(r) for r in rows]
        self.out += lines + [""]

    def table(self, t):
        head = [self.inl(c.kids, True) for c in t.find_all("thead")[0].els()[0].els()] if t.find_all("thead") else []
        rows = [[self.inl(c.kids, True) for c in tr.els()] for tr in t.find_all("tbody")[0].els()]
        self.md_table(head, rows)

    def unnumbered_caption(self, key):
        v = (self.add["table_captions"].get(key) or "").strip()
        if v:
            self.para(self.t(v))

    def block(self, el, page):
        tg, c = el.tag, el.classes()
        if tg == "h2":
            self.heading(self.add["sections"][page])
            return "after-heading"
        if tg == "h3":
            self.sub += 1
            self.para("### %d.%d %s" % (self.sec, self.sub, self.inl(el.kids)))
        elif tg == "p":
            if page == "p1" and "source" in c and self.add.get("scope_heading", "").strip():
                kids = list(el.kids)
                if kids and isinstance(kids[0], Node) and kids[0].tag == "b":
                    kids = kids[1:]
                self.para("### %s" % self.t(self.add["scope_heading"]))
                self.para(self.inl(kids))
            else:
                self.para(self.inl(el.kids))
        elif tg == "blockquote":
            cap = [k for k in el.els() if "cap" in k.classes()]
            body = self.inl([k for k in el.kids if k not in cap]).strip()
            lines = ["> " + body] + ["> " + self.inl(k.kids).strip() for k in cap]
            self.out.append("\n>\n".join(lines))
            self.out.append("")
        elif tg == "div" and "stats" in c:
            cap, self.caption = self.caption, None
            if cap:
                self.para(cap)
            else:
                self.unnumbered_caption("p1_figures_in_boxes")
            cells = [(clean(s.find_all("span", "big")[0].text()),
                      clean("".join(k for k in s.kids if isinstance(k, str)))) for s in el.els()]
            self.para(" · ".join("**%s** %s" % (self.t(a), self.t(b)) for a, b in cells))
        elif tg == "div" and "flow" in c:
            cap = [k for k in el.els() if "cap" in k.classes()]
            first = True
            for k in el.els():
                if k in cap:
                    continue
                lead = " ".join(self.inl(x.kids).strip() for x in cap) + " " if first else ""
                self.para("- " + lead + self.inl(k.kids).strip())
                first = False
        elif tg == "div" and "box" in c:
            lines = []
            for k in el.els():
                txt = self.inl(k.kids).strip()
                lines.append("> " + (self.wrap(txt, "*") if "cap" in k.classes() else txt))
            self.out.append("\n>\n".join(lines))
            self.out.append("")
        elif tg == "div" and "cap" in c:
            label, rest = split_caption(el.text())
            self.caption = ("**%s.** %s" % (self.t(label), self.t(rest))) if label else self.t(rest)
        elif tg == "div" and "scroller" in c:
            for k in el.els():
                self.block(k, page)
        elif tg == "table":
            cap, self.caption = self.caption, None
            if cap:
                self.para(cap)
            else:
                self.unnumbered_caption({"p3": "p3_table", "p6": "p6_table"}.get(page, ""))
            self.table(el)
        elif tg == "figure":
            cap = next(k for k in el.els() if "cap" in k.classes())
            guide = next(k for k in el.els() if "guide" in k.classes())
            figc = next(k for k in el.els() if k.tag == "figcaption")
            label, rest = split_caption(cap.text())
            ac = self.add["agent_copy"]
            self.para(self.t(ac["figure_table_note"]))
            rows = figure_rows(self.svg)
            self.md_table([self.t(h) for h in ac["figure_table_headers"]],
                          [[r["run"], str(r["turns"]), str(r["turns"] - r["after"]),
                            "%d / %d" % (r["after"], r["turns"]),
                            ", ".join(str(x) for x in r["stops"] if x <= r["turns"] - r["after"]) or self.t(ac["none_word"]),
                            ", ".join(str(x) for x in r["stops"] if x > r["turns"] - r["after"]) or self.t(ac["none_word"])]
                           for r in rows])
            keys = [self.t(clean("".join(k for k in sp.kids if isinstance(k, str)))) for sp in guide.els()]
            self.para("%s: %s." % (self.t(self.add["figure_key_lead"]), "; ".join(keys)))
            self.para("**%s.** %s. %s" % (self.t(label), self.t(rest), self.inl(figc.kids).strip()))
        elif tg == "div" and "excerpt" in c:
            self.out.append("\n>\n".join("> " + self.inl(k.kids).strip() for k in el.els()))
            self.out.append("")
        elif tg == "div" and "refs" in c:
            for k in el.els():
                if "cap" in k.classes():
                    self.para("### %s" % self.inl(k.kids).strip())
                else:
                    self.para("- " + self.inl(k.kids).strip())
        elif tg == "div" and "fine" in c:
            for k in el.els():
                self.block(k, page)
        elif tg == "div" and "eyebrow" in c:
            pass
        else:
            sys.exit("a part of the page the builder has no rule for: <%s class=%r> on %s" % (tg, sorted(c), page))
        return None

    def eyebrow(self, el):
        self.para(self.wrap(self.inl(el.kids).strip(), "*"))

    def front_matter(self, status, title, author):
        f, add = self.facts, self.add
        fm = add["agent_copy"]["front_matter"]
        q = lambda s: '"%s"' % str(s).replace("\\", "\\\\").replace('"', '\\"')
        L = ["---"]
        if self.mock:
            L.append("# %s" % add["mock_mark"])
        L += ["note: %s" % q(f["note"]), "title: %s" % q(title), "author: %s" % q(author),
              "publisher: %s" % q(add["affiliation"]), "edition: %s" % f["edition"], "draft: %s" % q(f["draft"]),
              "status_line: %s" % q(status), "text_date: %s" % fm["text_date"],
              "published: %s" % q(fm["published"]), "licence: %s" % fm["licence"],
              "how_to_check: %s" % q(fm["how_to_check"]), "labels:"]
        L += ["  %s: %s" % (re.sub(r"[^a-z0-9]+", "_", l["name"].lower()).strip("_"), q(l["text"])) for l in add["labels"]]
        L += ["same_words_as:   # %s" % fm["same_words_comment"],
              "  pdf_sha256: %s" % (f.get("pdf_sha256") or "null"),
              "  web_page_sha256: %s" % (f.get("web_sha256") or "null"),
              "records:   # %s" % fm["records_comment"]]
        for r in f["records"]:
            L += ["  - id: %s" % r["label"], "    sha256: %s" % r["sha256"], "    link: %s" % r["link"],
                  "    sealed_utc: %s" % r["sealed_utc"]]
        L += ["---", ""]
        return L

    def index_section(self):
        """The web page's screen-only list of cited turns, as one table. The filter buttons are left out."""
        ac, ix = self.add["agent_copy"], self.index
        self.para("## %s" % self.t(ac["index_heading"]))
        self.para(self.t(ac["index_note"]))
        for k in ix.els():
            if k.tag == "div" and "eyebrow" in k.classes():
                self.para(self.wrap(self.inl(k.kids).strip(), "*"))
            elif k.tag == "h2":
                self.para("**%s**" % self.inl(k.kids).strip())
            elif k.tag == "p" and k.attrs.get("id") != "status":
                self.para(self.inl(k.kids))
        rows = []
        for d in ix.find_all("details"):
            run = d.attrs.get("id", "")
            for p in d.els():                    # in the page's own order
                if p.tag == "summary":
                    self.para("### %s" % self.inl(p.kids).strip())
                elif p.tag == "div" and "subnav" in p.classes():
                    self.para(" · ".join(self.inl(a).strip() for a in p.els()))
                if p.tag != "p":
                    continue
                mono = p.find_all("span", "mono")
                if not mono:
                    self.para(self.inl(p.kids).replace("  \n", " · "))
                    continue
                b = p.find_all("b")[0]
                a = b.find_all("a")[0]
                speaker = clean("".join(k for k in b.kids if isinstance(k, str)))
                # everything between the speaker and the line of time, pointer and hash
                after_b = [k for k in p.kids[p.kids.index(b) + 1:] if k is not mono[0]]
                what = clean("".join(k if isinstance(k, str) else k.text() for k in after_b)).lstrip("· ").strip()
                parts = [clean(x) for x in re.split(r"\u00a0\s*/\s*\u00a0", mono[0].text())]
                while len(parts) < 3:
                    parts.append("")
                rows.append([run, self.inl(a), self.t(speaker), self.t(what), self.t(parts[0]),
                             "`%s`" % parts[1], "`%s`" % parts[2]])
        self.md_table([self.t(h) for h in ac["index_table_headers"]], rows)

    def build(self):
        add = self.add
        eyebrow, title, byline, deck, summary, rest, status = first_page_parts(self.pages["p1"], add)
        author = clean(byline.text())
        author = author[3:] if author.startswith("By ") else author
        title_text = clean(title.text())
        self.out += self.front_matter(status, title_text, author)
        self.para("# %s" % self.t(title_text))
        self.para("%s  \n%s  \n%s  \n%s" % (self.t(author), self.t(add["affiliation"]), self.t(add["dateline"]), self.t(status)))
        self.para("## %s" % self.t(add["summary"]["heading"]))
        self.para(self.inl(deck.kids))
        for p in summary:
            self.para(self.inl(p.kids))
        for l in add["labels"]:
            self.out.append("- **%s:** %s" % (self.t(l["name"]), self.t(l["text"])))
        self.out.append("")
        self.para(self.t(add["first_page_foot"]))
        self.heading(add["sections"]["p1"])
        self.eyebrow(eyebrow)
        for el in rest:
            self.block(el, "p1")
        for n in range(2, 10):
            page = "p%d" % n
            kids = part(self.pages[page], "main").els()
            eb = [k for k in kids if "eyebrow" in k.classes()]
            for el in kids:
                if self.block(el, page) == "after-heading":
                    for x in eb:
                        self.eyebrow(x)
        if self.index is not None:
            self.index_section()
        return "\n".join(self.out).rstrip("\n") + "\n"


# ---------------------------------------------------------------- look B: the author's page, with two blocks added

def theme_vars(t):
    """The author's seven colour names, given a theme's colours, and the looks' own names beside them."""
    return ("--ink:%(ink)s;--dark:%(band)s;--teal:%(accent)s;--copper:%(second)s;--faint:%(faint)s;--line:%(line)s;"
            "--muted:%(muted)s;--lk-ground:%(ground)s;--lk-page:%(page)s;--lk-title:%(title)s;"
            "--lk-band-text:%(band_text)s;--lk-on-accent:%(on_accent)s;--lk-edge:%(page_edge)s") % t


def web_css(pal, svg):
    """One added style. It gives the author's own colour names new values, so the author's rules are not
    touched. Light is the default. Dark comes from the reader's device, or from the switch."""
    light, dark, fig, mock = theme_vars(pal["light"]), theme_vars(pal["dark"]), pal["figure"], pal["mock"]
    card_off, card_on = "--lk-card:transparent;--lk-card-pad:0px", "--lk-card:%s;--lk-card-pad:12px" % fig["card"]
    not_light, is_dark = ':root:not([data-lk-theme="light"])', ':root[data-lk-theme="dark"]'
    rules = [
        # the themes
        ":root{%s;%s;color-scheme:light}" % (light, card_off),
        "@media (prefers-color-scheme:dark){%s{%s;%s;color-scheme:dark}%s figure{%s}}" % (not_light, dark, card_on, not_light, light),
        "%s{%s;%s;color-scheme:dark}%s figure{%s}" % (is_dark, dark, card_on, is_dark, light),
        "@media print{:root:root:root{%s;%s;color-scheme:light}}" % (light, card_off),
        # the places where the author's page names a colour outright
        "@media screen{body{background:var(--lk-ground)}.page{outline:1px solid var(--lk-edge)}}",
        ".page{background:var(--lk-page)}",
        "h1,h2,h3,.big,header strong{color:var(--lk-title)}",
        ".toc,.toc a{color:var(--lk-band-text)}",
        "button{background:var(--lk-page)}",
        'button[aria-pressed="true"]{color:var(--lk-on-accent)}',
        ".flag{background:var(--faint);color:var(--teal)}",
        # Figure 1: the same colours in both themes; on the dark page it sits on a light card
        "figure{background:var(--lk-card);padding:var(--lk-card-pad);border-radius:8px;color:var(--ink)}",
        ".key{background:%s}.key.out{background:%s;outline:1px solid %s}.key.dot{background:%s;border:2px solid %s}"
        % (fig["square"], fig["square_after"], fig["outline"], fig["dot"], fig["square"]),
        figure_css(pal, svg, "figure"),
        # the row of formats and the two boxes under the author's name
        '.lk-formats{display:flex;gap:8px;flex-wrap:wrap;margin:14px 0 10px;font:600 13px/1 "IBM Plex Sans",Arial,sans-serif}',
        ".lk-formats a,.lk-formats span{padding:8px 12px;border:1px solid var(--teal);border-radius:999px;color:var(--teal);text-decoration:none}",
        ".lk-formats .lk-on{background:var(--teal);color:var(--lk-on-accent)}",
        '.lk-label{border:1px solid var(--line);border-radius:8px;padding:10px 12px;margin:8px 0;font:14px/1.45 "IBM Plex Sans",Arial,sans-serif;background:var(--faint)}',
        ".lk-sum{margin:0;font-weight:600;color:var(--teal)}",
        ".lk-tog{all:unset;box-sizing:border-box;display:block;width:100%;cursor:pointer}",
        '.lk-tog::before{content:"";display:inline-block;border-style:solid;border-width:5px 0 5px 8px;'
        "border-color:transparent transparent transparent currentColor;margin-right:8px;vertical-align:1px}",
        '.lk-tog[aria-expanded="true"]::before{transform:rotate(90deg)}',
        '.lk-body p{margin:8px 0 0;font:14px/1.45 "IBM Plex Sans",Arial,sans-serif}.lk-body[hidden]{display:none}',
        # the dark and light switch
        ".lk-theme{display:flex;justify-content:flex-end;padding:8px 14px}.lk-theme[hidden]{display:none}",
        '.lk-theme button{all:unset;box-sizing:border-box;cursor:pointer;font:600 12px/1 "IBM Plex Sans",Arial,sans-serif;'
        "padding:9px 13px;color:var(--teal);border:1px solid var(--teal);background:var(--lk-page)}",
        ".lk-theme button+button{border-left:0}.lk-theme button:first-child{border-radius:999px 0 0 999px}"
        ".lk-theme button:last-child{border-radius:0 999px 999px 0}",
        '.lk-theme button[aria-pressed="true"]{background:var(--teal);color:var(--lk-on-accent)}',
        ".lk-tog:focus-visible,.lk-theme button:focus-visible{outline:2px solid var(--teal);outline-offset:2px}",
        # the mock-up mark
        ".lk-banner{position:fixed;left:0;right:0;bottom:0;background:%s;color:%s;font:600 12px/1 Arial,sans-serif;"
        "text-align:center;padding:7px;z-index:99;letter-spacing:.06em}" % (mock["mark_ground"], mock["mark_text"]),
        "@media print{.lk-formats,.lk-label,.lk-banner,.lk-theme{display:none}}",
    ]
    return "<style>" + "\n".join(rules) + "</style>"


# The one added script. It holds no word a reader sees. compare_words.py knows it by its fingerprint,
# so a change here must be made there too, by someone who has read it.
# It does three things: sets the theme the reader chose last (kept on the reader's own device), makes the
# switch work, and turns the two boxes under the author's name into drop-downs. With scripts off, the page
# follows the device's setting, the switch is not shown, and the two boxes stand open.
WEB_SCRIPT = """<script>(function(){var d=document,r=d.documentElement,K='lk-theme',s='auto';
try{s=localStorage.getItem(K)||'auto'}catch(e){}
if(s!=='light'&&s!=='dark')s='auto';
function set(v){s=v;if(v==='auto')r.removeAttribute('data-lk-theme');else r.setAttribute('data-lk-theme',v);
var b=d.querySelectorAll('[data-lk-set]');for(var i=0;i<b.length;i++)b[i].setAttribute('aria-pressed',String(b[i].getAttribute('data-lk-set')===v))}
set(s);
d.addEventListener('DOMContentLoaded',function(){
var g=d.querySelector('.lk-theme');
if(g){g.hidden=false;g.addEventListener('click',function(e){var t=e.target.closest('[data-lk-set]');if(!t)return;set(t.getAttribute('data-lk-set'));try{localStorage.setItem(K,s)}catch(x){}})}
set(s);
var q=d.querySelectorAll('.lk-sum');
for(var i=0;i<q.length;i++)(function(p){var body=d.getElementById(p.getAttribute('data-lk-for')),b=d.createElement('button');if(!body)return;
b.type='button';b.className='lk-tog';b.setAttribute('aria-controls',body.id);while(p.firstChild)b.appendChild(p.firstChild);p.appendChild(b);
function show(o){b.setAttribute('aria-expanded',String(o));body.hidden=!o}
show(p.getAttribute('data-lk-start')!=='closed');b.addEventListener('click',function(){show(body.hidden)})})(q[i]);
});})();</script>"""


def web_look(src, add, mock, pal, svg):
    """The author's page with nothing changed. Pieces are put in, each between two marks, so that taking them
    out again gives back the author's file byte for byte. The pieces: one style and one script in the head;
    the mock-up mark and the dark and light switch at the top of the body; the row of formats and two boxes
    under the author's name. The boxes are not <details>, because the page's own filter buttons hide and
    count every <details> on the page."""
    w = add["web"]
    fm = []
    for f in w["formats"]:
        fm.append('<a href="%s">%s</a>' % (esc(f["href"]), esc(f["label"])) if f["href"] else '<span class="lk-on">%s</span>' % esc(f["label"]))
    box = '<div class="lk-label"><p class="lk-sum" data-lk-for="%s" data-lk-start="%s">%s</p><div class="lk-body" id="%s">%s</div></div>'
    block = '<div class="lk-formats">%s</div>\n%s\n%s' % (
        "".join(fm),
        box % ("lk-what", "open", esc(w["labels_dropdown_summary"]), "lk-what",
               "".join("<p><b>%s:</b> %s</p>" % (esc(l["name"]), esc(l["text"])) for l in add["labels"])),
        box % ("lk-edition", "closed", esc(w["edition_dropdown_summary"]), "lk-edition",
               "<p>%s</p>" % esc(w["edition_dropdown_body"])))
    t = w["theme_switch"]
    switch = '<div class="lk-theme" role="group" aria-label="%s" hidden>%s</div>' % (
        esc(t["group_label"]),
        "".join('<button type="button" data-lk-set="%s" aria-pressed="false">%s</button>' % (esc(o["value"]), esc(o["label"]))
                for o in t["options"]))
    if [o["value"] for o in t["options"]] != ["auto", "light", "dark"]:
        sys.exit("additions: the theme switch must have the three values auto, light, dark, in that order")
    wrap = lambda s: ADD_START + s + ADD_END
    m = re.search(r'<p class="[^"]*\bbyline\b[^"]*">.*?</p>', src, re.S)
    if not m or src.count("</head>") != 1 or 'id="lk-' in src or "data-lk-" in src:
        sys.exit("the page has no author line, more than one </head>, or names the looks use; the web look was not made")
    out = src[:m.end()] + wrap(block) + src[m.end():]
    out = out.replace("</head>", wrap(web_css(pal, svg)) + wrap(WEB_SCRIPT) + "</head>", 1)
    b = re.search(r"<body[^>]*>", out)
    top = (wrap('<div class="lk-banner">%s</div>' % esc(add["mock_mark"])) if mock else "") + wrap(switch)
    return out[:b.end()] + top + out[b.end():]


def strip_added(text):
    return re.sub(re.escape(ADD_START) + r".*?" + re.escape(ADD_END), "", text, flags=re.S)


# ---------------------------------------------------------------- putting it together

def sha(path):
    return hashlib.sha256(open(path, "rb").read()).hexdigest()


def placeholders(x, where=""):
    found = []
    if isinstance(x, dict):
        for k, v in x.items():
            if not k.startswith("_"):
                found += placeholders(v, where + "/" + k)
    elif isinstance(x, list):
        for i, v in enumerate(x):
            found += placeholders(v, "%s/%d" % (where, i))
    elif isinstance(x, str) and PLACEHOLDER in x:
        found.append(where)
    return found


def main(argv):
    flags = [a for a in argv if a.startswith("--")]
    args = [a for a in argv if not a.startswith("--")]
    supplement = None
    if "--supplement" in argv:
        supplement = argv[argv.index("--supplement") + 1]
        args.remove(supplement)
    if len(args) != 5 or ("--mockup" in flags) == ("--final" in flags):
        sys.exit(__doc__)
    source, additions, index_csv, records_csv, out = args
    mock = "--mockup" in flags
    add = json.load(open(additions, encoding="utf-8"))
    left = placeholders(add)
    if left and not mock:
        sys.exit("--final refused: these values in the additions file are still placeholders:\n  " + "\n  ".join(left))
    src, pages, index, svg = read_source(source)
    pal = read_palette()
    os.makedirs(out, exist_ok=True)
    P = lambda name: os.path.join(out, name)

    rows = figure_rows(svg)
    fig_note = check_figure_against_supplement(rows, supplement) if supplement else \
        "the supplement's runs.csv was not given; the drawing was not cross-checked"

    # look B first: it is the author's file plus marked blocks, and must give the author's file back
    web = web_look(src, add, mock, pal, svg)
    if strip_added(web) != src:
        sys.exit("the web look does not give back the author's page when the added blocks are taken out")
    open(P("note.web.html"), "w", encoding="utf-8", newline="").write(web)

    # look A
    open(P("note.traditional.html"), "w", encoding="utf-8", newline="").write(Traditional(pages, svg, add, mock, pal).build())
    pdf_note = "not made (--no-pdf)"
    if "--no-pdf" not in flags:
        here = os.path.dirname(os.path.abspath(__file__))
        cmd = ["node", os.path.join(here, "make_pdf.js"), os.path.abspath(P("note.traditional.html")),
               os.path.abspath(P("note.traditional.pdf"))] + ([add["mock_mark"], pal["mock"]["mark_ground"]] if mock else [])
        r = subprocess.run(cmd, capture_output=True, text=True)
        if r.returncode != 0:
            sys.exit("the PDF was not made: " + (r.stderr or r.stdout).strip()[-400:])
        pdf_note = "made"

    # look C last: it names the fingerprints of the other two
    idx = [r for r in csv.DictReader(open(index_csv, newline="", encoding="utf-8"))]
    note_no = re.search(r"Symposium-(\d+)-", os.path.basename(source))
    row = next((r for r in idx if note_no and r["note"] == note_no.group(1)), idx[-1])
    facts = {"note": row["note"], "edition": row["edition"], "draft": row["draft"],
             "records": list(csv.DictReader(open(records_csv, newline="", encoding="utf-8"))),
             "pdf_sha256": sha(P("note.traditional.pdf")) if pdf_note == "made" else None,
             "web_sha256": sha(P("note.web.html"))}
    open(P("note.md"), "w", encoding="utf-8", newline="").write(Plain(pages, index, svg, add, mock, facts, fig_note).build())

    manifest = {"mode": "mockup" if mock else "final", "source_sha256": sha(source), "additions_sha256": sha(additions),
                "palette_sha256": sha(os.path.join(os.path.dirname(os.path.abspath(__file__)), "palette.json")),
                "web_script_sha256": hashlib.sha256(WEB_SCRIPT.encode("utf-8")).hexdigest(),
                "placeholders_left": left, "figure_1": fig_note, "pdf": pdf_note,
                "outputs": {n: sha(P(n)) for n in ("note.web.html", "note.traditional.html", "note.md")
                            + (("note.traditional.pdf",) if pdf_note == "made" else ())}}
    open(P("build-manifest.json"), "w", encoding="utf-8").write(json.dumps(manifest, indent=2) + "\n")
    print("built in %s (%s). Figure 1: %s. PDF: %s. Placeholders left: %d." %
          (out, manifest["mode"], fig_note, pdf_note, len(left)))


if __name__ == "__main__":
    main(sys.argv[1:])
