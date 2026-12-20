# Note 001, draft 0.3: what is new in it, checked

Every statement draft 0.3 adds to draft 0.2, against the nine live records (each matching its seal), the desk's earlier counts and the public catalogue pages. Draft 0.3 removed no number that draft 0.2 carried.

**34 hold. 0 do not hold. 7 are marked as the lab's own word. 1 is a question.**

| Page | Draft 0.3 says | | How it was checked |
|---|---|---|---|
| 1 | In all nine conversations, every debater worked under the same standing instruction. | **holds** | the instruction file's SHA-256 is the one fingerprint all nine records carry; that the text was sent to each model rests on that match and on the lab's code |
| 1 | The goal is not to agree, not to perform, and not to produce poetry for its own sake. | **holds** | word for word in the instruction file |
| 1 | Each turn must introduce a new move: a distinction, counterexample, clarification, refinement, or redirection. | **holds** | word for word in the instruction file |
| 8 | b47cf3f04e734dce1b1a9778c7b64a25681df05430ff6124fed4361c0f37b3b8 | **holds** | the SHA-256 of debate-instruction.txt as returned in the supplement |
| 1 | Two turns later, the auditor’s summary entered the prompt for R09 turn 13. | **holds** | /trajectoryInjections/6 is placed before turn 13 and logged before it; turn 11 is DeepSeek's |
| 1 | It named DeepSeek’s proposal and described “converging consensus”. | **holds** | the summary's text |
| 1 | DeepSeek's abolition move is the strongest so far, but it has an edge case: remove the category and the sorting doesn't vanish—it migrates. | **holds** | the opening words of /transcript/12/text, DeepSeek's |
| 3 | DeepSeek iteratively dismantles each redesign (event metrics, relational logs, editable records, burden-of-proof) and ends at abolishing the 'disengaged' category. GPT-5.4 mini adopts each correction and repackages it in a fixed list-and-equilibrium format. The result is progressive refinement but converging consensus, with little defense of rejected positions. | **holds** | the whole summary, from the audit that read 12 turns |
| 1 | Two additional audit attempts failed, one each in R07 and R08. | **holds** | /auditor/auditErrorLog: one entry in each of R07 and R08, none elsewhere |
| 5 | The auditor’s reply was unreadable in R07 and R08, once in each. | **holds** | both entries are of type audit_parse_error |
| 5 | 21 completed machine audits in chronological order | **holds** | entries of /auditor/auditLog across the nine |
| 5 | The second audits in R03 and R04 finished after the conversations ended. Neither summary reached the models. | **holds** | each is marked completed after the stop and logged after /endedAt; every summary placed in a prompt came from audit 1 |
| 2 | Gemini’s saved turn 2 begins with the stray prefix “[Palo Alto]: ”. | **holds** | /transcript/1/text of R05 |
| 3 | After starts with the first turn whose prompt held an audit summary. | **holds** | steering begins at turns {'R01': 13, 'R02': 13, 'R03': 13, 'R04': 14, 'R05': 10, 'R06': 9, 'R07': 7, 'R08': 7, 'R09': 7}; the nine rows' labels in the draft, in order: ['Before', 'After', 'After', 'After', 'Before', 'Before', 'Before', 'Before', 'After', 'After', 'After', 'After'] |
| 3 | All eight Gemma turns are cut-off planning notes. None is a reply. | **holds** | eight turns, each stopped at the length limit, each a bulleted list of notes, each logging zero output tokens. That none is a reply is the desk's reading of the eight texts |
| 3 | They account for 8 of the 56 length stops. | **holds** | finishReason across the nine |
| 3 | The first summary entered the prompt 1.6 seconds before Gemini’s T7. | **holds** | the placement is logged 1.633 s before turn 7 is logged; turn 7's own logged latency is 1633 ms, so the summary was placed as that turn's request began |
| 3 | The redesign and payoff modeling remain thin, and the equilibrium claims are asserted rather than modeled. | **holds** | /trajectoryInjections/0 of R07 |
| 3 | The second summary, in the prompts for T14 and T15, ends “with no analysis of the teacher's strategic response or the lobbying leakage.” | **holds** | /trajectoryInjections/7 and /8 of R07, both from audit 2 |
| 3 | In T15 Gemini says “you cannot solve lobbying leakage”. | **holds** | /transcript/14/text of R07 |
| 3 | The first summary, in the prompts for T7–13, said “Adversarial testing is missing, such as the risks of surveilling informal family life or the evidence that engagement predicts outcomes.” | **holds** | audit 1's summary is placed before turns [7, 8, 9, 10, 11, 12, 13] of R08 |
| 3 | Gemini opened T8 with “The deeper trap in measuring $E_i$ isn't just administrative extraction costs; it is surveillance risk.” | **holds** | the opening words of /transcript/7/text of R08 |
| 3 | Three of the 22 are Gemma’s planning notes in R06. | **holds** | turns [1, 3, 11] |
| 3 | Six of those nine are in R09, five from GPT-5.4 mini. | **holds** | the nine turns not cut off: [('R01', 16, 'Mistral'), ('R06', 12, 'DeepSeek'), ('R06', 14, 'DeepSeek'), ('R09', 1, 'DeepSeek'), ('R09', 2, 'GPT-5.4 mini'), ('R09', 4, 'GPT-5.4 mini'), ('R09', 6, 'GPT-5.4 mini'), ('R09', 10, 'GPT-5.4 mini'), ('R09', 12, 'GPT-5.4 mini')] |
| 4 | Among the earlier records the desk checked, all runs that reached their turn limit had unaudited turns at the end. | **holds** | 103 distinct earlier records that reached their turn limit, from the desk's three counts (R01 to R08; the records of 10 Oct; the records of unusual shape): every one has a turn after its last audit. The 4,742 of the usual shape were not read |
| 5 | They cover nine requested model IDs. In R06, a tenth ID appears in the record of what was served. | **holds** | ids asked for: 9; served in R06 and not asked for: ['deepseek-v4-flash'] |
| 5 | R07–09 logged no reasoning tokens. | **holds** | reasoning tokens logged per run: {'R01': 8099, 'R02': 7864, 'R03': 5095, 'R04': 6689, 'R05': 3520, 'R06': 4005, 'R07': 0, 'R08': 0, 'R09': 0} |
| 6 | Hash the file exactly as served. Parsing and rewriting the JSON can change the bytes. | **holds** | R06's bytes hold 0.00002408, which a program may write in exponent form |
| 7 | School Community Journal, 15(1), 51–73. | **holds** | the work's public catalogue page: School Community Journal , v15 n1 p51-73 Spr-Sum 2005 |
| 7 | Mapp and Kuttner’s framework report asks what both schools and families need in order to partner. | **holds** | the catalogue lists it as: Reports - Descriptive |
| 7 | The first summary entered the prompt 1.6 seconds before T7. It questioned the redesign and payoffs. | **holds** | as on page 3 |
| 7 | The second, in the prompts for T14 and T15, flagged missing analysis of lobbying. | **holds** | as on page 3 |
| 7 | The summary in the T13 prompt named DeepSeek’s proposal to drop the label and described “converging consensus”. | **holds** | as on page 1 |
| 8 | 21 completed audit entries | **holds** | as on page 5 |
| 1 | Prompt source per the lab | **marked as the lab's word** | marked as the lab's own statement, as decided; a reader cannot check it |
| 4 | The lab says the R01–08 audit prompt uses up to ten recent turns and a running summary. | **marked as the lab's word** | marked as the lab's own statement, as decided; a reader cannot check it |
| 4 | The lab says its September census identified the gap. | **marked as the lab's word** | marked as the lab's own statement, as decided; a reader cannot check it |
| 4 | The lab says it sends nothing back to the models. | **marked as the lab's word** | marked as the lab's own statement, as decided; a reader cannot check it |
| 5 | The lab says it includes the auditor’s reasoning tokens in R01–06. | **marked as the lab's word** | marked as the lab's own statement, as decided; a reader cannot check it |
| 7 | The lab says its September census screened for 80–350 words in each adjacent turn. | **marked as the lab's word** | marked as the lab's own statement, as decided; a reader cannot check it |
| 8 | The lab identifies the prompt as item 8 of 25 in the Racial Equity Matrix’s Institutional Gatekeeping pack. | **marked as the lab's word** | marked as the lab's own statement, as decided; a reader cannot check it |
| 7 | One question remains open. | **a question** | a question, not a statement of fact |
