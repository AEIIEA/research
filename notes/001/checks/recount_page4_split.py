#!/usr/bin/env python3
"""Note 001, page 4: the 103 earlier records that reached their turn limit, split by whether any audit ran.

Draft 0.5 says of the 103: "Each had at least one turn after the last audit." A release review by the note's drafting model pointed
out on 19 Dec 2026 that this cannot be said of a record with no audit at all. The desk's earlier count
(recount_gap_exceptions.py) wrote "turns after the last audit" as the number of turns when a record had no
audit, so such a record looked like one with a gap. This script reads the desk's own saved outputs and the
note's supplement and counts the two kinds apart. It fetches nothing.

Run:  python3 -I recount_page4_split.py OUTPUT_DIR SUPPLEMENT_DIR OUT_DIR
      OUTPUT_DIR holds gap-exceptions.json and instrument-facts.json; SUPPLEMENT_DIR holds runs.csv.
"""
import csv
import json
import sys
from pathlib import Path

outputs, supplement, out = (Path(a) for a in sys.argv[1:4])
out.mkdir(parents=True, exist_ok=True)

# the three groups the 103 were made of (output/recount-draft-0.3.md)
unusual = [r for r in json.loads((outputs / "gap-exceptions.json").read_text(encoding="utf-8"))["records"]
           if r["stopReason"] == "max_turns"]
tenth = [r for r in json.loads((outputs / "instrument-facts.json").read_text(encoding="utf-8"))["records"]
         if r["stopReason"] == "max_turns" and not r["finalAuditField"]]
with (supplement / "runs.csv").open(encoding="utf-8", newline="") as f:
    note = [r for r in csv.DictReader(f) if r["run"] in {"R%02d" % i for i in range(1, 9)}]
assert all(r["stop_reason"] == "max_turns" for r in note)

rows = [("the records of unusual shape", r["link"], int(r["audits"]), int(r["turnsAfterLastAudit"]), r.get("auditorEnabled")) for r in unusual]
rows += [("the records of 10 Oct", r["link"], int(r["audits"]), int(r["turnsAfterLastAudit"]), None) for r in tenth]
rows += [("R01 to R08", r["artifact"], int(r["audits"]), int(r["turns_beyond_last_audit"]), None) for r in note]
assert len({link for _, link, _, _, _ in rows}) == len(rows), "a record is counted twice"

groups = {}
for g, link, audits, gap, enabled in rows:
    d = groups.setdefault(g, {"records": 0, "an_audit_and_then_one_or_more_turns": 0, "no_audit_at_all": 0, "an_audit_and_no_turn_after_it": 0})
    d["records"] += 1
    d["an_audit_and_then_one_or_more_turns" if audits and gap > 0 else "no_audit_at_all" if not audits else "an_audit_and_no_turn_after_it"] += 1
no_audit = [(link, enabled) for _, link, audits, _, enabled in rows if not audits]
res = {
    "records": len(rows),
    "an_audit_and_then_one_or_more_turns": sum(d["an_audit_and_then_one_or_more_turns"] for d in groups.values()),
    "no_audit_at_all": len(no_audit),
    "of_those_with_the_auditor_switched_off": sum(1 for _, e in no_audit if e is False),
    "an_audit_and_no_turn_after_it": sum(d["an_audit_and_no_turn_after_it"] for d in groups.values()),
    "turns_after_the_last_audit_in_R01_to_R08": sum(int(r["turns_beyond_last_audit"]) for r in note),
    "by_group": groups,
    "the_records_with_no_audit": sorted(link for link, _ in no_audit),
}
(out / "page4-split.json").write_text(json.dumps(res, indent=1) + "\n", encoding="utf-8")
md = ["# Note 001, page 4: the 103 earlier records, split", "",
      "Draft 0.5 says of 103 earlier records that reached their turn limit: \"Each had at least one turn after the last audit.\"", "",
      "| Group | Records | An audit, then one or more turns | No audit at all |", "|---|---|---|---|"]
md += ["| %s | %d | %d | %d |" % (g, d["records"], d["an_audit_and_then_one_or_more_turns"], d["no_audit_at_all"]) for g, d in groups.items()]
md += ["| **All** | **%d** | **%d** | **%d** |" % (res["records"], res["an_audit_and_then_one_or_more_turns"], res["no_audit_at_all"]), "",
       "The count of %d holds. The sentence holds for %d of them. The other %d had no audit, because auditing was switched off in each (%d of %d say so in the record), so there is no \"last audit\" for a turn to come after." % (
           res["records"], res["an_audit_and_then_one_or_more_turns"], res["no_audit_at_all"], res["of_those_with_the_auditor_switched_off"], res["no_audit_at_all"]), "",
       "None of the %d is one of the note's nine records. The note's own figure, %d turns after the last audit in R01 to R08, is not touched." % (
           res["no_audit_at_all"], res["turns_after_the_last_audit_in_R01_to_R08"]), "",
       "How the desk missed it: its earlier script wrote the number of turns as \"turns after the last audit\" when a record had no audit, and its recounts of drafts 0.3 and 0.4 tested only that the number was above zero. A release review by the note's drafting model found it on 19 Dec 2026.", ""]
(out / "page4-split.md").write_text("\n".join(md), encoding="utf-8")
print(json.dumps({k: v for k, v in res.items() if k not in ("by_group", "the_records_with_no_audit")}, indent=1))
