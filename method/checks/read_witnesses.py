#!/usr/bin/env python3
"""Read which records an outside timestamp covers, from the public archive.

  python3 -I read_witnesses.py INDEX_JSON OUT_JSON

The archive publishes its outside timestamps at /api/witness/evidence: each is a timestamp from an
outside authority over an inventory, a list of the archive's daily index files with a digest of each.
This script fetches that list and each inventory, checks that an inventory's SHA-256 is the one its
name and the evidence give, reads the last day each inventory lists, and counts the index records
filed after the last day any inventory of real records covers. It does not check the authority's
signature: that is done on the reader's own device at the archive's /verify page.
"""
import hashlib, json, re, sys, urllib.request

BASE = "https://explorer.aeiiea.io"

def get(path):
    with urllib.request.urlopen(BASE + path, timeout=120) as r:
        return r.read()

def main(index_json, out_json):
    idx = json.load(open(index_json, encoding="utf-8"))["entries"]
    ev = json.loads(get("/api/witness/evidence"))
    out, seen = [], {}
    for w in ev["witnesses"]:
        name = w["files"]["inventory"]
        if name not in seen:
            data = get("/api/witness/file/" + name)
            digest = hashlib.sha256(data).hexdigest()
            days = sorted(set(re.findall(r"manifest/([a-z_0-9]+)/(\d{4}-\d{2}-\d{2})\.jsonl", data.decode("utf-8", "replace"))))
            seen[name] = {"sha256_matches_its_name": digest == name.split(".")[0], "sha256_matches_the_evidence": "sha256:" + digest == w["snapshot"],
                          "index_files_listed": len(days), "first_day": days[0][1] if days else None, "last_day": days[-1][1] if days else None}
        out.append(dict({"obtained_utc": w["obtainedAt"], "authority": w["authority"], "record_types": w["types"], "index_files_the_evidence_says": w["manifests"], "inventory": name[:12]}, **seen[name]))
    real = [w for w in out if w["record_types"] == ["symposium_session"]]
    last_day = max(w["last_day"] for w in real)
    after = [e for e in idx if e["timestamp"][:10] > last_day]
    res = {"read_utc_day": "2026-12-19", "timestamps": out, "timestamps_over_real_records": len(real), "newest_obtained_utc": max(w["obtained_utc"] for w in real),
           "last_day_of_the_index_any_of_them_covers": last_day, "index_records": len(idx),
           "index_records_filed_after_that_day": len(after), "the_days_those_were_filed": sorted(set(e["timestamp"][:10] for e in after)),
           "index_records_filed_on_or_before_it": len(idx) - len(after)}
    json.dump(res, open(out_json, "w", encoding="utf-8"), indent=1)
    print(json.dumps(res, indent=1))

if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
