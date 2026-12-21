#!/usr/bin/env python3
"""Check the contrast of every colour pair the three looks use. Standard library only.

  python3 -I check_contrast.py [PALETTE_JSON] [REPORT_MD] [BUILT_FOLDER]

It reads palette.json (beside this script unless another is named): the colours, and the list of pairs,
each a colour set on another. For each pair it works out the contrast the WCAG 2 way, from 1 (no
difference) to 21 (black on white), and fails the pair if it is under its floor:

  text         4.5 to 1   words of ordinary size
  large        3 to 1     words of 24 px and up, or 19 px bold and up
  graphic      3 to 1     a mark a reader must see to follow the page (a square, a button's edge)
  decoration   no floor   a line that carries no meaning; reported, not judged

A graphic pair may name an outline. Then it passes if the mark or its outline reaches 3 to 1.

With BUILT_FOLDER it also reads note.web.html and note.traditional.html there and lists every colour
written in them that palette.json does not hold. The author's own colours are still in the web page's
file, overridden by the added style; those are listed apart and are not faults.

Exit code 1 if any pair is under its floor, or a built page holds a colour from nowhere.
What it does not do: it does not look at the page as drawn. A rule that fails to apply would not be seen
here; that is what the pictures are for.
"""
import json, os, re, sys

FLOOR = {"text": 4.5, "large": 3.0, "graphic": 3.0, "decoration": None}


def luminance(colour):
    r, g, b = (int(colour[i:i + 2], 16) / 255 for i in (1, 3, 5))
    lin = lambda c: c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4
    return 0.2126 * lin(r) + 0.7152 * lin(g) + 0.0722 * lin(b)


def contrast(a, b):
    la, lb = luminance(a), luminance(b)
    return (max(la, lb) + 0.05) / (min(la, lb) + 0.05)


def colour(pal, ref):
    group, name = ref.split(".")
    return pal[group][name]


def long_form(c):
    c = c.lower()
    return "#" + "".join(ch * 2 for ch in c[1:]) if len(c) == 4 else c


