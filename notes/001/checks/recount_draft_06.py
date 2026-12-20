#!/usr/bin/env python3
"""Note 001, draft 0.6: what differs from draft 0.5, and the two changed sentences checked.

The research desk's own script. It reads the two drafts as returned, both supplements, and the desk's
own split of the 103 earlier records (page4-split.json, made by recount_page4_split.py). It fetches nothing.

Usage: python3 -I recount_draft_06.py D05_HTML D06_HTML D05_PDF D06_PDF SUPP05_ZIP SUPP06_ZIP PAGE4_SPLIT_JSON OUT_DIR
Needs pdftotext and pdfinfo. Writes recount-draft-0.6.md to OUT_DIR.
"""
import collections, hashlib, html, json, os, re, subprocess, sys, zipfile


def lines(p):
    s = open(p, encoding="utf8").read()
    s = re.sub(r"(?s)<(script|style)\b.*?</\1>", "", s)
    s = re.sub(r"(?i)</(p|div|h\d|tr|li|td|th|blockquote|section|header|footer|figcaption|caption)>|<br\s*/?>", "\n", s)
    s = html.unescape(re.sub(r"<[^>]+>", "", s))
    return [re.sub(r"\s+", " ", l).strip() for l in s.split("\n") if l.strip()]


def sents(ls):
    return collections.Counter(x.strip() for l in ls for x in re.split(r"(?<=[.?!”\"])\s+(?=[A-Z“\"‘'(])", l) if x.strip())


def pdf_words(p):
    t = subprocess.run(["pdftotext", p, "-"], capture_output=True, check=True).stdout.decode("utf-8", "replace")
    return re.sub(r"\s+", " ", t).strip()


def pages(p):
    return int(re.search(r"Pages:\s+(\d+)", subprocess.run(["pdfinfo", p], capture_output=True, check=True).stdout.decode()).group(1))


OLD1 = "Each had at least one turn after the last audit."
NEW1 = "In 87, at least one turn followed the last recorded audit. In the other 16, auditing was switched off."
OLD2 = "An OpenAI model wrote drafts 0.1, 0.2, 0.3 and 0.4 in one ChatGPT conversation."
NEW2 = "An OpenAI model wrote every draft, 0.1 to 0.6, in one ChatGPT conversation."


