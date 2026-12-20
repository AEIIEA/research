# Note 001, draft 0.2: what is new in it, checked against the records

Records fetched from the live archive 2026-12-18T17:45:09+00:00; each matched its seal. Draft 0.2 changed no number that draft 0.1 carried (`recount-draft.md`).

**13 of 16 hold. 1 does not hold as written. 2 could not be checked from public records.**

| Page | Draft 0.2 says | | How it was checked |
|---|---|---|---|
| 1, 4 | All nine conversations ran in the steered arm | **holds** | mode and trajectoryInjectionEnabled in each record |
| 1 | In eight of nine runs the last audit covered fewer turns than were saved; those eight used the earlier instrument | **holds** | turns after the last audit; no final-audit entry in R01 to R08 |
| 1 | R08: the auditor's summary went into the prompt for Gemini's next turn, just before Gemini expanded on its earlier proposal | **holds** | turn 2 and turn 14 are both Gemini's; the summary's placement is logged between audit 2 and turn 14 |
| 4 | R08: the second audit covered 13 turns, logged 08:16:20.383 UTC on 5 Oct, with the quoted words | **holds** | /auditor/auditLog/1 |
| 4 | R08: that summary entered the prompt at 08:16:21.446 UTC | **holds** | /trajectoryInjections/7: its time, and its text is audit 2's summary |
| 4 | R08: Gemini's next turn, logged 08:16:23.988, set out a redesign and a "Payoff shift" before cutting off | **holds** | /transcript/13 |
| 4 | R08: turn 2 had already proposed separating recommendations from attendance | **holds** | /transcript/1/text |
| 4 | Heading: eight runs ended with unaudited turns; the gap covers 30 of 165 turns across eight runs, including both 30-turn conversations | **holds** | counted from the nine |
| 4 | Through 10 October 2026 no final audit; since 11 October one is attempted at the turn limit | **holds** | all 75 records of 10 to 14 Oct: the last without the entry sealed 2026-10-10T18:12:43.635Z, the first with it begun 2026-10-11T15:01:51.977Z; none of 209 other earlier records read carries it |
| 4 | "Every conversation under that policy ended with unaudited turns." | **DOES NOT HOLD AS WRITTEN** | 7 earlier records with turns have no turn after their last audit: each stopped early on an API failure, exactly where an audit fell. Of the earlier records that reached their turn limit, every one the desk has read has turns after its last audit (35 of 35 sealed 10 Oct; 60 of 60 of unusual length or with the auditor off; R01 to R08). 4742 earlier records of the usual shape (15 or 30 turns, ended at the limit) were not read by the desk |
| 4 | Of the first 40 records under the new policy, 38 were audited to the end; in 2 the final audit's reply was unreadable and the gap remained | **holds** | the 40 records of 11 and 14 Oct that carry the entry |
| 4, 5, 8 | Eight records predate the change; only R09, sealed 20 October, came after; R09 alone was audited through its last turn | **holds** | exportedAt in each record |
| 4 | The other eight latest readings carry the label healthy_tension | **holds** | the last audit's convergenceType |
| 4 | It reads the finished conversation and sends nothing back to the models | **not checked from the records** | in R09 the last placement of a summary is logged before the final audit; that the design sends nothing back is the harness's code, which the review session read |
| 4, 1 | "The lab's September census identified the gap." | **cannot be checked by a reader** | the census is in the lab's private repository; the owner approved saying it |
| 2 | The extra work is a risk Gemini raises in the next turn (R05, turn 6) | **holds** | /transcript/5/text |
