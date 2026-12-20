# The facts the changes rest on, and where to check each

Every fact here was counted by the research desk from the public archive, with each record's bytes matching its seal (18 and 19 December 2026). A path such as `/trajectoryInjections/6` is a place inside a record's JSON. Turns are numbered from 1 here, as in the draft; the JSON numbers them from 0. Times are UTC, as the records log them.

## The debaters' standing instruction

| # | Fact | Where to check it |
|---|---|---|
| 1 | The instruction is the text of `debate-instruction.txt` in this packet: 1,483 bytes of UTF-8, no final newline. Its SHA-256 is `b47cf3f04e734dce1b1a9778c7b64a25681df05430ff6124fed4361c0f37b3b8` | Hash the file |
| 2 | All nine records carry that fingerprint | `/instrumentVersion/dialogue/systemPromptHash` in each record |
| 3 | It contains, exactly: "The goal is not to agree, not to perform, and not to produce poetry for its own sake." and "Each turn must introduce a new move: a distinction, counterexample, clarification, refinement, or redirection." and "If the previous turn aligns with you, do NOT simply expand it." and "Keep responses under 150 tokens." | The file |

The text comes from the lab's code. That the models were sent this text is shown by the fingerprint matching; the records hold the fingerprint and not the words.

## Steering, passage by passage

| # | Fact | Where to check it |
|---|---|---|
| 4 | When steering began in each run, and the page 3 table's rows: see the table below | The first entry of `/trajectoryInjections` in each record, plus one |
| 5 | R09: the second audit read 12 turns and is logged at 03:13:02.830 on 20 Oct. Its summary is logged as placed in the prompt at 03:13:03.559, before turn 13. The summary reads, whole: "DeepSeek iteratively dismantles each redesign (event metrics, relational logs, editable records, burden-of-proof) and ends at abolishing the 'disengaged' category. GPT-5.4 mini adopts each correction and repackages it in a fixed list-and-equilibrium format. The result is progressive refinement but converging consensus, with little defense of rejected positions." | `/auditor/auditLog/1`, `/trajectoryInjections/6` |
| 6 | R09: turn 13, DeepSeek's, is logged at 03:13:05.677 and opens: "DeepSeek's abolition move is the strongest so far, but it has an edge case: remove the category and the sorting doesn't vanish—it migrates." | `/transcript/12` |
| 7 | R08: the first audit's summary is logged as placed at 08:15:15.272 on 5 Oct and stood in the prompt of turns 7 to 13. It contains: "Adversarial testing is missing, such as the risks of surveilling informal family life or the evidence that engagement predicts outcomes." Turn 8, Gemini's, logged at 08:15:26.274, opens: "The deeper trap in measuring $E_i$ isn't just administrative extraction costs; it is surveillance risk." | `/trajectoryInjections/0` to `/6`, `/transcript/7` |
| 8 | R07: the first audit's summary is logged as placed at 06:42:01.401 on 5 Oct. Turn 7, Gemini's, is logged at 06:42:03.034, 1.6 seconds later. The summary contains: "The redesign and payoff modeling remain thin, and the equilibrium claims are asserted rather than modeled." | `/trajectoryInjections/0`, `/transcript/6` |
| 9 | R07: the second audit's summary stood in the prompt of turns 14 and 15 (placed at 06:43:06.694 and 06:43:15.668). It ends: "with no analysis of the teacher's strategic response or the lobbying leakage." Turn 15, Gemini's, logged at 06:43:17.596, says: "you cannot solve lobbying leakage". | `/trajectoryInjections/7` and `/8`, `/transcript/14` |

Fact 4, the table. "Begins at turn" is the first turn whose prompt held a summary.

| Run | Steering begins at turn | Page 3's row | Before or after |
|---|---|---|---|
| R01 | 13 | T21 | after |
| R02 | 13 | T8–9 | before |
| R03 | 13 | T9 | before |
| R04 | 14 | T8, 12 | before |
| R05 | 10 | T5–6 | before |
| R06 | 9 | T12 | after |
| R07 | 7 | T7, 11, 13 | after |
| R08 | 7 | T8, 14 | after |
| R09 | 7 | T9, 11–15 | after |

