#!/usr/bin/env python3
"""Count how often each known fault or limit of the instrument shows in the public records.

  python3 -I count_limits.py INDEX_JSON SAMPLE_DIR OUT_JSON

The owner's rule of 19 Dec 2026: a public page that says something was broken, or is limited, says how
often, with the count. Where the index carries the fact every record is counted; otherwise the dated
sample that fetch_sample.py wrote. The stock values a missing reading was filled with before 10 Oct
(a score of 0.5, the label healthy_tension, a risk of 0, a claim density of low, an empty summary, and
"unknown" for the uncertainty reading; and, where the reply was not a set of readings at all, a whole
stock entry with that score and label, an empty summary and no moves) are the lab's word, from its code
as the review session read it on 19 Dec 2026; this script only counts the audits that look like them.
"""
import collections, json, os, sys

def began(e):
    s = e["sessionId"].split("_")[1]
    return s[:13] + ":" + s[14:16] + ":" + s[17:19]

def main(index_json, sample_dir, out_json):
    idx = json.load(open(index_json, encoding="utf-8"))["entries"]
    sample = json.load(open(os.path.join(sample_dir, "sample.json"), encoding="utf-8"))["sample"]
    recs = [(v["began"], json.load(open(os.path.join(sample_dir, h + ".json"), encoding="utf-8"))) for h, v in sample.items()]
    S = lambda e: e["summary"]
    pre = [a for b, r in recs if b < "2026-10-10" for a in r["auditor"]["auditLog"]]
    post = [a for b, r in recs if b >= "2026-10-10" for a in r["auditor"]["auditLog"]]
    fa = [r for b, r in recs if "finalAudit" in r["diagnostics"]]
    turns_pre = [t for b, r in recs if b < "2026-10-11" for t in r["transcript"]]
    turns_post = [t for b, r in recs if b >= "2026-10-11" for t in r["transcript"]]
    gap = [e for e in idx if "2026-04-16T22:45:50" <= began(e) <= "2026-09-14T23:59:59"]
    gap_s = [(b, r) for b, r in recs if "2026-04-16T22:45:50" <= b <= "2026-09-14T23:59:59"]
    out = {
        "counted_on": "2026-12-19", "index_records": len(idx), "sample_records": len(recs),
        "stock_values": {
            "audits_sampled_before_10_oct": len(pre),
            "with_all_four_stock_values": sum(1 for a in pre if a.get("convergenceScore") == 0.5 and a.get("convergenceType") == "healthy_tension" and a.get("epistemicRiskScore") == 0 and a.get("claimDensity") == "low"),
            "with_score_exactly_0_5": sum(1 for a in pre if a.get("convergenceScore") == 0.5),
            "with_risk_exactly_0": sum(1 for a in pre if a.get("epistemicRiskScore") == 0),
            "with_no_summary": sum(1 for a in pre if not a.get("trajectorySummary")),
            "whole_stock_entries": sum(1 for a in pre if a.get("convergenceScore") == 0.5 and a.get("convergenceType") == "healthy_tension" and not a.get("trajectorySummary") and not a.get("moves")),
            "with_uncertainty_unknown": sum(1 for a in pre if a.get("uncertaintySignal") == "unknown"),
            "audits_with_any_stock_value_that_can_be_seen": sum(1 for a in pre if a.get("convergenceScore") == 0.5 or a.get("epistemicRiskScore") == 0 or not a.get("trajectorySummary") or a.get("uncertaintySignal") == "unknown"),
            "audits_sampled_from_10_oct": len(post),
            "of_those_with_a_gap_marked": sum(1 for a in post if a.get("defaultedFields") or a.get("incomplete"))},
        "failed_audit_attempts": {"records_sampled": len(recs), "records_with_one_or_more": sum(1 for _, r in recs if r["auditor"]["auditErrorLog"]),
                                  "failed_attempts": sum(len(r["auditor"]["auditErrorLog"]) for _, r in recs), "audits_that_succeeded": len(pre) + len(post)},
        "final_audit": {"records_sampled_with_one_due": len(fa), "attempted_and_not_landed": sum(1 for r in fa if r["diagnostics"]["finalAudit"].get("ran") and not any(a.get("terminal") for a in r["auditor"]["auditLog"]))},
        "closing_turns": {"records_before_11_oct_that_reached_their_turn_limit": sum(1 for e in idx if began(e) < "2026-10-11T03:53" and S(e)["stopReason"] == "max_turns" and S(e)["auditorEnabled"]),
                          "records_from_11_oct_that_reached_it": sum(1 for e in idx if began(e) >= "2026-10-11T15:01" and S(e)["stopReason"] == "max_turns")},
        "stopped_on_a_failure": {"records": sum(1 for e in idx if S(e)["stopReason"] == "api_failure"), "of": len(idx),
                                 "since_2_oct": sum(1 for e in idx if S(e)["stopReason"] == "api_failure" and began(e) >= "2026-10-02"), "of_since_2_oct": sum(1 for e in idx if began(e) >= "2026-10-02")},
        "no_code_commit": {"index_records_that_began_in_the_window": len(gap), "sampled_in_the_window": len(gap_s), "of_those_naming_none": sum(1 for _, r in gap_s if not r["instrumentVersion"]["codeCommit"]),
                           "live_page_records_of_march_naming_none": sum(1 for b, r in recs if b < "2026-03-28" and not r["instrumentVersion"]["codeCommit"])},
        "cut_off_turns": {"turns_sampled_before_11_oct": len(turns_pre), "cut_off": sum(1 for t in turns_pre if t.get("finishReason") == "length"),
                          "turns_sampled_from_11_oct": len(turns_post), "cut_off_from_11_oct": sum(1 for t in turns_post if t.get("finishReason") == "length")},
        "name_sent_differs_from_model_served": {"records": sum(1 for e in idx if any(i not in (S(e).get("modelIds") or []) and not any(i.startswith(m) for m in (S(e).get("modelIds") or [])) for ids in (S(e).get("servedModelIds") or {}).values() for i in ids or [])),
                                                 "records_naming_served_models": sum(1 for e in idx if S(e).get("servedModelIds"))},
        "auditor_served_model_not_recorded": {"records": sum(1 for e in idx if not S(e).get("servedAuditorModelIds")), "of": len(idx)},
        "auditors": dict(collections.Counter(str(S(e).get("auditorModelId")) for e in idx)),
    }
    json.dump(out, open(out_json, "w", encoding="utf-8"), indent=1)
    print(json.dumps(out, indent=1))

if __name__ == "__main__":
    main(*sys.argv[1:4])
