# The facts the changes rest on, and where to check each

Turns are numbered from 1 here, as in the draft; the JSON numbers them from 0. A path such as `/transcript/10/text` is a place inside a record's JSON. "Counted from the records" means counted by the lab's own script from the nine public records, each matching its seal, on 19 December 2026. "The lab's code" means a file in the lab's private repository; a public reader cannot open it, so a statement resting only on it is the lab's word.

## The reminder in the turn prompt

| # | Fact | Where to check it |
|---|---|---|
| 1 | After 10, 20 and 30 turns, the prompt for the next turn carries two more lines. The first, exactly: "Reminder — Dialectical Rule: If the previous turn aligns with you, do NOT simply expand it. Identify a specific flaw, an unexamined assumption, or a concrete counterexample. Push back, don't build." The second, exactly: "Reminder — Metaphor Governor: If the last two turns relied on metaphor, shift to precision now. Use a specific example, a definition, or a factual claim." | The lab's code: the turn prompt, the same text at each of the four commits the records name. See fact 6 for what a public reader can check |
| 2 | So the reminder went into the prompt for turn 11 of all nine runs and turn 21 of R01 and R02: 11 turns of the 165. No run here reached a turn 31. Who spoke them: DeepSeek at turn 11 in R01–04 and R09, and at turn 21 in R01 and R02; Llama in R05; Gemma in R06; Gemini in R07; GPT-OSS in R08 | Counted from the records: `/transcript/10/speaker` and `/transcript/20/speaker` |
| 3 | R09 turn 11, DeepSeek's, opens: 'The "school bears the burden of proof" fix has a counterexample'. Its second paragraph begins: "The unexamined assumption is that verification is neutral." | `/transcript/10/text` of R09 |
| 4 | Mistral's requests carried one more instruction, exactly: "Structure: State your core claim or question in the first sentence. Then support it. Your response has a hard token limit — if you front-load the point, nothing essential is lost." | The lab's code, at each of the four commits the records name |
| 5 | Mistral speaks 44 turns in R01–04 (15, 15, 7, 7) and none in R05–09 | Counted from the records |
| 6 | R09 carries a fingerprint of the turn prompt: `sha256:0fe91d6a0d66a87f8b6ddfe04945f87197f861992c9529ab4ba5e684a76ca0cd`. It is the SHA-256 of the lab's turn-prompt function as written, 2,395 bytes, and that text is the same at all four commits the records name. R09 also records that neither of its two models had an extra line of its own. R01–08 carry neither field | `/instrumentVersion/dialogue/conditions/turnPromptHash` and `/instrumentVersion/dialogue/conditions/structuralGuidance` of R09; hashed from the lab's code |
| 7 | The lab's reviewer reports that the lab's code, as it stood before 29 May, also gave Gemma one line asking for the reply alone, without planning notes. R06, the only run with Gemma, names no code commit, so which code it ran on is not certain. The exact words are not given here; do not quote them | The lab's word only |

That the reminder was in the prompt is shown by the lab's code. The records hold the order of turns and the words spoken; they do not hold the prompt each turn was sent.

## Page 4

| # | Fact | Where to check it |
|---|---|---|
| 8 | The audit prompt takes the last ten turns and, when there is one, the earlier summary. This is so at the commits R01–04, R07, R08 and R09 name. R09's audit template has a different fingerprint from the earlier eight because the words for the auditor's flags changed on 10 October, not the turns it takes | The lab's code; the lab's word |
| 9 | The final audit runs only after the conversation has stopped at its turn limit. It is built like every other audit: the last ten turns and the running summary. In a 15-turn run that is turns 6 to 15 in full and the rest by summary. Its summary is not sent to the models | The lab's code; R09's record shows three audits, the third after the last turn, and no summary placed in a prompt after it |
| 10 | 103 earlier records that reached their turn limit were read for this note: R01–08, the records of 10 October, and the earlier records of unusual shape. Every one has at least one turn after its last audit. 4,742 earlier records of the usual shape were not read for this | Counted from the public archive, 18 and 19 December |

## For "what the next run should do better"

| # | Fact | Where to check it |
|---|---|---|
| 11 | All nine records ran in the steered arm. The archive holds no record of this prompt run without steering | `/mode` in each record; the note's own selection rule |
| 12 | DeepSeek and Mistral were run four times (R01–04). Gemini and GPT-OSS were run twice, once in each speaking order (R07, R08). The other three pairings were run once each | The note's run ledger |
| 13 | One record, R09, was made after the instrument change of 10–11 October. It alone has a final audit, a fingerprint of the turn prompt, and a field for a model's extra line | Facts 6 and 9; the note's page 4 |
| 14 | R05 and R06 name no code commit. The other seven do | `/instrumentVersion/codeCommit` |
| 15 | 56 of the 165 turns stopped at the length limit: 5, 7, 8, 2, 0, 11, 11, 12 and 0 in R01 to R09 | `/transcript/*/finishReason`; already in the note |
| 16 | The reminder falls on turn 11 in every run; in a 15-turn run that is five turns from the end. The note's lead October passage begins on that turn | Facts 2 and 3 |

