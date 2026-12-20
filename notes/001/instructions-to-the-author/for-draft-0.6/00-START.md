# Symposium Research Note 001: one sentence on page 4, to draft 0.6

**For the note's author. 19 December 2026.** Sent by DeMar Pitman.

Draft 0.5 (HTML SHA-256 begins `ed0991c1`, PDF `fcd445fc`) was read by an outside reviewer before publication. One sentence on page 4 does not hold for 16 of the 103 records it speaks of. The mistake came from the count you were given, not from you. Nothing else in the note is affected.

Please make these two changes and nothing else. Use only the words and facts below. Change no other number, quotation, link or layout.

## 1. Page 4, under "Thirty of 165 turns fall beyond the last audit boundary"

**Now:** "The lab checked 103 earlier records that reached their turn limit, including R01–08. Each had at least one turn after the last audit."

**Do:** keep the first sentence. Replace the second with these two: "In 87, at least one turn followed the last recorded audit. In the other 16, auditing was switched off."

**Why:** 16 of the 103 records have no audit at all, because the auditor was switched off for those runs. A record with no audit has no "last audit" for a turn to come after. The count that was given to you treated those 16 as if every turn came after an audit.

**The facts, and where each can be checked:**

- 103 earlier records reached their turn limit. They are three groups with no record in two groups: 60 records of unusual shape, 35 records of 10 October 2026, and R01 to R08.
- 87 have one or more audits and one or more turns after the last one: 44 of the 60, all 35, and all 8.
- 16 have no audit. All 16 are among the 60, and each record says the auditor was off (`/auditorEnabled` is false, and `/auditor/auditLog` is empty).
- None of the 16 is one of the note's nine records. The note's own figure does not change: 30 of 165 turns fall after the last audit, in eight of the nine runs.

Leave the sentences around it as they are, including "The rest of the earlier archive was outside this check."

## 2. Page 8, "Who did what", the paragraph headed "Drafting."

**Now:** "An OpenAI model wrote drafts 0.1, 0.2, 0.3 and 0.4 in one ChatGPT conversation."

**Do:** say that it wrote every draft, 0.1 to 0.6, in one ChatGPT conversation. Keep the rest of the paragraph.

**Why:** drafts 0.5 and 0.6 were made in the same conversation, and the sentence stops at 0.4.

## What to send back

1. Draft 0.6 as PDF and as HTML, as files, and the supplement with its README's first sentence saying it accompanies draft 0.6 (refresh that one line in its SHA256SUMS, as before; no other file in it changes).
2. A change list as a file: the two changes, old words and new words, and anything else that had to move, listed apart.
3. The SHA-256 of each file.
4. The model name your screen shows, and the date.
