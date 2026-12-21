#!/usr/bin/env python3
"""Makes the source of draft 0.7 from the note's web page of draft 0.6.

  python3 -I make_draft_0_7.py DRAFT-0.6.html changes-0.6-to-0.7.json OUT.html REPORT.md
  python3 -I make_draft_0_7.py --undo DRAFT-0.7-SOURCE.html changes-0.6-to-0.7.json OUT-0.6.html

Each change in the list is a piece of the page's text. It must be found exactly the stated number of
times, or the script stops and writes nothing. After the changes, the script confirms that the new page
differs from the old one in those places and nowhere else: it undoes each change in the new page and
compares the result with the old page, byte for byte. Standard library only.

With --undo it goes the other way: it takes draft 0.7's source, undoes each change, writes the page that
results and prints its SHA-256. A reader who has only draft 0.7 can so make draft 0.6's web page again
and compare its fingerprint with the one the note's page gives for draft 0.6.
"""
import hashlib, json, sys


def sha(b):
    return hashlib.sha256(b).hexdigest()


def undo():
    src_path, changes_path, out_path = sys.argv[2:5]
    page = open(src_path, "rb").read().decode("utf-8")
    changes = json.load(open(changes_path, encoding="utf-8"))["changes"]
    for c in reversed(changes):
        found = page.count(c["new"])
        if found != c["count"]:
            sys.exit("change %d: its new text is found %d times, expected %d. Nothing written." % (c["n"], found, c["count"]))
        page = page.replace(c["new"], c["old"])
    data = page.encode("utf-8")
    open(out_path, "wb").write(data)
    print("%d changes undone in %d places" % (len(changes), sum(c["count"] for c in changes)))
    print("SHA-256 of the page written: %s" % sha(data))


def main():
    if len(sys.argv) == 5 and sys.argv[1] == "--undo":
        return undo()
    if len(sys.argv) != 5:
        sys.exit(__doc__)
    src_path, changes_path, out_path, report_path = sys.argv[1:5]
    old_bytes = open(src_path, "rb").read()
    page = old_bytes.decode("utf-8")
    changes = json.load(open(changes_path, encoding="utf-8"))["changes"]
    lines = []
    for c in changes:
        found = page.count(c["old"])
        if found != c["count"]:
            sys.exit("change %d: found %d times, expected %d. Nothing written." % (c["n"], found, c["count"]))
        if c["new"] in page:
            sys.exit("change %d: its new text is already in the page. Nothing written." % c["n"])
        page = page.replace(c["old"], c["new"])
        lines.append((c["n"], c["count"], c["what"], c["from"], c["old"], c["new"]))
    back = page
    for c in reversed(changes):
        if back.count(c["new"]) != c["count"]:
            sys.exit("change %d: cannot be undone cleanly. Nothing written." % c["n"])
        back = back.replace(c["new"], c["old"])
    if back.encode("utf-8") != old_bytes:
        sys.exit("the new page differs from the old one outside the listed changes. Nothing written.")
    new_bytes = page.encode("utf-8")
    open(out_path, "wb").write(new_bytes)
    r = ["# Draft 0.7's source: what changed from draft 0.6", "",
         "Written by `make_draft_0_7.py`. Not edited by hand.", "",
         "- Draft 0.6's web page: %d bytes, SHA-256 `%s`." % (len(old_bytes), sha(old_bytes)),
         "- Draft 0.7's source: %d bytes, SHA-256 `%s`." % (len(new_bytes), sha(new_bytes)),
         "- Changes: %d, in %d places." % (len(lines), sum(x[1] for x in lines)),
         "- Undoing the changes gives draft 0.6's page again, byte for byte: yes.", ""]
    for n, count, what, frm, old, new in lines:
        r += ["## %d. %s" % (n, what), "", "- From: %s." % frm, "- Places: %d." % count, "",
              "Was:", "", "```", old, "```", "", "Is:", "", "```", new, "```", ""]
    open(report_path, "w", encoding="utf-8").write("\n".join(r))
    print("draft 0.7's source written: %d changes in %d places" % (len(lines), sum(x[1] for x in lines)))


if __name__ == "__main__":
    main()
