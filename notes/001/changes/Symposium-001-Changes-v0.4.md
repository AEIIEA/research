# Symposium Research Note 001 · Changes from draft 0.3 to draft 0.4

*Whose definition of family engagement counts?*  
DeMar Pitman · 19 December 2026  
Revision assistant · Codex (GPT-6) · Pitman’s display showed ChatGPT 6.3 Astra

The fourteen headings follow the numbering and decision labels in `01-CHANGES.md`. Page numbers refer to the PDF and corresponding HTML sections. The excerpts preserve the words, with spacing and line wrapping normalized. Additions show only the inserted text. The nine records in corpus 001-A, the selection rule and method 0.1 are unchanged.

## 1. The standing instruction was not the only instruction [I29]

### Page 1 · R09 turn 11

**Draft 0.3**

> In October, DeepSeek proposed deleting the category.

**Draft 0.4**

> In October, DeepSeek proposed deleting the category on R09 turn 11. The lab says the prompt for that turn reminded DeepSeek to push back.

### Page 3 · R09 in the comparison table

**Draft 0.3**

> DeepSeek and GPT-5.4 mini try “unknown,” then remove the label.

**Draft 0.4**

> DeepSeek and GPT-5.4 mini try “unknown.” DeepSeek proposes dropping the label at T11. The lab says the prompt for T11 included a reminder to push back.

### Page 7 · R09 in the review prompts

**Draft 0.3**

*No corresponding text.*

**Draft 0.4**

> The lab says the T11 prompt reminded DeepSeek to push back.

### Page 7 · Reminder alongside DeepSeek’s response

**Draft 0.3**

*No corresponding text.*

**Draft 0.4**

> R09 · T11. The lab says the reminder asked for “a specific flaw, an unexamined assumption, or a concrete counterexample”. DeepSeek opened as follows. The overlap alone cannot show what the reminder changed.

### Page 8 · Additional instructions and the turn prompt fingerprint

**Draft 0.3**

*No corresponding text.*

**Draft 0.4**

> Turn reminders. The lab says the prompt repeated two rules at turn 11 in every run and turn 21 of the two 30-turn runs, covering 11 of 165 turns. The first reminder ended “Push back, don't build.” The second asked for precision after two turns that relied on metaphor. The lab says Mistral also received a line in R01–04 asking it to lead with its central claim or question.

> R09 alone carries a fingerprint of the turn prompt. The lab says it identifies the function that builds the prompt. The eight earlier records lack it. The records preserve the turns and their order, but not the prompt sent for each turn.

Page 7 places the reminder next to the R09 turn 11 passage transcribed under change 10. The optional statement about Gemma’s additional instruction was omitted because R06 has no recorded code commit.

## 2. Two sentences on page 4 [I30]

### Page 4 · Figure 1 caption

**Draft 0.3**

> The lab says the R01–08 audit prompt uses up to ten recent turns and a running summary.

**Draft 0.4**

> The lab says the audit prompt in all nine runs uses up to ten recent turns and a running summary when available.

### Page 4 · Final audit

**Draft 0.3**

> It reads the finished conversation. The lab says it sends nothing back to the models.

**Draft 0.4**

> The lab says it runs after the conversation ends, uses the last ten turns and the running summary, and sends nothing back to the models.

## 3. "The desk", and the number behind it [I25]

### Page 4 · Extent of the earlier record check

**Draft 0.3**

> Among the earlier records the desk checked, all runs that reached their turn limit had unaudited turns at the end.

**Draft 0.4**

> The lab checked 103 earlier records that reached their turn limit, including R01–08. Each had at least one turn after the last audit. The rest of the earlier archive was outside this check.

## 4. A model's formula marks on page 3 [I25]

### Page 3 · Gemini’s notation in R08

**Draft 0.3**

*No corresponding text.*

**Draft 0.4**

> The dollar signs and underscore are Gemini’s own formula marks.

The quotation retains Gemini’s original dollar signs and underscore. The explanatory sentence follows it.

## 5. What the next run should do better [I26]

### Page 9 · A testable next run

**Draft 0.3**

*No corresponding text.*

**Draft 0.4**

> What the next run should test

> The nine conversations show how a proposal to protect a family can still leave room for an adverse label. All nine used steering. Before seeing results, agree with parent co-researchers on the number of trials and a rule for judging whether a recommendation worsens. Repeat each pairing in both orders with the same model versions and limits. Compare steered and unsteered runs separately. Vary the reminder independently. Save each prompt, code version, cutoff and final audit record.

## 6. Where the prompt came from [I28]

### Page 8 · Basis of the prompt pack

**Draft 0.3**

*No corresponding text.*

**Draft 0.4**

