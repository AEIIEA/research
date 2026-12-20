#!/usr/bin/env python3
"""Note 001: the desk's check of the new point in the review session's read of draft 0.3.

Usage: python3 -I spot_check_review_read.py REC_DIR CODE_DIR OUT_DIR

REC_DIR   the nine records as fetched (fetch_records.py), <id>.json each.
CODE_DIR  copies of two of the lab's files at each commit the records name, made with
          `git show COMMIT:symposium/src/config/prompts.js > CODE_DIR/prompts-COMMIT.js`
          and the same for symposium/src/server/orchestrator.js as orch-COMMIT.js.
          The files are read as text. Nothing in them is run.
OUT_DIR   where spot-check-review-read.json is written.
"""
import hashlib, json, os, re, sys

IDS = ("5cec70861e28 f0c14d35e89b 25685ec5d038 666b65e05a56 7eb9edf32b18 "
       "7d4b7c42377b cceed0b589e7 12f98d929254 e2e636b8b7e0").split()
COMMITS = ["b0d6e4a8", "16dbf406", "dae276f9", "4bcffc9b"]
REMINDER_1 = ("Reminder — Dialectical Rule: If the previous turn aligns with you, do NOT simply expand it. "
              "Identify a specific flaw, an unexamined assumption, or a concrete counterexample. "
              "Push back, don\\'t build.")
REMINDER_2 = ("Reminder — Metaphor Governor: If the last two turns relied on metaphor, shift to precision now. "
              "Use a specific example, a definition, or a factual claim.")
MISTRAL_LINE = ("Structure: State your core claim or question in the first sentence. Then support it. "
                "Your response has a hard token limit — if you front-load the point, nothing essential is lost.")


def function_text(src, name):
    """The function's own text, from the word `function` to its closing brace."""
    i = src.index("function " + name)
    k = src.index("{", src.index(")", i))
    depth = 0
    while True:
        c = src[k]
        if c == "{":
            depth += 1
        elif c == "}":
            depth -= 1
            if depth == 0:
                return src[i:k + 1]
        k += 1


def main(rec_dir, code_dir, out_dir):
    out = {"records": {}, "code": {}, "checks": []}

    def check(what, ok, detail):
        out["checks"].append({"what": what, "same": bool(ok), "detail": detail})

    recs = [json.load(open(os.path.join(rec_dir, i + ".json"), encoding="utf-8")) for i in IDS]
    turns = 0
    for n, r in enumerate(recs, 1):
        t = r["transcript"]
        turns += len(t)
        cond = (r["instrumentVersion"]["dialogue"].get("conditions") or {})
        out["records"]["R%02d" % n] = {
            "turns": len(t),
            "speaker_turn_11": t[10]["speaker"],
            "speaker_turn_21": t[20]["speaker"] if len(t) > 20 else None,
            "mistral_turns": sum(1 for x in t if x["speaker"] == "Mistral"),
            "codeCommit": r["instrumentVersion"].get("codeCommit") or None,
            "turnPromptHash": cond.get("turnPromptHash"),
            "structuralGuidance": cond.get("structuralGuidance"),
        }
    R = out["records"]
    check("165 turns in the nine records", turns == 165, turns)
    reminder_turns = 9 + sum(1 for v in R.values() if v["speaker_turn_21"])
    check("a turn 11 in all nine and a turn 21 in two: eleven reminder turns", reminder_turns == 11, reminder_turns)
    want = ["DeepSeek"] * 4 + ["Llama", "Gemma", "Gemini", "GPT-OSS", "DeepSeek"]
    got = [R["R%02d" % n]["speaker_turn_11"] for n in range(1, 10)]
    check("who spoke turn 11, R01 to R09", got == want, got)
    check("who spoke turn 21 in R01 and R02", [R["R01"]["speaker_turn_21"], R["R02"]["speaker_turn_21"]] == ["DeepSeek"] * 2,
          [R["R01"]["speaker_turn_21"], R["R02"]["speaker_turn_21"]])
    m = sum(R["R%02d" % n]["mistral_turns"] for n in range(1, 5))
    check("Mistral's turns in R01 to R04: 44, and none in R05 to R09",
          m == 44 and not any(R["R%02d" % n]["mistral_turns"] for n in range(5, 10)), m)
    opening = recs[8]["transcript"][10]["text"]
    check("R09 turn 11 opens with the words the read quotes",
          opening.startswith('The "school bears the burden of proof" fix has a counterexample'), opening[:90])
    check("R05 and R06 name no code commit; the other seven do",
          [n for n in range(1, 10) if not R["R%02d" % n]["codeCommit"]] == [5, 6],
          {k: v["codeCommit"] for k, v in R.items()})
    check("only R09 carries a fingerprint of the turn prompt",
          [n for n in range(1, 10) if R["R%02d" % n]["turnPromptHash"]] == [9], R["R09"]["turnPromptHash"])
    check("R09's record says neither of its two models had an extra line",
          all(x.get("structuralGuidance") is None for x in (R["R09"]["structuralGuidance"] or [{"structuralGuidance": 1}])),
          R["R09"]["structuralGuidance"])

    hashes = set()
    for c in COMMITS:
        src = open(os.path.join(code_dir, "prompts-%s.js" % c), encoding="utf-8").read()
        fn = function_text(src, "buildTurnPrompt")
        h = hashlib.sha256(fn.encode("utf-8")).hexdigest()
        hashes.add(h)
        orch = open(os.path.join(code_dir, "orch-%s.js" % c), encoding="utf-8").read()
        out["code"][c] = {
            "turn_prompt_sha256": h,
            "turn_prompt_bytes": len(fn.encode("utf-8")),
            "reminder_at": re.search(r"reinforcementTurns = (\[[^\]]*\])", fn).group(1),
            "both_reminder_lines": REMINDER_1 in fn and REMINDER_2 in fn,
            "mistral_line_in_orchestrator": MISTRAL_LINE in orch,
        }
    check("the turn prompt's text is the same at the four commits the records name", len(hashes) == 1, sorted(hashes))
    check("its SHA-256 is the fingerprint R09 carries",
          R["R09"]["turnPromptHash"] == "sha256:" + sorted(hashes)[0], R["R09"]["turnPromptHash"])
    check("both reminder lines are in it at all four, set for after 10, 20 and 30 turns",
          all(v["both_reminder_lines"] and v["reminder_at"] == "[10, 20, 30]" for v in out["code"].values()),
          {k: v["reminder_at"] for k, v in out["code"].items()})
    check("the extra line for Mistral is in the orchestrator at all four commits",
          all(v["mistral_line_in_orchestrator"] for v in out["code"].values()),
          {k: v["mistral_line_in_orchestrator"] for k, v in out["code"].items()})

    out["same"] = sum(1 for c in out["checks"] if c["same"])
    out["not_same"] = sum(1 for c in out["checks"] if not c["same"])
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "spot-check-review-read.json"), "w", encoding="utf-8") as f:
        json.dump(out, f, indent=1, ensure_ascii=False)
        f.write("\n")
    for c in out["checks"]:
        print("same    " if c["same"] else "NOT SAME", c["what"])
    print(out["same"], "same;", out["not_same"], "not the same")


if __name__ == "__main__":
    main(*sys.argv[1:4])
