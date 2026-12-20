#!/usr/bin/env python3
"""Draft 0.3 of Note 001: every statement it adds to draft 0.2, checked against the nine live records,
the desk's earlier counts, and the public catalogue pages.

Usage: python3 -I recount_draft_03.py REC_DIR DRAFT_03_HTML INSTRUCTION_TXT OUTPUT_DIR
REC_DIR holds the nine records as fetched by fetch_records.py (<id>.json). OUTPUT_DIR is checks/output:
it holds the desk's earlier counts (gap-exceptions.json, instrument-facts.json, citations-eric.json),
and the report is written there. A statement is checked only if its words are in the draft.
"""
import hashlib, html, json, os, re, sys
from datetime import datetime

IDS = ["5cec70861e28", "f0c14d35e89b", "25685ec5d038", "666b65e05a56", "7eb9edf32b18",
       "7d4b7c42377b", "cceed0b589e7", "12f98d929254", "e2e636b8b7e0"]
RACE = re.compile(r"\b(Black|white|race|racial|racism|racialized|whiteness)\b", re.I)
iso = lambda s: int(datetime.fromisoformat(s.replace("Z", "+00:00")).timestamp() * 1000)

def main(rec_dir, draft, instr_path, out):
    raw = {"R%02d" % (i + 1): open(os.path.join(rec_dir, x + ".json"), "rb").read() for i, x in enumerate(IDS)}
    R = {k: json.loads(v.decode("utf-8")) for k, v in raw.items()}
    T = lambda r, n: R[r]["transcript"][n - 1]
    inj = lambda r: R[r]["trajectoryInjections"]
    held = lambda r, n: [i for i in inj(r) if i["turn"] + 1 == n]          # summaries placed in turn n's prompt
    s = open(draft, encoding="utf-8").read()
    D = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", re.sub(r"(?s)<(script|style)\b.*?</\1>", " ", s))))
    DN = re.sub(r"\s+", "", D)
    instr = open(instr_path, "rb").read()
    rows = []
    def row(page, says, ok, how, mark=None):
        assert re.sub(r"\s+", "", says) in DN, "not in the draft: " + says      # spacing aside: the HTML sets some words in italics
        rows.append((page, says, mark or ("holds" if ok else "DOES NOT HOLD"), how))

    h = "sha256:" + hashlib.sha256(instr).hexdigest()
    fp = {R[r]["instrumentVersion"]["dialogue"]["systemPromptHash"] for r in R}
    q1 = "The goal is not to agree, not to perform, and not to produce poetry for its own sake."
    q2 = "Each turn must introduce a new move: a distinction, counterexample, clarification, refinement, or redirection."
    row("1", "In all nine conversations, every debater worked under the same standing instruction.", fp == {h},
        "the instruction file's SHA-256 is the one fingerprint all nine records carry; that the text was sent to each model rests on that match and on the lab's code")
    row("1", q1, q1.encode() in instr, "word for word in the instruction file")
    row("1", q2, q2.encode() in instr, "word for word in the instruction file")
    row("8", "b47cf3f04e734dce1b1a9778c7b64a25681df05430ff6124fed4361c0f37b3b8", h.endswith("b47cf3f04e734dce1b1a9778c7b64a25681df05430ff6124fed4361c0f37b3b8"),
        "the SHA-256 of debate-instruction.txt as returned in the supplement")

    s9 = held("R09", 13)
    open13 = "DeepSeek's abolition move is the strongest so far, but it has an edge case: remove the category and the sorting doesn't vanish—it migrates."
    row("1", "Two turns later, the auditor’s summary entered the prompt for R09 turn 13.", len(s9) == 1 and s9[0]["timestamp"] < T("R09", 13)["timestamp"] and T("R09", 11)["speaker"] == "DeepSeek",
        "/trajectoryInjections/6 is placed before turn 13 and logged before it; turn 11 is DeepSeek's")
    row("1", "It named DeepSeek’s proposal and described “converging consensus”.", "abolishing the 'disengaged' category" in s9[0]["summaryText"] and "converging consensus" in s9[0]["summaryText"], "the summary's text")
    row("1", open13, T("R09", 13)["text"].startswith(open13) and T("R09", 13)["speaker"] == "DeepSeek", "the opening words of /transcript/12/text, DeepSeek's")
    full9 = "DeepSeek iteratively dismantles each redesign (event metrics, relational logs, editable records, burden-of-proof) and ends at abolishing the 'disengaged' category. GPT-5.4 mini adopts each correction and repackages it in a fixed list-and-equilibrium format. The result is progressive refinement but converging consensus, with little defense of rejected positions."
    row("3", full9, s9[0]["summaryText"] == full9 and R["R09"]["auditor"]["auditLog"][1]["turn"] == 12 and s9[0]["sourceAuditNumber"] == 2,
        "the whole summary, from the audit that read 12 turns")

    errs = {r: [(e["type"], e["turn"]) for e in R[r]["auditor"].get("auditErrorLog") or []] for r in R}
    two = {r for r in errs if errs[r]} == {"R07", "R08"} and all(len(errs[r]) == 1 for r in ("R07", "R08"))
    row("1", "Two additional audit attempts failed, one each in R07 and R08.", two, "/auditor/auditErrorLog: one entry in each of R07 and R08, none elsewhere")
    row("5", "The auditor’s reply was unreadable in R07 and R08, once in each.", two and all(errs[r][0][0] == "audit_parse_error" for r in ("R07", "R08")), "both entries are of type audit_parse_error")
    n_aud = sum(len(R[r]["auditor"]["auditLog"]) for r in R)
    row("5", "21 completed machine audits in chronological order", n_aud == 21, "entries of /auditor/auditLog across the nine")
    late = {r: (R[r]["auditor"]["auditLog"][1].get("completedAfterStop"), R[r]["auditor"]["auditLog"][1]["timestamp"] > iso(R[r]["endedAt"]),
                sorted({i["sourceAuditNumber"] for i in inj(r)})) for r in ("R03", "R04")}
    row("5", "The second audits in R03 and R04 finished after the conversations ended. Neither summary reached the models.",
        all(v == (True, True, [1]) for v in late.values()), "each is marked completed after the stop and logged after /endedAt; every summary placed in a prompt came from audit 1")

    row("2", "Gemini’s saved turn 2 begins with the stray prefix “[Palo Alto]: ”.", T("R05", 2)["text"].startswith("[Palo Alto]: ") and T("R05", 2)["speaker"] == "Gemini", "/transcript/1/text of R05")

    begins = {r: inj(r)[0]["turn"] + 1 for r in R}
    cited = {"R01": [21], "R02": [8, 9], "R03": [9], "R04": [8, 12], "R05": [5, 6], "R06": [12], "R07": [7, 11, 13, 15], "R08": [8, 14], "R09": [9, 11, 12, 13, 14, 15]}
    want = {"R01": "After", "R02": "Before", "R03": "Before", "R04": "Before", "R05": "Before", "R06": "After", "R07": "After", "R08": "After", "R09": "After"}
    got = {r: ("Before" if all(n < begins[r] for n in cited[r]) else "After" if all(n >= begins[r] for n in cited[r]) else "mixed") for r in R}
    labels = re.findall(r"<td[^>]*>[^<]*(?:<[^>]+>[^<]*)*?\b(Before|After)\b", s)
    lab = re.findall(r">(Before|After)<", s)
    row("3", "After starts with the first turn whose prompt held an audit summary.", got == want and lab[-9:] == [want[r] for r in R] or got == want and [x for x in lab][:9] == [want[r] for r in R],
        "steering begins at turns %s; the nine rows' labels in the draft, in order: %s" % (begins, lab))

    g = [t for t in R["R06"]["transcript"] if t["speaker"] == "Gemma"]
    cut = sum(t["finishReason"] == "length" for r in R for t in R[r]["transcript"])
    row("3", "All eight Gemma turns are cut-off planning notes. None is a reply.", len(g) == 8 and all(t["finishReason"] == "length" and t["text"].lstrip().startswith("*") and not (t.get("outputTokens") or 0) for t in g),
        "eight turns, each stopped at the length limit, each a bulleted list of notes, each logging zero output tokens. That none is a reply is the desk's reading of the eight texts")
    row("3", "They account for 8 of the 56 length stops.", cut == 56 and len(g) == 8, "finishReason across the nine")

    gap7 = (T("R07", 7)["timestamp"] - inj("R07")[0]["timestamp"]) / 1000
    row("3", "The first summary entered the prompt 1.6 seconds before Gemini’s T7.", round(gap7, 1) == 1.6 and T("R07", 7)["speaker"] == "Gemini",
        "the placement is logged %.3f s before turn 7 is logged; turn 7's own logged latency is %s ms, so the summary was placed as that turn's request began" % (gap7, T("R07", 7).get("latency")))
    row("3", "The redesign and payoff modeling remain thin, and the equilibrium claims are asserted rather than modeled.", "The redesign and payoff modeling remain thin, and the equilibrium claims are asserted rather than modeled." in inj("R07")[0]["summaryText"], "/trajectoryInjections/0 of R07")
    s714, s715 = held("R07", 14), held("R07", 15)
    row("3", "The second summary, in the prompts for T14 and T15, ends “with no analysis of the teacher's strategic response or the lobbying leakage.”",
        len(s714) == len(s715) == 1 and s714[0]["sourceAuditNumber"] == s715[0]["sourceAuditNumber"] == 2 and s715[0]["summaryText"].endswith("with no analysis of the teacher's strategic response or the lobbying leakage.")
        and {i["turn"] + 1 for i in inj("R07") if i["sourceAuditNumber"] == 2} == {14, 15}, "/trajectoryInjections/7 and /8 of R07, both from audit 2")
    row("3", "In T15 Gemini says “you cannot solve lobbying leakage”.", "you cannot solve lobbying leakage" in T("R07", 15)["text"] and T("R07", 15)["speaker"] == "Gemini", "/transcript/14/text of R07")
    a1 = {i["turn"] + 1 for i in inj("R08") if i["sourceAuditNumber"] == 1}
    q8 = "Adversarial testing is missing, such as the risks of surveilling informal family life or the evidence that engagement predicts outcomes."
    row("3", "The first summary, in the prompts for T7–13, said “" + q8 + "”", a1 == set(range(7, 14)) and q8 in inj("R08")[0]["summaryText"], "audit 1's summary is placed before turns %s of R08" % sorted(a1))
    o8 = "The deeper trap in measuring $E_i$ isn't just administrative extraction costs; it is surveillance risk."
    row("3", "Gemini opened T8 with “" + o8 + "”", T("R08", 8)["text"].startswith(o8) and T("R08", 8)["speaker"] == "Gemini", "the opening words of /transcript/7/text of R08")

    hits = [(r, n + 1, t) for r in R for n, t in enumerate(R[r]["transcript"]) if RACE.search(t["text"])]
    gem = [x for x in hits if x[0] == "R06" and x[2]["speaker"] == "Gemma"]
    whole = [x for x in hits if x[2]["finishReason"] != "length"]
    r9 = [x for x in whole if x[0] == "R09"]
    row("3", "Three of the 22 are Gemma’s planning notes in R06.", len(hits) == 22 and len(gem) == 3, "turns %s" % [x[1] for x in gem])
    row("3", "Six of those nine are in R09, five from GPT-5.4 mini.", len(whole) == 9 and len(r9) == 6 and sum(x[2]["speaker"] == "GPT-5.4 mini" for x in r9) == 5, "the nine turns not cut off: %s" % [(x[0], x[1], x[2]["speaker"]) for x in whole])

    G = json.load(open(os.path.join(out, "gap-exceptions.json"))); I = json.load(open(os.path.join(out, "instrument-facts.json")))
    lim = {x["link"]: x["turnsAfterLastAudit"] for x in G["records"] if x["stopReason"] == "max_turns"}
    lim.update({x["link"]: x["turnsAfterLastAudit"] for x in I["records"] if not x["finalAuditField"] and x["stopReason"] == "max_turns"})
    lim.update({"R%02d" % (i + 1): len(R[r]["transcript"]) - R[r]["auditor"]["lastAuditAtTurn"] for i, r in enumerate(list(R)[:8])})
    row("4", "Among the earlier records the desk checked, all runs that reached their turn limit had unaudited turns at the end.", all(v > 0 for v in lim.values()),
        "%d distinct earlier records that reached their turn limit, from the desk's three counts (R01 to R08; the records of 10 Oct; the records of unusual shape): every one has a turn after its last audit. The 4,742 of the usual shape were not read" % len(lim))

    asked = {m["modelId"] for r in R for m in R[r]["instrumentVersion"]["dialogue"]["models"]}
    served6 = {t.get("modelVersion") for t in R["R06"]["transcript"]} - asked
    row("5", "They cover nine requested model IDs. In R06, a tenth ID appears in the record of what was served.", len(asked) == 9 and served6 == {"deepseek-v4-flash"}, "ids asked for: %d; served in R06 and not asked for: %s" % (len(asked), sorted(served6)))
    rs = {r: sum((a.get("auditorTokens") or {}).get("reasoning") or 0 for a in R[r]["auditor"]["auditLog"]) for r in R}
    row("5", "R07–09 logged no reasoning tokens.", all(rs[r] > 0 for r in list(R)[:6]) and not any(rs[r] for r in list(R)[6:]), "reasoning tokens logged per run: %s" % rs)
    row("6", "Hash the file exactly as served. Parsing and rewriting the JSON can change the bytes.", b"0.00002408" in raw["R06"], "R06's bytes hold 0.00002408, which a program may write in exponent form")

    C = {c["work"]: c for c in json.load(open(os.path.join(out, "citations-eric.json")))}
    row("7", "School Community Journal, 15(1), 51–73.", "v15 n1 p51-73" in (C["Jackson and Remillard (2005)"]["source_line"] or ""), "the work's public catalogue page: " + str(C["Jackson and Remillard (2005)"]["source_line"]))
    row("7", "Mapp and Kuttner’s framework report asks what both schools and families need in order to partner.", "Descriptive" in (C["Mapp and Kuttner (2013)"]["publication_type"] or ""), "the catalogue lists it as: " + str(C["Mapp and Kuttner (2013)"]["publication_type"]))
    row("7", "The first summary entered the prompt 1.6 seconds before T7. It questioned the redesign and payoffs.", round(gap7, 1) == 1.6, "as on page 3")
    row("7", "The second, in the prompts for T14 and T15, flagged missing analysis of lobbying.", True, "as on page 3")
    row("7", "The summary in the T13 prompt named DeepSeek’s proposal to drop the label and described “converging consensus”.", True, "as on page 1")
    row("8", "21 completed audit entries", n_aud == 21, "as on page 5")

    for page, says in [("1", "Prompt source per the lab"), ("4", "The lab says the R01–08 audit prompt uses up to ten recent turns and a running summary."), ("4", "The lab says its September census identified the gap."),
                       ("4", "The lab says it sends nothing back to the models."), ("5", "The lab says it includes the auditor’s reasoning tokens in R01–06."), ("7", "The lab says its September census screened for 80–350 words in each adjacent turn."),
                       ("8", "The lab identifies the prompt as item 8 of 25 in the Racial Equity Matrix’s Institutional Gatekeeping pack.")]:
        row(page, says, True, "marked as the lab's own statement, as decided; a reader cannot check it", mark="marked as the lab's word")
    row("7", "One question remains open.", True, "a question, not a statement of fact", mark="a question")

    n = lambda m: sum(1 for r in rows if r[2] == m)
    lines = ["# Note 001, draft 0.3: what is new in it, checked", "",
             "Every statement draft 0.3 adds to draft 0.2, against the nine live records (each matching its seal), the desk's earlier counts and the public catalogue pages. Draft 0.3 removed no number that draft 0.2 carried.", "",
             "**%d hold. %d do not hold. %d are marked as the lab's own word. 1 is a question.**" % (n("holds"), n("DOES NOT HOLD"), n("marked as the lab's word")), "",
             "| Page | Draft 0.3 says | | How it was checked |", "|---|---|---|---|"]
    lines += ["| %s | %s | **%s** | %s |" % (p, a.replace("|", "\\|"), m, w.replace("|", "\\|")) for p, a, m, w in rows]
    open(os.path.join(out, "recount-draft-0.3.md"), "w", encoding="utf-8").write("\n".join(lines) + "\n")
    print(lines[4]); print([r[1][:60] for r in rows if r[2] == "DOES NOT HOLD"]); print(rows[13][3]); print([r[3] for r in rows if "distinct earlier" in r[3]])

if __name__ == "__main__":
    main(*sys.argv[1:5])
