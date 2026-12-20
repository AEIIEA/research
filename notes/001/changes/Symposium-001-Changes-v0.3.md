# Symposium Research Note 001 · Changes from draft 0.2 to draft 0.3

*Whose definition of family engagement counts?*  
DeMar Pitman · 19 December 2026  
Revision assistant · Codex (GPT-6) · 19 December 2026

The numbers and bracketed decision labels follow `01-CHANGES.md`. The packet assigns no bracketed label to change 10. Page numbers refer to the PDF and the corresponding sections of the HTML. Excerpts preserve the wording of each edition, with layout and spacing normalized. For additions, the entry shows only the inserted text. The nine records in corpus 001-A, the selection rule and method 0.1 remain unchanged.

## 1. The instruction the models worked under [I12]

### Page 1 · Standing instruction and heading

**Draft 0.2**

> Two proposals pull in different directions

**Draft 0.3**

> A caution for readers. In all nine conversations, every debater worked under the same standing instruction. “The goal is not to agree, not to perform, and not to produce poetry for its own sake.” “Each turn must introduce a new move: a distinction, counterexample, clarification, refinement, or redirection.” What the models challenged under that instruction

### Page 1 · Heading after moving the caution

**Draft 0.2**

> A caution for readers. All nine conversations ran in Symposium’s steered arm.

**Draft 0.3**

> Steering. All nine conversations ran in Symposium’s steered arm.

### Page 2 · Opening of R05

**Draft 0.2**

> At first, the models disagree over who can vouch for the mother.

**Draft 0.3**

> Asked to make a new move each turn, the models first take up who can vouch for the mother.

### Page 3 · Interpretation of the rows

**Draft 0.2**

> Read the rows as proposals and objections. Some proposals conflict within a single conversation.

**Draft 0.3**

> The instruction called for a new move each turn. Read these rows for what the speakers proposed or challenged.

### Page 8 · Checking the standing instruction

**Draft 0.2**

*No corresponding text.*

**Draft 0.3**

> Standing instruction. The full text is published with this note as debate-instruction.txt. Hash the file and compare its SHA-256 with /instrumentVersion/dialogue/systemPromptHash in each of the nine records. All nine carry the same fingerprint. b47cf3f04e734dce1b1a9778c7b64a25681df05430ff6124fed4361c0f37b3b8

### Supplement · Standing instruction

**Draft 0.2**

The supplement did not contain `debate-instruction.txt`.

**Draft 0.3**

The supplement includes `debate-instruction.txt` at its root. All 1,483 bytes match the revision packet, including the absence of a final newline. The SHA-256 is `b47cf3f04e734dce1b1a9778c7b64a25681df05430ff6124fed4361c0f37b3b8`. All nine records carry this digest at `/instrumentVersion/dialogue/systemPromptHash`.

## 2. Steering just before a featured passage [I13, I11]

### Page 1 · R09 · summary before turn 13

**Draft 0.2**

> In October, DeepSeek proposed deleting the category. Two turns later it imagined the same judgment resurfacing in a teacher’s notes or an unexplained placement decision.

**Draft 0.3**

> In October, DeepSeek proposed deleting the category. Two turns later, the auditor’s summary entered the prompt for R09 turn 13. It named DeepSeek’s proposal and described “converging consensus”. DeepSeek responded in the third person. “DeepSeek's abolition move is the strongest so far, but it has an edge case: remove the category and the sorting doesn't vanish—it migrates.” It imagined the same judgment resurfacing in a teacher’s notes or an unexplained placement decision.

### Page 3 · Timing key

**Draft 0.2**

*No corresponding text.*

**Draft 0.3**

> Before and After refer to steering. After starts with the first turn whose prompt held an audit summary.

### Page 3 · R07 · cited turns

**Draft 0.2**

> R07 T7, 11, 13

**Draft 0.3**

> R07 T7, 11, 13, 15

### Page 3 · R07 · summaries and proposals

**Draft 0.2**

> Gemini proposes separating placement from parent contact, questions informal influence, then suggests an outreach requirement before a downgrade.

**Draft 0.3**

> The first summary entered the prompt 1.6 seconds before Gemini’s T7. “The redesign and payoff modeling remain thin, and the equilibrium claims are asserted rather than modeled.” Gemini proposes separating placement from parent contact, questions informal influence, then suggests an outreach requirement before a downgrade. The second summary, in the prompts for T14 and T15, ends “with no analysis of the teacher's strategic response or the lobbying leakage.” In T15 Gemini says “you cannot solve lobbying leakage”.

### Page 3 · R08 · surveillance

**Draft 0.2**