def main(argv):
    here = os.path.dirname(os.path.abspath(__file__))
    palette = argv[0] if len(argv) > 0 else os.path.join(here, "palette.json")
    report = argv[1] if len(argv) > 1 else None
    built = argv[2] if len(argv) > 2 else None
    pal = json.load(open(palette, encoding="utf-8"))
    rows, failed = [], 0
    for p in pal["pairs"]:
        fg, bg = colour(pal, p["fg"]), colour(pal, p["bg"])
        c = contrast(fg, bg)
        floor = FLOOR[p["kind"]]
        note, ok = "", floor is None or c >= floor
        if "outline" in p:
            oc = contrast(colour(pal, p["outline"]), bg)
            note = "outline %s: %.2f" % (colour(pal, p["outline"]), oc)
            ok = ok or oc >= floor
        failed += 0 if ok else 1
        rows.append((p["where"], p["what"], fg, bg, c, p["kind"], floor, note, ok))

    fig = pal["figure"]
    L = ["# Contrast of every colour pair the three looks use", "",
         "Colours and pairs: `%s`. Contrast worked out the WCAG 2 way. Floors: text 4.5, large text 3, a mark 3; decoration is reported, not judged." % os.path.basename(palette), "",
         "**Result: %d pairs, %d under their floor.**" % (len(rows), failed), "",
         "| Where | What | Colour | On | Contrast | Kind | Floor | Passes |", "| --- | --- | --- | --- | --- | --- | --- | --- |"]
    for where, what, fg, bg, c, kind, floor, note, ok in rows:
        L.append("| %s | %s | `%s` | `%s` | %.2f%s | %s | %s | %s |" % (where, what, fg, bg, c, " (%s)" % note if note else "", kind,
                 "none" if floor is None else ("%.1f" % floor), "not judged" if floor is None else ("yes" if ok else "**NO**")))
    sq, sq2, card = fig["square"], fig["square_after"], fig["card"]
    L += ["", "## Figure 1: can the two kinds of square be told apart without colour?", "",
          "- Lightness of the darker square: %.3f. Of the lighter square: %.3f. (0 is black, 1 is white.)" % (luminance(sq), luminance(sq2)),
          "- The two against each other: %.2f to 1. The floor for a mark is 3." % contrast(sq, sq2),
          "- The lighter square also has an outline in the darker colour, so it does not rest on colour or on lightness alone.",
          "- Darker square on white: %.2f. On the dark page's light card: %.2f." % (contrast(sq, "#ffffff"), contrast(sq, card)),
          "- Lighter square on white: %.2f. On the card: %.2f. Its outline on the card: %.2f." % (contrast(sq2, "#ffffff"), contrast(sq2, card), contrast(fig["outline"], card)),
          "- White dot in a darker square: %.2f. In a lighter square: %.2f." % (contrast(fig["dot"], sq), contrast(fig["dot"], sq2))]
    strangers = 0
    if built:
        known = set()
        for group in ("light", "dark", "figure", "paper", "mock"):
            known |= {v for k, v in pal[group].items() if not k.startswith("_")}
        authors = {long_form(k) for k in pal["source_figure_colours"] if not k.startswith("_")}
        L += ["", "## Colours written in the built pages", ""]
        for name in ("note.web.html", "note.traditional.html"):
            text = open(os.path.join(built, name), encoding="utf-8").read()
            if name == "note.web.html":
                added = "".join(re.findall(r"<!-- looks:added:start -->(.*?)<!-- looks:added:end -->", text, flags=re.S))
                rest = re.sub(r"<!-- looks:added:start -->.*?<!-- looks:added:end -->", "", text, flags=re.S)
                rest_css = "".join(re.findall(r"<style[^>]*>(.*?)</style>", rest, flags=re.S))
                authors_css = {long_form(c) for c in re.findall(r"#[0-9a-fA-F]{6}\b|#[0-9a-fA-F]{3}\b", rest_css)}
                authors_all = authors | authors_css
                words_white = len(re.findall(r"[:\s]white\b", rest_css))
            else:
                added, authors_all, words_white = text, authors, 0
            # in the added part: a colour counts where it is a value; the author's colours appear there only as
            # the thing a rule looks for, [fill="#00665e"], which is not a use
            uses = re.sub(r'\[fill="[^"]*"\]', "", re.sub(r"<svg.*?</svg>", "", added, flags=re.S))
            found = {long_form(c) for c in re.findall(r"#[0-9a-fA-F]{6}\b|#[0-9a-fA-F]{3}\b", uses)}
            odd = sorted(c for c in found if c not in known)
            named = sorted(set(re.findall(r"(?:color|background|border[a-z-]*|outline|fill|stroke)\s*:\s*[^;}]*?\b(white|black|red|blue|green|grey|gray)\b", uses)))
            strangers += len(odd) + len(named)
            L.append("- `%s`: %d colours in the parts the looks wrote, %d of them not in the palette%s%s." % (
                name, len(found), len(odd), (": " + ", ".join(odd)) if odd else "",
                ("; colour names used: " + ", ".join(named)) if named else ""))
            if name == "note.web.html":
                L.append("  - The author's own part of the file still holds %d colours of its own (%s) and the word `white` %d times. "
                         "They are left in place so the file stays the author's byte for byte. The added style sets each aside; see the theme report for the list."
                         % (len(authors_all), ", ".join(sorted(authors_all)), words_white))
    L += ["", "**%s**" % ("PASSED" if failed == 0 and strangers == 0 else "NOT PASSED: %d pairs under their floor, %d colours from nowhere" % (failed, strangers))]
    text = "\n".join(L) + "\n"
    if report:
        open(report, "w", encoding="utf-8").write(text)
    print("%d pairs, %d under their floor; %d colours not from the palette. %s" % (len(rows), failed, strangers, "PASSED" if failed == 0 and strangers == 0 else "NOT PASSED"))
    for where, what, fg, bg, c, kind, floor, note, ok in rows:
        if not ok:
            print("  under its floor: %s, %s: %s on %s is %.2f, floor %s" % (where, what, fg, bg, c, floor))
    return 0 if failed == 0 and strangers == 0 else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
