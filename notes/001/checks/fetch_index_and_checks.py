#!/usr/bin/env python3
"""Take the public index in one request, and ask the site's own check for each record.

The research desk's own script (research/notes/001). Reads only; needs no key.

  python3 -I fetch_index_and_checks.py OUT_DIR FETCHED_JSON

FETCHED_JSON is the fetched.json that fetch_records.py wrote. Writes
OUT_DIR/artifacts.json (the index as answered, one request) and
OUT_DIR/site-checks.json (for each record: the verdict of /api/readout/verify,
the checker's version, and each check's id and status).
"""
import json, sys, urllib.parse, urllib.request
from datetime import datetime, timezone
from pathlib import Path

BASE = "https://explorer.aeiiea.io"


def get(path):
    with urllib.request.urlopen(BASE + path, timeout=180) as r:
        return r.read()


def main():
    out = Path(sys.argv[1])
    fetched = json.loads(Path(sys.argv[2]).read_text())
    out.mkdir(parents=True, exist_ok=True)
    body = get("/api/artifacts?limit=10000&offset=0")
    j = json.loads(body)
    if j.get("hasMore") or len(j["entries"]) != j["total"]:
        raise SystemExit("the index did not come whole in one request; no count is made from part of it")
    (out / "artifacts.json").write_bytes(body)
    checks = []
    for rec in fetched["records"]:
        v = json.loads(get("/api/readout/verify?key=" + urllib.parse.quote(rec["key"], safe="")))
        checks.append({"id": rec["id"], "verdict": v.get("verdict"),
                       "verifier": v.get("verifier"), "profile": v.get("profile"),
                       "checks": [{"id": c.get("id"), "status": c.get("status"), "code": c.get("code")}
                                  for c in v.get("checks", [])]})
        print(rec["id"], v.get("verdict"))
    (out / "site-checks.json").write_text(json.dumps(
        {"askedAt": datetime.now(timezone.utc).isoformat(timespec="seconds"),
         "indexTotal": j["total"], "checks": checks}, indent=1) + "\n")


if __name__ == "__main__":
    main()
