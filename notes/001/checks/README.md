# Note 001: the checks

The scripts that counted the note's figures again, and what each found. They are the desk's own, and none of them uses the author's code. One of them, in step 6, reads one of the author's tables, `runs.csv` in the supplement, and its output says so. Python 3, nothing to install. Run each with `-I`, which stops Python from loading code out of the folder it is run in.

`output/` holds what each script wrote when the desk ran it, on 18 and 19 December 2026.

## What you can run today, from public sources alone

Run every command from this folder, `notes/001/checks/`. `WORK` stands for any empty folder of your own; use the same one throughout. These commands read the public archive and need no key or account.

Run them in this order. Each step uses what the steps before it wrote.

**Step 1.** Fetch the nine records and compare each with its line in the public index:

```bash
python3 -I fetch_records.py WORK/rec 5cec70861e28 f0c14d35e89b 25685ec5d038 666b65e05a56 7eb9edf32b18 7d4b7c42377b cceed0b589e7 12f98d929254 e2e636b8b7e0
```

**Step 2.** Fetch the public index, and ask the archive's own check about each record:

```bash
python3 -I fetch_index_and_checks.py WORK/idx WORK/rec/fetched.json
```

**Step 3.** Count the note's figures: turns, length stops, audits, the turns after the last audit, tokens, the race-word counts, both tables and Figure 1. How each thing is counted is written at the top of the script.

```bash
python3 -I recount_draft.py WORK/rec WORK/idx WORK/out
```

**Step 4.** Make the two files that step 5 needs, `instrument-facts.json` and `gap-exceptions.json`. There are two ways.

- **Rebuild them from the archive.** These two commands fetch several hundred more records and take some minutes. They count the archive-wide statements: the first 40 records after Symposium changed, and which earlier runs ended exactly on an audit.

```bash
python3 -I recount_instrument_facts.py WORK/idx WORK/more WORK/out
```

```bash
python3 -I recount_gap_exceptions.py WORK/idx WORK/more WORK/out
```

- **Or reuse the two files the desk saved.** This checks the next step's arithmetic without fetching more records. It takes the desk's two files on trust.

```bash
cp output/instrument-facts.json output/gap-exceptions.json WORK/out/
```

**Step 5.** Check the statements draft 0.2 added. This reads the two files from step 4.

```bash
python3 -I recount_draft_02.py WORK/rec WORK/out
```

This step replays history, and it ends with exit status 1. That is expected. It finds again the one sentence in draft 0.2 that did not hold as written: "Every conversation under that policy ended with unaudited turns." Its report should say that 13 of 16 statements hold, 1 does not hold as written, and 2 could not be checked from public records. The objection and what was done about it are in [I09 of the decision log](../decisions.md); the published text was changed. Any other failure in this step is a real one.

**Step 6.** Split the 103 earlier records on page 4 by whether any audit ran. This also reads the two files from step 4, and the note's supplement.

```bash
python3 -I recount_page4_split.py WORK/out ../supplement WORK/out
```

**Any time after step 1.** List the marks each record carries of the software that made it (this makes `instrument-marks.csv`):

```bash
python3 -I instrument_marks.py WORK/rec WORK/out
```

Find again, in the records, the figures and quotations the two cold readers gave:

```bash
python3 -I spot_check_reader_memo_1.py WORK/rec WORK/out
```

```bash
python3 -I spot_check_cold_read_2.py WORK/rec ../supplement/debate-instruction.txt WORK/out
```

The archive grows, so a count of the whole index made today will be larger than the one in `output/`. The nine records do not change: their SHA-256s are in `../records.csv`.

The note's supplement has its own check, `../supplement/check.py`, written by the note's author. It answers a different question: it compares the supplement's tables with the records, using the full fingerprints saved with the note. The desk's scripts here do not use it.

## What is here to be read, and cannot be run from this folder

These scripts need a file this edition does not carry. They are published so that a reader can see exactly what was compared with what; their outputs are in `output/`.

| Script | What it did | What it needs that is not here |
|---|---|---|
| `recount_draft_03.py` | Checked each statement draft 0.3 added | Draft 0.3 |
| `recount_draft_04.py` | Checked each statement draft 0.4 added, and listed every sentence, number and link that left or came in | Drafts 0.3 and 0.4; the index as it stood on 18 December; the desk's table of decisions; the lab's code |
| `recount_draft_05.py` | Checked the three phrases draft 0.5 changed | Draft 0.4; the desk's table of decisions |
| `recount_draft_06.py` | Compared draft 0.6 with draft 0.5, in the web page, the PDF and the supplement, and checked the two sentences it changed | Draft 0.5 and its supplement. It also needs two programs from Poppler, `pdftotext` and `pdfinfo` |
| `compare_drafts.py` | Made the three `draft-…-to-….diff.txt` lists in `output/` | The earlier draft of each pair |
| `facts_for_revision_03.py`, `spot_check_reader_memo_2.py` | Checked the standing instruction's words and fingerprint | The lab's file that holds the instruction. Its text is published as `../supplement/debate-instruction.txt`, and its SHA-256 is the one each record carries |
| `spot_check_review_read.py` | Checked the reminder at turns 11 and 21, and the extra line for one model | Copies of two of the lab's code files |
| `read_citations.py` | Read the three cited works' public catalogue pages | Saved copies of those pages |

Some scripts name a file by its place in the lab's private repository. The place is given as it was; the file is not public.

## What these checks do not cover

- What the live index held on 16 December 2026. The desk has the index as it stood on 18 December. Keeping only the entries dated through 16 December gives 5,029 records and 731 topics, three of them with "family engagement" in them. That reproduces the note's figures. It cannot establish exactly what the live index held on the 16th.
- The two censuses the note mentions. Their files are private; the note marks those sentences as the lab's word.
- What the three cited works say. Only their catalogue pages were read here.
- Whether the note's reading of the runs is fair. That is a judgment, and it is the author's and the readers'.