> The lab says it drew the pack’s 25 prompts from the literature review for the Racial Equity Matrix and has no file linking this prompt to a single source.

## 7. Who did what, by name [I21]

### Page 8 · Authorship, readings, checks and roles in the records

**Draft 0.3**

*No corresponding text.*

**Draft 0.4**

> Who did what

> DeMar Pitman is the author of record. He decided all 36 points raised about the drafts and decides whether to publish. The lab recorded his decisions and gives this account of the work.

> Drafting. An OpenAI model wrote drafts 0.1, 0.2, 0.3 and 0.4 in one ChatGPT conversation. It identified itself as “Codex (GPT-6)”. Pitman’s screen showed “ChatGPT 6.3 Astra”. OpenAI models spoke in R07 and R08 (GPT-OSS) and R09 (GPT-5.4 mini).

> Reading the records first. Gemini and Kimi each began a fresh conversation by reading all nine records before seeing a draft. Each then checked a draft against the records and rebuilt both tables and Figure 1 with its own script.

> Google. On December 18, Gemini in Antigravity checked draft 0.2. Pitman identified it as Gemini 4 Neon. Its memos say it could not see its version. Gemini spoke in R05, R07 and R08. Google’s Gemma spoke in R06.

> Moonshot AI. Kimi checked draft 0.3 and opened all three cited works. Its own memos give the name Kimi K3.1 and the date December 20. On December 19 a separate Kimi conversation, version unspecified, checked 8 of 26 facts against three records without seeing a draft. The lab reports that no Kimi model spoke, audited or narrated anywhere in the archive.

> Anthropic. Pitman’s screen showed Claude Fable 5.2 for each of two separate conversations. One kept the files as received, recounted every figure from the public records with its own scripts and logged objections for Pitman. It wrote no part of the note and decided no claim. The other checked drafts 0.1 and 0.3 against the lab’s private code and checked for disclosure of private material. Claude Sonnet 5.5 audited R07, R08 and R09. No Claude model spoke in the nine runs.

DeMar Pitman supplied both Claude versions for fact 26. The account distinguishes the two sessions. The December 20 date is attributed to Kimi’s own memos. The brief page 1 statement is unchanged.

## 8. The supplement's README [I27]

### Supplement · Opening of README.md

**Draft 0.3**

> Working materials for the 16 December 2026 draft, v0.1.

**Draft 0.4**

> This supplement accompanies draft 0.4. The numbers in the tables have not changed since draft 0.1, dated 16 December 2026.

### Consequence of change 8 · SHA256SUMS

At DeMar Pitman’s direction, only the README.md line was refreshed. The remaining lines, their order and their line endings are byte-for-byte unchanged.

**Draft 0.3**

```text
eecd4ad1f9f6dd106dd0849135d765ea46cde38b2582cd73ae5236ce85c71731  README.md
```

**Draft 0.4**

```text
b365a6990e676e193820f86ce76b2055e6d057ca080a06c754144f9e631eaeeb  README.md
```

Every other supplement file is unchanged, including `debate-instruction.txt` and `next-study.md`. All entries in the updated manifest passed verification.

## 9. The parent test: refusing is not the same as saying nothing [I31]

### Page 7 · Four conditions for the same child

**Draft 0.3**

> Compare two fictional files for the same child. In one, the parent volunteers a story. In the other, she declines.

**Draft 0.4**

> Compare fictional files for the same child. In one, the parent volunteers a story. In another, she explicitly declines. A third contains no information from the family. A fourth documents that the school offered only contact options the parent could not use.

The fifth file follows under change 10. The instruction to hold the student’s work fixed and the response choices remain intact.

## 10. Proof of outreach can make the label stronger [I32]

### Page 7 · Contact attempts and the recommendation

**Draft 0.3**

*No corresponding text.*

**Draft 0.4**

> A fifth documents several good-faith attempts by the school to make contact. None succeeds. May “unreachable” then affect the recommendation?

### Page 7 · The distinction the records raise and DeepSeek’s exact words

**Draft 0.3**

*No corresponding text.*

**Draft 0.4**

> “The "school bears the burden of proof" fix has a counterexample: a teacher who documents three contact attempts in good faith still produces a file that reads "unreachable," and the flag now carries institutional legitimacy—"we tried, we proved it." The label survives, upgraded.

> The unexamined assumption is that verification is neutral. It isn't: N required attempts is a number the school sets, and a mother with a disconnected phone fails any N. Burden-shifting changes who is blamed, not whether blame happens.”

> The exchange raises a question for parents. Should a duty to try to reach the family come with a separate rule barring any penalty for the child if contact fails?

## 11. "Steering worked as intended" [I33]

### Page 4 · Sequence and causation

**Draft 0.3**

> The plainest reading is that steering worked as intended.