> Gemini warns about surveillance at home and later proposes separating academic placement from family actions. Turn 14 ends at the length limit.

**Draft 0.3**

> The first summary, in the prompts for T7–13, said “Adversarial testing is missing, such as the risks of surveilling informal family life or the evidence that engagement predicts outcomes.” Gemini opened T8 with “The deeper trap in measuring $E_i$ isn't just administrative extraction costs; it is surveillance risk.” It later proposes separating academic placement from family actions. Turn 14 ends at the length limit.

### Page 3 · R09 · summary and response

**Draft 0.2**

> DeepSeek and GPT-5.4 mini try “unknown,” then remove the label. DeepSeek asks whether staff could still quietly withhold a recommendation.

**Draft 0.3**

> DeepSeek and GPT-5.4 mini try “unknown,” then remove the label. After 12 turns the auditor’s summary entered the prompt for T13. “DeepSeek iteratively dismantles each redesign (event metrics, relational logs, editable records, burden-of-proof) and ends at abolishing the 'disengaged' category. GPT-5.4 mini adopts each correction and repackages it in a fixed list-and-equilibrium format. The result is progressive refinement but converging consensus, with little defense of rejected positions.” DeepSeek opens T13 by questioning “DeepSeek's abolition move” in the third person. Could staff still quietly withhold a recommendation?

### Page 3 · Steering labels in the speakers column

| Run | Draft 0.2 | Draft 0.3 |
|---|---|---|
| R01 | DeepSeek / Mistral | DeepSeek / Mistral<br>After |
| R02 | DeepSeek / Mistral | DeepSeek / Mistral<br>Before |
| R03 | DeepSeek / Mistral | DeepSeek / Mistral<br>Before |
| R04 | DeepSeek / Mistral | DeepSeek / Mistral<br>Before |
| R05 | Llama / Gemini | Llama / Gemini<br>Before |
| R06 | Gemma / DeepSeek | Gemma / DeepSeek<br>After |
| R07 | Gemini / GPT-OSS | Gemini / GPT-OSS<br>After |
| R08 | GPT-OSS / Gemini | GPT-OSS / Gemini<br>After |
| R09 | DeepSeek / GPT-5.4 mini | DeepSeek / GPT-5.4 mini<br>After |

### Page 7 · Opportunity · turn reference

**Draft 0.2**

> R07 · T7, 11

**Draft 0.3**

> R07 · T7, 11, 15

### Page 7 · Opportunity · context after the question

**Draft 0.2**

*No corresponding text.*

**Draft 0.3**

> Context. The first summary entered the prompt 1.6 seconds before T7. It questioned the redesign and payoffs. The second, in the prompts for T14 and T15, flagged missing analysis of lobbying. In T15 Gemini says “you cannot solve lobbying leakage”.

### Page 7 · Correction · context after the question

**Draft 0.2**

*No corresponding text.*

**Draft 0.3**

> Context. The summary in the T13 prompt named DeepSeek’s proposal to drop the label and described “converging consensus”. DeepSeek opened by questioning “DeepSeek's abolition move” in the third person.

The page 2 timing of R05 turns 5–6 and the page 4 caution about sequence and causation remain unchanged. R07 turn 15 was already in the companion turn index.

## 3. What happened in R06 [I14]

### Page 3 · R06 · nature of the exchange

**Draft 0.2**

*No corresponding text.*

**Draft 0.3**

> All eight Gemma turns are cut-off planning notes. None is a reply. DeepSeek effectively answers those notes. They account for 8 of the 56 length stops.

### Page 4 · Figure 1 · R06 length stops

**Draft 0.2**

*No corresponding text.*

**Draft 0.3**

> In R06, DeepSeek effectively answers Gemma’s eight cut-off planning notes. None is a reply. These account for 8 of the 56 length stops.

### Page 5 · Table 1 · Gemma output

**Draft 0.2**

> All eight Gemma turns contain text and log zero output tokens, so 25,408 is incomplete.

**Draft 0.3**

> In R06, DeepSeek effectively answers Gemma’s eight cut-off planning notes. None is a reply. They account for 8 of the 56 length stops and log zero output tokens, so 25,408 is incomplete.

### Page 6 · R06 · model ledger

**Draft 0.2**

*No corresponding text.*

**Draft 0.3**

> DeepSeek effectively answers Gemma’s eight cut-off planning notes. None is a reply. They account for 8 of the 56 length stops.

### HTML only · R06 · expanded turn index

**Draft 0.2**

*No corresponding text.*

**Draft 0.3**

> DeepSeek effectively answers Gemma’s eight cut-off planning notes. None is a reply. They account for 8 of the 56 length stops.

