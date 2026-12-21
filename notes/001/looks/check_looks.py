#!/usr/bin/env python3
"""Check the three looks of a note against the record of the build that made them.

  python3 -I check_looks.py NOTE_FOLDER WORK_FOLDER

NOTE_FOLDER holds the three looks under the names they carry in the edition. This script sits in the
folder that holds the kit: build-record.json, the source page, additions.json, changes-0.6-to-0.7.json
and compare_words.py. WORK_FOLDER is any empty folder of your own.

It does four things, and stops with exit code 1 if one fails:

  1. Each look's SHA-256 is the one in the build record.
  2. The source page, the list of added words and the list of changes are the ones the build used.
  3. Undoing the listed changes in the source page gives a page with the SHA-256 the record gives for
     the earlier draft's web page.
  4. The word check, compare_words.py, is run on the three looks: every word of the source page must be
     in each look, in order, and every other word must be explained by a named rule.

Standard library only. Step 4 needs pdftotext, from Poppler. Nothing is fetched.
"""
import hashlib, json, os, shutil, subprocess, sys

BUILDER_NAMES = {"web_page": "note.web.html", "pdf": "note.traditional.pdf", "plain_copy": "note.md"}


def sha(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()


def main():
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    note, work = sys.argv[1:3]
    kit = os.path.dirname(os.path.abspath(__file__))
    rec = json.load(open(os.path.join(kit, "build-record.json"), encoding="utf-8"))
    bad = []

    def say(ok, text):
        print(("ok    " if ok else "FAULT ") + text)
        if not ok:
            bad.append(text)

    for look, name in rec["edition_names"].items():
        p = os.path.join(note, name)
        say(os.path.isfile(p) and sha(p) == rec["looks_sha256"][look], "%s is the file the build made (%s)" % (name, look.replace("_", " ")))
    for key, name in (("source_sha256", rec["source_name"]), ("additions_sha256", "additions.json"), ("changes_sha256", "changes-0.6-to-0.7.json")):
        say(sha(os.path.join(kit, name)) == rec[key], "%s is the one the build used" % name)

    page = open(os.path.join(kit, rec["source_name"]), "rb").read().decode("utf-8")
    changes = json.load(open(os.path.join(kit, "changes-0.6-to-0.7.json"), encoding="utf-8"))["changes"]
    clean = True
    for c in reversed(changes):
        clean = clean and page.count(c["new"]) == c["count"]
        page = page.replace(c["new"], c["old"])
    back = hashlib.sha256(page.encode("utf-8")).hexdigest()
    say(clean and back == rec["earlier_draft_web_page_sha256"],
        "undoing the %d listed changes gives the earlier draft's web page (SHA-256 %s)" % (len(changes), rec["earlier_draft_web_page_sha256"]))

    if bad:
        print("\n%d fault(s). The word check was not run." % len(bad))
        sys.exit(1)
    os.makedirs(work, exist_ok=True)
    for look, name in rec["edition_names"].items():
        shutil.copyfile(os.path.join(note, name), os.path.join(work, BUILDER_NAMES[look]))
    report = os.path.join(work, "CHECK.md")
    r = subprocess.run([sys.executable, "-I", "-B", os.path.join(kit, "compare_words.py"), os.path.join(kit, rec["source_name"]),
                        os.path.join(kit, "additions.json"), work, report], capture_output=True, text=True)
    sys.stdout.write(r.stdout)
    if r.returncode != 0:
        sys.stderr.write(r.stderr)
    say(r.returncode == 0, "the word check passes: no word unexplained in any of the three looks (its report: %s)" % report)
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
