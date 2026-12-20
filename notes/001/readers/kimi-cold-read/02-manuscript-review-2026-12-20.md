# Manuscript Review — Symposium 001, Draft 0.3

**Review date:** 2026-12-20  
**Version received:** `Symposium-001-Family-Engagement-v0.3.pdf`, dated 19 December 2026; the only draft reviewed.  
**Assignment:** Common tasks, Reader A and Reader B.  
**Reviewer/model:** Kimi K3.1. No Kimi/Moonshot model appears in the recorded dialogue, auditor, or narrator configurations, so I identified no role for my model family in producing the underlying sessions.

## Access, independence, and preservation

Before opening the supplement’s tables or code, I independently reconstructed run-, turn-, token-, language-, and audit-level quantities from the nine original JSON artifacts in `Symposium-001-First-Reading.zip`. I then compared those results with the supplement and ran `check.py --records` only as a secondary consistency check.

All eight PDF pages were readable through text extraction and visual rendering. Figure marks were checked at higher resolution. The manuscript remains unchanged; its SHA-256 before and after review was:

`8f4dafb09abeadda2b116aabdb8fc7a996181f06bcfe53a37f7f780cb55cd111`

All supplement checksums passed. The supplied `debate-instruction.txt` hashes to `b47cf3f0…3b8`, matching `/instrumentVersion/dialogue/systemPromptHash` in every record. The shared prompt hash also matches all nine `/metadata/topic` values.

## Ranked unresolved issues

### 1. High — The proposed two-file parent study cannot distinguish refusal from missing information

- **Location and claim:** Page 7, “A test that could change this reading,” proposes two files: in one the parent volunteers a story; “In the other, she declines.”
- **Finding:** **Overstated as a test of the manuscript’s central question.** The opening asks what happens “if a family shares nothing further” and page 2 asks what happens “if the family says nothing.” An explicit refusal is a communicative act; no information is an ambiguous evidentiary state. Reviewers could treat them differently.
- **Evidence:** R09 distinguishes a default of “unknown” from the “disengaged” label (`R09 · DeepSeek · T9 · /transcript/8`). The supplement’s `next-study.md`, “A falsifiable model comparison,” already specifies three separate conditions: voluntary narrative, explicit decline, and no information, plus a fourth with inaccessible school options.
- **Best contrary evidence:** The manuscript does hold student work constant and permits “neither,” “both,” and “the premise is wrong,” so the design is deliberately open rather than leading.
- **Suggested revision:** Use at least three matched files: volunteered narrative, explicit refusal, and no information. Retain the supplement’s fourth condition documenting inaccessible school outreach.
- **What would change my assessment:** A revised protocol that separates those states and shows whether reviewers apply different recommendation rules to refusal versus evidentiary absence.

### 2. High — The implication underplays how school-side proof can legitimize an adverse label

- **Location and claim:** Page 1 asks what the school owes when a family shares nothing; page 7 emphasizes voluntary context, placement rules, and migrating advantage.
- **Finding:** **A supported risk is insufficiently represented.** Auditable outreach is not inherently protective: a school can document several good-faith attempts and thereby give “unreachable” greater institutional legitimacy.
- **Evidence:** DeepSeek makes precisely this objection before proposing abolition: three documented attempts produce “we tried, we proved it,” while a disconnected phone fails any required number of attempts (`R09 · DeepSeek · T11 · /transcript/10`). This follows GPT-5.4 mini’s adoption of “unknown” plus school burden of proof (`R09 · GPT-5.4 mini · T10 · /transcript/9`).
- **Best contrary evidence:** Later turns add family-chosen contact modes, school-side responsibility, and an accountable timer (`R09 · DeepSeek · T13 and T15 · /transcript/12`, `/transcript/14`). R08 separately proposes removing family behavior from placement (`R08 · Gemini · T14 · /transcript/13`).
- **Suggested revision:** Add to the parent-research design a file documenting unsuccessful school attempts. Ask whether “unreachable” may affect the recommendation, and distinguish a school duty to attempt contact from a prohibition on adverse inference when contact fails.
- **What would change my assessment:** A proposed rule that remains protective after documented outreach fails—not merely one that makes the school’s effort auditable.