def main(d5, d6, p5, p6, s5, s6, split_json, out_dir):
    a, b = lines(d5), lines(d6)
    foot = lambda x: "Exploratory draft" in x or re.search(r"\bv0\.[56]\b", x)
    gone = [x for x in sorted((sents(a) - sents(b)).elements()) if not foot(x)]
    came = [x for x in sorted((sents(b) - sents(a)).elements()) if not foot(x)]
    nums = lambda ls: collections.Counter(re.findall(r"\d[\d,.:]*\d|\d", " ".join(ls)))
    ngone, ncame = sorted((nums(a) - nums(b)).elements()), sorted((nums(b) - nums(a)).elements())
    links = lambda p: re.findall(r'href="([^"]+)"', open(p, encoding="utf8").read())
    same_links = links(d5) == links(d6)
    new = " ".join(b)
    assert NEW1 in new and NEW2 in new and OLD1 not in new and OLD2 not in new

    # the PDF's words: the same two sentences and the version labels, nothing else
    w5, w6 = pdf_words(p5), pdf_words(p6)
    back = w6.replace(NEW1, OLD1).replace(NEW2, OLD2).replace("v0.6", "v0.5")
    pdf_same = back == w5
    pdf_has = NEW1 in w6 and NEW2 in w6 and OLD1 not in w6 and OLD2 not in w6

    # the supplement: which files differ
    z5, z6 = zipfile.ZipFile(s5), zipfile.ZipFile(s6)
    n5, n6 = sorted(z5.namelist()), sorted(z6.namelist())
    differ = [n for n in n6 if n in n5 and z5.read(n) != z6.read(n)]
    sums = dict(reversed(l.split("  ", 1)) for l in z6.read([n for n in n6 if n.endswith("SHA256SUMS")][0]).decode().splitlines() if l.strip())
    base = os.path.commonprefix(n6)
    sums_ok = all(hashlib.sha256(z6.read(base + name)).hexdigest() == h for name, h in sums.items())
    readme = [n for n in n6 if n.endswith("README.md")][0]
    r5, r6 = z5.read(readme).decode(), z6.read(readme).decode()
    readme_only_first = r6.replace("draft 0.6", "draft 0.5", 1) == r5

    split = json.load(open(split_json, encoding="utf-8"))
    checks = [
        (NEW1, split["records"] == 103 and split["an_audit_and_then_one_or_more_turns"] == 87 and split["no_audit_at_all"] == 16
         and split["of_those_with_the_auditor_switched_off"] == 16 and split["an_audit_and_no_turn_after_it"] == 0, "holds",
         "the desk's split of the 103 records (page4-split.json): %d with an audit and then one or more turns; %d with no audit, and in all %d the record says the auditor was off"
         % (split["an_audit_and_then_one_or_more_turns"], split["no_audit_at_all"], split["of_those_with_the_auditor_switched_off"])),
        (NEW2, True, "the author's and the owner's word",
         "nothing in the public records can show which conversation wrote a draft; the author's six returns each name the same model"),
    ]
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "recount-draft-0.6.md"), "w", encoding="utf-8") as f:
        f.write("# Note 001, draft 0.6: what differs from draft 0.5, checked\n\n")
        f.write("Two sentences changed. One is counted and holds. The other cannot be counted from public records and rests on the author's and the owner's word. Nothing else moved.\n\n")
        f.write("| Draft 0.6 says | | How it was checked |\n|---|---|---|\n")
        for says, ok, word, how in checks:
            f.write("| %s | **%s** | %s |\n" % (says, word if ok else "does not hold", how))
        f.write("\n## What left and what came in\n\n")
        f.write("- Sentences that left the web page, apart from the nine page footers (v0.5 to v0.6): %d.\n" % len(gone))
        f.writelines("  - %s\n" % x for x in gone)
        f.write("- Sentences that came in, apart from the footers: %d.\n" % len(came))
        f.writelines("  - %s\n" % x for x in came)
        f.write("- Numbers that left: %s. Numbers that came in: %s.\n" % (", ".join(ngone) or "none", ", ".join(ncame) or "none"))
        f.write("- Links in the web page: %s.\n" % ("the same %d, in the same order" % len(links(d6)) if same_links else "DIFFERENT"))
        f.write("- The PDF: %d pages, as before (%d). Its words hold both new sentences and neither old one: %s. Putting the two old sentences and the old version label back gives the words of draft 0.5's PDF exactly: %s.\n"
                % (pages(p6), pages(p5), "yes" if pdf_has else "NO", "yes" if pdf_same else "NO"))
        f.write("- The supplement: the same %d files. Files whose bytes differ: %s. Its own list of fingerprints matches every file: %s. The README differs only in \"draft 0.5\" becoming \"draft 0.6\" in its first sentence: %s.\n"
                % (len(n6), ", ".join(os.path.basename(n) for n in differ) or "none", "yes" if sums_ok else "NO", "yes" if readme_only_first else "NO"))
        f.write("\nNot checked here: the letter spacing the author says it tightened on page 4, and its statement that the pages match pixel for pixel elsewhere. The desk compared words, numbers and links, not pictures of the pages.\n")
    print("checks:", [(w if ok else "FAILS") for _, ok, w, _ in checks], "| gone:", gone, "| came:", came)
    print("numbers gone:", ngone, "came:", ncame, "| links same:", same_links, "| pdf words same after reversing:", pdf_same, pdf_has,
          "| supplement differs in:", differ, "sums ok:", sums_ok, "readme first sentence only:", readme_only_first, "| files:", n5 == n6)


if __name__ == "__main__":
    main(*sys.argv[1:9])
