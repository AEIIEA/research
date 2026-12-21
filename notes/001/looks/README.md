# Note 001: three looks from one set of words

The note is published in three looks:

- a **PDF** laid out like a traditional paper, 11 pages: [`Symposium-001-Family-Engagement-v0.7.pdf`](../Symposium-001-Family-Engagement-v0.7.pdf);
- a **web page** that fits a phone, with a light and a dark theme: [`Symposium-001-Family-Engagement-v0.7.html`](../Symposium-001-Family-Engagement-v0.7.html);
- a **plain copy** for AI agents, with a block of facts first and then the words: [`Symposium-001-Family-Engagement-v0.7.md`](../Symposium-001-Family-Engagement-v0.7.md).

All three were made by script from one page, the source of draft 0.7. No look was edited by hand. This folder holds the scripts, their settings, and the record of the one build this edition carries.

## What the looks are made from

1. **Draft 0.6's web page**, as the author's model returned it on 19 December 2026. Its SHA-256 is `4cf1b22e84b0a7a55fb41cd59c8f4fbbcef9f069b452204a48ac16b0ab2013b1`. It is the text the readers' logs and most of the decision log speak of. It is not in this edition.
2. **12 listed changes, in 20 places**, in [`changes-0.6-to-0.7.json`](changes-0.6-to-0.7.json). `make_draft_0_7.py` applies them and stops if one is not found the stated number of times. The result is [`Symposium-001-Family-Engagement-v0.7.source.html`](Symposium-001-Family-Engagement-v0.7.source.html), the source of draft 0.7. [`../changes/draft-0.6-to-0.7-by-script.md`](../changes/draft-0.6-to-0.7-by-script.md) shows each change, with what was and what is.
3. **The words the layouts add**, in [`additions.json`](additions.json): the label lines, the foot line, the headings the traditional layout needs, the names of the formats on the web page, and the words round the plain copy's tables. Entries whose names begin with `_` are notes and are not printed. Three kinds of added word are not in that file, because the builder writes them itself: section numbers, page numbers, and the field names of the plain copy's opening block.
4. **The colours**, in [`palette.json`](palette.json). In the PDF only Figure 1 is coloured.

`build_looks.py` reads those and writes the three looks. `make_pdf.js` prints the PDF.

## Who wrote which words

- Draft 0.6 and the words of the 12 changes: the note's drafting model, except the version line at the foot of each page, which the desk's script brought into step with the text. The drafting model kept it.
- The three label lines, the five table captions and the foot line: the note's drafting model, in its answers for draft 0.7. The answers are in [`../changes/`](../changes/), as pasted.
- The headings "Summary", "The question" and "Scope and limits", and the wording of the three sentences that now name a section: proposed by the desk and kept by the drafting model.
- Every other entry in `additions.json` is the desk's, read and kept by the drafting model in its third answer: the line at the head of the PDF's first page, the affiliation line, the date line, the names of the three labels, the names of the formats, the two box headings on the web page, the labels of the theme switch, the word "Key", and the headings, notes and column names of the plain copy's two tables.
- Section numbers, page numbers and the field names of the plain copy's opening block: the builder's, added by rules the word check names. The opening block is the largest addition of all.

- Two entries changed after the drafting model read the list, and it has not read them. The second box on the web page was headed "Edition 1 · fingerprints · how to cite" and holds no fingerprint; it now says "licence". The plain copy's opening block said `published: null`; it now gives the place of the date as a value. The session that reads against the lab's code found both, and the author of record said to change them.

The decision log has these points at I66 to I71 and I78 to I81, with what the author of record decided on each.

## Who wrote the scripts

- **Helper sessions working under the desk wrote them,** on 21 December 2026. They are AI sessions of the same model family as the desk.
- **One helper wrote both the builder and the word check.** The two share no code, and each reads the page with its own reader. They are still not two separate hands.
- A second helper added the colours, the theme switch and the contrast check. A third wrote the build step and `check_looks.py`.
- **The desk ran every check and did not read every line** of the two large scripts.
- **The lab's review session then read both large scripts line by line,** and tried to fool the word check. What it found is below.

## How the looks are checked

`compare_words.py` shares no code with the builder. It reads the source page itself and works out, word for word, what each look must contain. Every word of the source must be in each look in order, or be dropped or moved by a named rule. Every other word must be explained by a named rule. It fails if one is not.

| Look | Words of the source it is held to | Dropped by rule | Moved by rule | Added by rule | Not explained |
|---|---|---|---|---|---|
| The PDF | 5,345 | 143 | 224 | 176 | 0 |
| The plain copy | 6,563 | 192 | 790 | 689 | 0 |
| The web page | 5,345 | 0 | 0 | 131 | 0 |

- **Dropped from the PDF and the plain copy:** the running header and footer of each of the nine pages, the word "By" before the author's name, and the lead word "Scope" where a heading takes its place. The plain copy also drops the lettering inside Figure 1, which it gives as a table, and the web page's filter buttons.
- **Moved:** the version line, the opening paragraphs (up into the Summary), each section's small line, and Figure 1's title.
- **The PDF does not carry the web page's last part, "Explore the evidence"**, with its 34 turn references: 1,218 words. The author's page marks that part for the screen only, and draft 0.6's PDF left it out too. The check does not hold the PDF to it, so the table does not count it as dropped. The plain copy has it.
- The bar of links at the top of the web page, with the nine page names, is in neither other look.

