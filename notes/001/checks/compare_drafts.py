#!/usr/bin/env python3
"""Show every difference in words and in links between two drafts' HTML files.

The research desk's own script. Used to see that a revision changed what its
change list says and nothing else.

  python3 -I compare_drafts.py OLD.html NEW.html > diff.txt
"""
import difflib, html, re, sys


def text(p):
    s = open(p, encoding="utf8").read()
    s = re.sub(r"(?s)<(script|style)\b.*?</\1>", "", s)
    s = re.sub(r"(?i)</(p|div|h\d|tr|li|td|th|blockquote|section|header|footer|figcaption|caption)>|<br\s*/?>", "\n", s)
    s = html.unescape(re.sub(r"<[^>]+>", "", s))
    return [re.sub(r"\s+", " ", l).strip() for l in s.split("\n") if l.strip()]


links = lambda p: re.findall(r'href="([^"]+)"', open(p, encoding="utf8").read())
a, b = sys.argv[1], sys.argv[2]
la, lb = links(a), links(b)
print(f"links: {len(la)} in the old, {len(lb)} in the new; " + ("the same, in the same order" if la == lb else "DIFFERENT"))
print("lines of words that differ (- old, + new):")
for l in difflib.unified_diff(text(a), text(b), n=0, lineterm=""):
    if not l.startswith(("---", "+++", "@@")):
        print(l)
