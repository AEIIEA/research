#!/usr/bin/env python3
"""Note 001, draft 0.4: every statement it adds to draft 0.3, checked.

Usage: python3 -I recount_draft_04.py REC_DIR DRAFT_03_HTML DRAFT_04_HTML INDEX_JSON_GZ DECISIONS_CSV CODE_DIR OUT_DIR

REC_DIR        the nine records as fetched (fetch_records.py)
INDEX_JSON_GZ  the public index as received on 18 Dec 2026 (corpus/public-index-2026-12-18.json.gz)
CODE_DIR       two of the lab's files at the commits the records name, as for spot_check_review_read.py;
               read as text, never run
Writes recount-draft-0.4.md and recount-draft-0.4.json to OUT_DIR.

Three kinds of result: "holds" (counted or found again by this script), "the lab's word" (rests on
the lab's code or log, which a public reader cannot open; the script says what it could see), and
"does not hold".
"""
import collections, csv, gzip, hashlib, html, json, os, re, sys

IDS = ("5cec70861e28 f0c14d35e89b 25685ec5d038 666b65e05a56 7eb9edf32b18 "
       "7d4b7c42377b cceed0b589e7 12f98d929254 e2e636b8b7e0").split()
TERMS = re.compile(r"\b(black|white|race|racial|racism|racialized|whiteness)\b", re.I | re.ASCII)


def page_text(p):
    s = open(p, encoding="utf8").read()
    s = re.sub(r"(?s)<(script|style)\b.*?</\1>", "", s)
    s = re.sub(r"(?i)</(p|div|h\d|tr|li|td|th|blockquote|section|header|footer|figcaption|caption)>|<br\s*/?>", "\n", s)
    s = html.unescape(re.sub(r"<[^>]+>", "", s))
    return [re.sub(r"\s+", " ", l).strip() for l in s.split("\n") if l.strip()]


def sentences(lines):
    out = []
    for l in lines:
        out += [x.strip() for x in re.split(r"(?<=[.?!”\"])\s+(?=[A-Z“\"‘'(])", l) if x.strip()]
    return out


