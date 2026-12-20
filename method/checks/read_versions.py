#!/usr/bin/env python3
"""Read, from public sources only, which versions are current: nothing here is typed by hand.

  python3 -I read_versions.py CHECKER_MANIFEST_JSON CHECKER_COMMIT OUT_DIR

Reads the public archive's index in one request, takes the newest Symposium record, fetches its
bytes, checks them against the index line's SHA-256, and reads the marks the record carries of
what made it. CHECKER_MANIFEST_JSON is MANIFEST.json from a fresh public clone of the checker's
repository, and CHECKER_COMMIT is that clone's commit. Writes OUT_DIR/versions.json.
Reads only; needs no key.
"""
import collections, hashlib, json, sys, urllib.parse, urllib.request
from datetime import datetime, timezone
from pathlib import Path

BASE = "https://explorer.aeiiea.io"


def get(path):
    with urllib.request.urlopen(BASE + path, timeout=180) as r:
        return r.read()


def main(manifest_json, checker_commit, out_dir):
    idx = json.loads(get("/api/artifacts?limit=10000&offset=0"))["entries"]
    sym = [e for e in idx if e.get("artifactType") == "symposium_session"]
    newest = max(sym, key=lambda e: e["timestamp"])
    body = get("/api/artifacts/" + urllib.parse.quote(newest["key"]))
    sha = "sha256:" + hashlib.sha256(body).hexdigest()
    rec = json.loads(body)
    iv = rec["instrumentVersion"]
    d = iv.get("dialogue") or {}
    cond = d.get("conditions") or {}
    man = json.load(open(manifest_json, encoding="utf-8"))
    out = {
        "read_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "how": "made by a script from public sources; no value typed by hand",
        "archive": {
            "source": BASE + "/api/artifacts",
            "records_in_index": len(idx),
            "symposium_records": len(sym),
            "record_format_versions": dict(collections.Counter(e.get("schemaVersion") for e in sym).most_common()),
        },
        "newest_symposium_record": {
            "link": BASE + "/r/" + newest["sha256"].split(":")[1][:12],
            "sealed_utc": newest["timestamp"],
            "sha256": newest["sha256"],
            "bytes_match_the_index_line": sha == newest["sha256"],
            "record_format_version": rec.get("schemaVersion"),
            "code_commit": iv.get("codeCommit"),
            "standing_instruction_sha256": d.get("systemPromptHash"),
            "turn_prompt_sha256": cond.get("turnPromptHash"),
            "auditor_model": (iv.get("auditor") or {}).get("modelId"),
            "auditor_prompt_sha256": (iv.get("auditor") or {}).get("promptHashes"),
            "signal_engine_version": (iv.get("heuristics") or {}).get("engineVersion"),
            "signal_engine_sha256": (iv.get("heuristics") or {}).get("sourceHash"),
            "narrator_model": (iv.get("narrator") or {}).get("modelId"),
        },
        "checker": {
            "source": "https://github.com/AEIIEA/record-contract",
            "commit": checker_commit,
            "release": man.get("release"),
            "name": man.get("name"),
        },
    }
    Path(out_dir).mkdir(parents=True, exist_ok=True)
    Path(out_dir, "versions.json").write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8")
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main(*sys.argv[1:4])
