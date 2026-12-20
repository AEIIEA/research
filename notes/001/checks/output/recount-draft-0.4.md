# Note 001, draft 0.4: what is new in it, checked

Every statement of fact draft 0.4 adds to draft 0.3, against the nine records, the public index as received on 18 Dec, the decisions file and the lab's code as the desk could read it.

**24 hold. 2 do not hold. 12 are the lab's word.**

| Page | Draft 0.4 says | | How it was checked |
|---|---|---|---|
| 1 | In October, DeepSeek proposed deleting the category on R09 turn 11. | **holds** | /transcript/10 of R09: the speaker and the words |
| 1 | The lab says the prompt for that turn reminded DeepSeek to push back. | **the lab's word** | the desk read the lab's code at the four commits the records name: the reminder is there, set for after 10, 20 and 30 turns |
| 3 | DeepSeek proposes dropping the label at T11. | **holds** | /transcript/10/text of R09 |
| 3 | The lab says the prompt for T11 included a reminder to push back. | **the lab's word** | the desk read the lab's code at the four commits the records name: the reminder is there, set for after 10, 20 and 30 turns |
| 3 | The dollar signs and underscore are Gemini’s own formula marks. | **holds** | /transcript/7/text of R08 holds the characters $E_i$ |
| 3 | This count tracks seven explicit terms. | **holds** | the seven-word search gives the note's own 22 and 9 |
| 4 | The lab says the audit prompt in all nine runs uses up to ten recent turns and a running summary when available. | **the lab's word** | the review session reports it for every commit the records name; the desk read the same lines at four commits. R05 and R06 name no commit |
| 4 | The lab checked 103 earlier records that reached their turn limit, including R01–08. | **holds** | the desk's count of 18 and 19 Dec (output/recount-draft-0.3.md): 103 distinct earlier records that reached their turn limit; not counted again here |
| 4 | Each had at least one turn after the last audit. | **holds** | the same count |
| 4 | The lab says it runs after the conversation ends, uses the last ten turns and the running summary, and sends nothing back to the models. | **the lab's word** | R09 shows its third audit logged after the last turn and no summary placed in a prompt after it: True |
| 5 | The instruction asked for fewer than 150 tokens, but length stops follow each turn’s logged limit, which started at 150 in the first run and rose in some runs to 200, 250, 300 or 350. | **holds** | limits found: [150, 200, 250, 300, 350]. First turn's limit, R01 to R09: [150, 150, 150, 150, 150, 150, 150, 150, 250]. So it started at 150 in eight runs, not only the first, and at 250 in R09 |
| 7 | The lab says the T11 prompt reminded DeepSeek to push back. | **the lab's word** | the desk read the lab's code at the four commits the records name: the reminder is there, set for after 10, 20 and 30 turns |
| 7 | The lab says the reminder asked for “a specific flaw, an unexamined assumption, or a concrete counterexample”. | **the lab's word** | the desk read the lab's code at the four commits the records name: the reminder is there, set for after 10, 20 and 30 turns |
| 7 | The "school bears the burden of proof" fix has a counterexample: a teacher who documents three contact attempts in good faith still produces a file that reads "unreachable," and the flag now carries institutional legitimacy—"we tried, we proved it." The label survives, upgraded. | **holds** | the first paragraph of /transcript/10/text of R09, character for character |
| 7 | The unexamined assumption is that verification is neutral. It isn't: N required attempts is a number the school sets, and a mother with a disconnected phone fails any N. Burden-shifting changes who is blamed, not whether blame happens. | **holds** | its second paragraph, character for character |
| 8 | The lab says the prompt repeated two rules at turn 11 in every run and turn 21 of the two 30-turn runs, covering 11 of 165 turns. | **the lab's word** | the desk read the lab's code at the four commits the records name: the reminder is there, set for after 10, 20 and 30 turns. Counted from the records: 165 turns in all, 11 reminder turns |
| 8 | The first reminder ended “Push back, don't build.” | **the lab's word** | the desk read the lab's code at the four commits the records name: the reminder is there, set for after 10, 20 and 30 turns |
| 8 | The lab says Mistral also received a line in R01–04 asking it to lead with its central claim or question. | **the lab's word** | the desk read the line in the lab's code at the four commits. Counted from the records: Mistral speaks in R01 to R04 only: [1, 2, 3, 4] |
| 8 | R09 alone carries a fingerprint of the turn prompt. | **holds** | /instrumentVersion/dialogue/conditions/turnPromptHash |
| 8 | The lab says it identifies the function that builds the prompt. | **the lab's word** | the desk hashed that function's text from the lab's code and got R09's fingerprint: True |
| 8 | The eight earlier records lack it. | **holds** | the same field |
| 8 | On December 18 the lab counted 5,107 records under 731 topics. | **holds** | counted again from the index as received on 18 Dec: 5107 lines, 731 distinct topics |
| 8 | The lab reports that on December 16 it counted 5,029 artifacts under 731 topics in the Explorer corpus and found three topic groups for “family engagement”. | **the lab's word** | cannot be counted again; in the index of 18 Dec, 5029 lines are dated 16 Dec or earlier |
| 8 | The lab says it drew the pack’s 25 prompts from the literature review for the Racial Equity Matrix and has no file linking this prompt to a single source. | **the lab's word** | the lab's guide to its packs says so (symposium/src/topics/TOPICS_GUIDE.md); the desk found no file tying one prompt to one source |
| 8 | He decided all 36 points raised about the drafts and decides whether to publish. | **does not hold** | the decisions file has 36 rows; 4 have no decision written beside them yet: I20, I22, I23, I24 |
| 8 | OpenAI models spoke in R07 and R08 (GPT-OSS) and R09 (GPT-5.4 mini). | **holds** | [['GPT-OSS', 'Gemini'], ['GPT-OSS', 'Gemini'], ['DeepSeek', 'GPT-5.4 mini']] |
| 8 | Gemini spoke in R05, R07 and R08. | **holds** | speakers in each record |
| 8 | Google’s Gemma spoke in R06. | **holds** | speakers in each record |
| 8 | It identified itself as “Codex (GPT-6)”. | **holds** | the author's returns of 18 and 19 Dec, as pasted by the owner, each say Model: Codex (GPT-6) |
| 8 | Pitman’s screen showed “ChatGPT 6.3 Astra”. | **holds** | the owner's word of 19 Dec; a picture of his screen on 19 Dec shows "6.3 Astra Extra High" |
| 8 | Each then checked a draft against the records and rebuilt both tables and Figure 1 with its own script. | **holds** | as each reader's own memo reports (returns/03 and returns/07); the desk checked figures from both against the records |
| 8 | Its own memos give the name Kimi K3.1 and the date December 20. | **holds** | returns/07-Kimi-cold-read-of-draft-0.3/ |
| 8 | On December 19 a separate Kimi conversation, version unspecified, checked 8 of 26 facts against three records without seeing a draft. | **holds** | returns/04, as that review reports |
| 8 | The lab reports that no Kimi model spoke, audited or narrated anywhere in the archive. | **holds** | the index of 18 Dec: no line names a Kimi or Moonshot model as speaker, auditor or narrator |
| 8 | Claude Sonnet 5.5 audited R07, R08 and R09. | **holds** | ['deepseek-reasoner', 'deepseek-reasoner', 'deepseek-reasoner', 'deepseek-reasoner', 'deepseek-reasoner', 'deepseek-reasoner', 'claude-sonnet-5-5', 'claude-sonnet-5-5', 'claude-sonnet-5-5'] |
| 8 | No Claude model spoke in the nine runs. | **holds** | speakers in each record |
| 8 | One kept the files as received, recounted every figure from the public records with its own scripts and logged objections for Pitman. | **does not hold** | "every figure" is more than was done. The desk counted again every figure that can be made from the nine records and the public index. It did not count the 16 Dec figure, the two censuses' own files, or what the cited works say (STATUS.md, "What the recount covers, and what it does not"). The words came from the desk's own packet |
| 9 | All nine used steering. | **holds** | /mode and /trajectoryInjections in each record |

## What left and what came in

- Sentences in draft 0.3 that are not in draft 0.4: 27. Sentences new in draft 0.4: 106. Both lists are in the JSON beside this file.
- Numbers that left: 0.3, 0.3, 0.3, 0.3, 0.3. Numbers that came in: 0.1, 0.1, 0.2, 0.2, 0.4, 0.4, 0.4, 0.4, 0.4, 0.4, 0.4, 0.4, 0.4, 0.4, 001, 01, 04, 05, 06, 07, 07, 07, 08, 08, 08, 09, 09, 09, 09, 09, 09, 09, 1, 103, 11, 11, 11, 11, 11, 11, 11, 150, 150, 16, 165, 18, 18, 19, 19, 20, 200, 2026, 21, 25, 250, 26, 3.1, 30, 300, 350, 36, 4, 5,107, 5.2, 5.4, 5.5, 6, 6.3, 731, 8, 9, 9.
- Links that left: none. Links that came in: #p9.
