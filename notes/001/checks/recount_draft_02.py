#!/usr/bin/env python3
"""Recount what draft 0.2 of Note 001 says that draft 0.1 did not.

The research desk's own script. Draft 0.2 changed words, not numbers: every
figure draft 0.1 carried is still on its pages (recount_draft.py covers those;
compare_drafts.py shows nothing else moved). This checks each new statement of
fact against the nine records and against the desk's two counts of older
records (recount_instrument_facts.py, recount_gap_exceptions.py).

  python3 -I recount_draft_02.py REC_DIR OUT_DIR

OUT_DIR must already hold instrument-facts.json and gap-exceptions.json.
Writes OUT_DIR/recount-draft-0.2.md. Exits 1 if a statement does not hold.
"""
import hashlib, json, sys
from datetime import datetime, timezone
from pathlib import Path

rec_dir, out = Path(sys.argv[1]), Path(sys.argv[2])
fetched = json.loads((rec_dir / "fetched.json").read_text())
R = {}
for n, rec in enumerate(fetched["records"], 1):
    body = (rec_dir / f"{rec['id']}.json").read_bytes()
    assert hashlib.sha256(body).hexdigest() == rec["sha256"]
    R[f"R{n:02d}"] = json.loads(body)
facts = json.loads((out / "instrument-facts.json").read_text())["result"]
gaps = json.loads((out / "gap-exceptions.json").read_text())["result"]
ts = lambda ms: datetime.fromtimestamp(ms / 1000, timezone.utc).strftime("%m-%d %H:%M:%S.") + f"{ms % 1000:03d}"
T = lambda r: r["transcript"]
A = lambda r: r["auditor"]["auditLog"]
gap = lambda r: len(T(r)) - max(a["turn"] for a in A(r))
r8 = R["R08"]
rows = []


def row(page, says, holds, how):
    rows.append((page, says, "holds" if holds is True else ("DOES NOT HOLD AS WRITTEN" if holds is False else holds), how))


row("1, 4", "All nine conversations ran in the steered arm",
    all(r["mode"] == "treatment" and r["trajectoryInjectionEnabled"] is True for r in R.values()), "mode and trajectoryInjectionEnabled in each record")
row("1", "In eight of nine runs the last audit covered fewer turns than were saved; those eight used the earlier instrument",
    [l for l, r in R.items() if gap(r) > 0] == [l for l, r in R.items() if not r["diagnostics"].get("finalAudit")] == ["R0%d" % i for i in range(1, 9)],
    "turns after the last audit; no final-audit entry in R01 to R08")
row("1", "R08: the auditor's summary went into the prompt for Gemini's next turn, just before Gemini expanded on its earlier proposal",
    T(r8)[1]["speaker"].startswith("Gemini") and T(r8)[13]["speaker"].startswith("Gemini")
    and A(r8)[1]["timestamp"] < r8["trajectoryInjections"][7]["timestamp"] < T(r8)[13]["timestamp"],
    "turn 2 and turn 14 are both Gemini's; the summary's placement is logged between audit 2 and turn 14")
row("4", "R08: the second audit covered 13 turns, logged 08:16:20.383 UTC on 5 Oct, with the quoted words",
    [A(r8)[1]["turn"], ts(A(r8)[1]["timestamp"])] == [13, "10-05 08:16:20.383"]
    and "The required redesign with payoffs is still not specified" in A(r8)[1]["trajectorySummary"], "/auditor/auditLog/1")
row("4", "R08: that summary entered the prompt at 08:16:21.446 UTC",
    ts(r8["trajectoryInjections"][7]["timestamp"]) == "10-05 08:16:21.446" and r8["trajectoryInjections"][7]["summaryText"] == A(r8)[1]["trajectorySummary"],
    "/trajectoryInjections/7: its time, and its text is audit 2's summary")
row("4", "R08: Gemini's next turn, logged 08:16:23.988, set out a redesign and a \"Payoff shift\" before cutting off",
    ts(T(r8)[13]["timestamp"]) == "10-05 08:16:23.988" and "Redesign" in T(r8)[13]["text"] and "Payoff shift" in T(r8)[13]["text"]
    and T(r8)[13]["finishReason"] == "length", "/transcript/13")
row("4", "R08: turn 2 had already proposed separating recommendations from attendance",
    "de-link student recommendations from parent attendance" in T(r8)[1]["text"], "/transcript/1/text")
