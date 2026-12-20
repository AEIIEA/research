#!/usr/bin/env python3
"""Fetch a note's records from the live archive and check each against its seal.

The research desk's own script (research/notes/001). Reads only; sends nothing
but GET requests to the public read API. Needs no key.

  python3 -I fetch_records.py OUT_DIR ID [ID ...]

For each seal prefix ID: /r/{id} gives the record's key; /api/entry?key= gives
its index line; /api/artifacts/{key} gives its bytes, which are hashed exactly
as received and compared with the line's sha256. Writes OUT_DIR/{id}.json (the
bytes), OUT_DIR/{id}.entry.json (the index line) and OUT_DIR/fetched.json (what
was fetched, when, and whether each seal matched). Exits 1 if any did not.
"""
import hashlib, json, sys, time, urllib.parse, urllib.request, urllib.error
from datetime import datetime, timezone
from pathlib import Path

BASE = "https://explorer.aeiiea.io"


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *a, **k):
        return None


OPENER = urllib.request.build_opener(NoRedirect)


def get(path, tries=4):
    for i in range(tries):
        try:
            with OPENER.open(BASE + path, timeout=60) as r:
                return r.status, dict(r.headers), r.read()
        except urllib.error.HTTPError as e:
            if e.code in (301, 302, 303, 307, 308):
                return e.code, dict(e.headers), b""
            if e.code == 429 and i < tries - 1:
                time.sleep(int(e.headers.get("Retry-After", "20")) + 1)
                continue
            raise
        except urllib.error.URLError:
            if i == tries - 1:
                raise
            time.sleep(2 ** (i + 1))


def key_for(rid):
    status, headers, _ = get("/r/" + rid)
    if status not in (301, 302, 303, 307, 308):
        raise SystemExit(f"{rid}: /r/ answered {status}, not one record")
    loc = headers.get("location") or headers.get("Location")
    q = urllib.parse.parse_qs(urllib.parse.urlparse(loc).query)
    return q["artifact"][0]


def main():
    out = Path(sys.argv[1])
    ids = sys.argv[2:]
    out.mkdir(parents=True, exist_ok=True)
    rows, bad = [], 0
    for rid in ids:
        key = key_for(rid)
        _, _, eb = get("/api/entry?key=" + urllib.parse.quote(key, safe=""))
        entry = json.loads(eb)
        line = entry.get("entry", entry)
        _, _, body = get("/api/artifacts/" + urllib.parse.quote(key, safe="/"))
        got = hashlib.sha256(body).hexdigest()
        want = str(line.get("sha256", "")).replace("sha256:", "")
        ok = got == want and got.startswith(rid)
        bad += 0 if ok else 1
        (out / f"{rid}.json").write_bytes(body)
        (out / f"{rid}.entry.json").write_bytes(eb)
        rows.append({"id": rid, "key": key, "sha256": got, "indexSha256": want,
                     "bytes": len(body), "sealMatches": ok,
                     "link": f"{BASE}/r/{rid}"})
        print(("ok   " if ok else "FAIL ") + rid + " " + got)
    (out / "fetched.json").write_text(json.dumps(
        {"fetchedAt": datetime.now(timezone.utc).isoformat(timespec="seconds"),
         "base": BASE, "records": rows}, indent=1) + "\n")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
