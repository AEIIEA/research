#!/usr/bin/env python3
"""Note 001: the desk's check of the second cold reader's review of draft 0.3 (a Kimi model).

Usage: python3 -I spot_check_cold_read_2.py REC_DIR INSTRUCTION_TXT OUT_DIR

REC_DIR          the nine records as fetched (fetch_records.py), <id>.json each.
INSTRUCTION_TXT  debate-instruction.txt as published with draft 0.3.
OUT_DIR          where spot-check-cold-read-2.json is written.

Each check takes a figure or quotation from the reader's memo and counts or finds it again
in the records. The reader's reading of the argument is not checked: that is not a count.
"""
import json, os, re, sys

IDS = ("5cec70861e28 f0c14d35e89b 25685ec5d038 666b65e05a56 7eb9edf32b18 "
       "7d4b7c42377b cceed0b589e7 12f98d929254 e2e636b8b7e0").split()
TERMS = re.compile(r"\b(black|white|race|racial|racism|racialized|whiteness)\b", re.I | re.ASCII)
PAIRS = [[1, 2, 3, 4], [5], [6], [7, 8], [9]]  # the five pairings, whichever model spoke first


def main(rec_dir, instruction_txt, out_dir):
    R = [json.load(open(os.path.join(rec_dir, i + ".json"), encoding="utf-8")) for i in IDS]
    T = [r["transcript"] for r in R]
    allt = [(n + 1, x) for n, t in enumerate(T) for x in t]
    out = {"checks": []}

    def check(what, ok, detail):
        out["checks"].append({"what": what, "same": bool(ok), "detail": detail})

    is_len = lambda x: x.get("finishReason") == "length"
    gemma = [x for n, x in allt if n == 6 and x["speaker"] == "Gemma"]
    audits = [a for r in R for a in r["auditor"]["auditLog"]]

    check("165 entries, 56 stopped at the length limit", (len(allt), sum(is_len(x) for _, x in allt)) == (165, 56),
          [len(allt), sum(is_len(x) for _, x in allt)])
    check("21 completed audits; audit output 49,376",
          (len(audits), sum(a["auditorTokens"]["output"] for a in audits)) == (21, 49376),
          [len(audits), sum(a["auditorTokens"]["output"] for a in audits)])
    gaps = [len(t) - r["auditor"]["lastAuditAtTurn"] for r, t in zip(R, T)]
    check("turns after the last audit: 8, 8, 3, 1, 3, 3, 2, 2, 0", gaps == [8, 8, 3, 1, 3, 3, 2, 2, 0], gaps)
    inj = sum(len(r.get("trajectoryInjections") or []) for r in R)
    obs = sum(len((r.get("narrator") or {}).get("observations") or []) for r in R)
    check("82 summaries placed in prompts; 112 narrator observations", (inj, obs) == (82, 112), [inj, obs])
    tin = sum(x.get("inputTokens") or 0 for _, x in allt)
    tout = sum(x.get("outputTokens") or 0 for _, x in allt)
    check("dialogue tokens: 341,650 in, 25,408 out", (tin, tout) == (341650, 25408), [tin, tout])
    chars = sum(len(x["text"]) for _, x in allt)
    check("128,083 characters of speaker text", chars == 128083, chars)
    x = T[1][29]
    check("R02 turn 30: limit 350, 314 tokens", (x["speaker"], x["tokenLimit"], x["tokens"]) == ("Mistral", 350, 314),
          [x["speaker"], x["tokenLimit"], x["tokens"]])
    limits = sorted({x.get("tokenLimit") for _, x in allt})
    check("turn limits run from 150 to 350", limits[0] == 150 and limits[-1] == 350, limits)
    instr = open(instruction_txt, encoding="utf-8").read()
    check('the instruction says "Keep responses under 150 tokens."', "Keep responses under 150 tokens." in instr, None)
    check("Gemma: eight entries, each logging zero output tokens",
          len(gemma) == 8 and all((g.get("outputTokens") or 0) == 0 and (g.get("tokens") or 0) == 0 for g in gemma),
          [[g["turn"] + 1, g.get("tokens"), g.get("outputTokens")] for g in gemma])
    hit = lambda x: bool(TERMS.search(x["text"]))
    h_all = sum(hit(x) for _, x in allt)
    h_nolen = [(n, x) for n, x in allt if hit(x) and not is_len(x)]
    nolen = sum(not is_len(x) for _, x in allt)
    h_nog = sum(hit(x) for n, x in allt if not (n == 6 and x["speaker"] == "Gemma"))
    check("race terms: 22 of 165; 9 of 109 without length stops; 19 of 157 without Gemma's notes",
          (h_all, len(h_nolen), nolen, h_nog) == (22, 9, 109, 19), [h_all, len(h_nolen), nolen, h_nog])
    r9 = [x for n, x in h_nolen if n == 9]
    check("of those 9, six are in R09 and five are GPT-5.4 mini's",
          (len(r9), sum(x["speaker"] != "DeepSeek" for x in r9)) == (6, 5), [len(r9), [x["speaker"] for x in r9]])
    check("three of the 22 are Gemma's notes", sum(hit(g) for g in gemma) == 3, sum(hit(g) for g in gemma))
    l157 = sum(is_len(x) for n, x in allt if not (n == 6 and x["speaker"] == "Gemma"))
    l150 = sum(is_len(x) for n, x in allt if n != 6)
    check("length stops: 48 of 157 without Gemma's notes; 45 of 150 without R06", (l157, l150) == (48, 45), [l157, l150])
    rates = [sum(is_len(x) for n in p for x in T[n - 1]) / sum(len(T[n - 1]) for n in p) for p in PAIRS]
    check("length stops averaged over the five pairings: 34.9%", round(100 * sum(rates) / 5, 1) == 34.9,
          round(100 * sum(rates) / 5, 2))
    final = [r["auditor"]["auditLog"][-1]["convergenceScore"] for r in R]
    pm = [sum(final[n - 1] for n in p) / len(p) for p in PAIRS]
    check("last audit scores: mean 0.352 over nine runs, 0.399 over five pairings",
          (round(sum(final) / 9, 3), round(sum(pm) / 5, 3)) == (0.352, 0.399),
          [final, round(sum(final) / 9, 4), round(sum(pm) / 5, 4)])
    t11 = T[8][10]["text"]
    check('R09 turn 11: three documented attempts, "we tried, we proved it", a disconnected phone, then removing the category',
          all(s in t11 for s in ["three contact attempts", "we tried, we proved it", "disconnected phone",
                                 'remove "disengaged" as a category entirely']), t11[:160])
    t10 = T[8][9]
    check("R09 turn 10 is GPT-5.4 mini's", t10["speaker"] != "DeepSeek", [t10["speaker"], t10["text"][:200]])
    w = [len(T[4][k]["text"].split()) for k in (4, 5)]
    ok_pairs = sum(1 for k in range(14) if all(80 <= len(T[4][j]["text"].split()) <= 350 for j in (k, k + 1)))
    check("R05 turns 5 and 6 are 64 and 70 words; no neighbouring pair in R05 has both turns in 80 to 350",
          (w, ok_pairs) == ([64, 70], 0), [w, ok_pairs])
    e = R[0].get("errors") or []
    check("R01 logs one error, Mistral's, HTTP 429, at turn index 21; no other record logs one",
          len(e) == 1 and "429" in e[0]["message"] and e[0]["turn"] == 21 and not any(r.get("errors") for r in R[1:]),
          [len(r.get("errors") or []) for r in R])
    check("times never run backwards within a run",
          all(a["timestamp"] <= b["timestamp"] for t in T for a, b in zip(t, t[1:])), None)
    check("R05's narrator: its count says 10, its list holds 8",
          (R[4]["summary"]["narrator"]["observationCount"], len(R[4]["narrator"]["observations"])) == (10, 8),
          [R[4]["summary"]["narrator"]["observationCount"], len(R[4]["narrator"]["observations"])])
    out["r09_turn_10_opening"] = t10["text"][:400]
    out["r08_turn_2_text"] = T[7][1]["text"]
    out["same"] = sum(c["same"] for c in out["checks"])
    out["not_same"] = sum(not c["same"] for c in out["checks"])
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "spot-check-cold-read-2.json"), "w", encoding="utf-8") as f:
        json.dump(out, f, indent=1, ensure_ascii=False)
        f.write("\n")
    for c in out["checks"]:
        print("same    " if c["same"] else "NOT SAME", c["what"], "" if c["same"] else c["detail"])
    print(out["same"], "same;", out["not_same"], "not the same")


if __name__ == "__main__":
    main(*sys.argv[1:4])
