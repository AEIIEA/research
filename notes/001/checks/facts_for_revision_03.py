#!/usr/bin/env python3
"""The facts the second revision packet (draft 0.2 to 0.3) gives the author, counted from the nine live records.

Usage: python3 -I facts_for_revision_03.py REC_DIR PROMPTS_JS OUT_DIR
REC_DIR holds the nine records as fetched by fetch_records.py (<id>.json).
PROMPTS_JS is symposium/src/config/prompts.js in the lab's repository; the debaters'
standing instruction is written out from it byte for byte, with no final newline.
Turns are numbered from 1 here, as in the draft. Reads only.
"""
import hashlib, json, os, re, sys
from datetime import datetime, timezone

IDS = ["5cec70861e28", "f0c14d35e89b", "25685ec5d038", "666b65e05a56", "7eb9edf32b18",
       "7d4b7c42377b", "cceed0b589e7", "12f98d929254", "e2e636b8b7e0"]
RACE = re.compile(r"\b(Black|white|race|racial|racism|racialized|whiteness)\b", re.I)
ts = lambda m: datetime.fromtimestamp(m / 1000, tz=timezone.utc).strftime("%Y-%m-%d %H:%M:%S.%f")[:-3] + " UTC"
iso = lambda s: int(datetime.fromisoformat(s.replace("Z", "+00:00")).timestamp() * 1000)

def main(rec_dir, prompts_js, out_dir):
    R = {"R%02d" % (i + 1): json.load(open(os.path.join(rec_dir, x + ".json"), encoding="utf-8")) for i, x in enumerate(IDS)}
    F = {}
    prompt = re.search(r"const SYSTEM_PROMPT = `(.*?)`;", open(prompts_js, encoding="utf-8").read(), re.S).group(1)
    assert "\\" not in prompt and "${" not in prompt        # plain text: what the code holds is what the models were sent
    h = "sha256:" + hashlib.sha256(prompt.encode("utf-8")).hexdigest()
    F["instruction"] = {"sha256": h, "bytes": len(prompt.encode("utf-8")),
                        "same_in_all_nine": {R[r]["instrumentVersion"]["dialogue"]["systemPromptHash"] for r in R} == {h}}
    F["steering"] = {}
    for r in R:
        inj = R[r]["trajectoryInjections"]
        F["steering"][r] = {"begins_before_turn": inj[0]["turn"] + 1,
                            "placements": [{"before_turn": i["turn"] + 1, "from_audit": i["sourceAuditNumber"], "logged": ts(i["timestamp"]), "text": i["summaryText"]} for i in inj]}
    F["turns"] = {"%s T%d" % (r, n): {"speaker": R[r]["transcript"][n - 1]["speaker"], "logged": ts(R[r]["transcript"][n - 1]["timestamp"]),
                                        "ended": R[r]["transcript"][n - 1]["finishReason"], "opens": R[r]["transcript"][n - 1]["text"][:160]}
                  for r, n in [("R05", 2), ("R05", 5), ("R05", 6), ("R07", 7), ("R07", 11), ("R07", 15), ("R08", 7), ("R08", 8), ("R08", 12), ("R09", 13)]}
    F["audits"] = {r: {"completed": [{"number": a["auditNumber"], "turns_read": a["turn"], "logged": ts(a["timestamp"]),
                                      "finished_after_the_end_by_seconds": round((a["timestamp"] - iso(R[r]["endedAt"])) / 1000) if a.get("completedAfterStop") else None,
                                      "output_tokens": a["auditorTokens"]["output"], "of_which_reasoning": a["auditorTokens"].get("reasoning") or 0}
                                     for a in R[r]["auditor"]["auditLog"]],
                       "failed": [{"type": e["type"], "turns_read": e["turn"], "logged": ts(e["timestamp"])} for e in R[r]["auditor"].get("auditErrorLog") or []]} for r in R}
    grp = lambda rs: {"output": sum(a["output_tokens"] for r in rs for a in F["audits"][r]["completed"]),
                      "of_which_reasoning": sum(a["of_which_reasoning"] for r in rs for a in F["audits"][r]["completed"])}
    F["audit_output"] = {"R01 to R06": grp(list(R)[:6]), "R07 to R09": grp(list(R)[6:])}
    g = [(n + 1, t) for n, t in enumerate(R["R06"]["transcript"]) if t["speaker"] == "Gemma"]
    F["R06"] = {"gemma_turns": [n for n, _ in g], "all_cut_off": all(t["finishReason"] == "length" for _, t in g),
                "all_zero_output_tokens": all((t.get("outputTokens") or 0) == 0 for _, t in g), "all_open_as_bulleted_notes": all(t["text"].lstrip().startswith("*") for _, t in g),
                "served": sorted({"%s: %s" % (t["speaker"], t.get("modelVersion")) for t in R["R06"]["transcript"]})}
    hits = {r: [{"turn": n + 1, "speaker": t["speaker"], "cut_off": t["finishReason"] == "length"} for n, t in enumerate(R[r]["transcript"]) if RACE.search(t["text"])] for r in R}
    allh = [(r, x) for r in hits for x in hits[r]]
    nog = [(r, x) for r, x in allh if not (r == "R06" and x["speaker"] == "Gemma")]
    F["race_words"] = {"by_run": hits, "turns_with_a_word": len(allh), "runs": len({r for r, _ in allh}),
                       "without_the_gemma_turns": {"turns_with_a_word": len(nog), "of_turns": sum(len(R[r]["transcript"]) for r in R) - len(g), "runs": len({r for r, _ in nog})},
                       "not_cut_off": [(r, x["turn"], x["speaker"]) for r, x in allh if not x["cut_off"]]}
    F["models"] = {"labels": sorted({m["name"] for r in R for m in R[r]["metadata"]["models"]}),
                   "ids_asked_for": sorted({m["modelId"] for r in R for m in R[r]["instrumentVersion"]["dialogue"]["models"]}),
                   "by_run": {r: ["%s = %s" % (a["name"], b["modelId"]) for a, b in zip(R[r]["metadata"]["models"], R[r]["instrumentVersion"]["dialogue"]["models"])] for r in R}}
    w = [len(t["text"].split()) for t in R["R05"]["transcript"]]
    F["R05"] = {"words_by_turn": w, "adjacent_pairs_both_80_to_350_words": [(i + 1, i + 2) for i in range(len(w) - 1) if 80 <= w[i] <= 350 and 80 <= w[i + 1] <= 350],
                "a_word_beginning_writ_in_turns_5_and_6": [bool(re.search(r"\bwrit", R["R05"]["transcript"][n]["text"], re.I)) for n in (4, 5)]}
    os.makedirs(out_dir, exist_ok=True)
    json.dump(F, open(os.path.join(out_dir, "facts-revision-0.3.json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    open(os.path.join(out_dir, "debate-instruction.txt"), "wb").write(prompt.encode("utf-8"))
    print(h, F["instruction"], F["audit_output"], F["race_words"]["without_the_gemma_turns"], len(F["race_words"]["not_cut_off"]))

if __name__ == "__main__":
    main(*sys.argv[1:4])