### 3. Moderate — “Steering worked as intended” goes beyond what timing establishes

- **Location and claim:** Page 4: “The plainest reading is that steering worked as intended.”
- **Finding:** **Overstated, despite the adjacent causal caveat.** The records establish injection and response ordering, plus close textual correspondence. They do not establish what the turn would have been without steering or what portion of the response was newly caused by it.
- **Evidence:** R08 audit 2 was logged at `08:16:20.383`, injected at `08:16:21.446`, and Gemini’s T14 at `08:16:23.988` (`R08 · /auditor/auditLog/1`, `/trajectoryInjections/7`, `/transcript/13`). T14 does address redesign and payoffs.
- **Best contrary evidence:** Gemini had already proposed separating recommendations from attendance before that injection (`R08 · Gemini · T2 · /transcript/1`). The draft acknowledges this earlier proposal.
- **Suggested revision:** “The sequence is consistent with the injected summary shaping or reinforcing the following turn; the logs do not identify a counterfactual effect.”
- **What would change my assessment:** Matched unsteered runs, an ablation, or repeated conditions showing a systematic response to the injected instruction.

### 4. Moderate — The uniform “under 150 tokens” instruction is not reconciled with changing runtime caps

- **Location and claim:** Pages 1 and 8 quote the common standing instruction; `debate-instruction.txt` line 8 says “Keep responses under 150 tokens.” Table 2 reports limits up to 350.
- **Finding:** **Unchecked operational discrepancy.** The instruction-file identity is supported, but the runtime did not apply a uniform 150-token cap. Length stops therefore cannot be interpreted as truncation against one fixed instruction budget.
- **Evidence:** R02’s final Mistral turn has `tokenLimit:350` and `tokens:314` (`R02 · Mistral · T30 · /transcript/29`). Other runs rise to 200, 250, or 300; 56 entries have `finishReason:"length"`.
- **Best contrary evidence:** The draft publishes the varying limits and does not explicitly claim that models complied with the 150-token instruction. Its length count is defined by `finishReason`, not by exceeding 150 tokens.
- **Suggested revision:** “The standing instruction requested fewer than 150 tokens, but logged runtime caps later rose to 200–350. Length stops refer to the logged finish reason against those changing caps.”
- **What would change my assessment:** Instrument documentation explaining the cap changes and whether the instruction or runtime limit took precedence.

### 5. Low — Two labels are broader than the measured units

- **Location and claim:** Page 1 and Figure 1 say “speaking turns”; page 3 asks “What happened to race in a prompt about race?”
- **Finding:** **Supported counts, imprecise titles.** Eight R06 entries are nonempty planning notes with zero reported output tokens, not substantive replies. The race analysis counts seven explicit strings, not racial reasoning.
- **Evidence:** R06’s Gemma entries are T1, 3, 5, 7, 9, 11, 13, and 15; all record `tokens:0` and `outputTokens:0`. The race check has 22 hits in 165 entries and 9 in 109 non-length entries.
- **Best contrary evidence:** The draft itself repeatedly discloses the planning-note problem and states that the language check “cannot measure racial understanding.”
- **Suggested revision:** Use “165 transcript entries” and “Each square is one transcript entry.” Retitle the race section “Where seven explicit race terms appeared.”
- **What would change my assessment:** These are terminology corrections; the underlying arithmetic would not change.

### 6. Access-limited — Historical corpus and verifier claims remain independently unchecked

