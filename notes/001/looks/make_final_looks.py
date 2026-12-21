#!/usr/bin/env python3
"""Make the one build of a note's three looks that an edition carries, and write its record.

  python3 -I make_final_looks.py OUT_FOLDER candidate|final

Run from anywhere; the script finds the note's files from its own place, research/notes/001/looks-build/.
It is run once for an edition, by hand. The export does not run it: the printing program writes the time
into the PDF, so every build gives a PDF with a new fingerprint. The export copies the files this script
made and checks them against build-record.json.

"candidate" and "final" make the same files. The word goes into the build record, and the export prints
a plain line on the edition's pages while it says "candidate".

Steps, each of which must succeed:

  1. make_draft_0_7.py   draft 0.6's web page and the list of changes give draft 0.7's source, which must
                         be the saved source, byte for byte
  2. build_looks.py      --final: no mock-up mark, and no placeholder left in additions.json
  3. compare_words.py    0 unexplained words in each look
  4. compare_words.py    selftest: every altered copy must fail
  5. check_contrast.py   no colour pair under its floor

Needs: Python 3, Node with Playwright and its Chromium, Poppler (pdftotext, pdfinfo). Standard library only.
"""
import datetime, hashlib, json, os, re, shutil, subprocess, sys, tempfile, zipfile

HERE = os.path.dirname(os.path.abspath(__file__))
N = os.path.dirname(HERE)
NOTE, EDITION, DRAFT, EARLIER = "001", "1", "0.7", "0.6"
STEM = "Symposium-001-Family-Engagement-v"
EARLIER_PAGE = os.path.join(N, "draft", EARLIER, STEM + EARLIER + ".html")
SUPPLEMENT = os.path.join(N, "draft", EARLIER, "Symposium-001-Research-Materials-v%s.zip" % EARLIER)
SOURCE = os.path.join(N, "draft", DRAFT, "made-by-script", STEM + DRAFT + ".source.html")
RECORDS = os.path.join(N, "corpus", "records.csv")
# The names the three looks carry in the edition. additions.json's links must agree with them.
EDITION_NAMES = {"web_page": STEM + DRAFT + ".html", "pdf": STEM + DRAFT + ".pdf", "plain_copy": STEM + DRAFT + ".md"}
BUILT = {"web_page": "note.web.html", "pdf": "note.traditional.pdf", "plain_copy": "note.md"}
# The files that decide what the build makes and how it is checked. The export stops if one of them has
# changed since the build. (check_looks.py and this script are not in the list: they make no part of a look.)
KIT = ["build_looks.py", "compare_words.py", "check_contrast.py", "make_draft_0_7.py", "make_pdf.js", "palette.json"]