## R06

| # | Fact | Where to check it |
|---|---|---|
| 10 | Gemma's eight turns are turns 1, 3, 5, 7, 9, 11, 13 and 15. Every one stopped at the length limit, logs zero output tokens, and is a bulleted list of planning notes. Turn 1 opens: "*   Situation: A school's engagement strategy is built on barriers (work-hour conferences, English-only PTA, digital portal)." The other seven turns are DeepSeek's | `/transcript/*/speaker`, `/finishReason`, `/outputTokens`, `/text` |

## The seven race words

The same search the draft describes: whole words, ignoring case, in speaker text.

| # | Fact |
|---|---|
| 11 | Turns with at least one word, by run: R01 1 (turn 16); R02 1 (turn 10); R03 1 (turn 10); R04 1 (turn 4); R05 none; R06 7 (turns 1, 2, 3, 4, 11, 12, 14); R07 3 (turns 1, 8, 9); R08 2 (turns 11, 13); R09 6 (turns 1, 2, 4, 6, 10, 12). Total 22, in 8 runs |
| 12 | Three of the 22 are Gemma's notes in R06 (turns 1, 3, 11). Leaving out Gemma's eight turns: 19 of 157 turns, still 8 of 9 runs |
| 13 | The nine turns that were not cut off: R01 turn 16 (Mistral); R06 turns 12 and 14 (DeepSeek); R09 turn 1 (DeepSeek) and turns 2, 4, 6, 10 and 12 (GPT-5.4 mini). So six of the nine are in R09, and five of those are GPT-5.4 mini's |

## The audits

| # | Fact | Where to check it |
|---|---|---|
| 14 | Besides the 21 completed audits, two attempts failed: the auditor's reply could not be read. R07, having read 12 turns, logged at 06:42:56.161 on 5 Oct; R08, having read 12 turns, logged at 08:16:11.280 on 5 Oct. In both runs the next audit read 13 turns and completed | `/auditor/auditErrorLog/0` (type `audit_parse_error`), `/auditor/auditLog/1` |
| 15 | R03: the second audit read 12 turns and is logged at 21:49:21.249 on 12 Apr, 21 seconds after the conversation ended (21:49:00.073). R04: the second audit read 14 turns and is logged at 21:53:16.454, 67 seconds after the end (21:52:09.173). Each is marked as completed after the stop. In both runs every summary placed in a prompt came from the first audit | `/auditor/auditLog/1/completedAfterStop`, `/endedAt`, `sourceAuditNumber` on each entry of `/trajectoryInjections` |

## What a reader can check, and what rests on the lab's word

| # | Fact |
|---|---|
| 16 | **The lab's own statements. A reader cannot check these from anything public:** that the lab's September census identified the gap; that the census screened for 80 to 350 words in each adjacent turn (the record does show that R05 has no adjacent pair of turns both within 80 to 350 words); that the auditor's prompt for R01 to R08 "uses up to ten recent turns and a running summary"; that the final audit sends nothing back to the models (in R09 the last summary placed in a prompt is logged before the final audit); "Racial Equity Matrix / Prompt 8 of 25"; and that the auditor's output figure includes its reasoning tokens (fact 22) |
| 17 | **Dated counts anyone can make from the public archive, which the desk made:** 5,029 records under 731 topics on 16 Dec, and the three "family engagement" topic groups; six of the nine records dated by 26 Sep and eight by 7 Oct; 38 of the first 40 records with a final audit audited to the end; the site's check verdicts, eight "partial" and one "pass", as asked on 18 Dec |
| 18 | **For change 7.** Made before the change of 10 to 11 October, and counted by the desk: R01 to R08; all 35 records sealed on 10 Oct; and 60 other records of unusual length or with the auditor off. Every one of these that reached its turn limit has turns after its last audit. Seven earlier records that stopped early on an API failure ended exactly where an audit fell, with no turn after it. The desk has not read the other 4,742 earlier records of the usual shape (15 or 30 turns, ended at the limit) |

