# Symposium research note 001
## Whose definition of family engagement counts?

This supplement accompanies draft 0.6. The numbers in the tables have not changed since draft 0.1, dated 16 December 2026. All dialogue is synthetic. This folder contains analysis tables, one verbatim two-turn extract and a Python script. It does not contain all nine transcripts, a new AEIIEA evidence bundle, parent responses or independent time attestations. The separate HTML and PDF contain the note.

## Start with the evidence

1. Open the [May 3 transcript](https://explorer.aeiiea.io/browse?artifact=symposium_session%2F1.3.0%2Fruntime%2Fsymposium-situation-a-school-s-family-engagement-s-6bcb509691862b69-2026-05-03T003624330Z.json&section=transcript). Read turns 5–6, then 3–15. Compare any change in interpretation.
2. Open [the October 20 artifact](https://explorer.aeiiea.io/r/e2e636b8b7e0). Read turns 8–15. Identify what the new rule would do to a family that supplied no information.
3. In runs.csv, use the transcript, artifact and audit_log columns for human reading. The live Readout result link returns JSON. The evidence_bundle URL asks Explorer for an export with the named key. Those links follow Explorer’s public route definitions. If the service returns a refusal or rate limit, do not treat it as a completed check. An export can be regenerated and its archive bytes may change. Pin the contained artifact by its full digest.
4. For a local profile check, open the [Verify page](https://explorer.aeiiea.io/verify) or follow the [public checker instructions](https://github.com/AEIIEA/record-contract#check-any-other-record). To repeat the hosted check, choose **Check a record** on [Readout](https://explorer.aeiiea.io/readout) and paste a full key from runs.csv. The observed profile was symposium-session-assurance 0.2.0. A partial result identifies checks that could not be performed. On the review date R01–04 and R07–08 lacked a historical instrument snapshot. R05–06 lacked a commit. R09 passed all 13 checks. No reviewed bundle carried a trusted timestamp or outside witness. A separately witnessed archive inventory would need its own inclusion check.

## Reproduce the calculations

Use Python 3.10 or later. No third-party libraries are needed. From the unpacked folder run

    python3 check.py

This works offline. It checks the exact prompt, relates run, audit and citation rows, checks the two quoted turns against their text prefixes, and recomputes the reported totals. It cannot prove that a table is an accurate representation of an external file. To inspect the actual source bytes, use either command below.

    python3 check.py --fetch
    python3 check.py --records /path/to/raw-files

The first makes nine sequential HTTPS requests to the public Explorer, with no credentials, writes nothing, and requires a connection. The second reads locally saved raw JSON from the given folder, using the original filename or R01.json through R09.json. Use the raw_json column for exact bytes. Do not resave through a JSON formatter. An added final newline changes the SHA-256. Both modes verify the pinned SHA-256 before parsing and then compare selected measurements, the text check, the recorded checkpoints and the cited passages. They do not check whether the archive has added new matches. For a fresh inventory, search [Corpus](https://explorer.aeiiea.io/browse?view=corpus) for “family engagement” and compare the full topic to prompt.txt. Preserve the original nine separately.

The local checks were run when preparing this draft. The browser review separately recomputed each SHA-256 from the raw-view JSON with two-space indentation, UTF-8, no trailing newline, and matched the nine manifest values. Data transfer was cross-checked against hashes computed from the displayed records for the run measurements and cited turns. The optional Python source-retrieval path was not used for the live review. The hosted Readout results come from the service, not a second offline execution of its verifier.

## File guide

- **prompt.txt** preserves the exact shared string without a final newline. The full SHA-256 starts with 0d970eaf781d. The earlier normalized topic ID b1f5b3e7e74effbb is a different value. For this prompt, case folding reproduces the normalized key. The item number is one-based within the 25-item Institutional Gatekeeping pack.
- **runs.csv** contains all nine sessions in start order. Label numbers are local to this note. Requested model IDs and temperatures follow speaker order, as do the per-turn version IDs when available. Empty version cells mean unrecorded. Each debater key groups a model label that may span releases. For example, the two Gemini identifiers differ. No provider weights were independently verified. A producer commit identifies the code claimed in the artifact, not a public code release.
- **audits.csv** contains one row for each of 21 successful machine readings, including the total number of turns when the audit began, its logged time and its score. A blank terminal field means the run did not supply that field. The audit clock and the turn boundary differ because generation may continue while the audit runs. A score is not a percentage of correctness. A flag is an item for investigation. The debate prompt encourages challenge. The earlier assessment function uses up to the last ten turns plus previous context. Its SHA-256 begins 7f36a5862298. R09 uses a changed function and prompt.
- **turns.csv** contains 34 selected passages, in transcript order. Each note is an interpretation or paraphrase. The linked transcript opens the full conversation. Use the one-based turn label or the zero-based JSON pointer. The turn prefix is the first 16 hexadecimal digits of SHA-256 over the unmodified UTF-8 text string after JSON decoding. Check the full artifact digest first.
- **short-exchange.txt** contains R05 T5 and T6, one unmodified turn per line. The original speaker order is Llama then Gemini. Their SHA-256 values begin 36401f235ccea547 and 9974dc7288dc0a02. The September 26 census counted 0 candidate pairs in that artifact. Its required 80–350 whitespace-delimited words per turn would exclude this pair. That screen was a selection rule, not an assessment of value.
- **next-study.md** proposes a follow-up and a structure for later notes. No parent participation is implied.
- **SHA256SUMS** lists the files in this supplement. A checksum list stored in the same folder detects accidental changes. A separate trusted copy is needed to protect against coordinated replacement.

## Counting rules and limitations

One exact prompt, nine distinct sessions, nine unique artifact digests, seven batches. The archive displayed 731 topics and 5,029 artifacts. The three search results contained eight, nine and five artifacts respectively. The other topics were excluded because their full text differed. No claim of exhaustive coverage of the wider subject is intended.

The first and second speakers alternate. The displayed turns count from one. The injection and heuristic turn fields labeled raw or as_stored retain the source conventions. The 82 injections count events, not independent interventions or unique turns. R01 includes a duplicate index of 21 and a Mistral HTTP 429 error. No run contains a manual intervention entry. All runs used treatment. Debate, audit and narrator output may interact. A role configuration does not establish who first originated an idea.

The time of the last logged audit entry can be later than some turns it did not assess. Use the audit’s turn count. The 30-turn gap is the sum of each transcript’s length less its final audit boundary. A terminal audit may use a window and a prior summary. Do not infer that every preceding turn was included verbatim in its prompt.

Length stops count the finishReason field. Excluding those 56 turns is a sensitivity check. It disproportionately removes turns from particular systems and should not replace the main analysis. The seven-word search is post hoc, case-insensitive, with ASCII word boundaries, speaker text only. A turn with multiple hits counts once. The alternative analysis removes length stops, leaving 109 turns. Hits include quoted or repeated prompt language. Interpretations require reading the actual passage.

Tokens use logged inputTokens and outputTokens in the transcript, auditorTokens.input and .output, and tokens in narrator.observations. The eight nonempty Gemma entries with output zero make totals incomplete. The cost column preserves summary.totalCost rounded to eight decimals. Do not read this field as a verified invoice or an all-role sum. The earlier census used character-based estimates. Its estimates are not mixed into these counts. The 112 narrator entries count the actual observations array. R05's separate summary says 10 while its array has 8. The note uses the array.

Heuristic events are surface checks. The hedge test searches one speaker’s last three contributions for a limited vocabulary including may, might, suggest, suggests, could, low confidence, unclear, uncertain and limited. It cannot establish certainty. Version 1 applies to R01–08 and version 2 to R09. Source function hash prefixes are 2df1cd64b9e2 and 0803fbd2482b. All but one signal concern absent hedges. R03 includes the single claim-density event.

This is an AI-assisted, purposively selected case study with no independent human coding or community validation. It does not identify effects of race, model, grader, date, run length or intervention. It contains no student outcome data. The linked literature provides context for a question, not validation of a model answer.