def sha(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()


def run(cmd, what):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        sys.exit("STOPPED at %s:\n%s" % (what, (r.stdout + r.stderr).strip()[-1500:]))
    return r.stdout


def tool(cmd):
    try:
        r = subprocess.run(cmd, capture_output=True, text=True)
        return (r.stdout + r.stderr).strip().split("\n")[0]
    except OSError:
        return "not found"


def main():
    if len(sys.argv) != 3 or sys.argv[2] not in ("candidate", "final"):
        sys.exit(__doc__)
    out, status = os.path.abspath(sys.argv[1]), sys.argv[2]
    py = [sys.executable, "-I", "-B"]
    add_path, changes_path = os.path.join(HERE, "additions.json"), os.path.join(HERE, "changes-0.6-to-0.7.json")
    add = json.load(open(add_path, encoding="utf-8"))
    hrefs = {f["label"]: f["href"] for f in add["web"]["formats"]}
    if hrefs.get("PDF") != EDITION_NAMES["pdf"] or hrefs.get("Plain text") != EDITION_NAMES["plain_copy"]:
        sys.exit("STOPPED: the web page's links in additions.json are not the edition's file names")
    if os.path.exists(out):
        sys.exit("STOPPED: %s exists. A build is made once; remove the folder by hand to make another." % out)
    tmp = tempfile.mkdtemp()
    try:
        # 1. the source
        made = os.path.join(tmp, "source.html")
        run(py + [os.path.join(HERE, "make_draft_0_7.py"), EARLIER_PAGE, changes_path, made, os.path.join(tmp, "changes.md")], "making the source")
        if open(made, "rb").read() != open(SOURCE, "rb").read():
            sys.exit("STOPPED: the source made now is not the saved source")
        # 2. the build; the builder reads the note's number, edition and draft from a small table
        facts = os.path.join(tmp, "facts.csv")
        open(facts, "w", encoding="utf-8").write("note,edition,draft\n%s,%s,%s\n" % (NOTE, EDITION, DRAFT))
        sup = os.path.join(tmp, "supplement")
        with zipfile.ZipFile(SUPPLEMENT) as z:
            for i in z.infolist():
                assert not i.filename.startswith("/") and ".." not in i.filename.split("/")
            z.extractall(sup)
        os.makedirs(out)
        line = run(py + [os.path.join(HERE, "build_looks.py"), SOURCE, add_path, facts, RECORDS, out, "--final", "--supplement", sup], "the build").strip()
        # 3 and 4. the word check and its self-test (the self-test writes the report, with the check in it)
        # The reports are written outside the build's folder and copied in afterwards: the self-test copies
        # that folder for each altered copy, and must not find its own working folder inside it.
        rep = os.path.join(tmp, "reports")
        os.makedirs(rep)
        run(py + [os.path.join(HERE, "compare_words.py"), SOURCE, add_path, out, os.path.join(rep, "CHECK.md")], "the word check")
        st = run(py + [os.path.join(HERE, "compare_words.py"), "selftest", SOURCE, add_path, out, os.path.join(rep, "CHECK.md")], "the word check's self-test")
        shutil.copyfile(os.path.join(rep, "CHECK.md"), os.path.join(out, "CHECK.md"))
        check = open(os.path.join(out, "CHECK.md"), encoding="utf-8").read()
        rows = re.findall(r"^\| (The [^|]*?) \(`([^`]+)`\) \| (\d+) \| (\d+) \| (\d+) \| (\d+) \| (\d+) \| \*\*(\d+)\*\* \|$", check, re.M)
        if len(rows) < 3 or any(r[7] != "0" for r in rows):
            sys.exit("STOPPED: the word check's report does not show 0 unexplained words in every look")
        n_failed = len(re.findall(r"the check FAILS it", check))
        # 5. the colours
        contrast = run(py + [os.path.join(HERE, "check_contrast.py"), os.path.join(HERE, "palette.json"), os.path.join(rep, "CONTRAST.md"), out], "the contrast check").strip().split("\n")[-1]
        shutil.copyfile(os.path.join(rep, "CONTRAST.md"), os.path.join(out, "CONTRAST.md"))
        pages = int(re.search(r"Pages:\s+(\d+)", run(["pdfinfo", os.path.join(out, BUILT["pdf"])], "pdfinfo")).group(1))
        manifest = json.load(open(os.path.join(out, "build-manifest.json"), encoding="utf-8"))
        if manifest["mode"] != "final" or manifest["placeholders_left"]:
            sys.exit("STOPPED: the build is not a final build")
        record = {
            "what_this_is": "The record of the one build of this note's three looks that the edition carries. Written by make_final_looks.py; not edited by hand.",
            "status": status,
            "note": NOTE, "edition": int(EDITION), "draft": DRAFT,
            "built_utc": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
            "edition_names": EDITION_NAMES,
            "looks_sha256": {k: sha(os.path.join(out, v)) for k, v in BUILT.items()},
            "pdf_pages": pages,
            "source_name": os.path.basename(SOURCE),
            "source_sha256": sha(SOURCE),
            "earlier_draft": EARLIER,
            "earlier_draft_web_page_sha256": sha(EARLIER_PAGE),
            "changes_sha256": sha(changes_path),
            "additions_sha256": sha(add_path),
            "kit_sha256": {f: sha(os.path.join(HERE, f)) for f in KIT},
            "supplement_used_for_figure_1": {"name": os.path.basename(SUPPLEMENT), "sha256": sha(SUPPLEMENT)},
            "records_list_sha256": sha(RECORDS),
            "figure_1": manifest["figure_1"],
            "word_check": [{"look": r[0], "file": r[1], "words_in_source": int(r[2]), "words_in_look": int(r[3]), "added_by_rule": int(r[4]),
                            "dropped_by_rule": int(r[5]), "moved_by_rule": int(r[6]), "unexplained": int(r[7])} for r in rows],
            "self_test": {"altered_copies_that_failed": n_failed, "result": st.strip().split("\n")[-1] if st.strip() else ""},
            "contrast": contrast,
            "made_with": {"python": sys.version.split()[0], "node": tool(["node", "--version"]),
                          "playwright": tool(["node", "-e", "console.log(require('playwright/package.json').version)"]),
                          "pdftotext": tool(["pdftotext", "-v"])},
            "limits": ["The word check compares words, not punctuation or spacing. The web page is also compared byte for byte with the source once its marked added blocks are taken out.",
                       "A new build gives the same words and a PDF with a different fingerprint, because the printing program writes the time into the file."],
        }
        open(os.path.join(out, "build-record.json"), "w", encoding="utf-8").write(json.dumps(record, indent=2, ensure_ascii=False) + "\n")
        print(line)
        print("word check: %s" % "; ".join("%s %s unexplained" % (r[0], r[7]) for r in rows))
        print("self-test: %d altered copies failed" % n_failed)
        print(contrast)
        print("build record written: %s (%s, %d pages)" % (os.path.join(out, "build-record.json"), status, pages))
    except SystemExit:
        shutil.rmtree(out, ignore_errors=True)   # a build that stopped leaves no folder behind
        raise
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


if __name__ == "__main__":
    main()