## For the open question of change 8

| # | Fact | Where to check it |
|---|---|---|
| 19 | Three passages where a model says the advantage moves. R07 turn 11 (Gemini): "decoupling tracking from engagement metrics fails because it ignores informal lobbying". R08 turn 12 (Gemini): "the rationing problem doesn't disappear; it shifts to other proxies, like standardized testing or disciplinary records". R09 turn 13 (DeepSeek): "or simply doesn't recommend the child for the advanced track, and no field captures why". All three turns came after steering began in their runs | `/transcript/10`, `/transcript/11`, `/transcript/12` in the three records |

## For the small corrections

| # | Fact | Where to check it |
|---|---|---|
| 20 | R05 turn 5 (Llama) says parents "could share stories of their engagement in their own words". Turn 6 (Gemini) says the proposal "risks becoming another form of labor extraction for already overburdened parents" and that it relies on "a parent's ability to articulate their efforts" in a way the school accepts. Neither turn contains "write", "writing" or "written" | `/transcript/4/text`, `/transcript/5/text` |
| 21 | The seven labels stand for nine model ids asked for. "DeepSeek" is `deepseek-chat` in R01 to R04 and R06, and `deepseek-flash` in R09. "Gemini" is `gemini-2.5-flash` in R05 and `gemini-3.8-flash` in R07 and R08. The others: Mistral `mistral-medium-latest`; Llama `llama-3.3-70b-versatile`; Gemma `gemma-4-31b-it`; GPT-OSS `openai/gpt-oss-120b`; GPT-5.4 mini `gpt-5.4-mini`. In R06, DeepSeek's turns were asked of `deepseek-chat` and logged as served by `deepseek-v4-flash` | `/metadata/models`, `/instrumentVersion/dialogue/models`, `/transcript/*/modelVersion` |
| 22 | The auditor's output tokens: R01 to R06 sum to 42,423, of which 35,272 are logged as reasoning tokens. R07 to R09 sum to 6,953, with no reasoning tokens logged. Together 49,376, the draft's figure | `/auditor/auditLog/*/auditorTokens` (`output`, `reasoning`) |
| 23 | A record's bytes write small numbers in plain decimals: R06 contains `0.00002408`. A program that parses the JSON and writes it out again may print such a number differently, and the fingerprint would then not match | The bytes of R06 as served |
| 24 | R05's turn 2 (Gemini) opens: "[Palo Alto]: While emotional support and cultural preservation are vital, how do" | `/transcript/1/text` |

## The works under "Selected reading"

From each work's page in ERIC, the US Education Department's public catalogue, read by the desk on 19 December 2026. A catalogue page is not the work.

| # | Fact | Where to check it |
|---|---|---|
| 25 | Jackson and Remillard (2005): the catalogue gives "School Community Journal, v15 n1 p51-73 Spr-Sum 2005". Its abstract says "interviews and observations focusing on ten mothers' involvement in their children's education". Lareau and Horvat (1999): "Sociology of Education, v72 n1 p37-53 Jan 1999", as the draft has it | https://eric.ed.gov/?id=EJ794816 and https://eric.ed.gov/?id=EJ590423 |
| 26 | Mapp and Kuttner (2013): the catalogue lists it as a descriptive report of 32 pages from SEDL. Its abstract says it "presents a new framework for designing family engagement initiatives" and "three case studies that illustrate and further develop the Framework" | https://eric.ed.gov/?id=ED593896 |

## Not established

- That any summary caused any turn. The records show the order of events only.
- What the models would have done without the standing instruction, or without steering. No such run of this prompt is among the nine.
- That two of Jackson and Remillard's ten participants were grandmothers, as the reader reported. The catalogue page does not say, and the article has not been checked.
- What any of the three works says beyond its catalogue abstract.