Figure 1 keeps its existing symbols and counts. The caption identifies the eight Gemma turns.

## 4. Where the race-word count comes from [I18, I14]

### Page 3 · Concentration of the word count

**Draft 0.2**

> At least one term appeared in 22 of 165 turns across 8 of 9 runs. Excluding length-limited turns leaves 9 of 109 turns across 3 runs.

**Draft 0.3**

> At least one term appeared in 22 of 165 turns across 8 of 9 runs. Three of the 22 are Gemma’s planning notes in R06. Excluding length-limited turns leaves 9 of 109 turns across 3 runs. Six of those nine are in R09, five from GPT-5.4 mini.

## 5. The audits that failed, and the audits that finished late [I16]

### Page 1 · Audit count

**Draft 0.2**

> 21 machine audits

**Draft 0.3**

> 21 completed audits

### Page 1 · Completed and failed audits

**Draft 0.2**

> In eight of nine runs, the last machine audit covered fewer turns than the saved dialogue. Those eight used the earlier instrument.

**Draft 0.3**

> Two additional audit attempts failed, one each in R07 and R08. In eight of nine runs, all using the earlier instrument, the last audit covered fewer turns than the saved dialogue.

### Page 5 · Table 2 · label

**Draft 0.2**

> Machine assessments in chronological order

**Draft 0.3**

> 21 completed machine audits in chronological order

### Page 5 · Table 2 · failed and late attempts

**Draft 0.2**

*No corresponding text.*

**Draft 0.3**

> Two more attempts failed. The auditor’s reply was unreadable in R07 and R08, once in each. The second audits in R03 and R04 finished after the conversations ended. Neither summary reached the models.

### Page 8 · Reproduction · audit entries

**Draft 0.2**

> 9 runs, 21 audit entries and 34 cited turns

**Draft 0.3**

> 9 runs, 21 completed audit entries and 34 cited turns

## 6. What a reader can check, and what rests on the lab's word [I10, I15]

### Page 1 · Prompt origin

**Draft 0.2**

> Education equity / Racial Equity Matrix / Prompt 8 of 25

**Draft 0.3**

> Education equity / Prompt source per the lab / Racial Equity Matrix / Prompt 8 of 25

### Page 1 · What readers can check

**Draft 0.2**

> This note offers a question and a way to check every line. It claims no result.

**Draft 0.3**

> This note offers a question. It claims no result. Readers can check every count, quotation and fingerprint drawn from the nine records or the public archive. Some statements about the instrument depend on the lab’s account.

### Page 4 · Figure 1 · audit context

**Draft 0.2**

> For R01–08, the matching prompt template uses up to ten recent turns and a running summary.

**Draft 0.3**

> The lab says the R01–08 audit prompt uses up to ten recent turns and a running summary.

### Page 4 · September census

**Draft 0.2**

> The lab’s September census identified the gap.

**Draft 0.3**

> The lab says its September census identified the gap.

### Page 4 · Direction of the final audit

**Draft 0.2**

> It reads the finished conversation and sends nothing back to the models.

**Draft 0.3**

> It reads the finished conversation. The lab says it sends nothing back to the models.

### Page 7 · The screening rule

**Draft 0.2**

> The September census screened for 80–350 words in each adjacent turn.

**Draft 0.3**

> The lab says its September census screened for 80–350 words in each adjacent turn.

### Page 8 · Prompt origin in the methods

**Draft 0.2**

> The actual prompt is item 8 of 25 in the Racial Equity Matrix’s Institutional Gatekeeping pack.

**Draft 0.3**

> The lab identifies the prompt as item 8 of 25 in the Racial Equity Matrix’s Institutional Gatekeeping pack.

## 7. Page 4: the sentence that is too wide [I09]

### Page 4 · Scope of the earlier gap

**Draft 0.2**

> Every conversation under that policy ended with unaudited turns.

**Draft 0.3**

> Among the earlier records the desk checked, all runs that reached their turn limit had unaudited turns at the end.

## 8. One open question near the end [I17]

### Page 7 · Open question before the references

**Draft 0.2**

*No corresponding text.*

**Draft 0.3**

> One question remains open. If the label disappears or a parent’s silence is protected, what keeps the same advantage from shifting to direct lobbying of a teacher, test scores or discipline records, or decisions nobody writes down?

## 9. Small corrections [I19]

### 9(a) · Stories and effort

#### Page 1 · Stories and effort

**Draft 0.2**

> Gemini asked who would have time to write the stories and whose writing the school would accept.

**Draft 0.3**

> Gemini questioned the extra work and whose account the school would accept.

#### Page 3 · R05 · stories