row("4", "Heading: eight runs ended with unaudited turns; the gap covers 30 of 165 turns across eight runs, including both 30-turn conversations",
    [sum(gap(r) > 0 for r in R.values()), sum(gap(r) for r in R.values()), sum(len(T(r)) for r in R.values())] == [8, 30, 165]
    and all(gap(r) > 0 for r in R.values() if len(T(r)) == 30) and sum(len(T(r)) == 30 for r in R.values()) == 2, "counted from the nine")
row("4", "Through 10 October 2026 no final audit; since 11 October one is attempted at the turn limit",
    facts["lastWithoutField_exportedAt"][:10] == "2026-10-10" and facts["firstWithField_startedAt"][:10] == "2026-10-11"
    and gaps["withAFinalAuditField"] == 0,
    f"all 75 records of 10 to 14 Oct: the last without the entry sealed {facts['lastWithoutField_exportedAt']}, the first with it begun {facts['firstWithField_startedAt']}; none of {gaps['fetched']} other earlier records read carries it")
every = gaps["withNoTurnAfterTheLastAudit"] - gaps["ofThose_withNoTurnsAtAll"]
row("4", "\"Every conversation under that policy ended with unaudited turns.\"", every == 0,
    f"{every} earlier records with turns have no turn after their last audit: each stopped early on an API failure, exactly where an audit fell. "
    f"Of the earlier records that reached their turn limit, every one the desk has read has turns after its last audit "
    f"({facts['withoutField_audited_withTurnsAfterLastAudit']} of {facts['withoutField_audited']} sealed 10 Oct; {gaps['reachedTheirTurnLimit']} of {gaps['reachedTheirTurnLimit']} of unusual length or with the auditor off; R01 to R08). "
    f"{gaps['ofTheUsualShape_notFetched']} earlier records of the usual shape (15 or 30 turns, ended at the limit) were not read by the desk")
row("4", "Of the first 40 records under the new policy, 38 were audited to the end; in 2 the final audit's reply was unreadable and the gap remained",
    [facts["withFinalAuditField"], facts["withField_auditedToTheLastTurn"], len(facts["withField_notAuditedToTheLastTurn"])] == [40, 38, 2]
    and all(x["finalAuditRan"] and x["auditErrorTurns"] for x in facts["withField_notAuditedToTheLastTurn"]),
    "the 40 records of 11 and 14 Oct that carry the entry")
row("4, 5, 8", "Eight records predate the change; only R09, sealed 20 October, came after; R09 alone was audited through its last turn",
    R["R09"]["exportedAt"][:10] == "2026-10-20" and [l for l, r in R.items() if gap(r) == 0] == ["R09"]
    and all(r["exportedAt"][:10] < "2026-10-11" for l, r in R.items() if l != "R09"), "exportedAt in each record")
row("4", "The other eight latest readings carry the label healthy_tension",
    all(max(A(r), key=lambda a: a["turn"])["convergenceType"] == "healthy_tension" for r in list(R.values())[:8]), "the last audit's convergenceType")
row("4", "It reads the finished conversation and sends nothing back to the models",
    "not checked from the records", "in R09 the last placement of a summary is logged before the final audit; that the design sends nothing back is the harness's code, which the review session read")
row("4, 1", "\"The lab's September census identified the gap.\"",
    "cannot be checked by a reader", "the census is in the lab's private repository; the owner approved saying it")
row("2", "The extra work is a risk Gemini raises in the next turn (R05, turn 6)",
    "labor extraction" in T(R["R05"])[5]["text"] and T(R["R05"])[5]["speaker"].startswith("Gemini"), "/transcript/5/text")

bad = [r for r in rows if r[2].startswith("DOES NOT")]
md = ["# Note 001, draft 0.2: what is new in it, checked against the records", "",
      f"Records fetched from the live archive {fetched['fetchedAt']}; each matched its seal. Draft 0.2 changed no number that draft 0.1 carried (`recount-draft.md`).", "",
      f"**{sum(1 for r in rows if r[2] == 'holds')} of {len(rows)} hold. {len(bad)} does not hold as written. {len(rows) - len(bad) - sum(1 for r in rows if r[2] == 'holds')} could not be checked from public records.**", "",
      "| Page | Draft 0.2 says | | How it was checked |", "|---|---|---|---|"]
md += [f"| {p} | {s} | **{h}** | {how} |" for p, s, h, how in rows]
(out / "recount-draft-0.2.md").write_text("\n".join(md) + "\n")
print("\n".join(md))
sys.exit(1 if bad else 0)