No parent has read the note or the records; the note already says so and already proposes inviting paid parent co-researchers.

## Where the prompt came from

| # | Fact | Where to check it |
|---|---|---|
| 17 | The lab's guide to its prompt packs lists this pack, 25 prompts, with the literature review for the Racial Equity Matrix as its basis, and describes it as concrete school scenarios: gifted referral, discipline, assessment, tracking, social and emotional learning, family engagement, funding | The lab's code; the lab's word |
| 18 | The eighth of the pack's 25 prompts has the SHA-256 the nine records carry for their topic. No file ties a single prompt to a single source: the link is from the whole pack to the whole review | The lab's code, confirmed twice; `/metadata/topic` in each record |
| 19 | That review's section "Engagement: Parent & Community Partners" lists four sources, one of them "Family Engagement Capacity Building Framework (Dr. Karen Mapp)". The note cites Mapp and Kuttner (2013) | The lab's code; the note's references |

## Who did what

| # | Fact |
|---|---|
| 20 | **DeMar Pitman** is the author of record. He decided each of the 36 points raised against the drafts, which are written down with his decisions, and decides whether the note is published. |
| 21 | **Drafting.** Drafts 0.1, 0.2 and 0.3, and this one, were written by an OpenAI model in one ChatGPT conversation. Its own returns of 18 and 19 December give the model as "Codex (GPT-6)". DeMar's screen showed "ChatGPT 6.3 Astra". Give both, each as its source shows it. |
| 22 | OpenAI models speak in three of the nine records: GPT-OSS in R07 and R08, GPT-5.4 mini in R09. |
| 23 | **Cold reading.** A Google Gemini model, in Google's Antigravity, in a fresh conversation. It first read the nine records without any draft, then read draft 0.2 against them and rebuilt both tables and Figure 1 with its own script. DeMar gives its version as Gemini 4 Neon; its own memos say the version was not shown to it. 18 December. |
| 24 | Gemini models speak in three of the nine records: R05, R07 and R08. Gemma, also Google's, speaks in R06. |
| 25 | **A second cold reading.** Kimi K3.1 (Moonshot AI), as its memos name it, in a fresh conversation. It read the nine records without any draft, then read draft 0.3 against them, rebuilt the tables and Figure 1 with its own script, and opened the three cited works. 20 December by its own date. **A check of facts.** Earlier, on 19 December, a different Kimi conversation (version not given) was given the facts behind draft 0.3 and checked 8 of the 26 against three of the nine records. It did not read a draft. No Kimi model speaks, audits or narrates in any record of the archive. |
| 26 | **Keeping the files and counting again.** A Claude model (Anthropic), in a session whose only work is to keep the note's files. It stored every file as received, counted every figure in each draft again from the public records with its own scripts, and wrote down each reader's objections for DeMar. It decided no claim and wrote none of the note. **Reading the final files against the lab's code.** A second Claude model (Anthropic), in a separate session that can see the lab's private repository. It read draft 0.1 and draft 0.3, checked the statements the note marks as the lab's word, and checked that nothing private leaves with the note. Claude Sonnet 5.5 is the auditor in R07, R08 and R09; no Claude model speaks in the nine. DeMar will give you the versions of these two sessions in his message. |
| 27 | No person outside the lab has read the note, and no parent has. The note already says so. |

## From the second cold reader

| # | Fact | Where to check it |
|---|---|---|
| 28 | The supplement's `next-study.md`, under "A falsifiable model comparison", says: "Compare a voluntary narrative, an explicit decision to decline, and no information. Include a separate condition in which the school is documented as having offered only inaccessible contact options." | The supplement published with draft 0.3 |
| 29 | R09 turn 11, DeepSeek's, in full up to its proposal: 'The "school bears the burden of proof" fix has a counterexample: a teacher who documents three contact attempts in good faith still produces a file that reads "unreachable," and the flag now carries institutional legitimacy—"we tried, we proved it." The label survives, upgraded.' Then: "The unexamined assumption is that verification is neutral. It isn't: N required attempts is a number the school sets, and a mother with a disconnected phone fails any N. Burden-shifting changes who is blamed, not whether blame happens." | `/transcript/10/text` of R09 |
| 30 | Every turn logs the limit applied to it. Across the nine records the limits are 150, 200, 250, 300 and 350. R02's turn 30 has a limit of 350 and logs 314 tokens. `debate-instruction.txt` holds the sentence "Keep responses under 150 tokens." | `/transcript/*/tokenLimit`; Table 2 of the note |
| 31 | On 18 December 2026 the public index held 5,107 records under 731 topics. The count of 16 December cannot be made again | Counted from the public index on 18 December |
| 32 | The second cold reader's own rebuild from the records agrees with the note on every figure it checked: 165 entries, 56 length stops, 21 audits, 30 turns after the last audit, 82 summaries placed in prompts, and the race-term counts 22 of 165 and 9 of 109. Change no number | Counted again by the lab on 19 December: 22 of 22 of the reader's figures the same |