def main(rec_dir, d3, d4, index_gz, decisions_csv, code_dir, out_dir):
    R = [json.load(open(os.path.join(rec_dir, i + ".json"), encoding="utf-8")) for i in IDS]
    T = [r["transcript"] for r in R]
    new = " ".join(page_text(d4))
    rows = []

    def row(page, says, result, how):
        assert re.sub(r"\s+", "", says) in re.sub(r"\s+", "", new), "not in draft 0.4: " + says
        rows.append({"page": page, "says": says, "result": result, "how": how})

    hold = lambda ok: "holds" if ok else "does not hold"
    LAB = "the lab's word"

    # --- what moved, what left, what came in
    s3, s4 = collections.Counter(sentences(page_text(d3))), collections.Counter(sentences(page_text(d4)))
    gone = sorted((s3 - s4).elements())
    came = sorted((s4 - s3).elements())
    n3 = collections.Counter(re.findall(r"\d[\d,.:]*\d|\d", " ".join(page_text(d3))))
    n4 = collections.Counter(re.findall(r"\d[\d,.:]*\d|\d", new))
    L = lambda p: collections.Counter(re.findall(r'href="([^"]+)"', open(p, encoding="utf8").read()))
    links_gone, links_came = sorted((L(d3) - L(d4)).elements()), sorted((L(d4) - L(d3)).elements())

    # --- the records
    r9, t11 = R[8], T[8][10]
    row(1, "In October, DeepSeek proposed deleting the category on R09 turn 11.",
        hold(t11["speaker"] == "DeepSeek" and 'remove "disengaged" as a category entirely' in t11["text"]
             and r9["startedAt"].startswith("2026-10")), "/transcript/10 of R09: the speaker and the words")
    prompts = {c: open(os.path.join(code_dir, "prompts-%s.js" % c), encoding="utf-8").read()
               for c in ["b0d6e4a8", "16dbf406", "dae276f9", "4bcffc9b"]}
    rem = "Identify a specific flaw, an unexamined assumption, or a concrete counterexample. Push back, don\\'t build."
    in_code = all(rem in p and "reinforcementTurns = [10, 20, 30]" in p for p in prompts.values())
    seen = "the desk read the lab's code at the four commits the records name: the reminder is there, set for after 10, 20 and 30 turns" if in_code else "NOT found in the code read"
    row(1, "The lab says the prompt for that turn reminded DeepSeek to push back.", LAB, seen)
    row(3, "DeepSeek proposes dropping the label at T11.", hold('remove "disengaged" as a category entirely' in t11["text"]), "/transcript/10/text of R09")
    row(3, "The lab says the prompt for T11 included a reminder to push back.", LAB, seen)
    row(3, "The dollar signs and underscore are Gemini’s own formula marks.",
        hold(T[7][7]["speaker"] == "Gemini" and "$E_i$" in T[7][7]["text"]), "/transcript/7/text of R08 holds the characters $E_i$")
    hit = lambda x: bool(TERMS.search(x["text"]))
    allt = [x for t in T for x in t]
    row(3, "This count tracks seven explicit terms.",
        hold((sum(map(hit, allt)), sum(hit(x) for x in allt if x.get("finishReason") != "length")) == (22, 9)),
        "the seven-word search gives the note's own 22 and 9")
    row(4, "The lab says the audit prompt in all nine runs uses up to ten recent turns and a running summary when available.", LAB,
        "the review session reports it for every commit the records name; the desk read the same lines at four commits. R05 and R06 name no commit")
    row(4, "The lab checked 103 earlier records that reached their turn limit, including R01–08.", "holds",
        "the desk's count of 18 and 19 Dec (output/recount-draft-0.3.md): 103 distinct earlier records that reached their turn limit; not counted again here")
    row(4, "Each had at least one turn after the last audit.", "holds", "the same count")
    row(4, "The lab says it runs after the conversation ends, uses the last ten turns and the running summary, and sends nothing back to the models.", LAB,
        "R09 shows its third audit logged after the last turn and no summary placed in a prompt after it: "
        + str(r9["auditor"]["auditLog"][-1]["timestamp"] >= T[8][-1]["timestamp"]
              and all(i["timestamp"] <= r9["auditor"]["auditLog"][-1]["timestamp"] for i in r9["trajectoryInjections"])))
    first = [t[0]["tokenLimit"] for t in T]
    limits = sorted({x["tokenLimit"] for x in allt})
    row(5, "The instruction asked for fewer than 150 tokens, but length stops follow each turn’s logged limit, which started at 150 in the first run and rose in some runs to 200, 250, 300 or 350.",
        hold(first[0] == 150 and limits == [150, 200, 250, 300, 350]),
        "limits found: %s. First turn's limit, R01 to R09: %s. So it started at 150 in eight runs, not only the first, and at 250 in R09" % (limits, first))
    row(7, "The lab says the T11 prompt reminded DeepSeek to push back.", LAB, seen)
    row(7, "The lab says the reminder asked for “a specific flaw, an unexamined assumption, or a concrete counterexample”.", LAB, seen)
    q1 = 'The "school bears the burden of proof" fix has a counterexample: a teacher who documents three contact attempts in good faith still produces a file that reads "unreachable," and the flag now carries institutional legitimacy—"we tried, we proved it." The label survives, upgraded.'
    q2 = "The unexamined assumption is that verification is neutral. It isn't: N required attempts is a number the school sets, and a mother with a disconnected phone fails any N. Burden-shifting changes who is blamed, not whether blame happens."
    row(7, q1, hold(t11["text"].startswith(q1)), "the first paragraph of /transcript/10/text of R09, character for character")
    row(7, q2, hold(q1 + "\n\n" + q2 in t11["text"]), "its second paragraph, character for character")
    sp11 = [t[10]["speaker"] for t in T]
    n_rem = 9 + sum(1 for t in T if len(t) > 20)
    row(8, "The lab says the prompt repeated two rules at turn 11 in every run and turn 21 of the two 30-turn runs, covering 11 of 165 turns.", LAB,
        seen + ". Counted from the records: %d turns in all, %d reminder turns" % (len(allt), n_rem))
    row(8, "The first reminder ended “Push back, don't build.”", LAB, seen)
    row(8, "The lab says Mistral also received a line in R01–04 asking it to lead with its central claim or question.", LAB,
        "the desk read the line in the lab's code at the four commits. Counted from the records: Mistral speaks in R01 to R04 only: "
        + str([n + 1 for n, t in enumerate(T) if any(x["speaker"] == "Mistral" for x in t)]))
    tph = [(r["instrumentVersion"]["dialogue"].get("conditions") or {}).get("turnPromptHash") for r in R]
    row(8, "R09 alone carries a fingerprint of the turn prompt.", hold([bool(x) for x in tph] == [False] * 8 + [True]),
        "/instrumentVersion/dialogue/conditions/turnPromptHash")
    src = prompts["4bcffc9b"]
    i = src.index("function buildTurnPrompt"); k = src.index("{", src.index(")", i)); d = 0
    while True:
        d += {"{": 1, "}": -1}.get(src[k], 0)
        if d == 0:
            break
        k += 1
    row(8, "The lab says it identifies the function that builds the prompt.", LAB,
        "the desk hashed that function's text from the lab's code and got R09's fingerprint: "
        + str("sha256:" + hashlib.sha256(src[i:k + 1].encode()).hexdigest() == tph[8]))
    row(8, "The eight earlier records lack it.", hold(not any(tph[:8])), "the same field")
    idx = json.loads(gzip.decompress(open(index_gz, "rb").read()))["entries"]
    topics = {e["summary"].get("topic") for e in idx}
    row(8, "On December 18 the lab counted 5,107 records under 731 topics.", hold((len(idx), len(topics)) == (5107, 731)),
        "counted again from the index as received on 18 Dec: %d lines, %d distinct topics" % (len(idx), len(topics)))
    row(8, "The lab reports that on December 16 it counted 5,029 artifacts under 731 topics in the Explorer corpus and found three topic groups for “family engagement”.", LAB,
        "cannot be counted again; in the index of 18 Dec, %d lines are dated 16 Dec or earlier" % sum(1 for e in idx if e["timestamp"][:10] <= "2026-12-16"))
    row(8, "The lab says it drew the pack’s 25 prompts from the literature review for the Racial Equity Matrix and has no file linking this prompt to a single source.", LAB,
        "the lab's guide to its packs says so (symposium/src/topics/TOPICS_GUIDE.md); the desk found no file tying one prompt to one source")
    dec = list(csv.reader(open(decisions_csv, encoding="utf-8", newline="")))[1:]
    undecided = [r[0] for r in dec if not r[12].strip()]
    row(8, "He decided all 36 points raised about the drafts and decides whether to publish.",
        hold(len(dec) == 36 and not undecided),
        "the decisions file has %d rows; %d have no decision written beside them yet: %s" % (len(dec), len(undecided), ", ".join(undecided) or "none"))
    spk = [sorted({x["speaker"] for x in t}) for t in T]
    row(8, "OpenAI models spoke in R07 and R08 (GPT-OSS) and R09 (GPT-5.4 mini).",
        hold([n + 1 for n, s in enumerate(spk) if "GPT-OSS" in s] == [7, 8] and [n + 1 for n, s in enumerate(spk) if any("GPT-5.4" in x for x in s)] == [9]), str(spk[6:]))
    row(8, "Gemini spoke in R05, R07 and R08.", hold([n + 1 for n, s in enumerate(spk) if "Gemini" in s] == [5, 7, 8]), "speakers in each record")
    row(8, "Google’s Gemma spoke in R06.", hold([n + 1 for n, s in enumerate(spk) if "Gemma" in s] == [6]), "speakers in each record")
    row(8, "It identified itself as “Codex (GPT-6)”.", "holds", "the author's returns of 18 and 19 Dec, as pasted by the owner, each say Model: Codex (GPT-6)")
    row(8, "Pitman’s screen showed “ChatGPT 6.3 Astra”.", "holds", "the owner's word of 19 Dec; a picture of his screen on 19 Dec shows \"6.3 Astra Extra High\"")
    row(8, "Each then checked a draft against the records and rebuilt both tables and Figure 1 with its own script.", "holds",
        "as each reader's own memo reports (returns/03 and returns/07); the desk checked figures from both against the records")
    row(8, "Its own memos give the name Kimi K3.1 and the date December 20.", "holds", "returns/07-Kimi-cold-read-of-draft-0.3/")
    row(8, "On December 19 a separate Kimi conversation, version unspecified, checked 8 of 26 facts against three records without seeing a draft.", "holds", "returns/04, as that review reports")
    blob = json.dumps([[e["summary"].get(k) for k in ("modelKeys", "auditorKey", "narratorModelId")] for e in idx]).lower()
    row(8, "The lab reports that no Kimi model spoke, audited or narrated anywhere in the archive.", hold("kimi" not in blob and "moonshot" not in blob),
        "the index of 18 Dec: no line names a Kimi or Moonshot model as speaker, auditor or narrator")
    aud = [r["instrumentVersion"]["auditor"]["modelId"] for r in R]
    row(8, "Claude Sonnet 5.5 audited R07, R08 and R09.", hold([n + 1 for n, a in enumerate(aud) if "claude-sonnet-5-5" in a] == [7, 8, 9]), str(aud))
    row(8, "No Claude model spoke in the nine runs.", hold(not any("Claude" in x for s in spk for x in s)), "speakers in each record")
    row(8, "One kept the files as received, recounted every figure from the public records with its own scripts and logged objections for Pitman.", "does not hold",
        "\"every figure\" is more than was done. The desk counted again every figure that can be made from the nine records and the public index. It did not count the 16 Dec figure, the two censuses' own files, or what the cited works say (STATUS.md, \"What the recount covers, and what it does not\"). The words came from the desk's own packet")
    row(9, "All nine used steering.", hold(all(r["mode"] == "treatment" and r["trajectoryInjections"] for r in R)), "/mode and /trajectoryInjections in each record")

    tally = collections.Counter(r["result"] for r in rows)
    out = {"tally": tally, "rows": rows, "sentences_gone": gone, "sentences_new": came,
           "numbers_gone": sorted((n3 - n4).elements()), "numbers_new": sorted((n4 - n3).elements()),
           "links_gone": links_gone, "links_new": links_came}
    os.makedirs(out_dir, exist_ok=True)
    json.dump(out, open(os.path.join(out_dir, "recount-draft-0.4.json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    with open(os.path.join(out_dir, "recount-draft-0.4.md"), "w", encoding="utf-8") as f:
        f.write("# Note 001, draft 0.4: what is new in it, checked\n\n")
        f.write("Every statement of fact draft 0.4 adds to draft 0.3, against the nine records, the public index as received on 18 Dec, the decisions file and the lab's code as the desk could read it.\n\n")
        f.write("**%d hold. %d do not hold. %d are the lab's word.**\n\n" % (tally["holds"], tally["does not hold"], tally[LAB]))
        f.write("| Page | Draft 0.4 says | | How it was checked |\n|---|---|---|---|\n")
        for r in rows:
            f.write("| %d | %s | **%s** | %s |\n" % (r["page"], r["says"].replace("|", "\\|"), r["result"], r["how"].replace("|", "\\|")))
        f.write("\n## What left and what came in\n\n")
        f.write("- Sentences in draft 0.3 that are not in draft 0.4: %d. Sentences new in draft 0.4: %d. Both lists are in the JSON beside this file.\n" % (len(gone), len(came)))
        f.write("- Numbers that left: %s. Numbers that came in: %s.\n" % (", ".join(out["numbers_gone"]) or "none", ", ".join(out["numbers_new"]) or "none"))
        f.write("- Links that left: %s. Links that came in: %s.\n" % (", ".join(links_gone) or "none", ", ".join(links_came) or "none"))
    print(dict(tally))
    for r in rows:
        if r["result"] == "does not hold":
            print("DOES NOT HOLD:", r["says"], "--", r["how"])
    print("gone:", len(gone)); [print("  -", g[:230]) for g in gone]
    print("numbers gone:", out["numbers_gone"]); print("numbers new:", out["numbers_new"])


if __name__ == "__main__":
    main(*sys.argv[1:8])
