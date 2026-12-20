# Review: Symposium Research Note 001 — Author Revision Packet 0.3
**Date of this review:** 2026-12-19 · **Reviewer:** independent (Kimi), at the user's request
**Subject:** `Symposium-001-Author-Revision-0.3.zip` — the revision packet for AEIIEA's first research note (nine records, corpus 001-A, method 0.1; "Racial Equity Matrix / Prompt 8 of 25" family-engagement topic)

---

## 1. Independent verification performed

I did not take the packet's word for anything checkable. Results:

| Check | Result |
|---|---|
| `debate-instruction.txt` is 1,483 bytes, no final newline, SHA-256 = `b47cf3f0…f37b3b8` | ✅ **Exact match** — and this fingerprint is the `systemPromptHash` embedded in archive records since 2026-03-20 (verified in my earlier audit of the oldest record) |
| Fact 5 — R09's second audit summary text (verbatim, incl. "converging consensus, with little defense of rejected positions") | ✅ Verbatim match in `/auditor/auditLog/1` and `/trajectoryInjections/6` |
| Fact 6 — R09 turn 13 (DeepSeek, 03:13:05.677) opens "DeepSeek's abolition move is the strongest so far…" | ✅ Exact match, timestamp to the millisecond |
| Fact 7 — R08 injection at 08:15:15.272 contains the surveillance-risk text; turn 8 (Gemini, 08:15:26.274) opens "The deeper trap in measuring $E_i$…" | ✅ Exact match, timestamp to the millisecond |
| Fact 8 — R07 injection at 06:42:01.401 contains "asserted rather than modeled"; turn 7 (Gemini) at 06:42:03.034 | ✅ Exactly 1.6 seconds later, as claimed |
| Fact 9 — R07 turn 15 (06:43:17.596) says "you cannot solve lobbying leakage" | ✅ Exact match |
| Fact 14 — failed audits: `audit_parse_error` in R07 (06:42:56.161) and R08 (08:16:11.280) | ✅ Both present at the claimed times |
| Fact 17 context — live archive grew past the dated count (5,107 records / 2026-12-18 at check time vs. "5,029 under 731 topics on 16 Dec") | ✅ Consistent — dated counts age as the archive grows; the packet's practice of dating every count is correct |

**8 of 26 facts spot-verified independently, including every load-bearing claim (the three steering cases and the failed audits). Zero discrepancies.** The records R07, R08, R09 were located on the public archive from the facts file's timestamps alone, fetched, and re-hashed against their manifest seals.

---

## 2. Does a weekly research-note series address the "no real study / no analysis" critique?

**Substantially yes — with two clear boundaries.**

### What it fixes
1. **The "no analysis" critique is answered.** This is real analysis: a bounded synthesis over nine sealed runs of one question, with a frozen selection rule (corpus 001-A, method 0.1), recounted figures, and claims tied to JSON paths in public records. It converts the archive from "data without output" into scholarship.
2. **It repairs two of my own methodological criticisms, unprompted.** Change 1 publishes the standing debate instruction — admitting the models were *instructed* not to agree ("The goal is not to agree… Each turn must introduce a new move"), so readers don't mistake engineered dialectic for emergent disagreement. Change 2 marks every featured passage as before/after auditor steering. Most evaluation papers never disclose either.
3. **It models epistemic hygiene others should copy:** a "Not established" section; checkable-vs-lab's-word marking (facts 16 vs 17); limits placed beside findings, not dumped at the end (rule 6); causal language refused ("the records show the order of events only"); a named human deciding changes, with dates.

### What it does not fix
1. **External validation.** A self-published weekly note is gray literature. Its checkability invites scrutiny — I could verify it precisely *because* the apparatus is public — but the review chain (desk → cold reader from another model family → DeMar → repo-access reviewer) is still entirely internal. Peer review, preregistration, and external replication remain open. The note series should run *alongside* the preregistered-study route (drift / auditor-reliability), not instead of it.
2. **Human ground truth.** Judgment is still machine-only. The note handles this correctly by bounding claims, but the Judging Room remains the missing layer for any claim about quality or truth.
3. **Generalization.** n = 9 runs of one topic is a case study. The note says so (change 7 narrows "every conversation"). A year of weekly notes yields a corpus of careful case studies — valuable, but not a validated instrument until the reliability work exists.

