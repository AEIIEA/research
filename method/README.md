# How a note is made and checked

This page describes the way the first note was made. It is a first method and has been used once. It will change. When it does, this page changes and says when.

## The steps

1. **One question, one set of records.** A note takes one prompt, or one small set, and every record in the public archive made from it. The list of records is frozen by fingerprint before anything is written. (For the first note the draft came two days before the list was frozen; [its page](../notes/001/README.md) says so.) The note says how the records were chosen and what was left out.
2. **A draft.** An AI model writes the draft from the records. The note says which model.
3. **Counting again.** A separate AI session, the desk, counts every figure in the draft that can be counted from the records and the public index, with its own scripts. It keeps each file it receives unchanged, with its fingerprint. The scripts and their results are published with the note.
4. **Cold readers.** A cold reader is an AI model from another maker. It reads the records first, with no draft. Only then is it given the draft, to check against the records. It is given its packet of files and nothing else.
5. **Every objection is written down** and decided by the author, one by one. The list is published with the note, including the objections that were not taken.
6. **The author's model revises**, from a short packet that says exactly what to change and gives the facts to use. The desk compares the new draft with the old, word by word, and counts again.
7. **A read against the lab's code.** A second session that can see the lab's private code checks each statement the note marks "the lab says", and checks that nothing private leaves with the note.
8. **Three looks from one set of words.** (Added on 21 December 2026, for the first note.) A script lays the final text out as a PDF, a web page and a plain copy for AI agents. A second script, which shares no code with the first, checks that every word of the text is in each look, or is dropped or moved by a named rule, and names every word a look adds. Its report gives the counts. Both are published with the note.
9. **The author decides** whether to publish.

## What this does and does not give a reader

- Every count, quotation and fingerprint drawn from the records can be made again by anyone, from public data.
- Statements about how Symposium works inside rest on the lab's word. They are marked.
- The readers are AI models. A model may share a maker with a model that speaks in the records; each note says where that is so.
- No one outside the lab has reviewed a note, and no parent or teacher has. The first note says so and proposes how that should be done.

## What made the records

Each record carries marks of the software that made it:

- the version of the record's format;
- the code it ran on;
- a fingerprint of the instruction the models worked under;
- the auditing model, and fingerprints of its prompts;
- the version of the rule-based signal engine.

Not every record carries every mark. In Note 001, two of the nine records, R05 and R06, name no code version.

Each note prints the marks its own records carry. A script reads them from the records and writes `instrument-marks.csv` in the note's folder.

[`versions.md`](versions.md) says what the newest public record carries and which release the public checker is at. It is made by a script from public sources, with the date it was read.

[`symposium.md`](symposium.md) describes Symposium: its seats, what each seat sees, and what the auditor's readings are. It also lists the faults and limits counted so far, each with how often it shows in the records and where it stands today.

[`symposium-changes.md`](symposium-changes.md) lists what has changed in Symposium. Each change is dated by the first public record that shows it. The scripts behind the counts are in [`checks/`](checks/).
