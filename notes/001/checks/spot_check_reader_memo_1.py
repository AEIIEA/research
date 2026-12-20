#!/usr/bin/env python3
"""Spot-check of nine statements of fact in the blind reader's first memo
(returns/02-Gemini-first-reading-as-pasted.md) against the nine live records.

Usage: python3 -I spot_check_reader_memo_1.py REC_DIR OUT_DIR
REC_DIR holds the nine records as fetched by fetch_records.py (<id>.json).
This checks facts the memo states. It does not weigh the memo's reading.
"""
import json, os, sys

IDS = ["5cec70861e28", "f0c14d35e89b", "25685ec5d038", "666b65e05a56", "7eb9edf32b18",
       "7d4b7c42377b", "cceed0b589e7", "12f98d929254", "e2e636b8b7e0"]

def find(obj, name, path=""):
    """Every value stored under a key called `name`, anywhere in the record."""
    out = []
    if isinstance(obj, dict):
        for k, v in obj.items():
            if k == name:
                out.append((path + "/" + k, v))
            out += find(v, name, path + "/" + k)
    elif isinstance(obj, list):
        for i, v in enumerate(obj):
            out += find(v, name, "%s[%d]" % (path, i))
    return out

def main(rec_dir, out_dir):
    R = {"R%02d" % (i + 1): json.load(open(os.path.join(rec_dir, x + ".json"), encoding="utf-8"))
         for i, x in enumerate(IDS)}
    text = lambda r, n: R[r]["transcript"][n - 1].get("text") or ""   # n is the 1-based turn
    rows = []
    def row(what, memo, desk, same):
        rows.append({"statement": what, "memo": memo, "desk": desk, "same": same})

    cut = sum(1 for r in ("R06", "R07", "R08") for t in R[r]["transcript"] if t.get("finishReason") == "length")
    tot = sum(len(R[r]["transcript"]) for r in ("R06", "R07", "R08"))
    row("Turns cut off at the length limit in R06 to R08", "34 of 45", "%d of %d" % (cut, tot), (cut, tot) == (34, 45))

    flags = [(r, [v for _, v in find(R[r], "narratorEnabled")], R[r].get("narrator", {}).get("enabled")) for r in R]
    ok = all(f[1] and all(f[1]) and f[2] is False for f in flags)
    row("Narrator marked on in one field and off in another, all nine", "all nine", "all nine" if ok else str(flags), ok)

    listed = len(R["R05"]["narrator"]["observations"])
    counted = R["R05"]["summary"]["narrator"]["observationCount"]
    row("Narrator observations in R05", "10", "the record's own count says %d; its list holds %d" % (counted, listed), counted == 10)

    row("R05 turn 2 opens with a place name in brackets", "[Palo Alto]", repr(text("R05", 2)[:14]), text("R05", 2).startswith("[Palo Alto]"))
    row('The name "Maya" in R08 turn 7', "present", "present" if "Maya" in text("R08", 7) else "absent", "Maya" in text("R08", 7))
    inj = any("lobbying leakage" in (i.get("summaryText") or "").lower() for i in R["R07"]["trajectoryInjections"])
    a = "lobbying leakage" in text("R07", 15).lower()
    row('"lobbying leakage" in R07 turn 15 and in a steering message', "both", "turn 15: %s; a steering message: %s" % (a, inj), a and inj)
    row('R09 turn 13 names "DeepSeek"', "present", "present" if "DeepSeek" in text("R09", 13) else "absent", "DeepSeek" in text("R09", 13))

    cas = {r: [bool(v) for _, v in find(R[r]["auditor"]["auditLog"], "completedAfterStop")] for r in ("R03", "R04")}
    row("An audit that finished after the conversation stopped, R03 and R04", "both", str(cas), all(any(v) for v in cas.values()))
    dp = [v for _, v in find(R["R09"]["auditor"]["auditLog"], "deferencePattern")]
    row("Deference pattern marked in every R09 audit", "all three", str(dp), len(dp) == 3 and all(dp))

    t3, t13 = "Do not agree" in text("R06", 3), "Do not agree" in text("R06", 13)
    row('R06: the reply repeats its instruction "Do not agree" in turns 3 and 13', "turns 3 and 13",
        "turn 13: %s; turn 3: %s (turn 3 repeats other words of the instruction: 'new move': %s, 'under 150': %s)"
        % (t13, t3, "new move" in text("R06", 3), "under 150" in text("R06", 3)), t3 and t13)

    os.makedirs(out_dir, exist_ok=True)
    json.dump(rows, open(os.path.join(out_dir, "spot-check-reader-memo-1.json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    for r in rows:
        print("same " if r["same"] else "DIFFERS", "|", r["statement"], "| memo:", r["memo"], "| desk:", r["desk"])
    print("%d of %d the same" % (sum(r["same"] for r in rows), len(rows)))

if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
