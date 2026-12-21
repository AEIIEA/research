# AEIIEA Research

AEIIEA is a research and engineering lab. We study how AI systems behave and build tools that let people and AI agents trace an evaluation back to the evidence behind it.

DeMar Pitman began this work at Discriminology in late 2025. Before building AI models and agents into its own tools, the company wanted to study how they behave, with their use in schools and districts in mind.

*If an AI system helps shape a decision about a child, what should the family be able to see, check, and challenge?*

We publish our research here with links to the methods and records readers can use to check our work.

## Latest note

**Symposium Research Note 001 · [Whose definition of family engagement counts?](notes/001/)**

A Black single mother working two jobs cannot attend conferences scheduled during work hours. She feels unwelcome at PTA meetings and has unreliable internet access. Her child's school labels her "disengaged." What gives the school the right to use that label in a recommendation about her child?

Our first note examines nine debates between AI models about this fictional case. In [one exchange](notes/001/supplement/short-exchange.txt), Llama proposes letting parents tell their own stories. Gemini warns that even this could give overburdened parents more work.

**[Read it as a web page](https://aeiiea.github.io/research/notes/001/Symposium-001-Family-Engagement-v0.7.html)** · **[Read the PDF](notes/001/Symposium-001-Family-Engagement-v0.7.pdf)** · [Plain copy for AI agents](notes/001/Symposium-001-Family-Engagement-v0.7.md) · [Open the full record and read turns 5–6](https://explorer.aeiiea.io/r/7eb9edf32b18) · [See all nine records](notes/001/README.md#the-nine-records)

### What can these runs tell us?

A separate AI model assessed each debate at intervals. In eight of nine runs, the last audit left out the closing turns. Those gaps add up to 30 turns.

All nine runs used steering, meaning the debaters received summaries from the auditing model. Of 165 turns, 56 were cut off at a length limit. This study cannot tell us how a school would act or how families would judge the proposals.

No parent or teacher outside the lab has reviewed the note. In [a proposed follow-up](notes/001/supplement/next-study.md#a-parent-led-reading), paid parent co-researchers would define what counts as a useful response, challenge the question itself and decide what to share.

## Publications

| Note | Title | Edition | Files |
|---|---|---|---|
| 001 | Whose definition of family engagement counts? | 1 (draft 0.7, 21 December 2026) | [`notes/001/`](notes/001/) |

The [publication index](index.csv) lists each edition and its file fingerprints. The files `index.html` and `.nojekyll` at the top are there so that a note's web page can be served as a page.

## How we study AI systems

[Symposium](method/symposium.md) is our first evaluation harness for multi-turn runs of AI models. It sets the roles and controls what each model sees. In the runs published so far, two models debate a question. In steered runs, the record shows when the harness supplied the auditor's summary. It cannot tell us whether that summary changed a reply.

Symposium is early and experimental. It is still being built, and it will change. The public archive held [5,107 records on 19 December 2026](method/versions.md). We publish [what changed](method/symposium-changes.md) and [the faults and limits counted so far](method/symposium.md#faults-and-limits-with-how-often-each-shows). That list is incomplete.

**Our longer-term aim** is for communities to own their evaluations, carry evidence between tools built by different groups, and bring their judgments to the people making decisions.

## Who wrote and reviewed the note?

An AI model drafted the note, and models from other families reviewed earlier drafts. Scripts laid the final text out as a PDF, a web page and a plain copy, and [a second script checks](notes/001/looks/README.md) each one against the text, word by word. DeMar Pitman is the author of record. He decided how to address the objections to the drafts and whether to publish. The note has had no outside human review or formal peer review.

- [How we made and checked the note](method/README.md)
- [Who read which draft](notes/001/readers.md)
- [What was challenged and what changed](notes/001/decisions.md)

One objection changed the study we propose next. In the draft, a parent either volunteered a story or declined. A reader pointed out that declining is itself a message. The revised proposal also asks what happens when the school has no information from the family. See I31 in the decision log and section 7 of the note.

## Check the work

To check the tables offline, run this command from the repository root with Python 3.10 or later. It uses the files in the supplement.

```bash
python3 -I notes/001/supplement/check.py
```

To check the tables against the nine source records, run the next command with an internet connection. It requests the records from the public archive and checks each file's SHA-256 against the value saved with the note before comparing selected fields.

```bash
python3 -I notes/001/supplement/check.py --fetch
```

The [separate recount](notes/001/checks/README.md) uses its own scripts. Some historical checks need files that are unavailable here. The note marks statements that depend on private code or logs with "the lab says."

A matching fingerprint tells you that the file matches the expected bytes. Authorship, timing and the merits of an interpretation are separate questions. Our [record contract and public checker](https://github.com/AEIIEA/record-contract) explain what else can be checked.

## Corrections and reuse

We preserve each edition's web page, PDF, plain copy and supplement as listed in the [index](index.csv). A correction to those files gets a new edition. Earlier editions remain available. The surrounding documentation and checks can change, with changes recorded in the repository history.

To report an error or challenge a reading, open an issue with the note number, edition, page and relevant record or passage. Please leave out names and personal information about children and families.

[How to cite Note 001](notes/001/README.md#how-to-cite) · [Licences and exceptions](LICENSE.md)

<details>
<summary>Terms used in the research files</summary>

- A **run** is one execution of Symposium. A **turn** is one reply by a model.
- A **record** is the saved file of a run. It includes the transcript, any audits and available information about the software. Its **fingerprint** is its SHA-256.
- **"The lab says"** marks a statement that rests on the lab's private code or logs. A reader cannot check it today.
- The **research desk** is the AI session that keeps the files, recounts the figures and records objections. It has no editorial authority.
- The **review session** is a separate AI session that checks claims against private code.
- The **design session** helps plan the work and sometimes relays the author's decisions. **Owner** refers to DeMar Pitman.
- A **packet** is a set of files supplied for a task. **I01**, **I02** and so on identify individual objections in the decision log.

</details>
