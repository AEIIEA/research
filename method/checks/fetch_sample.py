#!/usr/bin/env python3
"""Fetch a dated sample of public Symposium records, for checking a description of the instrument.

  python3 -I fetch_sample.py INDEX_JSON CACHE_DIR [OTHER_DIR_OF_RECORDS ...]

INDEX_JSON is the public index as fetched (/api/artifacts?limit=10000&offset=0). The sample is:
the records beginning nearest each date in BOUNDARIES (EACH_SIDE before and EACH_SIDE after), one
record in every SPREAD-th place across the whole index, every record the live page made, every record
whose arm as asked differs from the arm that ran, the longest runs, and the first and newest record of
each record format. Each record is fetched from the public archive with no key, its SHA-256 compared
with its index line, and written to CACHE_DIR/<sha256>.json. A record already in CACHE_DIR, or in one
of the other folders under that name, is not fetched again; its SHA-256 is still checked.
Writes CACHE_DIR/sample.json: which records, and why each is in.
"""
import hashlib, json, os, shutil, sys, time, urllib.parse, urllib.request

BASE = "https://explorer.aeiiea.io"
BOUNDARIES = ["2026-04-12T00:00", "2026-04-15T16:00", "2026-04-16T22:37", "2026-04-23T00:00", "2026-04-27T00:00", "2026-05-06T00:00",
              "2026-08-01T00:00", "2026-09-14T00:00", "2026-10-02T14:08", "2026-10-02T20:31", "2026-10-09T13:56", "2026-10-10T00:39",
              "2026-10-10T05:06", "2026-10-11T03:53", "2026-10-16T00:00", "2026-11-21T00:00"]
EACH_SIDE, SPREAD = 5, 100


def began(e):
    s = e["sessionId"].split("_")[1]
    return s[:13] + ":" + s[14:16] + ":" + s[17:19]


def main(index_json, cache, others):
    entries = sorted(json.load(open(index_json, encoding="utf-8"))["entries"], key=began)
    why = {}
    def add(e, reason):
        why.setdefault(e["sha256"].split(":")[1], {"began": began(e), "key": e["key"], "why": []})["why"].append(reason)
    for b in BOUNDARIES:
        i = next((k for k, e in enumerate(entries) if began(e) >= b), len(entries))
        for e in entries[max(0, i - EACH_SIDE):i]:
            add(e, "before " + b)
        for e in entries[i:i + EACH_SIDE]:
            add(e, "after " + b)
    for e in entries[::SPREAD]:
        add(e, "spread")
    for e in entries:
        s = e["summary"]
        if e.get("createdBy") != "batch-runner":
            add(e, "made by the live page")
        if s.get("mode") != s.get("effectiveMode"):
            add(e, "asked arm differs from the arm that ran")
        if s.get("auditorEnabled") is False:
            add(e, "auditor off")
    for e in sorted(entries, key=lambda e: -(e["summary"].get("turnCount") or 0))[:6]:
        add(e, "longest")
    for v in sorted(set(e["schemaVersion"] for e in entries)):
        xs = [e for e in entries if e["schemaVersion"] == v]
        add(xs[0], "first of format " + v); add(xs[-1], "newest of format " + v)
    os.makedirs(cache, exist_ok=True)
    fetched = reused = 0
    for h, info in why.items():
        p = os.path.join(cache, h + ".json")
        if not os.path.exists(p):
            src = next((os.path.join(o, h + ".json") for o in others if os.path.exists(os.path.join(o, h + ".json"))), None)
            if src:
                shutil.copyfile(src, p)
            else:
                url = BASE + "/api/artifacts/" + urllib.parse.quote(info["key"], safe="/")
                for attempt in range(4):
                    try:
                        with urllib.request.urlopen(url, timeout=120) as r:
                            data = r.read()
                        break
                    except Exception:
                        if attempt == 3:
                            raise
                        time.sleep(3 * (attempt + 1))
                open(p, "wb").write(data)
                fetched += 1
                time.sleep(0.25)
        else:
            reused += 1
        got = hashlib.sha256(open(p, "rb").read()).hexdigest()
        if got != h:
            os.remove(p)
            raise SystemExit("bytes do not match the index line: " + info["key"])
    json.dump({"index_records": len(entries), "sample": why}, open(os.path.join(cache, "sample.json"), "w", encoding="utf-8"), indent=1)
    print("%d records in the sample; %d fetched now; every one matches its index line" % (len(why), fetched))


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2], sys.argv[3:])
