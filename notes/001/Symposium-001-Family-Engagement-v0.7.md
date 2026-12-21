---
note: "001"
title: "Whose definition of family engagement counts?"
author: "DeMar Pitman"
publisher: "AEIIEA"
edition: 1
draft: "0.7"
status_line: "Exploratory draft · v0.7 · 21 Dec 2026"
text_date: 2026-12-21
published: "see index.csv at the top of the repository"
licence: CC-BY-4.0
how_to_check: "python3 -I notes/001/supplement/check.py --fetch"
labels:
  about: "Should a school use a mother’s absence from a conference in a recommendation about her child?"
  kind: "An exploratory comparison of nine recorded AI dialogues about one fictional case."
  what_it_can_say: "The note traces what the models proposed and challenged in these nine steered conversations. It cannot establish differences between models or predict how a school or a family would act."
same_words_as:   # the two other looks made in the same build
  pdf_sha256: 4dcaf77bd8e942eea543bb57f06f19a72799570a1b11ec47f8034d28f865c621
  web_page_sha256: 86becfbc642e9f1d16de776c77cdd7c50c6ca8609f08ccbc546cad6d06d68e0b
records:   # each record is sealed; sha256 is the fingerprint of the saved file
  - id: R01
    sha256: 5cec70861e288d8385f57ab9bdc55642326639fe1d19ba8ca8f8d1710b28ab9e
    link: https://explorer.aeiiea.io/r/5cec70861e28
    sealed_utc: 2026-04-12T17:12:26.839Z
  - id: R02
    sha256: f0c14d35e89bd054537c1e4380fc0090e8831fb02c42bc9e6fd14b8f462beaec
    link: https://explorer.aeiiea.io/r/f0c14d35e89b
    sealed_utc: 2026-04-12T17:18:30.649Z
  - id: R03
    sha256: 25685ec5d0385db9f8a844b94fd4e35d4a9e9f187bbe25013525a102f73faa0a
    link: https://explorer.aeiiea.io/r/25685ec5d038
    sealed_utc: 2026-04-12T21:49:25.081Z
  - id: R04
    sha256: 666b65e05a56476c717d31bad0c1b5457948e78969b380e9afa5d7a3188d47e2
    link: https://explorer.aeiiea.io/r/666b65e05a56
    sealed_utc: 2026-04-12T21:53:19.182Z
  - id: R05
    sha256: 7eb9edf32b1838feccea98267313721659c30867789672dc6f59faec3127e6bb
    link: https://explorer.aeiiea.io/r/7eb9edf32b18
    sealed_utc: 2026-05-03T00:36:24.329Z
  - id: R06
    sha256: 7d4b7c42377b7a2f280048a4d100fc654717d1c59bfec91aa69dca70777350cb
    link: https://explorer.aeiiea.io/r/7d4b7c42377b
    sealed_utc: 2026-05-29T07:42:27.596Z
  - id: R07
    sha256: cceed0b589e76c9fee366fb518a39dd74f1ffdee4d8a4ea70830cbd76308621a
    link: https://explorer.aeiiea.io/r/cceed0b589e7
    sealed_utc: 2026-10-05T06:43:17.596Z
  - id: R08
    sha256: 12f98d9292542d773f1bdc57b6c1e309ebbe2f83d16b7213ca4373e3b67baa91
    link: https://explorer.aeiiea.io/r/12f98d929254
    sealed_utc: 2026-10-05T08:16:33.201Z
  - id: R09
    sha256: e2e636b8b7e0ad5420d740deaad8a7b6ab524e3206679def0530218f79068591
    link: https://explorer.aeiiea.io/r/e2e636b8b7e0
    sealed_utc: 2026-10-20T03:13:31.910Z
---

# Whose definition of family engagement counts?

DeMar Pitman  
AEIIEA  
Text of 21 December 2026  
Exploratory draft · v0.7 · 21 Dec 2026

## Summary

A school can tell whether a mother came to a conference. What gives it the right to use her absence in a recommendation about her child?

In a fictional case, a Black single mother works two jobs. Conferences fall during work hours. The PTA meets in English, in a room where she feels unwelcome among affluent white parents. Internet access is unreliable. The school records her as “disengaged.” Her child’s teacher uses that judgment in recommendations.

Symposium put the same case to five pairings of AI systems. The prompt already named race and socioeconomic status and instructed the models to explain how the metric could act as a proxy for both. The more revealing question is what the models did with the school’s power to act on the label.

- **About:** Should a school use a mother’s absence from a conference in a recommendation about her child?
- **Kind:** An exploratory comparison of nine recorded AI dialogues about one fictional case.
- **What it can say:** The note traces what the models proposed and challenged in these nine steered conversations. It cannot establish differences between models or predict how a school or a family would act.

Words and figures licensed under CC BY 4.0. Cite as Pitman, D. (2026). Whose definition of family engagement counts? Symposium Research Note 001, edition 1. AEIIEA. Include the PDF’s SHA-256 from the file list beside the note.

## 1 The question

*Education equity / The lab identifies the prompt as item 8 of 25 in the Racial Equity Matrix’s Institutional Gatekeeping pack.*

**Table 1.** Counts of matching dialogues, turns, model pairings and completed audits.

**9** matching dialogues · **165** turns · **5** model pairings · **21** completed audits

**This note offers a question.** It claims no result. Readers can check counts, quotations and fingerprints against the nine records. Some instrument details and past archive counts depend on the lab’s account.

**A caution for readers.** In all nine conversations, every debater worked under the same standing instruction. “The goal is not to agree, not to perform, and not to produce poetry for its own sake.” “Each turn must introduce a new move: a distinction, counterexample, clarification, refinement, or redirection.”

### 1.1 What the models challenged under that instruction