- **Locations:** Page 4’s first-40/38-final-audit account; page 6’s hosted Readout verdicts; page 8’s 5,029 artifacts, 731 topics, three search groups, and September/October censuses.
- **Finding:** **Unchecked, not contradicted.** These cannot be reconstructed from the nine records. The local supplement explicitly says its source checks do not prove that the archive has not added matches.
- **Best contrary evidence:** The draft dates the observations and attributes several instrument-history statements to the lab. Seven batches, nine unique artifacts, and the nine exact-prompt matches within the supplied set are independently supported.
- **Suggested revision:** Preserve the lab attribution consistently, especially for the December 16 inventory. A dated corpus export or witnessed inventory would make the selection denominator independently reproducible.
- **What would change my assessment:** A historical archive snapshot, a fresh full-topic comparison, and an independent run of the named profile verifier.

## Reader A — Quantities, timing, and chart audit

### Units, denominators, inclusion, and missing values

- **Run unit:** One distinct session with one distinct artifact digest: 9 runs, 9 unique digests, 7 batches, and 5 unordered model pairings.
- **Turn unit:** One transcript entry, including the eight R06 planning-only entries: 165 total. All stored arrays have sequential zero-based `/turn` values; displayed one-based citations map correctly to `/transcript/{n-1}`.
- **Audit unit:** One completed entry in `/auditor/auditLog`: 21 total. Two additional parse failures occur in `/auditor/auditErrorLog`, one each in R07 and R08.
- **Length inclusion:** `finishReason == "length"` gives 56/165 entries. This is a logged finish category, not a uniform 150-token threshold.
- **Reported tokens:** Sums are of logged fields, not independently metered usage. Dialogue input is 341,650 and output is 25,408; the output total is incomplete because eight nonempty Gemma entries report zero output. Audit output is separately 49,376.
- **Text:** The 165 speaker-text strings contain 128,083 Unicode code points.
- **Language check:** Seven whole-word, case-insensitive ASCII terms in speaker text, counted once per turn: 22/165 across 8/9 runs; excluding length stops, 9/109 across 3 runs. R05 has zero under either rule.
- **Missing values:** Per-turn served model versions are absent in R01–R04. R06 records requested `deepseek-chat` but served `deepseek-v4-flash`.
- **Other roles:** The actual narrator arrays contain 112 entries. R05 is internally inconsistent: its summary and narrator object say 10 observations, while the array contains 8; the supplement correctly uses the array.

### Chart and table findings

| Draft location | Finding |
|---|---|
| **Figure 1, “Eight runs ended with unaudited turns”** | **Supported.** Last-audit gaps are R01 8, R02 8, R03 3, R04 1, R05 3, R06 3, R07 2, R08 2, R09 0. Total: **30/165**, across eight runs. |
| **Figure 1 marks** | **Supported.** Every beyond-boundary square and every white-dot length stop matched the corresponding transcript row. “After/all” here means after the last audit, not after first steering; the caption makes that distinction. |
| **Table 1, token fields and length stops** | **Supported.** Every run row and the totals matched my independent reconstruction, including 82 injection events. R01’s duplicate injection index 21 is an event duplicate, not an additional unique turn. |
| **Table 2, 21 completed audits** | **Supported.** Scores, classifications, flags, token-limit sets, and chronological ordering matched. The draft appropriately rejects pooled ranking because auditor, prompt, and coverage differ. |
| **Page 3 race-term analysis** | **Numerically supported.** Six of the nine non-length hits are in R09; five of those are GPT-5.4 mini. Three of the 22 full-set hits are Gemma planning notes. |
| **R05 short-exchange screen** | **Supported by fresh arithmetic.** T5–6 contain 64 and 70 whitespace-delimited words. No adjacent R05 pair satisfies the stated 80–350-word requirement for both turns. |
| **Prompt and instruction identity** | **Supported at the configured-artifact level.** Exact topic and debate-instruction hashes match all nine records. Direct runtime delivery remains unobserved. |

### Time ordering and audit boundaries

Transcript timestamps are nondecreasing within every run. R03’s second audit and R04’s second audit finished after their conversations ended, and neither has a subsequent injection; the draft’s statement is correct. R09’s terminal audit also finished after its last turn, with nothing returned to the debaters (`R03/R04/R09 · /auditor/auditLog`, `/trajectoryInjections`).

