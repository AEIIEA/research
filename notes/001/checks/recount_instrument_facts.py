#!/usr/bin/env python3
"""Recount the facts the revision of Note 001 will add, from the live archive.

The research desk's own script. The owner approved two paragraphs for draft 0.2
(decisions I03 and I04). They bring figures the draft did not have: when the
final audit begins to appear in the records, and how often it lands. This
fetches every record the index dates from FROM_DAY to TO_DAY, checks each
against its seal, and counts. Reads only; needs no key.

  python3 -I recount_instrument_facts.py IDX_DIR WORK_DIR OUT_DIR [FROM_DAY TO_DAY]

IDX_DIR holds artifacts.json from fetch_index_and_checks.py. Fetched records
are kept in WORK_DIR (outside the repository) and not fetched twice.
"""
import hashlib, json, sys, time, urllib.parse, urllib.request, urllib.error
from pathlib import Path

BASE = "https://explorer.aeiiea.io"
idx_dir, work, out = (Path(a) for a in sys.argv[1:4])
day_from, day_to = (sys.argv[4:6] + ["2026-10-10", "2026-10-14"])[:2] if len(sys.argv) >= 6 else ("2026-10-10", "2026-10-14")
work.mkdir(parents=True, exist_ok=True)


def fetch(key):
    for i in range(5):
        try:
            with urllib.request.urlopen(BASE + "/api/artifacts/" + urllib.parse.quote(key, safe="/"), timeout=60) as r:
                return r.read()
        except urllib.error.HTTPError as e:
            if e.code != 429:
                raise
            time.sleep(int(e.headers.get("Retry-After", "20")) + 1)
    raise SystemExit("rate-limited five times: " + key)


entries = [e for e in json.loads((idx_dir / "artifacts.json").read_text())["entries"]
           if day_from <= e["timestamp"][:10] <= day_to]
rows = []
for e in sorted(entries, key=lambda e: e["timestamp"]):
    seal = e["sha256"].replace("sha256:", "")
    f = work / (seal + ".json")
    if not f.exists():
        f.write_bytes(fetch(e["key"]))
        time.sleep(0.6)
    body = f.read_bytes()
    if hashlib.sha256(body).hexdigest() != seal:
        raise SystemExit("seal does not match: " + e["key"])
    r = json.loads(body)
    al = (r.get("auditor") or {}).get("auditLog") or []
    el = (r.get("auditor") or {}).get("auditErrorLog") or []
    fa = (r.get("diagnostics") or {}).get("finalAudit")
    turns = len(r["transcript"])
    last = max((a["turn"] for a in al), default=None)
    rows.append({"seal": seal[:12], "link": f"{BASE}/r/{seal[:12]}", "startedAt": r.get("startedAt"),
                 "exportedAt": r.get("exportedAt"), "indexDay": e["timestamp"][:10], "turns": turns,
                 "audits": len(al), "lastAuditReadThrough": last,
                 "turnsAfterLastAudit": None if last is None else turns - last,
                 "finalAuditField": bool(fa), "finalAuditRan": (fa or {}).get("ran"),
                 "auditErrorTurns": [x.get("turn") for x in el], "stopReason": r.get("stopReason")})

without = [x for x in rows if not x["finalAuditField"]]
with_ = [x for x in rows if x["finalAuditField"]]
audited = lambda xs: [x for x in xs if x["audits"]]
res = {
    "window": [day_from, day_to], "records": len(rows), "allMatchedTheirSeals": True,
    "byIndexDay": {d: sum(1 for x in rows if x["indexDay"] == d) for d in sorted({x["indexDay"] for x in rows})},
    "withoutFinalAuditField": len(without), "withFinalAuditField": len(with_),
    "lastWithoutField_exportedAt": max((x["exportedAt"] for x in without), default=None),
    "firstWithField_startedAt": min((x["startedAt"] for x in with_), default=None),
    "firstWithField_link": min(with_, key=lambda x: x["startedAt"])["link"] if with_ else None,
    "withoutField_audited": len(audited(without)),
    "withoutField_audited_withTurnsAfterLastAudit": sum(1 for x in audited(without) if x["turnsAfterLastAudit"] > 0),
    "withField_auditedToTheLastTurn": sum(1 for x in with_ if x["turnsAfterLastAudit"] == 0),
    "withField_notAuditedToTheLastTurn": [
        {k: x[k] for k in ("link", "turns", "lastAuditReadThrough", "turnsAfterLastAudit", "finalAuditRan", "auditErrorTurns", "stopReason")}
        for x in with_ if x["turnsAfterLastAudit"] != 0],
}
out.mkdir(parents=True, exist_ok=True)
(out / "instrument-facts.json").write_text(json.dumps({"result": res, "records": rows}, indent=1) + "\n")
print(json.dumps(res, indent=1))