- The record of the build, [`build-record.json`](build-record.json), gives the result for each look: 0 unexplained words.
- The check was tried on 13 altered copies: a word changed, a sentence deleted, two sentences swapped, a word hidden in the web page's added blocks. It failed every one. [`CHECK.md`](CHECK.md) is its report.
- With its marked added blocks taken out, the web page is the source page byte for byte.
- `check_contrast.py` works out the contrast of each pair of colours. [`CONTRAST.md`](CONTRAST.md) is its report.

## What the check does not see

A word, to this check, is a run of letters and digits. The lab's review session made 17 altered copies that a reader would get differently, and the check passed all 17. The kinds:

- **Link addresses** in the PDF and the plain copy. A link sent to another site passes.
- **The plain copy's opening block,** apart from its title and the two fingerprints. A changed record fingerprint, link or licence there passes.
- **Punctuation that carries meaning.** "5,029" made "5.029" passes, and so does a quotation mark moved.
- **Which cell of a table a word is in.** Two cells run together pass.
- **Whether a word is shown.** A sentence hidden, covered, struck through or printed in white passes: the check reads each file's text, not the page as drawn.

Two things keep these from being faults in this edition. `check_looks.py` first compares each look's SHA-256 with the build record, so an altered file fails there. And the review session tested this edition's own looks for each kind, with its own script: link addresses, the opening block against the records list, every number with its punctuation, the tables cell for cell, and whether each word is shown. It found none of these faults. That test was run on 21 December 2026 on the first build, and again the same day on this one. The two builds differ by four changes, at I78 to I81 of the decision log.

The check also does not judge the layout, the typefaces, or how the page reads on a given device. Nobody has yet tried the web page on a real phone, in Safari or Firefox, or with a screen reader. The PDF carries structure tags for a screen reader (headings, paragraphs, tables and links), written by the browser that prints it; nobody has yet listened to it with one.

## What the web page does on your device

- It keeps your choice of theme in your own browser, as one word under the name `lk-theme`. It sets no cookie, sends nothing and loads nothing from elsewhere.
- With scripts off, it follows your device's setting, the switch is not shown, and both boxes stand open.
- It names typefaces it does not carry, so each device draws it in its own.
- Its links "PDF" and "Plain text" are plain file names. They work when the three files sit in one folder.
- To read the web page, on a phone or in any browser, open [https://aeiiea.github.io/research/notes/001/Symposium-001-Family-Engagement-v0.7.html](https://aeiiea.github.io/research/notes/001/Symposium-001-Family-Engagement-v0.7.html). On GitHub itself a web page is shown as its code.

## Check it yourself

Run these from this folder, `notes/001/looks/`. `WORK` stands for any empty folder of your own. Python 3, nothing to install; the first command also needs `pdftotext`, from Poppler. Nothing is fetched.

**The looks in this edition are the ones the build made, and they carry the source's words:**

```bash
python3 -I check_looks.py .. WORK/looks
```

It compares each look's SHA-256 with the build record, makes sure the source, the added words and the changes are the ones the build used, and runs the word check. It ends with exit status 0 if all of that holds.

**Draft 0.6's web page, made again from draft 0.7's source:**

```bash
python3 -I make_draft_0_7.py --undo Symposium-001-Family-Engagement-v0.7.source.html changes-0.6-to-0.7.json WORK/draft-0.6.html
```

It prints the SHA-256 of the page it wrote. That should be `4cf1b22e84b0a7a55fb41cd59c8f4fbbcef9f069b452204a48ac16b0ab2013b1`.

**Build the looks again.** This needs Node with Playwright, for the PDF.

```bash
python3 -I build_looks.py Symposium-001-Family-Engagement-v0.7.source.html additions.json ../../../index.csv ../records.csv WORK/build --final --supplement ../supplement
```

A new build has the same words. Its web page is the same file, byte for byte. Its PDF has a different SHA-256, because the printing program writes the time into the file; the plain copy quotes the PDF's SHA-256, so it differs in that one line. That is why an edition carries one build, and its record.

## What is in this folder

| File | What it is |
|---|---|
| `Symposium-001-Family-Engagement-v0.7.source.html` | The source of draft 0.7: draft 0.6's web page with the listed changes |
| `changes-0.6-to-0.7.json`, `make_draft_0_7.py` | The changes, and the script that applies or undoes them |
| `additions.json` | The words the looks add, apart from the three kinds the builder writes itself (above) |
| `palette.json` | Every colour |
| `build_looks.py`, `make_pdf.js`, `package.json` | The builder, the script that prints the PDF, and the name and version of the one package that script needs |
| `compare_words.py`, `check_contrast.py` | The word check and the contrast check |
| `check_looks.py` | Checks this edition's three files against the build record |
| `make_final_looks.py` | The script that ran the one build and wrote its record. It is here to be read: it names files by their place in the lab's own folders, so it cannot be run from here |
| `build-record.json`, `CHECK.md`, `CONTRAST.md` | The record and the two reports of the one build this edition carries |

The scripts are under Apache 2.0. See [the licence page](../../../LICENSE.md).