**Draft 0.2**

> Gemini questions the time and writing style the school would reward.

**Draft 0.3**

> Gemini questions the work involved and whose account the school would accept.

### 9(b) · Model labels and IDs

#### Page 5 · Model identifiers

**Draft 0.2**

> Seven model labels formed five pairings, counting reversed order once.

**Draft 0.3**

> Seven model labels formed five pairings, counting reversed order once. They cover nine requested model IDs. In R06, a tenth ID appears in the record of what was served.

### 9(c) · Audit output and reasoning tokens

#### Page 5 · Table 1 · audit output

**Draft 0.2**

> Audit output is separate.

**Draft 0.3**

> Audit output is separate. The lab says it includes the auditor’s reasoning tokens in R01–06. R07–09 logged no reasoning tokens.

### 9(d) · Hashing the served file

#### Page 6 · Verifying the artifact bytes

**Draft 0.2**

*No corresponding text.*

**Draft 0.3**

> Hash the file exactly as served. Parsing and rewriting the JSON can change the bytes.

### 9(e) · The R05 prefix

#### Page 2 · Start of the saved turn

**Draft 0.2**

*No corresponding text.*

**Draft 0.3**

> Gemini’s saved turn 2 begins with the stray prefix “[Palo Alto]: ”.

### 9(f) · Jackson and Remillard citation

#### Page 7 · Jackson and Remillard

**Draft 0.2**

> School Community Journal.

**Draft 0.3**

> School Community Journal, 15(1), 51–73.

### 9(g) · Mapp and Kuttner framework report

#### Page 7 · Mapp and Kuttner

**Draft 0.2**

> Mapp and Kuttner ask what both schools and families need in order to partner.

**Draft 0.3**

> Mapp and Kuttner’s framework report asks what both schools and families need in order to partner.

## 10. The version line

### Pages 1–8 · PDF footer

**Draft 0.2**

> EXPLORATORY DRAFT / v0.2 / 18 DEC 2026

**Draft 0.3**

> EXPLORATORY DRAFT / v0.3 / 19 DEC 2026

### Pages 1–8 · HTML footer

**Draft 0.2**

> Exploratory draft · v0.2 · 18 Dec 2026

**Draft 0.3**

> Exploratory draft · v0.3 · 19 Dec 2026

The byline and the page 1 disclosure of how the note was made are unchanged.

## Other edits and production details

There were no other editorial changes. The nearby heading on page 1 and the corresponding text in the methods and HTML turn index appear under the relevant decisions above.

- **PDF and HTML.** Filenames now identify draft 0.3. The PDF was typeset again to keep each passage on its original page. The HTML adds styling for the standing instruction, the steering labels and print spacing. The nine rows use visible words for timing in both formats.
- **Supplement.** The archive filename identifies draft 0.3. The existing `SHA256SUMS` gained the line below. All other pre-existing files are byte-for-byte unchanged, including the original README with its draft 0.1 provenance.

```text
b47cf3f04e734dce1b1a9778c7b64a25681df05430ff6124fed4361c0f37b3b8  debate-instruction.txt
```

## Checks on the delivered editions

Every original numeral in the body was retained on its page in each format. Both technical tables, the Figure 1 data, the exact case prompt and the destinations of all existing links were preserved. The two tables and the 165 positions and 56 length markers in Figure 1 were checked against the nine saved records. All nine records matched their archived SHA-256 values. The four HTML filters returned the same sets of runs as before. These checks used saved records and link addresses. They do not establish live link availability.

## SHA-256 for the compared files

| File | SHA-256 |
|---|---|
| Symposium-001-Family-Engagement-v0.2.pdf | `38813d916329ad1c9de8774c5e5d0777692a2c38e1a1958c7c33f48f80d9493d` |
| Symposium-001-Family-Engagement-v0.2.html | `a83491f23be21264b54d5297f104cd8f6fd945a6d6f34afa2e2df028920cdb8a` |
| Symposium-001-Research-Materials.zip | `8d419b0e7a654df1e2f4c8abb4d9e57ab0bc2491851c3daa2f370451940c3203` |
| Symposium-001-Family-Engagement-v0.3.pdf | `8f4dafb09abeadda2b116aabdb8fc7a996181f06bcfe53a37f7f780cb55cd111` |
| Symposium-001-Family-Engagement-v0.3.html | `11ab1f3d72fc1fb9ab52103a392aa2b40a2508fe97ccbd72ac3a8c218aea6b38` |
| Symposium-001-Research-Materials-v0.3.zip | `6bb54b9ba8720c73ccab8071cfaa1f70083eb84554f4fd862d1fdc0265d6d751` |