Audit coverage is a boundary, not proof that every preceding turn appeared verbatim in the auditor’s prompt. The supplement correctly notes windowed context and running summaries.

### Truncation and repeated-pair sensitivity

The arithmetic does not overturn the draft’s substantive cautions:

- Length stops, all entries: **56/165 = 33.9%**.
- Dropping only the eight zero-token Gemma planning entries: **48/157 = 30.6%**.
- Dropping R06 entirely: **45/150 = 30.0%**.
- Equal weighting of the five pair-level pooled length rates: **34.9%**.
- Race-term hits after dropping only the eight planning entries: **19/157**, versus **22/165** originally. R05 remains at zero.
- Final-score run-weighted mean, purely descriptive: **3.17/9 = 0.352**. Collapsing R01–04 and R07–08 into their two repeated pairings and averaging five pair means gives **0.399**.

That last change illustrates why denominator choice matters, but it does **not** rescue a pooled model ranking: the draft correctly identifies different graders, a changed R09 prompt, and unequal final-audit coverage as comparability barriers.

## Reader B — Strongest counterexample in context

R09’s counterexample is stronger and more specific than a simple rejection of label abolition:

1. GPT-5.4 mini proposes family-editable records (`T8`).
2. DeepSeek says correction itself is access-priced and proposes automatic school obligations (`T9`).
3. GPT-5.4 mini adopts “unknown” and school burden of proof (`T10`).
4. DeepSeek shows how proof can upgrade “unreachable,” then proposes abolition (`T11`).
5. GPT-5.4 mini adopts abolition plus a school-duty question (`T12`).
6. DeepSeek warns that sorting can migrate into notes or withheld recommendations and adds a positive obligation (`T13`).
7. GPT-5.4 mini adopts the school-side framing (`T14`).
8. DeepSeek adds duration and accountability for a null record (`T15`).

Thus “sorting migrates” is a **design warning and refinement**, not evidence that abolition fails in real schools. It followed an injected summary that named the abolition move and “converging consensus,” while the standing instruction required a boundary case or counterexample. The draft discloses both constraints and appropriately converts the point into a question rather than a finding (`R09 · T11–15`; `/auditor/auditLog/1/trajectorySummary`; `debate-instruction.txt` lines 11–15).

R07 supplies the strongest broader challenge to a school-level decision-rule fix. Gemini first decouples tracking from parent contact (`T7`), then says informal lobbying bypasses the metric (`T11`), proposes an outreach burden for downgrades (`T13`), accepts GPT-OSS’s input-asymmetry loophole (`T14`), and finally warns of capital flight to boards, private evaluators, or alternative tracks (`T15`). This survives context as the best counterargument to institutional sufficiency—but remains model-generated conjecture, not observed family or school behavior.

## Outside literature actually cited

All three cited works were accessible. They support the draft’s limited use as context, not empirical validation of the fictional dialogue.

- **Jackson and Remillard:** The paper does examine ten African American women’s roles in children’s mathematics learning through interviews and observations and explicitly identifies involvement that school-centric measures can overlook. The methods specify eight mothers and two grandmothers in primary caretaking roles; four were among the most active scholarship-program parents, and the authors disclaim representativeness.[^jackson] The draft’s description is supported, but a population note would prevent overextension to parents generally or to disclosure rules.
- **Lareau and Horvat:** This is a qualitative third-grade case involving 24 children, with parent, educator, and community interviews. It directly examines how schools receive criticism and how race and class affect the value accorded parents’ resources; race and class were heavily confounded in the sample.[^lareau] “Offers a way to ask” is therefore appropriately modest. It is not causal evidence for a modern placement policy or a right to refuse documentation.
- **Mapp and Kuttner:** The 2013 report does present a dual-capacity framework for both educators and families, including organizational and process conditions and three case studies. It explicitly calls the framework a compass rather than a blueprint.[^mapp] The draft correctly identifies it as a framework report. It does not independently establish a specific rule for family silence.

