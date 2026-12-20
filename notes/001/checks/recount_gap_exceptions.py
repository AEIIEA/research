#!/usr/bin/env python3
"""Look for records made before the final audit that have no turn after their last audit.

The research desk's own script. Draft 0.2 of Note 001 says of the earlier
instrument: "Every conversation under that policy ended with unaudited turns."
The desk had counted that for the 35 records of 10 Oct 2026 only. This looks
where an exception is likeliest: every record the index dates before 11 Oct
2026 that did not end at 15 or 30 turns by reaching its turn limit (those that
stopped early on an API failure, the 50-turn runs, runs with the auditor off).
Each is fetched, checked against its seal, and counted. Reads only; no key.

  python3 -I recount_gap_exceptions.py IDX_DIR WORK_DIR OUT_DIR
"""
import hashlib, json, sys, time, urllib.parse, urllib.request, urllib.error
from collections import Counter
from pathlib import Path

BASE = "https://explorer.aeiiea.io"
idx_dir, work, out = (Path(a) for a in sys.argv[1:4])
work.mkdir(parents=True, exist_ok=True)


def fetch(key):
    for i in range(6):
        try:
            with urllib.request.urlopen(BASE + "/api/artifacts/" + urllib.parse.quote(key, safe="/"), timeout=60) as r:
                return r.read()
        except urllib.error.HTTPError as e:
            if e.code != 429:
                raise
            time.sleep(int(e.headers.get("Retry-After", "20")) + 1)
    raise SystemExit("rate-limited: " + key)


es = json.loads((idx_dir / "artifacts.json").read_text())["entries"]
pre = [e for e in es if e["timestamp"][:10] < "2026-10-11"]
usual = lambda e: e["summary"].get("stopReason") == "max_turns" and e["summary"].get("turnCount") in (15, 30) \
    and e["summary"].get("auditorEnabled") is True
looked = [e for e in pre if not usual(e)]
rows = []
for e in looked:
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
    turns = len(r["transcript"])
    last = max((a["turn"] for a in al), default=0)
    rows.append({"link": f"{BASE}/r/{seal[:12]}", "sealed": e["timestamp"], "stopReason": r.get("stopReason"),
                 "maxTurns": (r.get("metadata") or {}).get("maxTurns"), "auditorEnabled": r.get("auditorEnabled"),
                 "turns": turns, "audits": len(al), "lastAuditReadThrough": last, "turnsAfterLastAudit": turns - last,
                 "finalAuditField": bool((r.get("diagnostics") or {}).get("finalAudit"))})
none_after = [x for x in rows if x["turnsAfterLastAudit"] == 0]
res = {"recordsBeforeChange": len(pre), "ofTheUsualShape_notFetched": len(pre) - len(looked), "fetched": len(rows),
       "withAFinalAuditField": sum(x["finalAuditField"] for x in rows),
       "byHowTheyEnded": dict(Counter(x["stopReason"] for x in rows)),
       "reachedTheirTurnLimit": sum(1 for x in rows if x["stopReason"] == "max_turns"),
       "reachedTheirTurnLimit_withNoTurnAfterLastAudit": sum(1 for x in none_after if x["stopReason"] == "max_turns"),
       "withNoTurnAfterTheLastAudit": len(none_after),
       "ofThose_withNoTurnsAtAll": sum(1 for x in none_after if x["turns"] == 0),
       "ofThose_byHowTheyEnded": dict(Counter(x["stopReason"] for x in none_after)),
       "withNoAuditAtAll": sum(1 for x in rows if x["audits"] == 0),
       "examples": [x for x in none_after if x["turns"] > 0][:8]}
out.mkdir(parents=True, exist_ok=True)
(out / "gap-exceptions.json").write_text(json.dumps({"result": res, "records": rows}, indent=1) + "\n")
print(json.dumps(res, indent=1))