**Net:** the critique moves from "nothing published, nothing analyzable" to "a verifiable scholarly record in production." That is a real threshold crossed.

---

## 3. Feedback on the packet itself

### Exceptional — keep doing
- **Publishing the debate instruction with its hash is the single best decision here.** It converts a hidden lever into a checkable artifact, and the fingerprint chain (file → record field → public archive) works end-to-end; I verified it.
- **The steering disclosures (facts 5–9) are the most scientifically interesting content in the packet** — see §4.
- **Fact-table-with-JSON-paths** is the right standard for verifiable gray literature. Anyone can repeat what I did.
- **R06 disclosure** (Gemma's eight "replies" are cut-off planning notes logging zero output tokens) is exactly the kind of unflattering detail that builds trust.
- **The "two grandmothers" handling** — leave the catalogue wording, flag the discrepancy as unchecked, don't launder it — is correct.

### Change / watch
1. **Publish the apparatus with the note.** The supplement carries `debate-instruction.txt`; include `02-FACTS.md` and the change list (old words → new words) too. The packet itself is your credibility asset — don't keep it internal.
2. **Disclose model authorship on the byline.** 00-START asks the author for "the model name your screen shows" — make sure that and the human decision layer (DeMar's role, the cold-reader pass) are stated in the published note, not just the packet.
3. **State the selection rule in the note.** Corpus 001-A is frozen (good) — but say *how* the nine records were chosen, or a skeptic will assume cherry-picking.
4. **Cadence risk.** This packet represents ~26 verified facts, a cold cross-family review, ten adjudicated changes, and two recount passes — for one note. Weekly is a promise a one-person lab will eventually break, and a missed week costs more trust than a slower cadence ever saves. Recommend: fortnightly, or "when it clears the desk," with dates on everything (as you already do).
5. **One inherent limit to keep marking:** fact 16's "lab's own statements" (the census parameters, the final audit's behavior) rest on the lab's word. The packet marks them — keep that marking in every note; it's the honest seam.

---

## 4. What is of genuine interest here — and to whom

1. **Timestamped evidence of auditor leakage into debate trajectories.** R09: the injected summary names "DeepSeek's abolition move"; DeepSeek's next turn, 2 seconds later, opens by criticizing "DeepSeek's abolition move" *in the third person*. R07: a turn 1.6 seconds after injection. R08: the injected phrase "surveillance risk" becomes the next turn's opening. The multi-agent-debate and LLM-as-judge literatures worry about exactly this contamination and almost never have sealed, timestamped, publicly checkable evidence of it. AEIIEA disclosing it in its own flagship note — while correctly refusing to claim causation — is a methodological contribution, not just a caveat. This is the part eval researchers will cite.
2. **A working template for verifiable gray literature** (hash-pinned facts, JSON-path citations, "Not established" sections, checkable-vs-lab's-word marking). Metascience/reproducibility audiences will find the *process* as interesting as the findings.
3. **The substantive education content** — family-engagement measurement, deficit frames, lobbying leakage ("the advantage moves" passages in fact 19) — speaks directly to Discriminology's education-equity audience and the parent-researcher question the note poses.
4. **For funders:** this is precisely the "one published analysis" milestone — evidence of execution, not just infrastructure.

---

## 5. Bottom line

The packet passes independent verification at every point I could check, and its review process is more rigorous than most peer review I've seen. A note series like this **does** answer the "no analysis" critique and begins answering the "no validation" critique — but it does not replace preregistration, external review, or the human judgment layer. Run the series as the *voice* of the project, keep the preregistered studies as its *spine*, publish the verification apparatus with every note, and don't promise weekly — promise verifiable.