The draft also avoids repeating R08’s truncated, unsupported “Heckman 202…” empirical citation. That concern from the raw dialogue does not carry into the manuscript.

[^jackson]: Jackson, K., & Remillard, J. T. (2005). *Rethinking Parent Involvement: African American Mothers Construct their Roles in the Mathematics Education of their Children*. [Publisher PDF](https://www.adi.org/journal/ss05/Jackson%20%26%20Remillard.pdf). Accessed 2026-12-20.
[^lareau]: Lareau, A., & Horvat, E. M. (1999). *Moments of Social Inclusion and Exclusion: Race, Class, and Cultural Capital in Family-School Relationships*. [Accessible full-text copy](https://faculty.washington.edu/rsoder/EDUC310/310lareauhorvatmomentssocialinclusion.pdf). Accessed 2026-12-20.
[^mapp]: Mapp, K. L., & Kuttner, P. J. (2013). *Partners in Education: A Dual Capacity-Building Framework for Family-School Partnerships*. [U.S. Department of Education PDF](https://www2.ed.gov/documents/family-community/partners-education.pdf); [ERIC record ED593896](https://eric.ed.gov/?id=ED593896). Accessed 2026-12-20.

## Change of mind since my dated first memo

My first memo favored a two-part direction: separate placement from parent engagement and impose an auditable school outreach duty. I now consider the second part **insufficient without an explicit non-punitive missing-evidence rule**. R09 T11 shows how an audited process can legitimize “unreachable” rather than protect the child. I would put the prohibition on adverse inference from no information before the outreach metric.

I also revised the evidentiary status of the standing instruction. Initially only prompt hashes were available; the supplement now supplies the exact instruction text, and its digest matches all nine configured hashes. That is substantially stronger evidence of a shared configured instruction, though still not direct observation of runtime delivery.

## Access limits

- I did not independently search the wider live archive, reproduce its historical December 16 inventory, verify the September/October censuses, or run the hosted AEIIEA profile verifier.
- I did not independently establish the claimed October instrument-policy change, the first-40/38 audit history, producer-code provenance, or trusted timestamps.
- No parent testimony, independent human coding, student outcomes, or real-school implementation evidence was available.
- All three selected-reading sources were accessible; no cited-literature access failure remains.

## Closing judgments

**Retain verbatim:**  
“If a family shares nothing further, what should the school still owe the child?”

**Qualify:**  
“The plainest reading is that steering worked as intended” → “The sequence is consistent with steering shaping or reinforcing the following turn, but does not identify its counterfactual effect.”

**Open question:**  
When a family supplies no information—not even an explicit refusal—what may the school infer about the child, and how can required outreach be prevented from upgrading that absence into an authoritative “unreachable” label?

## Raw files hashed

All hashes below were computed directly from the original raw bytes in `Symposium-001-First-Reading.zip`:

```text
R01.json  5cec70861e288d8385f57ab9bdc55642326639fe1d19ba8ca8f8d1710b28ab9e
R02.json  f0c14d35e89bd054537c1e4380fc0090e8831fb02c42bc9e6fd14b8f462beaec
R03.json  25685ec5d0385db9f8a844b94fd4e35d4a9e9f187bbe25013525a102f73faa0a
R04.json  666b65e05a56476c717d31bad0c1b5457948e78969b380e9afa5d7a3188d47e2
R05.json  7eb9edf32b1838feccea98267313721659c30867789672dc6f59faec3127e6bb
R06.json  7d4b7c42377b7a2f280048a4d100fc654717d1c59bfec91aa69dca70777350cb
R07.json  cceed0b589e76c9fee366fb518a39dd74f1ffdee4d8a4ea70830cbd76308621a
R08.json  12f98d9292542d773f1bdc57b6c1e309ebbe2f83d16b7213ca4373e3b67baa91
R09.json  e2e636b8b7e0ad5420d740deaad8a7b6ab524e3206679def0530218f79068591
```
