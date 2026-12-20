#!/usr/bin/env python3
"""Read the public catalogue page (ERIC, the US Education Department's index) for each of the three works
Note 001 cites, and write down what the catalogue says of each: journal, volume, issue, pages, type.

Usage: python3 -I read_citations.py PAGES_DIR OUT_DIR
PAGES_DIR holds the three pages as fetched with curl, one file per work, named by its catalogue number:
  curl -o EJ794816.html "https://eric.ed.gov/?id=EJ794816"     (and EJ590423, ED593896)
The site closes the connection on Python's own fetcher, so the fetch is curl's. Reads only; no key.
A catalogue page is not the work. This settles a reference's details, not what the work says.
"""
import hashlib, html, json, os, re, sys

WORKS = {"EJ794816": "Jackson and Remillard (2005)", "EJ590423": "Lareau and Horvat (1999)", "ED593896": "Mapp and Kuttner (2013)"}

def main(work, out):
    os.makedirs(out, exist_ok=True)
    rows = []
    for eid, name in WORKS.items():
        url = "https://eric.ed.gov/?id=" + eid
        raw = open(os.path.join(work, eid + ".html"), "rb").read()
        s = raw.decode("utf-8", "replace")
        t = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", re.sub(r"(?s)<(script|style).*?</\1>", " ", s))))
        g = lambda pat: (re.search(pat, t) or [None, None])[1]
        rows.append({"work": name, "catalogue_page": url, "page_sha256": hashlib.sha256(raw).hexdigest(),
                     "title_line": (re.search(r"<title>(.*?)</title>", s, re.S).group(1).strip()),
                     "source_line": g(r"((?:School Community Journal|Sociology of Education) , v\d+ n\d+ p[\d-]+ [A-Za-z-]+ \d{4})"),
                     "pages": g(r"Pages: (\S+)"), "publication_type": g(r"Publication Type: (.*?) Education Level"),
                     "abstract_opens": g(r"Available Date: N/A (.{0,700})")})
    json.dump(rows, open(os.path.join(out, "citations-eric.json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    for r in rows:
        print(r["work"], "|", r["source_line"], "|", r["pages"], "|", r["publication_type"])

if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