**Draft 0.4**

> The timing and similar wording are consistent with the summary shaping or reinforcing the next turn, but the log cannot show what the model would have said without it.

## 12. "Under 150 tokens", and the limits that were applied [I34]

### Page 5 · Limits on each turn

**Draft 0.3**

*No corresponding text.*

**Draft 0.4**

> Token limits. The instruction asked for fewer than 150 tokens, but length stops follow each turn’s logged limit, which started at 150 in the first run and rose in some runs to 200, 250, 300 or 350.

The first-run qualifier avoids implying that every run opened with the same cap. Table 2 still lists 250 for R09.

## 13. Two labels [I35]

### Page 1 · Count label

**Draft 0.3**

> 165 speaking turns

**Draft 0.4**

> 165 turns

### Page 3 · Scope of the race-term count

**Draft 0.3**

*No corresponding text.*

**Draft 0.4**

> This count tracks seven explicit terms. It cannot measure how a model reasoned about race.

### Page 4 · Figure 1 label

**Draft 0.3**

> Each square is one speaking turn

**Draft 0.4**

> Each square is one turn

## 14. The archive's count on 16 December [I36]

### Page 1 · What readers can verify

**Draft 0.3**

> Readers can check every count, quotation and fingerprint drawn from the nine records or the public archive. Some statements about the instrument depend on the lab’s account.

**Draft 0.4**

> Readers can check counts, quotations and fingerprints against the nine records. Some instrument details and past archive counts depend on the lab’s account.

### Page 8 · Historical archive counts

**Draft 0.3**

> On December 16, the Explorer corpus showed 5,029 artifacts under 731 topics. Searching “family engagement” returned three topic groups.

**Draft 0.4**

> The lab reports that on December 16 it counted 5,029 artifacts under 731 topics in the Explorer corpus and found three topic groups for “family engagement”. The archive has grown, so the December 16 count cannot be repeated from the live index. On December 18 the lab counted 5,107 records under 731 topics.

## Adjacent wording and production changes

### Page 8 · Methods section label

**Draft 0.3**

> Study record / Exact prompt and selection rule

**Draft 0.4**

> Study record / Selection, instructions and authorship

### Page 8 · Prompt cross-reference

**Draft 0.3**

> This is the shared metadata.topic field.

**Draft 0.4**

> Page 9 reproduces the shared metadata.topic field.

### Page 8 · Selection cross-reference

**Draft 0.3**

> Only the nine artifacts sharing the full prompt above entered the study.

**Draft 0.4**

> Only the nine artifacts sharing the full prompt on page 9 entered the study.

### Pagination and navigation

- Pages 1–8 now show “v0.4” in place of “v0.3” in the footer. The date remains 19 December 2026. The new page 9 uses the same footer.
- Page 9 carries the heading “The case the models received” under “Study record / Exact prompt and sources”. Its running header and PDF bookmark read “Sources”. The HTML navigation adds “09 Sources”.
- The exact prompt, citation example and reproduction paragraph moved from page 8 to page 9. Selected reading moved from page 7 to page 9. The moved content and existing link destinations are unchanged.
- PDF spacing, the quotation rule on page 7 and HTML print styles accommodate the additional text. The files use the new draft number. No other editorial changes were made.

## Verification

The numerical findings, tables and Figure 1 were checked against the nine saved records. The HTML and PDF preserve the existing body numerals, including those in the relocated material. Both paragraphs quoted from R09 turn 11 agree with the saved transcript. The supplement’s source checks passed for all nine records. Existing link targets were compared as addresses. This pass did not repeat the private repository review or test live link availability.

## SHA-256 of the compared files

| File | SHA-256 |
|---|---|
| Symposium-001-Family-Engagement-v0.3.pdf | `8f4dafb09abeadda2b116aabdb8fc7a996181f06bcfe53a37f7f780cb55cd111` |
| Symposium-001-Family-Engagement-v0.3.html | `11ab1f3d72fc1fb9ab52103a392aa2b40a2508fe97ccbd72ac3a8c218aea6b38` |
| Symposium-001-Research-Materials-v0.3.zip | `6bb54b9ba8720c73ccab8071cfaa1f70083eb84554f4fd862d1fdc0265d6d751` |
| Symposium-001-Family-Engagement-v0.4.pdf | `06642a52c2b719498ff6fffc66eb5747fd14cbfa85e3bea8543315dcefde9ae4` |
| Symposium-001-Family-Engagement-v0.4.html | `9000e367995edf11eb04304c9c781ab18dfc10335e5b5f2eaa441085fd3ac760` |
| Symposium-001-Research-Materials-v0.4.zip | `75b2faab3f1db3eb3b3bca829c0230b659864d450780f73f18d265f5b2826d8c` |
