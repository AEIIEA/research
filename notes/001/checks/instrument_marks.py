#!/usr/bin/env python3
"""Note 001: the marks each of the nine records carries of what made it.

  python3 -I instrument_marks.py REC_DIR OUT_DIR

Reads the nine records as fetched (fetch_records.py) and writes OUT_DIR/instrument-marks.csv:
one row per record, every value read from the record itself.
"""
import csv, json, os, sys

IDS = ("5cec70861e28 f0c14d35e89b 25685ec5d038 666b65e05a56 7eb9edf32b18 "
       "7d4b7c42377b cceed0b589e7 12f98d929254 e2e636b8b7e0").split()


def main(rec_dir, out_dir):
    cols = ["record", "link", "started_utc", "record_format_version", "code_commit", "arm",
            "debaters", "standing_instruction_sha256", "turn_prompt_sha256", "token_limit_first_turn",
            "auditor_model", "auditor_system_prompt_sha256", "auditor_template_sha256",
            "signal_engine_version", "signal_engine_sha256", "narrator_model", "final_audit"]
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "instrument-marks.csv"), "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(cols)
        for n, i in enumerate(IDS, 1):
            r = json.load(open(os.path.join(rec_dir, i + ".json"), encoding="utf-8"))
            iv = r["instrumentVersion"]
            d = iv.get("dialogue") or {}
            a = iv.get("auditor") or {}
            h = iv.get("heuristics") or {}
            cond = d.get("conditions") or {}
            strip = lambda x: (x or "").replace("sha256:", "")
            w.writerow([
                "R%02d" % n, "https://explorer.aeiiea.io/r/" + i, r.get("startedAt"), iv.get("schemaVersion"),
                iv.get("codeCommit") or "not recorded", r.get("mode"),
                " / ".join(m.get("modelId", "") for m in d.get("models") or []),
                strip(d.get("systemPromptHash")), strip(cond.get("turnPromptHash")) or "not recorded",
                r["transcript"][0].get("tokenLimit"), a.get("modelId"),
                strip((a.get("promptHashes") or {}).get("system")), strip((a.get("promptHashes") or {}).get("assessmentTemplate")),
                h.get("engineVersion"), strip(h.get("sourceHash")), (iv.get("narrator") or {}).get("modelId"),
                "yes" if any(x.get("terminal") for x in r["auditor"]["auditLog"]) else "no",
            ])
    print(open(os.path.join(out_dir, "instrument-marks.csv"), encoding="utf-8").read()[:900])


if __name__ == "__main__":
    main(*sys.argv[1:3])
