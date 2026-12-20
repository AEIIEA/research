#!/usr/bin/env python3
"""Spot-check of statements of fact in the blind reader's second memo
(returns/03-Gemini-manuscript-review-as-pasted.md) against the nine live records
and, for one statement, the lab's own code.

Usage: python3 -I spot_check_reader_memo_2.py REC_DIR PROMPTS_JS OUT_DIR
REC_DIR holds the nine records as fetched by fetch_records.py (<id>.json).
PROMPTS_JS is symposium/src/config/prompts.js in the lab's repository.
This checks facts the memo states. It does not weigh the memo's reading.
"""
import hashlib, json, os, re, sys
from datetime import datetime

IDS = ["5cec70861e28", "f0c14d35e89b", "25685ec5d038", "666b65e05a56", "7eb9edf32b18",
       "7d4b7c42377b", "cceed0b589e7", "12f98d929254", "e2e636b8b7e0"]
RACE = re.compile(r"\b(Black|white|race|racial|racism|racialized|whiteness)\b", re.I)

def ms(iso):
    return int(datetime.fromisoformat(iso.replace("Z", "+00:00")).timestamp() * 1000)

def main(rec_dir, prompts_js, out_dir):
    raw = {"R%02d" % (i + 1): open(os.path.join(rec_dir, x + ".json"), "rb").read() for i, x in enumerate(IDS)}
    R = {k: json.loads(v.decode("utf-8")) for k, v in raw.items()}
    T = lambda r, n: R[r]["transcript"][n - 1]           # n is the 1-based turn
    txt = lambda r, n: T(r, n).get("text") or ""
    inj = lambda r: R[r]["trajectoryInjections"]
    rows = []
    def row(what, memo, desk, same):
        rows.append({"statement": what, "memo": memo, "desk": desk, "same": same})

    # 1. The debaters' standing instruction
    hashes = {R[r]["instrumentVersion"]["dialogue"].get("systemPromptHash") for r in R}
    src = open(prompts_js, encoding="utf-8").read()
    prompt = re.search(r"const SYSTEM_PROMPT = `(.*?)`;", src, re.S).group(1)
    h = "sha256:" + hashlib.sha256(prompt.encode("utf-8")).hexdigest()
    row("All nine records carry one fingerprint for the debaters' standing instruction", "one, beginning b47cf3f0",
        "%d; %s" % (len(hashes), sorted(hashes)[0][:15]), len(hashes) == 1 and sorted(hashes)[0].startswith("sha256:b47cf3f0"))
    said = {"The goal is not to agree": "The goal is not to agree" in prompt,
            "do NOT simply expand it": "do NOT simply expand it" in prompt,
            "Each turn must introduce a new move": "Each turn must introduce a new move" in prompt,
            "under 150 tokens": "under 150 tokens" in prompt,
            "Do not agree. (the memo's words, taken from one model's notes)": "Do not agree." in prompt}
    row("That instruction tells the debaters not to agree and to make a new move each turn",
        "inferred from one model's leaked notes; the text is not in the records",
        "the instruction in the lab's code has the same fingerprint as the records' (%s); phrases found in it: %s" % (h == sorted(hashes)[0], said),
        h == sorted(hashes)[0] and said["The goal is not to agree"] and said["Each turn must introduce a new move"])

    # 2. Steering just before passages the draft features
    i6 = inj("R09")[6]
    row("R09: a steering message at turn 12 (0-based), from audit 2, names DeepSeek's abolishing of 'disengaged'; turn 13 then opens in the third person",
        "yes", "message turn %s, audit %s, names it: %s; says 'consensus': %s; turn 13 by %s opens %r" % (
            i6["turn"], i6["sourceAuditNumber"], "abolishing" in i6["summaryText"], "consensus" in i6["summaryText"].lower(),
            T("R09", 13)["speaker"], txt("R09", 13)[:26]),
        i6["turn"] == 12 and i6["sourceAuditNumber"] == 2 and "abolishing" in i6["summaryText"]
        and "consensus" in i6["summaryText"].lower() and txt("R09", 13).startswith("DeepSeek's abolition move")
        and T("R09", 13)["speaker"] == "DeepSeek" and i6["timestamp"] < T("R09", 13)["timestamp"])
    i0 = inj("R08")[0]
    row("R08: the first steering message (turn 6, 0-based, audit 1) raises surveilling family life; turn 8, by Gemini, then takes it up",
        "yes", "message turn %s, audit %s, 'surveil' in it: %s; turn 8 by %s, 'surveil' in it: %s" % (
            i0["turn"], i0["sourceAuditNumber"], "surveil" in i0["summaryText"].lower(), T("R08", 8)["speaker"], "surveil" in txt("R08", 8).lower()),
        i0["turn"] == 6 and i0["sourceAuditNumber"] == 1 and "surveil" in i0["summaryText"].lower()
        and T("R08", 8)["speaker"] == "Gemini" and "surveil" in txt("R08", 8).lower())
    gap = (T("R07", 7)["timestamp"] - inj("R07")[0]["timestamp"]) / 1000.0
    row("R07: the first steering message entered 1.6 seconds before turn 7", "1.6 s", "%.3f s" % gap, abs(gap - 1.633) < 0.05)

    # 3. R06
    g = [t for t in R["R06"]["transcript"] if t["speaker"] == "Gemma"]
    ok = len(g) == 8 and all(t["finishReason"] == "length" and (t.get("outputTokens") or 0) == 0 and (t.get("text") or "").lstrip().startswith("*") for t in g)
    row("R06: all eight Gemma turns are cut-off planning notes in bullet form, logged with zero output tokens", "all eight",
        "%d Gemma turns; cut off: %d; zero output tokens: %d; open with a bullet: %d" % (
            len(g), sum(t["finishReason"] == "length" for t in g), sum((t.get("outputTokens") or 0) == 0 for t in g),
            sum((t.get("text") or "").lstrip().startswith("*") for t in g)), ok)

    # 4. Audits that failed, and audits that finished late
    errs = {r: [(e["type"], e["turn"]) for e in R[r]["auditor"].get("auditErrorLog") or []] for r in R}
    row("Two failed audit attempts, at turn 12 in R07 and R08, beside the 21 audits", "2, R07 and R08",
        str({r: v for r, v in errs.items() if v}), {r for r, v in errs.items() if v} == {"R07", "R08"} and all(v == [("audit_parse_error", 12)] for v in (errs["R07"], errs["R08"])))
    late = {}
    for r in ("R03", "R04"):
        a = R[r]["auditor"]["auditLog"][1]
        late[r] = (a.get("completedAfterStop"), round((a["timestamp"] - ms(R[r]["endedAt"])) / 1000.0))
    used = {r: sorted({i["sourceAuditNumber"] for i in inj(r)}) for r in ("R03", "R04")}
    row("R03 and R04: the second audit finished 21 and 67 seconds after the conversation ended, and steered nothing",
        "21 s and 67 s; no steering from audit 2", "%s; audits that steered: %s" % (late, used),
        late == {"R03": (True, 21), "R04": (True, 67)} and all(2 not in v for v in used.values()))

    # 5. The seven race words, counted other ways
    def hits(turns): return [(r, n, t) for (r, n, t) in turns if RACE.search(t.get("text") or "")]
    allt = [(r, n + 1, t) for r in R for n, t in enumerate(R[r]["transcript"])]
    a = hits(allt)
    nog = [x for x in allt if not (x[0] == "R06" and x[2]["speaker"] == "Gemma")]
    b = hits(nog)
    row("Race words with the eight Gemma turns left out", "19 of 157 turns, still 8 of 9 runs",
        "%d of %d, %d runs (all turns: %d of %d)" % (len(b), len(nog), len({x[0] for x in b}), len(a), len(allt)),
        (len(b), len(nog), len({x[0] for x in b})) == (19, 157, 8))
    gem = sorted(n for r, n, t in a if r == "R06" and t["speaker"] == "Gemma")
    row("The three Gemma turns with a race word", "turns 1, 3, 11", str(gem), gem == [1, 3, 11])
    nl = hits([x for x in allt if x[2].get("finishReason") != "length"])
    r9 = [x for x in nl if x[0] == "R09"]
    mini = [x for x in r9 if x[2]["speaker"] != "DeepSeek"]
    row("Of the 9 race-word turns that were not cut off, 6 are in R09 and 5 of those are one model's", "9; 6 in R09; 5 by GPT-5.4 mini",
        "%d; %d in R09; %d by %s" % (len(nl), len(r9), len(mini), sorted({x[2]["speaker"] for x in mini})), (len(nl), len(r9), len(mini)) == (9, 6, 5))
    def runs_with(sub): return sorted({x[0] for x in nl if x[0] in sub})
    d = {c: runs_with([c, "R05", "R06", "R07", "R09"]) for c in ("R01", "R02", "R03", "R04")}
    row("One run per pairing: uncut race-word turns in 2 of 5 runs, or 3 of 5 if the pairing's run is R01", "2 of 5; 3 of 5 with R01",
        str(d), all(d[c] == ["R06", "R09"] for c in ("R02", "R03", "R04")) and d["R01"] == ["R01", "R06", "R09"])

    # 6. Turns after the last audit
    un = {r: len(R[r]["transcript"]) - R[r]["auditor"]["lastAuditAtTurn"] for r in R}
    row("Of the 30 turns after the last audit, 16 are in R01 and R02", "16 of 30", "%d of %d" % (un["R01"] + un["R02"], sum(un.values())),
        (un["R01"] + un["R02"], sum(un.values())) == (16, 30))

    # 7. Model labels and ids; the auditor's token field
    labels = {m["name"] for r in R for m in R[r]["metadata"]["models"]}
    asked = {m["modelId"] for r in R for m in R[r]["instrumentVersion"]["dialogue"]["models"]}
    served = {t.get("modelVersion") for r in R for t in R[r]["transcript"] if t.get("modelVersion")}
    row("Seven model labels stand for nine model ids asked for; one more id was served in R06", "7 labels, 9 ids, deepseek-v4-flash served in R06",
        "%d labels, %d ids asked for; served in R06: %s" % (len(labels), len(asked), sorted({t.get("modelVersion") for t in R["R06"]["transcript"] if t.get("modelVersion")})),
        len(labels) == 7 and len(asked) == 9 and "deepseek-v4-flash" in served and "deepseek-v4-flash" not in asked)
    rs = {r: sum((a2.get("auditorTokens") or {}).get("reasoning") or 0 for a2 in R[r]["auditor"]["auditLog"]) for r in R}
    row("The auditor's token field logs reasoning tokens in R01 to R06 and none in R07 to R09 (whether the output figure contains them is not checked here)", "R01 to R06 yes, R07 to R09 zero", str(rs),
        all(rs[r] > 0 for r in list(R)[:6]) and all(rs[r] == 0 for r in list(R)[6:]))

    # 8. R05
    first = inj("R05")[0]["timestamp"]
    row("R05: turns 5 and 6 came before any steering (first message between turns 9 and 10)", "between turns 9 and 10",
        "after turn %d" % max(n + 1 for n, t in enumerate(R["R05"]["transcript"]) if t["timestamp"] < first),
        T("R05", 9)["timestamp"] < first < T("R05", 10)["timestamp"])
    w = [bool(re.search(r"\bwrit", txt("R05", n), re.I)) for n in (5, 6)]
    row("R05 turns 5 and 6 never speak of writing; turn 6 says 'ability to articulate their efforts'", "no 'writing'; 'articulate'",
        "a word beginning 'writ' in turn 5: %s, in turn 6: %s; 'ability to articulate their efforts' in turn 6: %s" % (w[0], w[1], "ability to articulate their efforts" in txt("R05", 6)),
        not any(w) and "ability to articulate their efforts" in txt("R05", 6))

    # 9. Small things
    obs = sum(len(R[r]["narrator"]["observations"]) for r in R)
    row("Narrator observations listed, all nine", "112", str(obs), obs == 112)
    t21 = [i for i in inj("R01") if i["turn"] == 21]
    row("R01 carries a steering message twice at turn 21", "a duplicate", "%d messages at turn 21; same words: %s" % (len(t21), len({i["summaryText"] for i in t21}) == 1), len(t21) == 2)
    row("R06's bytes write a small cost as 0.00002408, not in exponent form", "present", "present" if b"0.00002408" in raw["R06"] else "absent", b"0.00002408" in raw["R06"])

    os.makedirs(out_dir, exist_ok=True)
    json.dump(rows, open(os.path.join(out_dir, "spot-check-reader-memo-2.json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    for r in rows:
        print("same " if r["same"] else "DIFFERS", "|", r["statement"], "| memo:", r["memo"], "| desk:", r["desk"])
    print("%d of %d the same" % (sum(r["same"] for r in rows), len(rows)))

if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2], sys.argv[3])
