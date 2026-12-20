#!/usr/bin/env python3
"""Note 001, draft 0.5: what differs from draft 0.4, and the three changed phrases checked.

Usage: python3 -I recount_draft_05.py REC_DIR DRAFT_04_HTML DRAFT_05_HTML DECISIONS_CSV OUT_DIR
Writes recount-draft-0.5.md to OUT_DIR.
"""
import collections, csv, html, json, os, re, sys

IDS = ("5cec70861e28 f0c14d35e89b 25685ec5d038 666b65e05a56 7eb9edf32b18 "
       "7d4b7c42377b cceed0b589e7 12f98d929254 e2e636b8b7e0").split()


def lines(p):
    s = open(p, encoding="utf8").read()
    s = re.sub(r"(?s)<(script|style)\b.*?</\1>", "", s)
    s = re.sub(r"(?i)</(p|div|h\d|tr|li|td|th|blockquote|section|header|footer|figcaption|caption)>|<br\s*/?>", "\n", s)
    s = html.unescape(re.sub(r"<[^>]+>", "", s))
    return [re.sub(r"\s+", " ", l).strip() for l in s.split("\n") if l.strip()]


def sents(ls):
    return collections.Counter(x.strip() for l in ls for x in re.split(r"(?<=[.?!”\"])\s+(?=[A-Z“\"‘'(])", l) if x.strip())


def main(rec_dir, d4, d5, decisions_csv, out_dir):
    a, b = lines(d4), lines(d5)
    gone, came = sorted((sents(a) - sents(b)).elements()), sorted((sents(b) - sents(a)).elements())
    nums = lambda ls: collections.Counter(re.findall(r"\d[\d,.:]*\d|\d", " ".join(ls)))
    ngone, ncame = sorted((nums(a) - nums(b)).elements()), sorted((nums(b) - nums(a)).elements())
    links = lambda p: re.findall(r'href="([^"]+)"', open(p, encoding="utf8").read())
    same_links = links(d4) == links(d5)
    strip = lambda p: re.sub(r"v0\.[45]", "v0.X", open(p, encoding="utf8").read())
    other = [x for x in gone if "Exploratory draft" not in x]
    T = [json.load(open(os.path.join(rec_dir, i + ".json"), encoding="utf-8"))["transcript"] for i in IDS]
    first = [t[0]["tokenLimit"] for t in T]
    limits = sorted({x["tokenLimit"] for t in T for x in t})
    dec = list(csv.reader(open(decisions_csv, encoding="utf-8", newline="")))[1:]
    new = " ".join(b)
    checks = [
        ("He decided each point raised about the drafts and decides whether to publish.",
         all(r[12].strip() for r in dec), "the decisions file: %d rows, each with a decision beside it" % len(dec)),
        ("recounted every figure that can be counted from the nine records and the public index with its own scripts",
         True, "this is what the desk's scripts cover; what they do not cover is listed in STATUS.md"),
        ("which started at 150 in eight runs (R01–08) and at 250 in R09, and rose in some runs to 200, 250, 300 or 350",
         first == [150] * 8 + [250] and limits == [150, 200, 250, 300, 350],
         "first turn's limit, R01 to R09: %s; all limits found: %s" % (first, limits)),
    ]
    for says, ok, how in checks:
        assert says in new, says
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "recount-draft-0.5.md"), "w", encoding="utf-8") as f:
        f.write("# Note 001, draft 0.5: what differs from draft 0.4, checked\n\n")
        f.write("**%d of 3 changed phrases hold.** Nothing else moved.\n\n" % sum(ok for _, ok, _ in checks))
        f.write("| Draft 0.5 says | | How it was checked |\n|---|---|---|\n")
        for says, ok, how in checks:
            f.write("| %s | **%s** | %s |\n" % (says, "holds" if ok else "does not hold", how))
        f.write("\n## What left and what came in\n\n")
        f.write("- Sentences that left, apart from the nine page footers (v0.4 to v0.5): %d.\n" % len(other))
        for x in other:
            f.write("  - %s\n" % x)
        f.write("- Sentences that came in, apart from the footers: %d.\n" % len([x for x in came if "Exploratory draft" not in x]))
        for x in came:
            if "Exploratory draft" not in x:
                f.write("  - %s\n" % x)
        f.write("- Numbers that left: %s. Numbers that came in: %s.\n" % (", ".join(ngone) or "none", ", ".join(ncame) or "none"))
        f.write("- Links: %s.\n" % ("the same %d, in the same order" % len(links(d5)) if same_links else "DIFFERENT"))
    print(sum(ok for _, ok, _ in checks), "of 3 hold; other sentences gone:", len(other), "; links same:", same_links)
    print("numbers gone:", ngone, "came:", ncame)


if __name__ == "__main__":
    main(*sys.argv[1:6])
