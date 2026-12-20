# The changes, decided by DeMar Pitman on 19 December 2026

Each change says where it goes, what the draft says now, what the page must tell the reader, and why. The label in brackets is the row in the lab's decisions file; please quote it in your change list. Fact numbers refer to `02-FACTS.md`.

## 1. The instruction the models worked under [I12]

**Now:** the draft never says that the debaters were instructed not to agree. Page 1 says "Two proposals pull in different directions"; page 2 says "At first, the models disagree".

**Do:**
- On page 1, in or beside "A caution for readers", say that every model in all nine conversations worked under one standing instruction, and quote from it exactly: "The goal is not to agree, not to perform, and not to produce poetry for its own sake." and "Each turn must introduce a new move: a distinction, counterexample, clarification, refinement, or redirection." You may also quote "If the previous turn aligns with you, do NOT simply expand it."
- Where the note presents a disagreement between two models (page 1, page 2, page 3), do not present the fact of disagreement as something the models arrived at. What they disagreed about is still theirs to report.
- In the methods (page 8), give the instruction's SHA-256, say that each record carries it at `/instrumentVersion/dialogue/systemPromptHash`, and say that the full text is published with the note as `debate-instruction.txt`, so a reader can hash it and compare (facts 1 to 3).

**Why:** a reader who is not told will take the back-and-forth as tension the models found. The instruction asked for it. Until now only the instruction's fingerprint was public; DeMar has decided to publish its words.

## 2. Steering just before a featured passage [I13, I11]

**Now:** pages 1 and 4 say that in R08 the auditor's summary went into the prompt just before turn 14. The same is true of other passages the note features, and the draft does not say so. The page 3 table does not show which passages came before steering and which after.

**Do:**
- Page 3: mark every row of the table as before or after steering began in that run (fact 4). How you mark it is yours.
- Say, where each of these passages is featured, what the record shows about the summary that had just been placed in the prompt:
  - R09, turn 13 (pages 1, 3 and 7): facts 5 and 6.
  - R08, turn 8 (page 3): fact 7.
  - R07, turns 7 and 15 (pages 3 and 7): facts 8 and 9.
- Keep page 4's sentence that the log shows the order of events and cannot show that a summary caused a turn. It applies to all of these alike.
- R05, turns 5 and 6, came before any steering. The draft already says so on page 2; keep it.

**Why:** the draft applies its own caution to one passage and not to the others. The sharpest case is R09: the summary named DeepSeek's proposal and called the dialogue a converging consensus, and DeepSeek's next turn opened by criticising "DeepSeek's abolition move" in the third person.

## 3. What happened in R06 [I14]

**Now:** the note under Table 1 says "All eight Gemma turns contain text and log zero output tokens, so 25,408 is incomplete."

**Do:** say plainly, there and wherever R06 is described (the page 3 row, Figure 1's caption), that all eight Gemma turns are cut-off planning notes and not replies, so R06 is in effect one model answering another's notes (fact 10). Say that these eight are 8 of the 56 turns that stopped at the length limit. Whether Figure 1 marks them differently is yours to propose; do not change the figure's counts.

**Why:** "log zero output tokens" is true and tells the reader nothing about what is in those turns.

## 4. Where the race-word count comes from [I18, I14]

**Now:** page 3: "At least one term appeared in 22 of 165 turns across 8 of 9 runs. Excluding length-limited turns leaves 9 of 109 turns across 3 runs."

**Do:** keep both counts. Add where they come from (facts 11 to 13): three of the 22 are the R06 notes of change 3; of the nine turns that were not cut off, six are in R09, and five of those are one model's.

**Why:** the numbers are right and lean on few turns. The reader should see that.

## 5. The audits that failed, and the audits that finished late [I16]

**Now:** page 1 counts "21 machine audits"; Table 2 lists 21.

**Do:** say 21 completed audits, and that two more attempts failed, one each in R07 and R08 (fact 14). Say that in R03 and R04 the second audit finished after the conversation had ended, and no summary from it reached the models (fact 15). Page 1's large number may stay 21 if its label says "completed".

## 6. What a reader can check, and what rests on the lab's word [I10, I15]

**Now:** page 1: "This note offers a question and a way to check every line."

**Do:**
- Qualify that sentence: every count, quotation and fingerprint drawn from the nine records and the public archive can be checked; a small number of statements about the lab's own instrument cannot.
- Mark each of these as the lab's own statement, where it stands (fact 16): that the lab's September census identified the gap (page 4); that the census screened for 80 to 350 words (page 7); "up to ten recent turns and a running summary" (Figure 1's caption); that the final audit "sends nothing back to the models" (page 4); "Racial Equity Matrix / Prompt 8 of 25" (page 1).
- Statements that are dated counts from the public archive stay as they are; fact 17 lists them, so you can see they are not in the first group.

## 7. Page 4: the sentence that is too wide [I09]

**Now:** "Every conversation under that policy ended with unaudited turns."

**Do:** narrow it to conversations that reached their turn limit, and to what has been counted (fact 18). Do not say "every" of the whole archive.

**Why:** you flagged it yourself in your reply with draft 0.2, and the count agrees with you.

## 8. One open question near the end [I17]

**Now:** the note's question for parent researchers is about telling a story or staying silent (pages 1 and 7).

**Do:** keep that question as the note's question. Near the end, among what this note does not settle, add **one short open question**: once a label is removed, or a parent's silence is protected, what stops the same advantage from moving somewhere else? The records raise three places it could go: direct lobbying of a teacher, other measures such as test scores or discipline records, and decisions nobody writes down (fact 19). It is one question, not a second argument, and it does not go on page 1.

**Why:** DeMar's decision. The reader asked for a second question of equal weight; DeMar wants it named as something the note leaves open.

## 9. Small corrections [I19]

- **(a) Pages 1 and 3:** "write the stories", "whose writing", "writing style". Neither turn speaks of writing (fact 20). Say what the turn says.
- **(b) Page 5:** "Seven model labels" stand for nine model ids, and in R06 a tenth was served (fact 21). Say so in a few words.
- **(c) Page 5, Table 1:** the audit-output column adds two unlike things. Say in the table's note that for R01 to R06 it includes the auditor's reasoning tokens, and for R07 to R09 none were logged (fact 22). Change no figure.
- **(d) Page 6:** where the note describes how a record's bytes are written, add that a reader should hash the file as served and not write it out again from parsed JSON (fact 23).
- **(e) Page 2 or 6:** R05's turn 2 opens with a stray "[Palo Alto]: " in the saved text (fact 24). One clause, where R05 is described.
- **(f) Page 7, "Selected reading":** the Jackson and Remillard reference lacks its volume, issue and pages: *School Community Journal*, 15(1), 51–73 (fact 25).
- **(g) Page 7:** where the note names Mapp and Kuttner, it is a framework report, not a study. If the sentence can be read as describing a study, say "framework" (fact 26).

## 10. The version line

Draft 0.3, with the date you make it. Keep the byline and the line on how the note was made.

## Not part of this revision

- Anything about the three works under "Selected reading" beyond 9(f) and 9(g). The desk checked their public catalogue pages, not the works themselves. The reader also said that two of Jackson and Remillard's ten participants were grandmothers; the catalogue page says "ten mothers", and nobody at the lab has checked the article. Leave "ten African American mothers" as it is. If you can open the article yourself, tell us in your reply what you found and on which page; do not change the note.
- The parent page's design (page 7) stays, apart from changes 2 and 8.
- No public-chain copy of this note. Nothing in the note should mention one.
- No new numbers beyond `02-FACTS.md`.