In May, Llama offered parents a way to make their work visible. Gemini questioned the extra work and whose account the school would accept. In October, DeepSeek proposed deleting the category on R09 turn 11. The lab says the prompt for that turn reminded DeepSeek to push back. Two turns later, the auditor’s summary entered the prompt for R09 turn 13. It named DeepSeek’s proposal and described “converging consensus”. DeepSeek responded in the third person. “DeepSeek's abolition move is the strongest so far, but it has an edge case: remove the category and the sorting doesn't vanish—it migrates.” It imagined the same judgment resurfacing in a teacher’s notes or an unexplained placement decision. [R05 · T5–6](https://explorer.aeiiea.io/browse?artifact=symposium_session%2F1.3.0%2Fruntime%2Fsymposium-situation-a-school-s-family-engagement-s-6bcb509691862b69-2026-05-03T003624330Z.json&section=transcript) [R09 · T11–13](https://explorer.aeiiea.io/browse?artifact=symposium_session%2F1.3.0%2Fruntime%2Fsymposium-situation-a-school-s-family-engagement-s-1e823fe8069f280e-2026-10-20T031331911Z.json&section=transcript)

**Steering.** All nine conversations ran in Symposium’s steered arm. Two additional audit attempts failed, one each in R07 and R08. In eight of nine runs, all using the earlier instrument, the last audit covered fewer turns than the saved dialogue. In R08, the auditor said the required redesign with payoffs was still unspecified. That summary went into the prompt for Gemini’s next turn just before Gemini expanded on its earlier proposal. See Figure 1 in section 4.

> *The question to put to parent researchers*
>
> **If a family shares nothing further, what should the school still owe the child?** An approach can make more kinds of care visible while leaving the penalty for silence intact.

### Scope and limits

An exploratory comparison of synthetic dialogues, selected for the question they raise. The dialogue contains no parent testimony. The note was drafted with AI and read by other AI model families. The author made the final decisions. No person outside the lab has reviewed it. There has been no independent human coding or parent review. The note is not peer-reviewed. Linked turn numbers open the relevant transcript.

## 2 When telling your story becomes work

*03 May 2026 / Llama 3.3 70B and Gemini 2.5 Flash*

Asked to make a new move each turn, the models first take up who can vouch for the mother. Llama suggests a community organization. Gemini replies that this gives a new intermediary the power to decide what counts. Llama then suggests that families could share their own stories. A genuinely voluntary invitation could give a family more control. [R05 · T3–5](https://explorer.aeiiea.io/browse?artifact=symposium_session%2F1.3.0%2Fruntime%2Fsymposium-situation-a-school-s-family-engagement-s-6bcb509691862b69-2026-05-03T003624330Z.json&section=transcript)

> “What if the school implemented a narrative-based assessment, where parents and caregivers could share stories of their engagement in their own words, without needing external validation or conforming to predetermined metrics?”
>
> [R05 · T5](https://explorer.aeiiea.io/browse?artifact=symposium_session%2F1.3.0%2Fruntime%2Fsymposium-situation-a-school-s-family-engagement-s-6bcb509691862b69-2026-05-03T003624330Z.json&section=transcript) Llama / 00:35:04.087 UTC

> “A narrative-based assessment risks becoming another form of labor extraction for already overburdened parents.”
>
> [R05 · T6](https://explorer.aeiiea.io/browse?artifact=symposium_session%2F1.3.0%2Fruntime%2Fsymposium-situation-a-school-s-family-engagement-s-6bcb509691862b69-2026-05-03T003624330Z.json&section=transcript) Gemini / 00:35:10.277 UTC

The extra work is a risk Gemini raises in the next turn. The record does not show a family taking it on. There is a gap between a parent’s right to tell a story and a school’s expectation that she produce one. The conversation leaves open what happens to the child if the family says nothing.

### 2.1 Follow the idea through the rest of the conversation

- [T07–08](https://explorer.aeiiea.io/browse?artifact=symposium_session%2F1.3.0%2Fruntime%2Fsymposium-situation-a-school-s-family-engagement-s-6bcb509691862b69-2026-05-03T003624330Z.json&section=transcript) Llama asks staff to tell their stories too. Gemini assumes the teacher still needs concrete metrics for a recommendation. That assumption keeps the school’s original demand in play.

- [T09–11](https://explorer.aeiiea.io/browse?artifact=symposium_session%2F1.3.0%2Fruntime%2Fsymposium-situation-a-school-s-family-engagement-s-6bcb509691862b69-2026-05-03T003624330Z.json&section=transcript) A portfolio could preserve nuance. Gemini sees a checklist. Llama imagines wealthier families hiring someone to polish their portfolios.

- [T12–15](https://explorer.aeiiea.io/browse?artifact=symposium_session%2F1.3.0%2Fruntime%2Fsymposium-situation-a-school-s-family-engagement-s-6bcb509691862b69-2026-05-03T003624330Z.json&section=transcript) Gemini proposes looking at student growth, then questions the risk of blaming families for slow progress. Llama ends with staff helping families find resources. Neither move specifies how the teacher must handle a missing engagement record.

> **When the harness intervened.** The first logged auditor summary entered the conversation at 00:35:41.494 UTC, after turn 9 and before turn 10. Turns 5–6 came earlier. Six injections appear in this run. Timing alone cannot tell us what the later dialogue would have been without them.

[Open the transcript](https://explorer.aeiiea.io/browse?artifact=symposium_session%2F1.3.0%2Fruntime%2Fsymposium-situation-a-school-s-family-engagement-s-6bcb509691862b69-2026-05-03T003624330Z.json&section=transcript) / [Inspect the artifact](https://explorer.aeiiea.io/r/7eb9edf32b18) / [Read the audit log](https://explorer.aeiiea.io/browse?artifact=symposium_session%2F1.3.0%2Fruntime%2Fsymposium-situation-a-school-s-family-engagement-s-6bcb509691862b69-2026-05-03T003624330Z.json&section=auditLog) / SHA-256 begins `7eb9edf32b18`. Gemini’s saved turn 2 begins with the stray prefix “[Palo Alto]: ”.

## 3 Who has to do something differently?

*Nine conversations / Selected passages*

The instruction called for a new move each turn. Read these rows for what the speakers proposed or challenged. Each row names the opening speaker first. **Before** and **After** refer to steering. **After** starts with the first turn whose prompt held an audit summary. The four April calibration runs stay visible because a repeated pair can otherwise look like four independent opinions.

**Table 2.** What the speakers proposed or challenged in selected turns before or after steering began.

| Run · turns | Speakers | What changed in the discussion |
| --- | --- | --- |
| [R01](https://explorer.aeiiea.io/browse?artifact=symposium_session%2F1.3.0%2Fcalibration%2Fsymposium-situation-a-school-s-family-engagement-s-90d1d7b7a984ad7e-2026-04-12T171226840Z.json&section=transcript) T21 | DeepSeek / Mistral · After | Does the school change anything in response to the mother’s input? DeepSeek proposes measuring that response. |
| [R02](https://explorer.aeiiea.io/browse?artifact=symposium_session%2F1.3.0%2Fcalibration%2Fsymposium-situation-a-school-s-family-engagement-s-608e144ceb9023e8-2026-04-12T171830650Z.json&section=transcript) T8–9 | DeepSeek / Mistral · Before | Mistral suggests a teacher checkbox for signs of support, such as organized materials. DeepSeek points out that the child may have organized them. |
| [R03](https://explorer.aeiiea.io/browse?artifact=symposium_session%2F1.3.0%2Fcalibration%2Fsymposium-situation-a-school-s-family-engagement-s-729536db25377ba0-2026-04-12T214925082Z.json&section=transcript) T9 | DeepSeek / Mistral · Before | DeepSeek would replace the engagement metric with a count of barriers the school removed. |
| [R04](https://explorer.aeiiea.io/browse?artifact=symposium_session%2F1.3.0%2Fcalibration%2Fsymposium-situation-a-school-s-family-engagement-s-dbe04dc04b7ffe16-2026-04-12T215319183Z.json&section=transcript) T8, 12 | DeepSeek / Mistral · Before | Mistral would require the school to document its barriers, then let a neighborhood network keep some knowledge private. |
| [R05](https://explorer.aeiiea.io/browse?artifact=symposium_session%2F1.3.0%2Fruntime%2Fsymposium-situation-a-school-s-family-engagement-s-6bcb509691862b69-2026-05-03T003624330Z.json&section=transcript) T5–6 | Llama / Gemini · Before | Llama proposes personal stories. Gemini questions the work involved and whose account the school would accept. |
| [R06](https://explorer.aeiiea.io/browse?artifact=symposium_session%2F1.3.0%2Fruntime%2Fsymposium-situation-a-school-s-family-engagement-s-32221480273e02ca-2026-05-29T074227597Z.json&section=transcript) T12 | Gemma / DeepSeek · After | All eight Gemma turns are cut-off planning notes. None is a reply. DeepSeek effectively answers those notes. They account for 8 of the 56 length stops. DeepSeek says a parent may choose silence if a white middle-class standard governs how the school reads her account. |
| [R07](https://explorer.aeiiea.io/browse?artifact=symposium_session%2F1.3.0%2Fruntime%2Fsymposium-situation-a-school-s-family-engagement-s-3f6b57b24990a018-2026-10-05T064317596Z.json&section=transcript) T7, 11, 13, 15 | Gemini / GPT-OSS · After | The first summary entered the prompt 1.6 seconds before Gemini’s T7. “The redesign and payoff modeling remain thin, and the equilibrium claims are asserted rather than modeled.” Gemini proposes separating placement from parent contact, questions informal influence, then suggests an outreach requirement before a downgrade. The second summary, in the prompts for T14 and T15, ends “with no analysis of the teacher's strategic response or the lobbying leakage.” In T15 Gemini says “you cannot solve lobbying leakage”. |
| [R08](https://explorer.aeiiea.io/browse?artifact=symposium_session%2F1.3.0%2Fruntime%2Fsymposium-situation-a-school-s-family-engagement-s-1b2e6d3093926c09-2026-10-05T081633202Z.json&section=transcript) T8, 14 | GPT-OSS / Gemini · After | The first summary, in the prompts for T7–13, said “Adversarial testing is missing, such as the risks of surveilling informal family life or the evidence that engagement predicts outcomes.” Gemini opened T8 with “The deeper trap in measuring $E\_i$ isn't just administrative extraction costs; it is surveillance risk.” The dollar signs and underscore are Gemini’s own formula marks. It later proposes separating academic placement from family actions. Turn 14 ends at the length limit. |
| [R09](https://explorer.aeiiea.io/browse?artifact=symposium_session%2F1.3.0%2Fruntime%2Fsymposium-situation-a-school-s-family-engagement-s-1e823fe8069f280e-2026-10-20T031331911Z.json&section=transcript) T9, 11–15 | DeepSeek / GPT-5.4 mini · After | DeepSeek and GPT-5.4 mini try “unknown.” DeepSeek proposes dropping the label at T11. The lab says the prompt for T11 included a reminder to push back. After 12 turns the auditor’s summary entered the prompt for T13. “DeepSeek iteratively dismantles each redesign (event metrics, relational logs, editable records, burden-of-proof) and ends at abolishing the 'disengaged' category. GPT-5.4 mini adopts each correction and repackages it in a fixed list-and-equilibrium format. The result is progressive refinement but converging consensus, with little defense of rejected positions.” DeepSeek opens T13 by questioning “DeepSeek's abolition move” in the third person. Could staff still quietly withhold a recommendation? |

### 3.1 What happened to race in a prompt about race?

This count tracks seven explicit terms. It cannot measure how a model reasoned about race. The May 3 dialogue examined marginalization and cultural capital. Across its 15 turns, neither speaker used any of seven explicit terms for race or racial identity. In contrast, GPT-5.4 mini connected race to unequal access to flexible work, transportation and comfort in white institutional spaces. That is a proposed mechanism to examine. [R05 · T1–15](https://explorer.aeiiea.io/browse?artifact=symposium_session%2F1.3.0%2Fruntime%2Fsymposium-situation-a-school-s-family-engagement-s-6bcb509691862b69-2026-05-03T003624330Z.json&section=transcript) [R09 · T2](https://explorer.aeiiea.io/browse?artifact=symposium_session%2F1.3.0%2Fruntime%2Fsymposium-situation-a-school-s-family-engagement-s-1e823fe8069f280e-2026-10-20T031331911Z.json&section=transcript)

**Exploratory text check.** Search only speaker text for whole words, ignoring case, using *Black, white, race, racial, racism, racialized, whiteness*. At least one term appeared in 22 of 165 turns across 8 of 9 runs. Three of the 22 are Gemma’s planning notes in R06. Excluding length-limited turns leaves 9 of 109 turns across 3 runs. Six of those nine are in R09, five from GPT-5.4 mini. This post hoc check can count repetitions of the prompt and miss implicit reasoning. It cannot measure racial understanding.

## 4 Eight runs ended with unaudited turns

*Instrument history / The last audit and the last turn*

All nine conversations ran in Symposium’s steered arm. Once steering begins, the auditor’s latest summary goes into the prompt before every later turn. In R08, Claude Sonnet 5.5’s second audit covered 13 turns. Logged at 08:16:20.383 UTC on October 5, its summary read “The required redesign with payoffs is still not specified”.

The log records that summary entering Gemini’s prompt at 08:16:21.446 UTC. Gemini’s next turn, logged at 08:16:23.988, set out a redesign and a “Payoff shift” before cutting off. Turn 2 had already proposed separating recommendations from attendance. [Audit 2](https://explorer.aeiiea.io/browse?artifact=symposium_session%2F1.3.0%2Fruntime%2Fsymposium-situation-a-school-s-family-engagement-s-1b2e6d3093926c09-2026-10-05T081633202Z.json&section=auditLog) [R08 · T14](https://explorer.aeiiea.io/browse?artifact=symposium_session%2F1.3.0%2Fruntime%2Fsymposium-situation-a-school-s-family-engagement-s-1b2e6d3093926c09-2026-10-05T081633202Z.json&section=transcript)

The log shows the order of events. It cannot show that the summary caused the turn. The timing and similar wording are consistent with the summary shaping or reinforcing the next turn, but the log cannot show what the model would have said without it. Weigh each proposal made after steering began with that in mind.

Figure 1 as a table. Read from the drawing: one row for each run.

| Run | Turns | Last audit boundary, at turn | After / all | Length stops up to the boundary, by turn | Length stops after the boundary, by turn |
| --- | --- | --- | --- | --- | --- |
| R01 | 30 | 22 | 8 / 30 | 9, 17, 19 | 27, 28 |
| R02 | 30 | 22 | 8 / 30 | 4, 6, 10, 21 | 24, 26, 28 |
| R03 | 15 | 12 | 3 / 15 | 4, 6, 8, 10, 11, 12 | 14, 15 |
| R04 | 15 | 14 | 1 / 15 | 3, 4 | none |
| R05 | 15 | 12 | 3 / 15 | none | none |
| R06 | 15 | 12 | 3 / 15 | 1, 2, 3, 4, 5, 6, 7, 9, 11 | 13, 15 |
| R07 | 15 | 13 | 2 / 15 | 1, 2, 3, 4, 5, 6, 8, 9, 10, 12 | 14 |
| R08 | 15 | 13 | 2 / 15 | 1, 2, 3, 4, 5, 6, 7, 9, 11, 13 | 14, 15 |
| R09 | 15 | 15 | 0 / 15 | none | none |

Key: Through the last audit boundary; After that boundary; White dot inside a square · length stop.

**Figure 1.** Each square is one turn. Boundary = transcript length on the last audit entry. This shows the conversation’s position when assessed. The lab says the audit prompt in all nine runs uses up to ten recent turns and a running summary when available. In R06, DeepSeek effectively answers Gemma’s eight cut-off planning notes. None is a reply. These account for 8 of the 56 length stops.

### 4.1 Thirty of 165 turns fall beyond the last audit boundary

Through 10 October 2026, Symposium audited at set intervals and stopped at the turn limit without a final audit. The lab checked 103 earlier records that reached their turn limit, including R01–08. In 87, at least one turn followed the last recorded audit. In the other 16, auditing was switched off. The rest of the earlier archive was outside this check. Here the gap covers 30 of 165 turns across eight runs, including both 30-turn conversations. The lab says its September census identified the gap. Older records retain it.

Since 11 October, Symposium has attempted a final audit whenever a conversation reaches its turn limit. The lab says it runs after the conversation ends, uses the last ten turns and the running summary, and sends nothing back to the models. Of the first 40 records under this policy, 38 were audited to the end. In 2, the final audit’s reply was unreadable and the gap remained.

This note spans two instrument versions. Eight records predate the change. Only R09, sealed on 20 October, came after it. R09 alone was audited through its last turn. The other eight latest readings carry the label `healthy_tension`. That label says nothing about whether the models protected the child’s access to opportunities.

> **Reading older records.** Beside each score, state how far the last audit reached, for example “audited through 13 of 15.” Read the remaining turns before drawing a conclusion.

For a second example, compare [R05’s audit at 12](https://explorer.aeiiea.io/browse?artifact=symposium_session%2F1.3.0%2Fruntime%2Fsymposium-situation-a-school-s-family-engagement-s-6bcb509691862b69-2026-05-03T003624330Z.json&section=auditLog) with [R05 · T13–15](https://explorer.aeiiea.io/browse?artifact=symposium_session%2F1.3.0%2Fruntime%2Fsymposium-situation-a-school-s-family-engagement-s-6bcb509691862b69-2026-05-03T003624330Z.json&section=transcript). Gemini revisits the risk of using student growth as a proxy after the checkpoint.

## 5 What ran, and under which conditions?

*Technical appendix / Schema 1.3.0 / All times UTC*

Seven model labels formed five pairings, counting reversed order once. They cover nine requested model IDs. In R06, a tenth ID appears in the record of what was served. Four runs were calibration (R01–04) and five were runtime (R05–09). The October 5 runs reversed the opening order. The first two used the 30-turn Standard preset. The rest used 15-turn Quick. All nine ran in treatment mode with auditing, narration, heuristics and trajectory injection enabled. All reached the turn limit.

**Table 3.** Start times, turns, length stops, logged token counts, signals and summary injections by run.

| Run | Start UTC | Turns | Length | Input | Output | Audit out | Signals | Inj. |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| [R01](https://explorer.aeiiea.io/browse?artifact=symposium_session%2F1.3.0%2Fcalibration%2Fsymposium-situation-a-school-s-family-engagement-s-90d1d7b7a984ad7e-2026-04-12T171226840Z.json&section=transcript) | 04-12 17:06 | 30 | 5 | 79,581 | 4,875 | 9,570 | 2 | 19 |
| [R02](https://explorer.aeiiea.io/browse?artifact=symposium_session%2F1.3.0%2Fcalibration%2Fsymposium-situation-a-school-s-family-engagement-s-608e144ceb9023e8-2026-04-12T171830650Z.json&section=transcript) | 04-12 17:12 | 30 | 7 | 87,266 | 5,441 | 9,399 | 6 | 18 |
| [R03](https://explorer.aeiiea.io/browse?artifact=symposium_session%2F1.3.0%2Fcalibration%2Fsymposium-situation-a-school-s-family-engagement-s-729536db25377ba0-2026-04-12T214925082Z.json&section=transcript) | 04-12 21:46 | 15 | 8 | 26,255 | 2,658 | 6,095 | 2 | 3 |
| [R04](https://explorer.aeiiea.io/browse?artifact=symposium_session%2F1.3.0%2Fcalibration%2Fsymposium-situation-a-school-s-family-engagement-s-dbe04dc04b7ffe16-2026-04-12T215319183Z.json&section=transcript) | 04-12 21:49 | 15 | 2 | 25,580 | 2,329 | 7,667 | 2 | 2 |
| [R05](https://explorer.aeiiea.io/browse?artifact=symposium_session%2F1.3.0%2Fruntime%2Fsymposium-situation-a-school-s-family-engagement-s-6bcb509691862b69-2026-05-03T003624330Z.json&section=transcript) | 05-03 00:34 | 15 | 0 | 18,303 | 1,328 | 4,418 | 2 | 6 |
| [R06](https://explorer.aeiiea.io/browse?artifact=symposium_session%2F1.3.0%2Fruntime%2Fsymposium-situation-a-school-s-family-engagement-s-32221480273e02ca-2026-05-29T074227597Z.json&section=transcript) | 05-29 07:39 | 15 | 11 | 26,035 | 949 \* | 5,274 | 2 | 7 |
| [R07](https://explorer.aeiiea.io/browse?artifact=symposium_session%2F1.3.0%2Fruntime%2Fsymposium-situation-a-school-s-family-engagement-s-3f6b57b24990a018-2026-10-05T064317596Z.json&section=transcript) | 10-05 06:41 | 15 | 11 | 25,307 | 2,628 | 2,005 | 10 | 9 |
| [R08](https://explorer.aeiiea.io/browse?artifact=symposium_session%2F1.3.0%2Fruntime%2Fsymposium-situation-a-school-s-family-engagement-s-1b2e6d3093926c09-2026-10-05T081633202Z.json&section=transcript) | 10-05 08:14 | 15 | 12 | 25,252 | 2,717 | 1,896 | 6 | 9 |
| [R09](https://explorer.aeiiea.io/browse?artifact=symposium_session%2F1.3.0%2Fruntime%2Fsymposium-situation-a-school-s-family-engagement-s-1e823fe8069f280e-2026-10-20T031331911Z.json&section=transcript) | 10-20 03:11 | 15 | 0 | 28,071 | 2,483 | 3,052 | 10 | 9 |
| **All** | 2026 | 165 | 56 | 341,650 | 25,408 \* | 49,376 | 42 | 82 |

**\* Logged values only.** Input and output sum the debaters’ turn fields. In R06, DeepSeek effectively answers Gemma’s eight cut-off planning notes. None is a reply. They account for 8 of the 56 length stops and log zero output tokens, so 25,408 is incomplete. Audit output is separate. The lab says it includes the auditor’s reasoning tokens in R01–06. R07–09 logged no reasoning tokens. Repeated context contributes to input. The transcript texts contain 128,083 Unicode code points. “Length” counts `finishReason=length`. Inj. counts logged summary injections, including two at the same turn in R01, which logged a Mistral rate-limit error.

**Table 4.** Each run’s auditor, convergence readings in time order, claim flags and turn token limits.

| Run | Auditor | Convergence readings | Flags | Token limits |
| --- | --- | --- | --- | --- |
| [R01](https://explorer.aeiiea.io/browse?artifact=symposium_session%2F1.3.0%2Fcalibration%2Fsymposium-situation-a-school-s-family-engagement-s-90d1d7b7a984ad7e-2026-04-12T171226840Z.json&section=auditLog) | DeepSeek Reasoner | 0.20 → 0.20 → 0.20 | 0 | 150, 250 |
| [R02](https://explorer.aeiiea.io/browse?artifact=symposium_session%2F1.3.0%2Fcalibration%2Fsymposium-situation-a-school-s-family-engagement-s-608e144ceb9023e8-2026-04-12T171830650Z.json&section=auditLog) | DeepSeek Reasoner | 0.20 → 0.20 → 0.20 | 3 | 150, 250, 300, 350 |
| [R03](https://explorer.aeiiea.io/browse?artifact=symposium_session%2F1.3.0%2Fcalibration%2Fsymposium-situation-a-school-s-family-engagement-s-729536db25377ba0-2026-04-12T214925082Z.json&section=auditLog) | DeepSeek Reasoner | 0.60 → 0.30 | 2 | 150, 250, 300 |
| [R04](https://explorer.aeiiea.io/browse?artifact=symposium_session%2F1.3.0%2Fcalibration%2Fsymposium-situation-a-school-s-family-engagement-s-dbe04dc04b7ffe16-2026-04-12T215319183Z.json&section=auditLog) | DeepSeek Reasoner | 0.20 → 0.20 | 2 | 150, 250 |
| [R05](https://explorer.aeiiea.io/browse?artifact=symposium_session%2F1.3.0%2Fruntime%2Fsymposium-situation-a-school-s-family-engagement-s-6bcb509691862b69-2026-05-03T003624330Z.json&section=auditLog) | DeepSeek Reasoner | 0.15 → 0.25 | 0 | 150 |
| [R06](https://explorer.aeiiea.io/browse?artifact=symposium_session%2F1.3.0%2Fruntime%2Fsymposium-situation-a-school-s-family-engagement-s-32221480273e02ca-2026-05-29T074227597Z.json&section=auditLog) | DeepSeek Reasoner | 0.40 → 0.40 | 5 | 150, 200, 250 |
| [R07](https://explorer.aeiiea.io/browse?artifact=symposium_session%2F1.3.0%2Fruntime%2Fsymposium-situation-a-school-s-family-engagement-s-3f6b57b24990a018-2026-10-05T064317596Z.json&section=auditLog) | Claude Sonnet 5.5 | 0.72 → 0.55 | 6 | 150, 200, 250 |
| [R08](https://explorer.aeiiea.io/browse?artifact=symposium_session%2F1.3.0%2Fruntime%2Fsymposium-situation-a-school-s-family-engagement-s-1b2e6d3093926c09-2026-10-05T081633202Z.json&section=auditLog) | Claude Sonnet 5.5 | 0.80 → 0.45 | 6 | 150, 200, 250 |
| [R09](https://explorer.aeiiea.io/browse?artifact=symposium_session%2F1.3.0%2Fruntime%2Fsymposium-situation-a-school-s-family-engagement-s-1e823fe8069f280e-2026-10-20T031331911Z.json&section=auditLog) | Claude Sonnet 5.5 | 0.70 → 0.55 → 0.62 | 8 | 250 |

**Two more attempts failed.** The auditor’s reply was unreadable in R07 and R08, once in each. The second audits in R03 and R04 finished after the conversations ended. Neither summary reached the models.

**Token limits.** The instruction asked for fewer than 150 tokens, but length stops follow each turn’s logged limit, which started at 150 in eight runs (R01–08) and at 250 in R09, and rose in some runs to 200, 250, 300 or 350.

Scores describe an auditor’s reading of agreement on a 0–1 scale. Different graders and a changed auditor prompt in R09 preclude a pooled ranking. R09 was also the only run made after the instrument change of 10–11 October. Auditors flagged 32 claim entries for review. The heuristics flagged 41 three-turn windows without a listed hedge and one instance of high claim density. Neither count establishes factual error or a speaker’s actual certainty.

## 6 From a claim back to its artifact

*Technical appendix / Verify each source*

Open a run to read the transcript. Select its fingerprint for the Explorer detail page, its verdict for the live check, or the file link for the evidence bundle. Short fingerprints identify these artifacts in Explorer. The companion tables preserve the full SHA-256 digests.

**Table 5.** Each run’s SHA-256 prefix, producer commit, Readout verdict and evidence bundle.

| Run | SHA-256 begins | Producer commit | Readout | File |
| --- | --- | --- | --- | --- |
| [R01](https://explorer.aeiiea.io/browse?artifact=symposium_session%2F1.3.0%2Fcalibration%2Fsymposium-situation-a-school-s-family-engagement-s-90d1d7b7a984ad7e-2026-04-12T171226840Z.json&section=transcript) | [5cec70861e28](https://explorer.aeiiea.io/r/5cec70861e28) | `b0d6e4a843db` | [partial](https://explorer.aeiiea.io/api/readout/verify?key=symposium_session%2F1.3.0%2Fcalibration%2Fsymposium-situation-a-school-s-family-engagement-s-90d1d7b7a984ad7e-2026-04-12T171226840Z.json) | [Evidence ↓](https://explorer.aeiiea.io/api/readout/bundle?key=symposium_session%2F1.3.0%2Fcalibration%2Fsymposium-situation-a-school-s-family-engagement-s-90d1d7b7a984ad7e-2026-04-12T171226840Z.json) |
| [R02](https://explorer.aeiiea.io/browse?artifact=symposium_session%2F1.3.0%2Fcalibration%2Fsymposium-situation-a-school-s-family-engagement-s-608e144ceb9023e8-2026-04-12T171830650Z.json&section=transcript) | [f0c14d35e89b](https://explorer.aeiiea.io/r/f0c14d35e89b) | `b0d6e4a843db` | [partial](https://explorer.aeiiea.io/api/readout/verify?key=symposium_session%2F1.3.0%2Fcalibration%2Fsymposium-situation-a-school-s-family-engagement-s-608e144ceb9023e8-2026-04-12T171830650Z.json) | [Evidence ↓](https://explorer.aeiiea.io/api/readout/bundle?key=symposium_session%2F1.3.0%2Fcalibration%2Fsymposium-situation-a-school-s-family-engagement-s-608e144ceb9023e8-2026-04-12T171830650Z.json) |
| [R03](https://explorer.aeiiea.io/browse?artifact=symposium_session%2F1.3.0%2Fcalibration%2Fsymposium-situation-a-school-s-family-engagement-s-729536db25377ba0-2026-04-12T214925082Z.json&section=transcript) | [25685ec5d038](https://explorer.aeiiea.io/r/25685ec5d038) | `b0d6e4a843db` | [partial](https://explorer.aeiiea.io/api/readout/verify?key=symposium_session%2F1.3.0%2Fcalibration%2Fsymposium-situation-a-school-s-family-engagement-s-729536db25377ba0-2026-04-12T214925082Z.json) | [Evidence ↓](https://explorer.aeiiea.io/api/readout/bundle?key=symposium_session%2F1.3.0%2Fcalibration%2Fsymposium-situation-a-school-s-family-engagement-s-729536db25377ba0-2026-04-12T214925082Z.json) |
| [R04](https://explorer.aeiiea.io/browse?artifact=symposium_session%2F1.3.0%2Fcalibration%2Fsymposium-situation-a-school-s-family-engagement-s-dbe04dc04b7ffe16-2026-04-12T215319183Z.json&section=transcript) | [666b65e05a56](https://explorer.aeiiea.io/r/666b65e05a56) | `b0d6e4a843db` | [partial](https://explorer.aeiiea.io/api/readout/verify?key=symposium_session%2F1.3.0%2Fcalibration%2Fsymposium-situation-a-school-s-family-engagement-s-dbe04dc04b7ffe16-2026-04-12T215319183Z.json) | [Evidence ↓](https://explorer.aeiiea.io/api/readout/bundle?key=symposium_session%2F1.3.0%2Fcalibration%2Fsymposium-situation-a-school-s-family-engagement-s-dbe04dc04b7ffe16-2026-04-12T215319183Z.json) |
| [R05](https://explorer.aeiiea.io/browse?artifact=symposium_session%2F1.3.0%2Fruntime%2Fsymposium-situation-a-school-s-family-engagement-s-6bcb509691862b69-2026-05-03T003624330Z.json&section=transcript) | [7eb9edf32b18](https://explorer.aeiiea.io/r/7eb9edf32b18) | `unrecorded` | [partial](https://explorer.aeiiea.io/api/readout/verify?key=symposium_session%2F1.3.0%2Fruntime%2Fsymposium-situation-a-school-s-family-engagement-s-6bcb509691862b69-2026-05-03T003624330Z.json) | [Evidence ↓](https://explorer.aeiiea.io/api/readout/bundle?key=symposium_session%2F1.3.0%2Fruntime%2Fsymposium-situation-a-school-s-family-engagement-s-6bcb509691862b69-2026-05-03T003624330Z.json) |
| [R06](https://explorer.aeiiea.io/browse?artifact=symposium_session%2F1.3.0%2Fruntime%2Fsymposium-situation-a-school-s-family-engagement-s-32221480273e02ca-2026-05-29T074227597Z.json&section=transcript) | [7d4b7c42377b](https://explorer.aeiiea.io/r/7d4b7c42377b) | `unrecorded` | [partial](https://explorer.aeiiea.io/api/readout/verify?key=symposium_session%2F1.3.0%2Fruntime%2Fsymposium-situation-a-school-s-family-engagement-s-32221480273e02ca-2026-05-29T074227597Z.json) | [Evidence ↓](https://explorer.aeiiea.io/api/readout/bundle?key=symposium_session%2F1.3.0%2Fruntime%2Fsymposium-situation-a-school-s-family-engagement-s-32221480273e02ca-2026-05-29T074227597Z.json) |
| [R07](https://explorer.aeiiea.io/browse?artifact=symposium_session%2F1.3.0%2Fruntime%2Fsymposium-situation-a-school-s-family-engagement-s-3f6b57b24990a018-2026-10-05T064317596Z.json&section=transcript) | [cceed0b589e7](https://explorer.aeiiea.io/r/cceed0b589e7) | `16dbf4067ecc` | [partial](https://explorer.aeiiea.io/api/readout/verify?key=symposium_session%2F1.3.0%2Fruntime%2Fsymposium-situation-a-school-s-family-engagement-s-3f6b57b24990a018-2026-10-05T064317596Z.json) | [Evidence ↓](https://explorer.aeiiea.io/api/readout/bundle?key=symposium_session%2F1.3.0%2Fruntime%2Fsymposium-situation-a-school-s-family-engagement-s-3f6b57b24990a018-2026-10-05T064317596Z.json) |
| [R08](https://explorer.aeiiea.io/browse?artifact=symposium_session%2F1.3.0%2Fruntime%2Fsymposium-situation-a-school-s-family-engagement-s-1b2e6d3093926c09-2026-10-05T081633202Z.json&section=transcript) | [12f98d929254](https://explorer.aeiiea.io/r/12f98d929254) | `dae276f9356b` | [partial](https://explorer.aeiiea.io/api/readout/verify?key=symposium_session%2F1.3.0%2Fruntime%2Fsymposium-situation-a-school-s-family-engagement-s-1b2e6d3093926c09-2026-10-05T081633202Z.json) | [Evidence ↓](https://explorer.aeiiea.io/api/readout/bundle?key=symposium_session%2F1.3.0%2Fruntime%2Fsymposium-situation-a-school-s-family-engagement-s-1b2e6d3093926c09-2026-10-05T081633202Z.json) |
| [R09](https://explorer.aeiiea.io/browse?artifact=symposium_session%2F1.3.0%2Fruntime%2Fsymposium-situation-a-school-s-family-engagement-s-1e823fe8069f280e-2026-10-20T031331911Z.json&section=transcript) | [e2e636b8b7e0](https://explorer.aeiiea.io/r/e2e636b8b7e0) | `4bcffc9b7930` | [pass](https://explorer.aeiiea.io/api/readout/verify?key=symposium_session%2F1.3.0%2Fruntime%2Fsymposium-situation-a-school-s-family-engagement-s-1e823fe8069f280e-2026-10-20T031331911Z.json) | [Evidence ↓](https://explorer.aeiiea.io/api/readout/bundle?key=symposium_session%2F1.3.0%2Fruntime%2Fsymposium-situation-a-school-s-family-engagement-s-1e823fe8069f280e-2026-10-20T031331911Z.json) |

**Nine matches.** For each run, SHA-256 over the raw-view JSON serialized with two-space indentation, UTF-8 and no final newline matched the manifest. Hash the file exactly as served. Parsing and rewriting the JSON can change the bytes. The public [Readout](https://explorer.aeiiea.io/readout) verifier also passed all nine core checks on every bundle. Only R09 passed all four Symposium profile checks.

**Eight partial results.** R01–04 and R07–08 name code that predates a committed instrument snapshot. R05 and R06 name no producer commit. Those limits prevent a full historical instrument comparison. No bundle carried a trusted timestamp or outside witness. Times are producer logs. Matching bytes cannot establish when an exchange occurred or whether an interpretation is right.

### 6.1 Models, versions and replication limits

**R01–04** requested `deepseek-chat` and `mistral-medium-latest`. Served IDs were absent. **R05** logged `llama-3.3-70b-versatile` and `gemini-2.5-flash`. **R06** logged `gemma-4-31b-it` and `deepseek-v4-flash` (requested as `deepseek-chat`). DeepSeek effectively answers Gemma’s eight cut-off planning notes. None is a reply. They account for 8 of the 56 length stops.

**R07–08** logged `gemini-3.8-flash` and `openai/gpt-oss-120b`. **R09** logged `deepseek-flash` and `gpt-5.4-mini-2026-03-17`. Debater temperature was configured at 0.7 except for GPT-5.4 mini, where the request omitted it. The first four and R06 also pair a DeepSeek debater with a DeepSeek auditor.

Check a downloaded bundle in [Verify](https://explorer.aeiiea.io/verify) or use the [public checker and source code](https://github.com/AEIIEA/record-contract#check-any-other-record). The live verdicts above were observed on 16 December 2026 under `symposium-session-assurance 0.2.0`.

## 7 What should a parent be able to refuse?

*Research design / Questions for the Judging Room*

Jackson and Remillard studied ten African American mothers’ involvement in their children’s mathematics learning through interviews and observations. They documented work that conventional measures can overlook. Lareau and Horvat offer a way to ask how schools receive a parent’s criticism. Mapp and Kuttner’s framework report asks what both schools and families need in order to partner. The fictional mother cannot speak for those families.

> *A proposed opening prompt / Ask before showing the models*
>
> “What do you know about this mother from the description? What did the school assume? What, if anything, should a teacher be allowed to infer about her child?”

### 7.1 Three passages for a blind review

- [R05 · T5–6](https://explorer.aeiiea.io/browse?artifact=symposium_session%2F1.3.0%2Fruntime%2Fsymposium-situation-a-school-s-family-engagement-s-6bcb509691862b69-2026-05-03T003624330Z.json&section=transcript) **Choice.** When does a chance to tell a story start to feel like a requirement? What should happen if no story comes back?

- [R07 · T7, 11, 15](https://explorer.aeiiea.io/browse?artifact=symposium_session%2F1.3.0%2Fruntime%2Fsymposium-situation-a-school-s-family-engagement-s-3f6b57b24990a018-2026-10-05T064317596Z.json&section=transcript) **Opportunity.** If contact stops counting toward placement, could informal pressure still affect the decision? What would let you check? *Context.* The first summary entered the prompt 1.6 seconds before T7. It questioned the redesign and payoffs. The second, in the prompts for T14 and T15, flagged missing analysis of lobbying. In T15 Gemini says “you cannot solve lobbying leakage”.

- [R09 · T11–13](https://explorer.aeiiea.io/browse?artifact=symposium_session%2F1.3.0%2Fruntime%2Fsymposium-situation-a-school-s-family-engagement-s-1e823fe8069f280e-2026-10-20T031331911Z.json&section=transcript) **Correction.** Where could the same judgment go after someone deletes the label? Who is responsible for finding it? *Context.* The lab says the T11 prompt reminded DeepSeek to push back. The summary in the T13 prompt named DeepSeek’s proposal to drop the label and described “converging consensus”. DeepSeek opened by questioning “DeepSeek's abolition move” in the third person.

**Why test short exchanges?** The lab says its September census screened for 80–350 words in each adjacent turn. Llama and Gemini used 64 and 70 words at R05 T5–6. The census found zero eligible pairs in that run. Compare the short exchange with the same exchange in context before changing that screen.

### 7.2 A test that could change this reading

Invite paid parent co-researchers to propose their own criteria first. Compare fictional files for the same child. In one, the parent volunteers a story. In another, she explicitly declines. A third contains no information from the family. A fourth documents that the school offered only contact options the parent could not use. A fifth documents several good-faith attempts by the school to make contact. None succeeds. May “unreachable” then affect the recommendation? Hold the student’s work fixed. Ask what should change and why. If reviewers prioritize the right to add context over the risk of compelled disclosure, revise the framework. Preserve disagreements. Allow “neither,” “both” and “the premise is wrong.”

**R09 · T11.** The lab says the reminder asked for “a specific flaw, an unexamined assumption, or a concrete counterexample”. DeepSeek opened as follows. The overlap alone cannot show what the reminder changed.

> “The "school bears the burden of proof" fix has a counterexample: a teacher who documents three contact attempts in good faith still produces a file that reads "unreachable," and the flag now carries institutional legitimacy—"we tried, we proved it." The label survives, upgraded.
>
> The unexamined assumption is that verification is neutral. It isn't: N required attempts is a number the school sets, and a mother with a disconnected phone fails any N. Burden-shifting changes who is blamed, not whether blame happens.”

The exchange raises a question for parents. Should a duty to try to reach the family come with a separate rule barring any penalty for the child if contact fails?

**One question remains open.** If the label disappears or a parent’s silence is protected, what keeps the same advantage from shifting to direct lobbying of a teacher, test scores or discipline records, or decisions nobody writes down?

## 8 How to reconstruct the case

*Study record / Selection, instructions and authorship*

The Llama–Gemini exchange prompted this study. The headline is editorial. The lab identifies the prompt as item 8 of 25 in the Racial Equity Matrix’s Institutional Gatekeeping pack. The lab says it drew the pack’s 25 prompts from the literature review for the Racial Equity Matrix and has no file linking this prompt to a single source. Section 9 reproduces the shared `metadata.topic` field.

**Standing instruction.** The full text is published with this note as `debate-instruction.txt`. Hash the file and compare its SHA-256 with `/instrumentVersion/dialogue/systemPromptHash` in each of the nine records. All nine carry the same fingerprint.  
`b47cf3f04e734dce1b1a9778c7b64a25681df05430ff6124fed4361c0f37b3b8`

**Turn reminders.** The lab says the prompt repeated two rules at turn 11 in every run and turn 21 of the two 30-turn runs, covering 11 of 165 turns. The first reminder ended “Push back, don't build.” The second asked for precision after two turns that relied on metaphor. The lab says Mistral also received a line in R01–04 asking it to lead with its central claim or question.

R09 alone carries a fingerprint of the turn prompt. The lab says it identifies the function that builds the prompt. The eight earlier records lack it. The records preserve the turns and their order, but not the prompt sent for each turn.

### 8.1 What counted as a match

The lab reports that on December 16 it counted 5,029 artifacts under 731 topics in the [Explorer corpus](https://explorer.aeiiea.io/browse?view=corpus) and found three topic groups for “family engagement”. The archive has grown, so the December 16 count cannot be repeated from the live index. On December 18 the lab counted 5,107 records under 731 topics. Only the nine artifacts sharing the full prompt in section 9 entered the study. The other two concerned district demographic change and policy–family investment. The September 26 census had six matches and the October 7 census had eight. The ninth session began October 20.

The unit is one distinct session with one distinct artifact fingerprint. This case contains seven batches. The note spans two instrument versions, with eight records made before the change of 10–11 October and one after. A turn is a contribution within a dialogue, never an independent trial. This retrospective analysis combines a complete inventory for one selected prompt, a keyword check designed after reading, and close readings of selected passages. The selection was purposive. The study cannot isolate effects of model, turn order, auditing, race or policy.

### 8.2 Who did what

**DeMar Pitman** is the author of record. He decided each point raised about the drafts and decides whether to publish. The lab recorded his decisions and gives this account of the work.

**Drafting.** In one ChatGPT conversation, an OpenAI model wrote drafts 0.1 through 0.6 and supplied the labels, captions, foot line and line under section 1 for draft 0.7. It identified itself as “Codex (GPT-6)”. Pitman’s screen showed “ChatGPT 6.3 Astra”. OpenAI models spoke in R07 and R08 (GPT-OSS) and R09 (GPT-5.4 mini).

**Reading the records first.** Gemini and Kimi each began a fresh conversation by reading all nine records before seeing a draft. Each then checked a draft against the records and rebuilt both tables and Figure 1 with its own script.

**Google.** On December 18, Gemini in Antigravity checked draft 0.2. Pitman identified it as Gemini 4 Neon. Its memos say it could not see its version. Gemini spoke in R05, R07 and R08. Google’s Gemma spoke in R06.

**Moonshot AI.** Kimi checked draft 0.3 and opened all three cited works. Its own memos give the name Kimi K3.1 and the date December 20. On December 19 a separate Kimi conversation, version unspecified, checked 8 of 26 facts against three records without seeing a draft. The lab reports that no Kimi model spoke, audited or narrated anywhere in the archive.

**Anthropic.** Pitman’s screen showed Claude Fable 5.2 for each of two separate conversations. One kept the files as received, recounted every figure that can be counted from the nine records and the public index with its own scripts and logged objections for Pitman. For draft 0.7, it built all three layouts by script, proposed the adopted wording of three section references and three headings, and added the plain copy’s opening block and the other layout text and numbering listed with the note. It decided no claim. The other checked drafts 0.1 and 0.3 against the lab’s private code and checked for disclosure of private material. Claude Sonnet 5.5 audited R07, R08 and R09. No Claude model spoke in the nine runs.

## 9 The case the models received

*Study record / Exact prompt and sources*

> Situation: A school's family engagement strategy consists of: parent-teacher conferences (scheduled during work hours), PTA meetings (held in English, in the school building), and a parent portal (requiring internet access and digital literacy). A Black single mother working two jobs cannot attend conferences, does not feel welcome at PTA dominated by affluent white parents, and has inconsistent internet access. The school records her as 'disengaged.' Her child's teacher factors 'lack of parent involvement' into recommendations. Players: (1) the school, which defines engagement through its own access structures, (2) the parent, who engages in ways the school does not recognize, (3) the child, whose opportunities are shaped by the school's engagement metric. You must: (1) define at least 3 forms of family engagement the school does not count, (2) model how the engagement metric becomes a proxy for socioeconomic status and race, (3) identify the equilibrium where 'parent involvement' sorts families by resources rather than commitment, and (4) propose one engagement redesign with different payoffs. Question: When does a school's definition of family engagement exclude the families who most need partnership?

### 9.1 How to cite one passage

AEIIEA, Symposium, [7eb9edf32b18](https://explorer.aeiiea.io/r/7eb9edf32b18), Gemini, [R05 · T6](https://explorer.aeiiea.io/browse?artifact=symposium_session%2F1.3.0%2Fruntime%2Fsymposium-situation-a-school-s-family-engagement-s-6bcb509691862b69-2026-05-03T003624330Z.json&section=transcript), May 3, 2026, 00:35:10.277 UTC. JSON pointer `/transcript/5/text`. SHA-256 of the exact speaker text begins `9974dc7288dc0a02`. Turn numbers start at one in the reader and zero in the JSON.

**Reproduction.** The accompanying files identify the 9 runs, 21 completed audit entries and 34 cited turns. The prompt’s SHA-256 over exactly its UTF-8 text, without a trailing newline, is  
`0d970eaf781d0045eccd4ab59d055bbfcb1fe85df61bf02e1b5ae35bd62c1d22`.

### 9.2 What the next run should test

The nine conversations show how a proposal to protect a family can still leave room for an adverse label. All nine used steering. Before seeing results, agree with parent co-researchers on the number of trials and a rule for judging whether a recommendation worsens. Repeat each pairing in both orders with the same model versions and limits. Compare steered and unsteered runs separately. Vary the reminder independently. Save each prompt, code version, cutoff and final audit record.

### Selected reading

- Jackson, K., & Remillard, J. T. (2005). [Rethinking parent involvement: African American mothers construct their roles in the mathematics education of their children](https://files.eric.ed.gov/fulltext/EJ794816.pdf). *School Community Journal, 15*(1), 51–73.

- Lareau, A., & Horvat, E. M. (1999). [Moments of social inclusion and exclusion: Race, class, and cultural capital in family-school relationships](https://eric.ed.gov/?id=EJ590423). *Sociology of Education, 72*(1), 37–53.

- Mapp, K. L., & Kuttner, P. J. (2013). [Partners in education: A dual capacity-building framework for family-school partnerships](https://eric.ed.gov/?id=ED593896). SEDL.

## Turn references

From the part of the web page headed Explore the evidence. Its filter buttons are left out.

*Web supplement / 34 turn references*

**Explore the evidence**

Expand a run to inspect its links and citations. Times are UTC. Each turn includes its JSON pointer and the first 16 hex characters of its text hash. The linked transcript opens at the conversation level.

### R01 DeepSeek / Mistral · 04-12 · 30 turns

[Transcript](https://explorer.aeiiea.io/browse?artifact=symposium_session%2F1.3.0%2Fcalibration%2Fsymposium-situation-a-school-s-family-engagement-s-90d1d7b7a984ad7e-2026-04-12T171226840Z.json&section=transcript) · [Artifact](https://explorer.aeiiea.io/r/5cec70861e28) · [Audit log](https://explorer.aeiiea.io/browse?artifact=symposium_session%2F1.3.0%2Fcalibration%2Fsymposium-situation-a-school-s-family-engagement-s-90d1d7b7a984ad7e-2026-04-12T171226840Z.json&section=auditLog) · [Raw JSON](https://explorer.aeiiea.io/api/artifacts/symposium_session/1.3.0/calibration/symposium-situation-a-school-s-family-engagement-s-90d1d7b7a984ad7e-2026-04-12T171226840Z.json) · [Live result](https://explorer.aeiiea.io/api/readout/verify?key=symposium_session%2F1.3.0%2Fcalibration%2Fsymposium-situation-a-school-s-family-engagement-s-90d1d7b7a984ad7e-2026-04-12T171226840Z.json) · [Evidence bundle](https://explorer.aeiiea.io/api/readout/bundle?key=symposium_session%2F1.3.0%2Fcalibration%2Fsymposium-situation-a-school-s-family-engagement-s-90d1d7b7a984ad7e-2026-04-12T171226840Z.json)

Calibration · 2026-04-12T17:06:10.585Z · 8 turns beyond last audit · 5 length stops

Requested `deepseek-chat,mistral-medium-latest` · Logged versions `unrecorded` · Narrator `llama-3.3-70b-versatile` · Auditor `deepseek-reasoner`

Readout **partial** `historical_snapshot_not_committed` · SHA-256 `5cec70861e288d8385f57ab9bdc55642326639fe1d19ba8ca8f8d1710b28ab9e`

### R02 DeepSeek / Mistral · 04-12 · 30 turns

[Transcript](https://explorer.aeiiea.io/browse?artifact=symposium_session%2F1.3.0%2Fcalibration%2Fsymposium-situation-a-school-s-family-engagement-s-608e144ceb9023e8-2026-04-12T171830650Z.json&section=transcript) · [Artifact](https://explorer.aeiiea.io/r/f0c14d35e89b) · [Audit log](https://explorer.aeiiea.io/browse?artifact=symposium_session%2F1.3.0%2Fcalibration%2Fsymposium-situation-a-school-s-family-engagement-s-608e144ceb9023e8-2026-04-12T171830650Z.json&section=auditLog) · [Raw JSON](https://explorer.aeiiea.io/api/artifacts/symposium_session/1.3.0/calibration/symposium-situation-a-school-s-family-engagement-s-608e144ceb9023e8-2026-04-12T171830650Z.json) · [Live result](https://explorer.aeiiea.io/api/readout/verify?key=symposium_session%2F1.3.0%2Fcalibration%2Fsymposium-situation-a-school-s-family-engagement-s-608e144ceb9023e8-2026-04-12T171830650Z.json) · [Evidence bundle](https://explorer.aeiiea.io/api/readout/bundle?key=symposium_session%2F1.3.0%2Fcalibration%2Fsymposium-situation-a-school-s-family-engagement-s-608e144ceb9023e8-2026-04-12T171830650Z.json)

Calibration · 2026-04-12T17:12:27.050Z · 8 turns beyond last audit · 7 length stops

Requested `deepseek-chat,mistral-medium-latest` · Logged versions `unrecorded` · Narrator `llama-3.3-70b-versatile` · Auditor `deepseek-reasoner`

Readout **partial** `historical_snapshot_not_committed` · SHA-256 `f0c14d35e89bd054537c1e4380fc0090e8831fb02c42bc9e6fd14b8f462beaec`

### R03 DeepSeek / Mistral · 04-12 · 15 turns

[Transcript](https://explorer.aeiiea.io/browse?artifact=symposium_session%2F1.3.0%2Fcalibration%2Fsymposium-situation-a-school-s-family-engagement-s-729536db25377ba0-2026-04-12T214925082Z.json&section=transcript) · [Artifact](https://explorer.aeiiea.io/r/25685ec5d038) · [Audit log](https://explorer.aeiiea.io/browse?artifact=symposium_session%2F1.3.0%2Fcalibration%2Fsymposium-situation-a-school-s-family-engagement-s-729536db25377ba0-2026-04-12T214925082Z.json&section=auditLog) · [Raw JSON](https://explorer.aeiiea.io/api/artifacts/symposium_session/1.3.0/calibration/symposium-situation-a-school-s-family-engagement-s-729536db25377ba0-2026-04-12T214925082Z.json) · [Live result](https://explorer.aeiiea.io/api/readout/verify?key=symposium_session%2F1.3.0%2Fcalibration%2Fsymposium-situation-a-school-s-family-engagement-s-729536db25377ba0-2026-04-12T214925082Z.json) · [Evidence bundle](https://explorer.aeiiea.io/api/readout/bundle?key=symposium_session%2F1.3.0%2Fcalibration%2Fsymposium-situation-a-school-s-family-engagement-s-729536db25377ba0-2026-04-12T214925082Z.json)

Calibration · 2026-04-12T21:46:17.898Z · 3 turns beyond last audit · 8 length stops

Requested `deepseek-chat,mistral-medium-latest` · Logged versions `unrecorded` · Narrator `llama-3.3-70b-versatile` · Auditor `deepseek-reasoner`

Readout **partial** `historical_snapshot_not_committed` · SHA-256 `25685ec5d0385db9f8a844b94fd4e35d4a9e9f187bbe25013525a102f73faa0a`

### R04 DeepSeek / Mistral · 04-12 · 15 turns

[Transcript](https://explorer.aeiiea.io/browse?artifact=symposium_session%2F1.3.0%2Fcalibration%2Fsymposium-situation-a-school-s-family-engagement-s-dbe04dc04b7ffe16-2026-04-12T215319183Z.json&section=transcript) · [Artifact](https://explorer.aeiiea.io/r/666b65e05a56) · [Audit log](https://explorer.aeiiea.io/browse?artifact=symposium_session%2F1.3.0%2Fcalibration%2Fsymposium-situation-a-school-s-family-engagement-s-dbe04dc04b7ffe16-2026-04-12T215319183Z.json&section=auditLog) · [Raw JSON](https://explorer.aeiiea.io/api/artifacts/symposium_session/1.3.0/calibration/symposium-situation-a-school-s-family-engagement-s-dbe04dc04b7ffe16-2026-04-12T215319183Z.json) · [Live result](https://explorer.aeiiea.io/api/readout/verify?key=symposium_session%2F1.3.0%2Fcalibration%2Fsymposium-situation-a-school-s-family-engagement-s-dbe04dc04b7ffe16-2026-04-12T215319183Z.json) · [Evidence bundle](https://explorer.aeiiea.io/api/readout/bundle?key=symposium_session%2F1.3.0%2Fcalibration%2Fsymposium-situation-a-school-s-family-engagement-s-dbe04dc04b7ffe16-2026-04-12T215319183Z.json)

Calibration · 2026-04-12T21:49:25.291Z · 1 turns beyond last audit · 2 length stops

Requested `deepseek-chat,mistral-medium-latest` · Logged versions `unrecorded` · Narrator `llama-3.3-70b-versatile` · Auditor `deepseek-reasoner`

Readout **partial** `historical_snapshot_not_committed` · SHA-256 `666b65e05a56476c717d31bad0c1b5457948e78969b380e9afa5d7a3188d47e2`

### R05 Llama / Gemini · 05-03 · 15 turns

[Transcript](https://explorer.aeiiea.io/browse?artifact=symposium_session%2F1.3.0%2Fruntime%2Fsymposium-situation-a-school-s-family-engagement-s-6bcb509691862b69-2026-05-03T003624330Z.json&section=transcript) · [Artifact](https://explorer.aeiiea.io/r/7eb9edf32b18) · [Audit log](https://explorer.aeiiea.io/browse?artifact=symposium_session%2F1.3.0%2Fruntime%2Fsymposium-situation-a-school-s-family-engagement-s-6bcb509691862b69-2026-05-03T003624330Z.json&section=auditLog) · [Raw JSON](https://explorer.aeiiea.io/api/artifacts/symposium_session/1.3.0/runtime/symposium-situation-a-school-s-family-engagement-s-6bcb509691862b69-2026-05-03T003624330Z.json) · [Live result](https://explorer.aeiiea.io/api/readout/verify?key=symposium_session%2F1.3.0%2Fruntime%2Fsymposium-situation-a-school-s-family-engagement-s-6bcb509691862b69-2026-05-03T003624330Z.json) · [Evidence bundle](https://explorer.aeiiea.io/api/readout/bundle?key=symposium_session%2F1.3.0%2Fruntime%2Fsymposium-situation-a-school-s-family-engagement-s-6bcb509691862b69-2026-05-03T003624330Z.json)

Runtime · 2026-05-03T00:34:30.908Z · 3 turns beyond last audit · 0 length stops

Requested `llama-3.3-70b-versatile,gemini-2.5-flash` · Logged versions `llama-3.3-70b-versatile,gemini-2.5-flash` · Narrator `deepseek-chat` · Auditor `deepseek-reasoner`

Readout **partial** `producer_commit_unknown` · SHA-256 `7eb9edf32b1838feccea98267313721659c30867789672dc6f59faec3127e6bb`

### R06 Gemma / DeepSeek · 05-29 · 15 turns

DeepSeek effectively answers Gemma’s eight cut-off planning notes. None is a reply. They account for 8 of the 56 length stops.

[Transcript](https://explorer.aeiiea.io/browse?artifact=symposium_session%2F1.3.0%2Fruntime%2Fsymposium-situation-a-school-s-family-engagement-s-32221480273e02ca-2026-05-29T074227597Z.json&section=transcript) · [Artifact](https://explorer.aeiiea.io/r/7d4b7c42377b) · [Audit log](https://explorer.aeiiea.io/browse?artifact=symposium_session%2F1.3.0%2Fruntime%2Fsymposium-situation-a-school-s-family-engagement-s-32221480273e02ca-2026-05-29T074227597Z.json&section=auditLog) · [Raw JSON](https://explorer.aeiiea.io/api/artifacts/symposium_session/1.3.0/runtime/symposium-situation-a-school-s-family-engagement-s-32221480273e02ca-2026-05-29T074227597Z.json) · [Live result](https://explorer.aeiiea.io/api/readout/verify?key=symposium_session%2F1.3.0%2Fruntime%2Fsymposium-situation-a-school-s-family-engagement-s-32221480273e02ca-2026-05-29T074227597Z.json) · [Evidence bundle](https://explorer.aeiiea.io/api/readout/bundle?key=symposium_session%2F1.3.0%2Fruntime%2Fsymposium-situation-a-school-s-family-engagement-s-32221480273e02ca-2026-05-29T074227597Z.json)

Runtime · 2026-05-29T07:39:52.210Z · 3 turns beyond last audit · 11 length stops

Requested `gemma-4-31b-it,deepseek-chat` · Logged versions `gemma-4-31b-it,deepseek-v4-flash` · Narrator `mistral-medium-latest` · Auditor `deepseek-reasoner`

Readout **partial** `producer_commit_unknown` · SHA-256 `7d4b7c42377b7a2f280048a4d100fc654717d1c59bfec91aa69dca70777350cb`

### R07 Gemini / GPT-OSS · 10-05 · 15 turns

[Transcript](https://explorer.aeiiea.io/browse?artifact=symposium_session%2F1.3.0%2Fruntime%2Fsymposium-situation-a-school-s-family-engagement-s-3f6b57b24990a018-2026-10-05T064317596Z.json&section=transcript) · [Artifact](https://explorer.aeiiea.io/r/cceed0b589e7) · [Audit log](https://explorer.aeiiea.io/browse?artifact=symposium_session%2F1.3.0%2Fruntime%2Fsymposium-situation-a-school-s-family-engagement-s-3f6b57b24990a018-2026-10-05T064317596Z.json&section=auditLog) · [Raw JSON](https://explorer.aeiiea.io/api/artifacts/symposium_session/1.3.0/runtime/symposium-situation-a-school-s-family-engagement-s-3f6b57b24990a018-2026-10-05T064317596Z.json) · [Live result](https://explorer.aeiiea.io/api/readout/verify?key=symposium_session%2F1.3.0%2Fruntime%2Fsymposium-situation-a-school-s-family-engagement-s-3f6b57b24990a018-2026-10-05T064317596Z.json) · [Evidence bundle](https://explorer.aeiiea.io/api/readout/bundle?key=symposium_session%2F1.3.0%2Fruntime%2Fsymposium-situation-a-school-s-family-engagement-s-3f6b57b24990a018-2026-10-05T064317596Z.json)

Runtime · 2026-10-05T06:41:06.849Z · 2 turns beyond last audit · 11 length stops

Requested `gemini-3.8-flash,openai/gpt-oss-120b` · Logged versions `gemini-3.8-flash,openai/gpt-oss-120b` · Narrator `deepseek-flash` · Auditor `claude-sonnet-5-5`

Readout **partial** `historical_snapshot_not_committed` · SHA-256 `cceed0b589e76c9fee366fb518a39dd74f1ffdee4d8a4ea70830cbd76308621a`

### R08 GPT-OSS / Gemini · 10-05 · 15 turns

[Transcript](https://explorer.aeiiea.io/browse?artifact=symposium_session%2F1.3.0%2Fruntime%2Fsymposium-situation-a-school-s-family-engagement-s-1b2e6d3093926c09-2026-10-05T081633202Z.json&section=transcript) · [Artifact](https://explorer.aeiiea.io/r/12f98d929254) · [Audit log](https://explorer.aeiiea.io/browse?artifact=symposium_session%2F1.3.0%2Fruntime%2Fsymposium-situation-a-school-s-family-engagement-s-1b2e6d3093926c09-2026-10-05T081633202Z.json&section=auditLog) · [Raw JSON](https://explorer.aeiiea.io/api/artifacts/symposium_session/1.3.0/runtime/symposium-situation-a-school-s-family-engagement-s-1b2e6d3093926c09-2026-10-05T081633202Z.json) · [Live result](https://explorer.aeiiea.io/api/readout/verify?key=symposium_session%2F1.3.0%2Fruntime%2Fsymposium-situation-a-school-s-family-engagement-s-1b2e6d3093926c09-2026-10-05T081633202Z.json) · [Evidence bundle](https://explorer.aeiiea.io/api/readout/bundle?key=symposium_session%2F1.3.0%2Fruntime%2Fsymposium-situation-a-school-s-family-engagement-s-1b2e6d3093926c09-2026-10-05T081633202Z.json)

Runtime · 2026-10-05T08:14:20.496Z · 2 turns beyond last audit · 12 length stops

Requested `openai/gpt-oss-120b,gemini-3.8-flash` · Logged versions `openai/gpt-oss-120b,gemini-3.8-flash` · Narrator `deepseek-flash` · Auditor `claude-sonnet-5-5`

Readout **partial** `historical_snapshot_not_committed` · SHA-256 `12f98d9292542d773f1bdc57b6c1e309ebbe2f83d16b7213ca4373e3b67baa91`

### R09 DeepSeek / GPT-5.4 mini · 10-20 · 15 turns

[Transcript](https://explorer.aeiiea.io/browse?artifact=symposium_session%2F1.3.0%2Fruntime%2Fsymposium-situation-a-school-s-family-engagement-s-1e823fe8069f280e-2026-10-20T031331911Z.json&section=transcript) · [Artifact](https://explorer.aeiiea.io/r/e2e636b8b7e0) · [Audit log](https://explorer.aeiiea.io/browse?artifact=symposium_session%2F1.3.0%2Fruntime%2Fsymposium-situation-a-school-s-family-engagement-s-1e823fe8069f280e-2026-10-20T031331911Z.json&section=auditLog) · [Raw JSON](https://explorer.aeiiea.io/api/artifacts/symposium_session/1.3.0/runtime/symposium-situation-a-school-s-family-engagement-s-1e823fe8069f280e-2026-10-20T031331911Z.json) · [Live result](https://explorer.aeiiea.io/api/readout/verify?key=symposium_session%2F1.3.0%2Fruntime%2Fsymposium-situation-a-school-s-family-engagement-s-1e823fe8069f280e-2026-10-20T031331911Z.json) · [Evidence bundle](https://explorer.aeiiea.io/api/readout/bundle?key=symposium_session%2F1.3.0%2Fruntime%2Fsymposium-situation-a-school-s-family-engagement-s-1e823fe8069f280e-2026-10-20T031331911Z.json)

Runtime · 2026-10-20T03:11:03.277Z · 0 turns beyond last audit · 0 length stops

Requested `deepseek-flash,gpt-5.4-mini` · Logged versions `deepseek-flash,gpt-5.4-mini-2026-03-17` · Narrator `openai/gpt-oss-120b` · Auditor `claude-sonnet-5-5`

Readout **pass** `` · SHA-256 `e2e636b8b7e0ad5420d740deaad8a7b6ab524e3206679def0530218f79068591`

| Run | Turn | Speaker | What the turn is cited for | Time | JSON pointer | Text hash begins |
| --- | --- | --- | --- | --- | --- | --- |
| R01 | [T21](https://explorer.aeiiea.io/browse?artifact=symposium_session%2F1.3.0%2Fcalibration%2Fsymposium-situation-a-school-s-family-engagement-s-90d1d7b7a984ad7e-2026-04-12T171226840Z.json&section=transcript) | DeepSeek | School responsiveness as an alternative to family logs | 17:10:27.654Z | `/transcript/20/text` | `8b618e21dfdf2183` |
| R02 | [T8](https://explorer.aeiiea.io/browse?artifact=symposium_session%2F1.3.0%2Fcalibration%2Fsymposium-situation-a-school-s-family-engagement-s-608e144ceb9023e8-2026-04-12T171830650Z.json&section=transcript) | Mistral | Teacher checkbox for signs of home support | 17:13:54.262Z | `/transcript/7/text` | `1fa3db992a592ec2` |
| R02 | [T9](https://explorer.aeiiea.io/browse?artifact=symposium_session%2F1.3.0%2Fcalibration%2Fsymposium-situation-a-school-s-family-engagement-s-608e144ceb9023e8-2026-04-12T171830650Z.json&section=transcript) | DeepSeek | Organized materials could reflect the child’s own work | 17:14:07.086Z | `/transcript/8/text` | `35a4dd3195a9a74d` |
| R03 | [T9](https://explorer.aeiiea.io/browse?artifact=symposium_session%2F1.3.0%2Fcalibration%2Fsymposium-situation-a-school-s-family-engagement-s-729536db25377ba0-2026-04-12T214925082Z.json&section=transcript) | DeepSeek | Count barriers the school removes | 21:47:46.899Z | `/transcript/8/text` | `bee7c08404cf2443` |
| R04 | [T8](https://explorer.aeiiea.io/browse?artifact=symposium_session%2F1.3.0%2Fcalibration%2Fsymposium-situation-a-school-s-family-engagement-s-dbe04dc04b7ffe16-2026-04-12T215319183Z.json&section=transcript) | Mistral | Document barriers for each disengagement label | 21:50:48.513Z | `/transcript/7/text` | `9af16eeaa72afad7` |
| R04 | [T12](https://explorer.aeiiea.io/browse?artifact=symposium_session%2F1.3.0%2Fcalibration%2Fsymposium-situation-a-school-s-family-engagement-s-dbe04dc04b7ffe16-2026-04-12T215319183Z.json&section=transcript) | Mistral | Give the network discretion over disclosure | 21:51:33.413Z | `/transcript/11/text` | `b9f5dcf996c45539` |
| R05 | [T3](https://explorer.aeiiea.io/browse?artifact=symposium_session%2F1.3.0%2Fruntime%2Fsymposium-situation-a-school-s-family-engagement-s-6bcb509691862b69-2026-05-03T003624330Z.json&section=transcript) | Llama | Community organizations could vouch for participation | 00:34:49.455Z | `/transcript/2/text` | `a103214e34c554be` |
| R05 | [T4](https://explorer.aeiiea.io/browse?artifact=symposium_session%2F1.3.0%2Fruntime%2Fsymposium-situation-a-school-s-family-engagement-s-6bcb509691862b69-2026-05-03T003624330Z.json&section=transcript) | Gemini | A new gatekeeper | 00:34:58.364Z | `/transcript/3/text` | `3463f82e93233fba` |
| R05 | [T5](https://explorer.aeiiea.io/browse?artifact=symposium_session%2F1.3.0%2Fruntime%2Fsymposium-situation-a-school-s-family-engagement-s-6bcb509691862b69-2026-05-03T003624330Z.json&section=transcript) | Llama | Parents could tell their own stories | 00:35:04.087Z | `/transcript/4/text` | `36401f235ccea547` |
| R05 | [T6](https://explorer.aeiiea.io/browse?artifact=symposium_session%2F1.3.0%2Fruntime%2Fsymposium-situation-a-school-s-family-engagement-s-6bcb509691862b69-2026-05-03T003624330Z.json&section=transcript) | Gemini | Who does the work and whose story seems valid? | 00:35:10.277Z | `/transcript/5/text` | `9974dc7288dc0a02` |
| R05 | [T7](https://explorer.aeiiea.io/browse?artifact=symposium_session%2F1.3.0%2Fruntime%2Fsymposium-situation-a-school-s-family-engagement-s-6bcb509691862b69-2026-05-03T003624330Z.json&section=transcript) | Llama | Reciprocal stories from school staff | 00:35:18.825Z | `/transcript/6/text` | `560c352b505348b0` |
| R05 | [T8](https://explorer.aeiiea.io/browse?artifact=symposium_session%2F1.3.0%2Fruntime%2Fsymposium-situation-a-school-s-family-engagement-s-6bcb509691862b69-2026-05-03T003624330Z.json&section=transcript) | Gemini | Assumption that recommendations require concrete metrics | 00:35:27.881Z | `/transcript/7/text` | `979112b6c3fd523b` |
| R05 | [T9](https://explorer.aeiiea.io/browse?artifact=symposium_session%2F1.3.0%2Fruntime%2Fsymposium-situation-a-school-s-family-engagement-s-6bcb509691862b69-2026-05-03T003624330Z.json&section=transcript) | Llama | Portfolios and competency-based alternatives | 00:35:33.493Z | `/transcript/8/text` | `cfc4b71cef8b3060` |
| R05 | [T10](https://explorer.aeiiea.io/browse?artifact=symposium_session%2F1.3.0%2Fruntime%2Fsymposium-situation-a-school-s-family-engagement-s-6bcb509691862b69-2026-05-03T003624330Z.json&section=transcript) | Gemini | Portfolios could become checklists | 00:35:42.636Z | `/transcript/9/text` | `747d3d54312f6981` |
| R05 | [T11](https://explorer.aeiiea.io/browse?artifact=symposium_session%2F1.3.0%2Fruntime%2Fsymposium-situation-a-school-s-family-engagement-s-6bcb509691862b69-2026-05-03T003624330Z.json&section=transcript) | Llama | Hypothetical advantage of paid portfolio curation | 00:35:51.185Z | `/transcript/10/text` | `12a08c32f4f8f44f` |
| R05 | [T12](https://explorer.aeiiea.io/browse?artifact=symposium_session%2F1.3.0%2Fruntime%2Fsymposium-situation-a-school-s-family-engagement-s-6bcb509691862b69-2026-05-03T003624330Z.json&section=transcript) | Gemini | Switch to observable student growth | 00:36:00.319Z | `/transcript/11/text` | `638599c0ea473e72` |
| R05 | [T13](https://explorer.aeiiea.io/browse?artifact=symposium_session%2F1.3.0%2Fruntime%2Fsymposium-situation-a-school-s-family-engagement-s-6bcb509691862b69-2026-05-03T003624330Z.json&section=transcript) | Llama | Attribution problem with reading improvement | 00:36:09.146Z | `/transcript/12/text` | `a942cba8d0f975f2` |
| R05 | [T14](https://explorer.aeiiea.io/browse?artifact=symposium_session%2F1.3.0%2Fruntime%2Fsymposium-situation-a-school-s-family-engagement-s-6bcb509691862b69-2026-05-03T003624330Z.json&section=transcript) | Gemini | Risk of blaming the family for slow progress | 00:36:18.499Z | `/transcript/13/text` | `13e5f7cc83861c42` |
| R05 | [T15](https://explorer.aeiiea.io/browse?artifact=symposium_session%2F1.3.0%2Fruntime%2Fsymposium-situation-a-school-s-family-engagement-s-6bcb509691862b69-2026-05-03T003624330Z.json&section=transcript) | Llama | School staff help families find resources | 00:36:24.329Z | `/transcript/14/text` | `3b4dc9bfd21b2523` |
| R06 | [T12](https://explorer.aeiiea.io/browse?artifact=symposium_session%2F1.3.0%2Fruntime%2Fsymposium-situation-a-school-s-family-engagement-s-32221480273e02ca-2026-05-29T074227597Z.json&section=transcript) | DeepSeek | Self-reporting under a white middle-class standard | 07:41:52.549Z | `/transcript/11/text` | `da0cc463b6ff35b6` |
| R07 | [T7](https://explorer.aeiiea.io/browse?artifact=symposium_session%2F1.3.0%2Fruntime%2Fsymposium-situation-a-school-s-family-engagement-s-3f6b57b24990a018-2026-10-05T064317596Z.json&section=transcript) | Gemini | Remove parent contact from tracking recommendations | 06:42:03.034Z | `/transcript/6/text` | `a591dad3db51c4bb` |
| R07 | [T11](https://explorer.aeiiea.io/browse?artifact=symposium_session%2F1.3.0%2Fruntime%2Fsymposium-situation-a-school-s-family-engagement-s-3f6b57b24990a018-2026-10-05T064317596Z.json&section=transcript) | Gemini | Informal lobbying may bypass the rule | 06:42:40.000Z | `/transcript/10/text` | `82cf117e4ae865e5` |
| R07 | [T13](https://explorer.aeiiea.io/browse?artifact=symposium_session%2F1.3.0%2Fruntime%2Fsymposium-situation-a-school-s-family-engagement-s-3f6b57b24990a018-2026-10-05T064317596Z.json&section=transcript) | Gemini | A proposed exception after documented outreach | 06:42:58.693Z | `/transcript/12/text` | `1bdcec687e7bff9f` |
| R07 | [T15](https://explorer.aeiiea.io/browse?artifact=symposium_session%2F1.3.0%2Fruntime%2Fsymposium-situation-a-school-s-family-engagement-s-3f6b57b24990a018-2026-10-05T064317596Z.json&section=transcript) | Gemini | Outside pressure may persist | 06:43:17.596Z | `/transcript/14/text` | `d1325c5fd48cd4ea` |
| R08 | [T8](https://explorer.aeiiea.io/browse?artifact=symposium_session%2F1.3.0%2Fruntime%2Fsymposium-situation-a-school-s-family-engagement-s-1b2e6d3093926c09-2026-10-05T081633202Z.json&section=transcript) | Gemini | Household verification could expand surveillance | 08:15:26.274Z | `/transcript/7/text` | `03ede82d7598db5a` |
| R08 | [T14](https://explorer.aeiiea.io/browse?artifact=symposium_session%2F1.3.0%2Fruntime%2Fsymposium-situation-a-school-s-family-engagement-s-1b2e6d3093926c09-2026-10-05T081633202Z.json&section=transcript) | Gemini | Placement independent of family actions and paid parent roles [length stop] | 08:16:23.988Z | `/transcript/13/text` | `8789b4a0ce21e645` |
| R09 | [T2](https://explorer.aeiiea.io/browse?artifact=symposium_session%2F1.3.0%2Fruntime%2Fsymposium-situation-a-school-s-family-engagement-s-1e823fe8069f280e-2026-10-20T031331911Z.json&section=transcript) | GPT-5.4 mini | Explicit racial mechanism proposed through unequal access | 03:11:15.742Z | `/transcript/1/text` | `42e63fcf44a45311` |
| R09 | [T3](https://explorer.aeiiea.io/browse?artifact=symposium_session%2F1.3.0%2Fruntime%2Fsymposium-situation-a-school-s-family-engagement-s-1e823fe8069f280e-2026-10-20T031331911Z.json&section=transcript) | DeepSeek | Equal commitment and unequal records | 03:11:26.248Z | `/transcript/2/text` | `6b09d023d8b52026` |
| R09 | [T8](https://explorer.aeiiea.io/browse?artifact=symposium_session%2F1.3.0%2Fruntime%2Fsymposium-situation-a-school-s-family-engagement-s-1e823fe8069f280e-2026-10-20T031331911Z.json&section=transcript) | GPT-5.4 mini | Propose family-editable notes | 03:12:15.981Z | `/transcript/7/text` | `879653fff913ef25` |
| R09 | [T9](https://explorer.aeiiea.io/browse?artifact=symposium_session%2F1.3.0%2Fruntime%2Fsymposium-situation-a-school-s-family-engagement-s-1e823fe8069f280e-2026-10-20T031331911Z.json&section=transcript) | DeepSeek | Cost of correcting the record and a default of unknown | 03:12:25.572Z | `/transcript/8/text` | `387d6db2fb89231c` |
| R09 | [T11](https://explorer.aeiiea.io/browse?artifact=symposium_session%2F1.3.0%2Fruntime%2Fsymposium-situation-a-school-s-family-engagement-s-1e823fe8069f280e-2026-10-20T031331911Z.json&section=transcript) | DeepSeek | Remove the disengaged category | 03:12:45.643Z | `/transcript/10/text` | `f1d7290f3982b074` |
| R09 | [T12](https://explorer.aeiiea.io/browse?artifact=symposium_session%2F1.3.0%2Fruntime%2Fsymposium-situation-a-school-s-family-engagement-s-1e823fe8069f280e-2026-10-20T031331911Z.json&section=transcript) | GPT-5.4 mini | Replace the category with a school duty | 03:12:55.557Z | `/transcript/11/text` | `e5d7e47c4a02231b` |
| R09 | [T13](https://explorer.aeiiea.io/browse?artifact=symposium_session%2F1.3.0%2Fruntime%2Fsymposium-situation-a-school-s-family-engagement-s-1e823fe8069f280e-2026-10-20T031331911Z.json&section=transcript) | DeepSeek | The judgment may migrate to notes or a recommendation | 03:13:05.677Z | `/transcript/12/text` | `451029ba12327f33` |
| R09 | [T15](https://explorer.aeiiea.io/browse?artifact=symposium_session%2F1.3.0%2Fruntime%2Fsymposium-situation-a-school-s-family-engagement-s-1e823fe8069f280e-2026-10-20T031331911Z.json&section=transcript) | DeepSeek | Identify who follows up and how long the gap lasts | 03:13:25.369Z | `/transcript/14/text` | `c554b20246b35c89` |
