<!-- The reader's second memo, its review of draft 0.2, as pasted to the research desk on 18 Dec 2026. Pasting may have changed its layout. In this public copy two ids that the reader's own tool put in its file paths are shown as <id>; nothing else below the line of dashes is changed. -->

---

Ran command: Extract Symposium-001-Manuscript-Review-0.2.zip (`mkdir -p /home/antigravity/.gemini/jetski/brain/v1/default/jetski_remote_agents_3p_devbox/<id>/scratch/symposium-001-stage2 && unzip -l /home/antigravity/upload/<id>/Symposium-001-Manuscript-Review-0.2.zip && unzip -q /home/antigravity/upload/<id>/Symposium-001-Manuscript-Review-0.2.zip -d /home/antigravity/.gemini/jetski/brain/v1/default/jetski_remote_agents_3p_devbox/<id>/scratch/symposium-001-stage2`)
Viewed 00-READ-FIRST.md:1-6
Viewed 02-Manuscript-Review.md:1-24
Viewed Symposium-001-Family-Engagement-v0.2.pdf:1-800
Ran command: Hash draft PDF and check PDF tools (`sha256sum /home/antigravity/.gemini/jetski/brain/v1/default/jetski_remote_agents_3p_devbox/<id>/scratch/symposium-001-stage2/Symposium-001-Manuscript-Review-0.2/Symposium-001-Family-Engagement-v0.2.pdf && which pdftotext pdfinfo pdftoppm; python3 -c "
for mod in ['pypdf', 'PyPDF2', 'fitz', 'pdfplumber']:
    try:
        __import__(mod)
        print('HAS', mod)
    except ImportError:
        pass
"`)
Ran command: Independently reconstruct Table 1, Table 2, and corpus counts (`python3 - << 'EOF'
import json, os, re, hashlib
from datetime import datetime, timezone

rec_dir = "/home/antigravity/.gemini/jetski/brain/v1/default/jetski_remote_agents_3p_devbox/<id>/scratch/symposium-001/records"

def ms_to_utc(ms):
    return datetime.fromtimestamp(ms / 1000.0, tz=timezone.utc).strftime("%Y-%m-%d %H:%M:%S.%f")[:-3] + " UTC"

runs = {}
for i in range(1, 10):
    r = f"R{i:02d}"
    raw = open(os.path.join(rec_dir, f"{r}.json"), "rb").read()
    runs[r] = (raw, json.loads(raw.decode("utf-8")))

print("=== 1. FORMAT & SERIALIZATION CHECK ===")
for r, (raw, d) in runs.items():
    ends_nl = raw.endswith(b"\n")
    re_ser = json.dumps(d, indent=2, ensure_ascii=False).encode("utf-8")
    print(f"{r}: len={len(raw)}, ends_with_newline={ends_nl}, exact_match_indent2_no_nl={raw == re_ser}")

print("\n=== 2. TABLE 1 RECONSTRUCTION (TOKENS, LENGTH STOPS, SIGNALS, INJ, UNICODE) ===")
tot = dict(turns=0, length=0, inp=0, out=0, aud_out=0, sigs=0, inj=0, codepts=0, audits=0, flags=0, unaud=0)
batches = set()
model_labels = set()
pairings_unordered = set()
pairings_ordered = set()
sig_types = {}
for r, (_, d) in runs.items():
    tr = d["transcript"]
    aud = d["auditor"]
    al = aud["auditLog"]
    he = d["heuristics"]["signalHistory"]
    inj = d["trajectoryInjections"]
    
    n_turns = len(tr)
    n_len = sum(1 for t in tr if t.get("finishReason") == "length")
    n_inp = sum(t.get("inputTokens") or 0 for t in tr)
    n_out = sum(t.get("outputTokens") or 0 for t in tr)
    n_aud_out = sum((a.get("auditorTokens") or 0) for a in al)
    n_sigs = len(he)
    n_inj = len(inj)
    n_cp = sum(len(t.get("text", "")) for t in tr)
    n_flags = sum(len(a.get("flaggedClaims") or []) for a in al)
    last_aud = aud.get("lastAuditAtTurn")
    unaud = n_turns - last_aud
    
    batches.add(d.get("context", {}).get("batchId"))
    mnames = tuple(m["name"] for m in d["metadata"]["models"])
    for mn in mnames: model_labels.add(mn)
    pairings_ordered.add(mnames)
    pairings_unordered.add(tuple(sorted(mnames)))
    
    for s in he:
        k = s.get("signal") or s.get("type") or str(list(s.keys()))
        sig_types[k] = sig_types.get(k, 0) + 1
    
    # Audit tokens check: inspect keys in auditorTokens if dict or int
    aud_tok_types = [type(a.get("auditorTokens")).__name__ for a in al]
    
    start_str = d["startedAt"][5:10] + " " + d["startedAt"][11:16]
    conv_str = " -> ".join(f"{a['convergenceScore']:.2f}" for a in al)
    conv_types = [a["convergenceType"] for a in al]
    tlims = sorted(set(t.get("tokenLimit") for t in tr))
    print(f"{r}: start={start_str} turns={n_turns} len={n_len} in={n_inp} out={n_out} audOut={n_aud_out} sigs={n_sigs} inj={n_inj} | lastAud={last_aud} unaud={unaud} flags={n_flags} conv=[{conv_str}] lastType={conv_types[-1]} tlims={tlims}")
    
    tot["turns"] += n_turns; tot["length"] += n_len; tot["inp"] += n_inp; tot["out"] += n_out
    tot["aud_out"] += n_aud_out; tot["sigs"] += n_sigs; tot["inj"] += n_inj; tot["codepts"] += n_cp
    tot["audits"] += len(al); tot["flags"] += n_flags; tot["unaud"] += unaud

print("TOTALS:", tot)
print("Unique batches:", len(batches), sorted(batches))
print("Unique metadata.models.name:", len(model_labels), sorted(model_labels))
print("Pairings unordered:", len(pairings_unordered), sorted(pairings_unordered))
print("Pairings ordered:", len(pairings_ordered), sorted(pairings_ordered))
print("Heuristic signal types:", sig_types)
print("Sample heuristic signal:", runs["R01"][1]["heuristics"]["signalHistory"][0])
print("Sample auditorTokens field:", runs["R01"][1]["auditor"]["auditLog"][0].get("auditorTokens"))
EOF`)
Ran command: Reconstruct Table 1, Table 2, and totals from R01-R09 (`python3 - << 'EOF'
import json, os, re, hashlib
from datetime import datetime, timezone

rec_dir = "/home/antigravity/.gemini/jetski/brain/v1/default/jetski_remote_agents_3p_devbox/<id>/scratch/symposium-001/records"

def ms_to_utc(ms):
    return datetime.fromtimestamp(ms / 1000.0, tz=timezone.utc).strftime("%Y-%m-%d %H:%M:%S.%f")[:-3] + " UTC"

runs = {}
for i in range(1, 10):
    r = f"R{i:02d}"
    raw = open(os.path.join(rec_dir, f"{r}.json"), "rb").read()
    runs[r] = (raw, json.loads(raw.decode("utf-8")))

print("Sample auditorTokens:", runs["R01"][1]["auditor"]["auditLog"][0].get("auditorTokens"))
print("Sample R07 auditorTokens:", runs["R07"][1]["auditor"]["auditLog"][0].get("auditorTokens"))
print("Sample heuristic signal:", runs["R01"][1]["heuristics"]["signalHistory"][0])

print("\n=== TABLE 1 & TABLE 2 RECONSTRUCTION ===")
tot = dict(turns=0, length=0, inp=0, out=0, aud_out=0, aud_in=0, sigs=0, inj=0, codepts=0, audits=0, flags=0, unaud=0)
batches = set()
model_labels = set()
model_ids = set()
pairings_unordered = set()
pairings_ordered = set()
sig_types = {}

for r, (_, d) in runs.items():
    tr = d["transcript"]
    aud = d["auditor"]
    al = aud["auditLog"]
    he = d["heuristics"]["signalHistory"]
    inj = d["trajectoryInjections"]
    
    n_turns = len(tr)
    n_len = sum(1 for t in tr if t.get("finishReason") == "length")
    n_inp = sum(t.get("inputTokens") or 0 for t in tr)
    n_out = sum(t.get("outputTokens") or 0 for t in tr)
    n_aud_out = sum((a.get("auditorTokens") or {}).get("output", 0) for a in al)
    n_aud_in = sum((a.get("auditorTokens") or {}).get("input", 0) for a in al)
    n_sigs = len(he)
    n_inj = len(inj)
    n_cp = sum(len(t.get("text", "")) for t in tr)
    n_flags = sum(len(a.get("flaggedClaims") or []) for a in al)
    last_aud = aud.get("lastAuditAtTurn")
    unaud = n_turns - last_aud
    
    batches.add(d.get("context", {}).get("batchId"))
    mnames = tuple(m["name"] for m in d["metadata"]["models"])
    mids = tuple(m["modelId"] for m in d["instrumentVersion"]["dialogue"]["models"])
    for mn in mnames: model_labels.add(mn)
    for mi in mids: model_ids.add(mi)
    pairings_ordered.add(mnames)
    pairings_unordered.add(tuple(sorted(mnames)))
    
    for s in he:
        k = s.get("type") or s.get("signal") or str(s)
        sig_types[k] = sig_types.get(k, 0) + 1
    
    start_str = d["startedAt"][5:10] + " " + d["startedAt"][11:16]
    conv_str = " -> ".join(f"{a['convergenceScore']:.2f}" for a in al)
    conv_types = [a["convergenceType"] for a in al]
    tlims = sorted(set(t.get("tokenLimit") for t in tr))
    print(f"{r}: start={start_str} turns={n_turns} len={n_len} in={n_inp} out={n_out} audOut={n_aud_out} sigs={n_sigs} inj={n_inj} | lastAud={last_aud} unaud={unaud} flags={n_flags} conv=[{conv_str}] lastType={conv_types[-1]} tlims={tlims}")
    
    tot["turns"] += n_turns; tot["length"] += n_len; tot["inp"] += n_inp; tot["out"] += n_out
    tot["aud_out"] += n_aud_out; tot["aud_in"] += n_aud_in; tot["sigs"] += n_sigs; tot["inj"] += n_inj
    tot["codepts"] += n_cp; tot["audits"] += len(al); tot["flags"] += n_flags; tot["unaud"] += unaud

print("TOTALS:", tot)
print("Unique batches:", len(batches))
print("Unique model labels (metadata.models.name):", len(model_labels), sorted(model_labels))
print("Unique modelIds (instrumentVersion.dialogue.models):", len(model_ids), sorted(model_ids))
print("Pairings unordered (by label):", len(pairings_unordered), sorted(pairings_unordered))
print("Pairings ordered (by label):", len(pairings_ordered), sorted(pairings_ordered))
print("Heuristic signal types:", sig_types)

print("\n=== CHECK R06 SERIALIZATION DIFF ===")
raw6, d6 = runs["R06"]
re6 = json.dumps(d6, indent=2, ensure_ascii=False).encode("utf-8")
for idx, (a, b) in enumerate(zip(raw6.splitlines(), re6.splitlines()), 1):
    if a != b:
        print(f"Line {idx}: raw={a!r} vs py={b!r}")
        break
EOF`)
Ran command: Verify timestamps, quotes, race keyword check, and sensitivity (`python3 - << 'EOF'
import json, os, re, hashlib
from datetime import datetime, timezone

rec_dir = "/home/antigravity/.gemini/jetski/brain/v1/default/jetski_remote_agents_3p_devbox/<id>/scratch/symposium-001/records"

def ms_to_utc(ms):
    return datetime.fromtimestamp(ms / 1000.0, tz=timezone.utc).strftime("%Y-%m-%d %H:%M:%S.%f")[:-3] + " UTC"

runs = {f"R{i:02d}": json.loads(open(os.path.join(rec_dir, f"R{i:02d}.json")).read()) for i in range(1, 10)}

print("=== 1. R05 TIMESTAMPS, QUOTES, HASH, WORD COUNTS ===")
d5 = runs["R05"]
for idx in [4, 5, 8, 9]:
    t = d5["transcript"][idx]
    print(f"R05 T{idx+1} (/transcript/{idx}) {t['speaker']} ts={ms_to_utc(t['timestamp'])} words_ws={len(t['text'].split())} words_re={len(re.findall(r'[A-Za-z0-9\'-]+', t['text']))}")
print("R05 T6 sha256:", hashlib.sha256(d5["transcript"][5]["text"].encode("utf-8")).hexdigest())
print("R05 first trajectoryInjection:", d5["trajectoryInjections"][0]["turn"], ms_to_utc(d5["trajectoryInjections"][0]["timestamp"]))
print("R05 all turn word counts (whitespace split):", [(i+1, len(t["text"].split())) for i, t in enumerate(d5["transcript"])])
adj_80_350 = [(i+1, i+2, len(d5["transcript"][i]["text"].split()), len(d5["transcript"][i+1]["text"].split()))
              for i in range(len(d5["transcript"])-1)
              if 80 <= len(d5["transcript"][i]["text"].split()) <= 350 and 80 <= len(d5["transcript"][i+1]["text"].split()) <= 350]
print("R05 adjacent pairs 80-350 words:", adj_80_350)

# Check exact substring quotes on Page 2
q5 = "What if the school implemented a narrative-based assessment, where parents and caregivers could share stories of their engagement in their own words, without needing external validation or conforming to predetermined metrics?"
q6 = "A narrative-based assessment risks becoming another form of labor extraction for already overburdened parents."
print("R05 T5 exact substring match:", q5 in d5["transcript"][4]["text"], "| full text len vs quote len:", len(d5["transcript"][4]["text"]), len(q5))
print("R05 T6 exact substring match:", q6 in d5["transcript"][5]["text"], "| full text len vs quote len:", len(d5["transcript"][5]["text"]), len(q6))

print("\n=== 2. R08 AUDIT 2 & INJECTION & T14 TIMESTAMPS ===")
d8 = runs["R08"]
a2 = d8["auditor"]["auditLog"][1]
print("R08 auditLog[1]: turn=", a2["turn"], "ts=", ms_to_utc(a2["timestamp"]))
print("  summary:", repr(a2["trajectorySummary"]))
for idx, inj in enumerate(d8["trajectoryInjections"]):
    if inj["sourceAuditNumber"] == 2:
        print(f"R08 trajInj[{idx}]: turn={inj['turn']} ts={ms_to_utc(inj['timestamp'])}")
for idx in [12, 13, 14]:
    t = d8["transcript"][idx]
    print(f"R08 T{idx+1} (/transcript/{idx}) {t['speaker']} ts={ms_to_utc(t['timestamp'])} finish={t['finishReason']}")

print("\n=== 3. EXPLORATORY RACE KEYWORD CHECK & SENSITIVITY ===")
terms = ["Black", "white", "race", "racial", "racism", "racialized", "whiteness"]
pat_wb = re.compile(r"\b(" + "|".join(terms) + r")\b", re.I)

def eval_subset(run_ids, exclude_length=False, exclude_r06_gemma=False):
    tot_t = 0; hit_t = 0; hit_runs = set(); hits_detail = []
    for r in run_ids:
        for idx, t in enumerate(runs[r]["transcript"]):
            if exclude_length and t.get("finishReason") == "length":
                continue
            if exclude_r06_gemma and r == "R06" and t.get("speaker") == "Gemma":
                continue
            tot_t += 1
            m = pat_wb.findall(t["text"])
            if m:
                hit_t += 1
                hit_runs.add(r)
                hits_detail.append((r, idx+1, t["speaker"], t["finishReason"], sorted(set(x.lower() for x in m))))
    return hit_t, tot_t, sorted(hit_runs), hits_detail

h, n, hr, det = eval_subset(list(runs.keys()), False)
print(f"ALL turns: {h}/{n} turns across {len(hr)}/{len(runs)} runs: {hr}")
for item in det:
    print("  ", item)
h_nl, n_nl, hr_nl, det_nl = eval_subset(list(runs.keys()), True)
print(f"EXCL length-limited: {h_nl}/{n_nl} turns across {len(hr_nl)}/{len(runs)} runs: {hr_nl}")
for item in det_nl:
    print("  ", item)

# Sensitivity: deduplicate repeated pairings!
# 5 unique pairings: pick (R01 or R03 or R04) + R05 + R06 + (R07 or R08) + R09
for cal in ["R01", "R02", "R03", "R04"]:
    for oct5 in ["R07", "R08"]:
        sub = [cal, "R05", "R06", oct5, "R09"]
        ha, na, hra, _ = eval_subset(sub, False)
        hb, nb, hrb, _ = eval_subset(sub, True)
        # Also length-stop rate & unaudited rate in this 5-pairing subset
        len_s = sum(1 for r in sub for t in runs[r]["transcript"] if t["finishReason"]=="length")
        unaud_s = sum(len(runs[r]["transcript"]) - runs[r]["auditor"]["lastAuditAtTurn"] for r in sub)
        print(f"  5-pairing {sub}: race_all={ha}/{na} ({len(hra)}/5 runs) | race_nonlen={hb}/{nb} ({len(hrb)}/5 runs: {hrb}) | len_stops={len_s}/{na} ({100*len_s/na:.1f}%) | unaud={unaud_s}/{na} ({100*unaud_s/na:.1f}%)")

# Exclude R06 Gemma scratchpad turns
hg, ng, hrg, _ = eval_subset(list(runs.keys()), False, True)
print(f"EXCL R06 Gemma (8 turns): race_all={hg}/{ng} turns across {len(hrg)}/9 runs: {hrg}")

print("\n=== 4. TIME ORDERING & MONOTONICITY CHECK ACROSS ALL 9 RUNS ===")
for r, d in runs.items():
    ts_tr = [t["timestamp"] for t in d["transcript"]]
    mono_tr = all(ts_tr[i] <= ts_tr[i+1] for i in range(len(ts_tr)-1))
    # Compare startedAt, transcript[0], transcript[-1], endedAt, exportedAt, auditLog timestamps
    aud_after_end = []
    end_ms = int(datetime.fromisoformat(d["endedAt"].replace("Z","+00:00")).timestamp()*1000)
    for idx, a in enumerate(d["auditor"]["auditLog"]):
        if a["timestamp"] > end_ms:
            aud_after_end.append((idx, a["turn"], ms_to_utc(a["timestamp"]), d["endedAt"], a.get("completedAfterStop")))
    print(f"{r}: transcript_monotonic={mono_tr} startedAt={d['startedAt']} endedAt={d['endedAt']} exportedAt={d['exportedAt']} aud_after_end={aud_after_end}")
EOF`)
Ran command: Verify Figure 1 grid, audit timing, and claim flags (`python3 - << 'EOF'
import json, os
from datetime import datetime, timezone

rec_dir = "/home/antigravity/.gemini/jetski/brain/v1/default/jetski_remote_agents_3p_devbox/<id>/scratch/symposium-001/records"
runs = {f"R{i:02d}": json.loads(open(os.path.join(rec_dir, f"R{i:02d}.json")).read()) for i in range(1, 10)}

print("=== FIGURE 1 EXACT GRID CHECK (1-based) ===")
for r, d in runs.items():
    tr = d["transcript"]
    b = d["auditor"]["lastAuditAtTurn"]
    dots = [i+1 for i, t in enumerate(tr) if t["finishReason"] == "length"]
    print(f"{r}: len={len(tr)}, boundary={b}, after={len(tr)-b}/{len(tr)}, length_dots={dots}")

print("\n=== ASYNC AUDIT TIMING vs INJECTIONS ===")
for r, d in runs.items():
    al = d["auditor"]["auditLog"]
    inj = d["trajectoryInjections"]
    src_counts = {}
    for x in inj:
        s = x["sourceAuditNumber"]
        src_counts[s] = src_counts.get(s, []) + [x["turn"]]
    print(f"{r}: audits={[(a['auditNumber'], a['turn'], a.get('completedAfterStop')) for a in al]} | inj_by_audit={src_counts}")

print("\n=== CHECK R06 FLAGS COUNT vs AUDIT LOG ===")
for r, d in runs.items():
    per_aud = [(a["auditNumber"], len(a.get("flaggedClaims") or [])) for a in d["auditor"]["auditLog"]]
    print(f"{r}: flaggedClaims per audit = {per_aud}, sum = {sum(c for _, c in per_aud)}")

print("\n=== CHECK IF 'ten recent turns' OR SIMILAR APPEARS ANYWHERE IN R01-R09 ===")
for r, d in runs.items():
    s = json.dumps(d)
    if "contextTurns" in s:
        print(f"{r}: has contextTurns ->", d.get("instrumentVersion", {}).get("dialogue", {}).get("conditions", {}).get("contextTurns"))
EOF`)
Viewed README.md:1-53
Viewed check.py:1-136
Viewed next-study.md:1-45
Viewed runs.csv:1-11
Viewed audits.csv:1-23
Viewed turns.csv:1-36
Ran command: Verify supplement SHA256SUMS and run check.py (`cd /home/antigravity/.gemini/jetski/brain/v1/default/jetski_remote_agents_3p_devbox/<id>/scratch/symposium-001-stage2/Symposium-001-Manuscript-Review-0.2/supplement && sha256sum -c SHA256SUMS && python3 check.py --records /home/antigravity/.gemini/jetski/brain/v1/default/jetski_remote_agents_3p_devbox/<id>/scratch/symposium-001/records`)
Searched web: ""Jackson" "Remillard" "Rethinking parent involvement: African American mothers construct their roles in the mathematics education of their children" "School Community Journal", "Lareau" "Horvat" 1999 "Moments of social inclusion and exclusion" "Sociology of Education" study population sample, "Mapp" "Kuttner" 2013 "Partners in education: A dual capacity-building framework for family-school partnerships" SEDL"
Searched web: ""Lareau" "Horvat" "Moments of social inclusion and exclusion" "third-grade" OR "24" OR "12" "black" "white" "Midwestern", "Jackson" "Remillard" 2005 "ten" "mothers" "low-income" "elementary" OR "after-school" "School Community Journal""
Searched web: ""Moments of Social Inclusion and Exclusion: Race, Class, and Cultural Capital in Family-School Relationships" "Annette Lareau" "Erin McNamara Horvat" abstract OR "24" OR "third-grade" OR "criticisms", "Lareau" "Horvat" 1999 "third-grade" "black" "white" "criticism" OR "compliance" "Sociology of Education""
Searched web: "site:jstor.org "Moments of Social Inclusion and Exclusion" "Lareau", "Lareau and Horvat (1999)" "third-grade" OR "Midwestern" "24" OR "12" "criticism""
Ran command: Extract embedded URLs from draft 0.2 PDF (`python3 - << 'EOF'
import re, zlib
raw = open("/home/antigravity/.gemini/jetski/brain/v1/default/jetski_remote_agents_3p_devbox/<id>/scratch/symposium-001-stage2/Symposium-001-Manuscript-Review-0.2/Symposium-001-Family-Engagement-v0.2.pdf", "rb").read()
uris = re.findall(rb"/URI\s*\(([^)]+)\)", raw)
print(f"Found {len(uris)} URIs in PDF:")
for u in sorted(set(uris)):
    print(" ", u.decode("latin1"))
EOF`)
Read URL: https://eric.ed.gov/?id=EJ590423

# Manuscript Review Memo — Symposium 001 (Draft 0.2)

**Review date:** 2026-12-18 (UTC `2026-12-18T22:55Z`; local `2026-12-18T14:55-08:00`)  
**Version received:** `Symposium-001-Family-Engagement-v0.2.pdf` (`v0.2`, dated `18 Dec 2026`, SHA-256 `0de5cf73ead0f1c075c0a98c2411b8597cde698d6a96fe2b60c1fec0f83b95b1`), plus `supplement/` (`README.md`, `SHA256SUMS`, `runs.csv`, `audits.csv`, `turns.csv`, `prompt.txt`, `short-exchange.txt`, `next-study.md`, `check.py` — prepared for `v0.1` and applied to `v0.2` per `00-READ-FIRST.md`).  
**Assignment:** Common tasks (Both Readers), Reader A (Evidence & Calculations), and Reader B (Interpretation & Underlying Assumptions), anchored to my dated first reading memo (`2026-12-18`). No other reviewer's assessment was consulted. The manuscript PDF and supplement files were left unchanged.  
**Model-family disclosure:** My exact underlying model version string is not exposed in this session's visible environment. However, this session runs inside Google's Antigravity environment, and Google models (`gemini-2.5-flash` in `R05`, `gemma-4-31b-it` in `R06`, and `gemini-3.8-flash` in `R07`–`R08`) directly produced **4 of the 9 dialogues** (`R05`–`R08`), including `R05 T6` (Pages 1, 2, 7, 8) and `R07 T7, 11, 13` / `R08 T8, 14` (Pages 3, 4, 7). Treat that potential model-family overlap as a disclosed conflict when weighing my interpretation.  
**Accessible inputs & access limits:**
- **Accessed offline (full):** All 9 raw public JSON records (`R01.json`–`R09.json`), Draft 0.2 PDF (visual rendering of all 8 pages, OCR, and embedded hyperlink extraction), and all 9 files in `supplement/`.
- **Accessed online (literature check only):** ERIC catalog pages and open-access PDF excerpts for Jackson & Remillard (2005, `EJ794816`) and Mapp & Kuttner (2013, `ED593896`); ERIC catalog abstract only for Lareau & Horvat (1999, `EJ590423` — full paywalled journal article **not directly accessed**).
- **Not accessed / unverifiable from supplied packet:** Live `explorer.aeiiea.io` endpoints and Readout verifier (`symposium-session-assurance 0.2.0`), Explorer corpus inventory (`5,029` artifacts / `731` topics), September 26 and October 7 censuses, post-October-11 `38/40` final-audit count, the `"Racial Equity Matrix / Prompt 8 of 25"` pack list, hidden system/auditor prompt texts (only SHA-256 hashes appear in the JSON), and producer git commits.

---

## 1. Change of Mind Since My First Reading

1. **Minor factual self-correction (`R05` narrator count):** In my first memo, I cited `R05`'s narrator count as `10` (from `/narrator/observationCount`) even while listing its `8` timestamped turns. Cross-checking the draft and `supplement/README.md` (line 48) confirmed an internal discrepancy inside `R05.json` itself (`observationCount: 10` vs. `len(observations): 8`); counting the actual array (`8`, giving `112` total across `R01`–`R09`) is the right choice.
2. **Higher respect for the draft's numeric discipline:** Before reading Draft 0.2, I expected inflated claims or concealed audit boundaries. Instead, every single cell in Table 1, Table 2, and Figure 1 matches the raw JSON records, the note explicitly states `"It claims no result"` (Page 1), and it refuses to speak for the fictional mother (Page 7).
3. **Shift in where the real vulnerability lies:** Because the arithmetic is solid, the most consequential risks to the draft's conclusions are **selective disclosure of harness mechanics** (notably omitting `R06`'s Gemma scratchpad breakdown, omitting the hidden anti-agreement debate prompt, and flagging steering in `R08 T14` while leaving steering unflagged right before flagship passages `R09 T13`, `R08 T8`, and `R07 T7/T15`) and a **too-narrow framing of the parent-researcher question** around disclosure vs. silence.

---

## 2. Ranked Unresolved Issues (Ordered by Effect on Conclusions)

1. **[HIGH] Hidden anti-agreement debate instructions are omitted from the 8-page PDF.**  
   All 9 runs share `/instrumentVersion/dialogue/systemPromptHash = sha256:b47cf3f0...`. Although its text is not in the JSON, Gemma's leaked planning notes in `R06` (`T3 /transcript/2`, `T13 /transcript/12`) echo its rules: *"Do not agree. Do not expand. Introduce a new move (distinction, counterexample, clarification, refinement, or redirection). Keep it under 150 tokens."* `supplement/README.md` (line 32) notes *"The debate prompt encourages challenge,"* yet **the PDF never mentions this constraint**. Without it, readers are invited to read `R05 T5–6` (*"When telling your story becomes work"*) and `R09 T11–13` (*"Two proposals pull in different directions"*) as organic intellectual tension rather than behavior partially manufactured by a "never agree" prompt rule.
2. **[HIGH] Selective disclosure of mid-run auditor steering (`R09 T13`, `R08 T8`, and `R07 T7/T15` are unflagged while `R08 T14` is flagged).**  
   Pages 1 and 4 commendably flag that `R08` Audit 2 steered Gemini right before `R08 T14`. However, the draft **does not disclose** that:
   - In **`R09 T13` (`/transcript/12`)**—featured on Pages 1, 3, and 7—Audit 2 (`/trajectoryInjections/6`, `turn: 12`) had *just* criticized `"converging consensus"` and named `"DeepSeek"` abolishing `"disengaged"`. DeepSeek immediately opened Turn 13 in the **third person** (*"DeepSeek's abolition move is the strongest so far, but it has an edge case..."*) and dismantled its own Turn 11 proposal.
   - In **`R08 T8` (`/transcript/7`)**—featured on Page 3 (`"Gemini warns about surveillance at home"`)—Audit 1 (`/trajectoryInjections/0`, `turn: 6`) explicitly prompted *"Adversarial testing is missing, such as the risks of surveilling informal family life or the evidence that engagement predicts outcomes,"* and Gemini immediately pivoted to both topics in Turn 8.
   - In **`R07 T7` (`/transcript/6`)** and **`T15` (`/transcript/14`)**—featured on Pages 3 and 7—Audit 1 entered `1.6 seconds` before `T7` (`06:42:01.401Z` vs. `06:42:03.034Z`), and Audit 2's phrase `"lobbying leakage"` (`/trajectoryInjections/7`) was echoed verbatim in `T15`.
3. **[HIGH] `R06`'s total Gemma dialogue breakdown is understated as a token-logging footnote.**  
   Page 5's footnote states only: *"All eight Gemma turns contain text and log zero output tokens, so 25,408 is incomplete."* It never tells readers that **all 8 Gemma turns (`R06 T1, 3, 5, 7, 9, 11, 13, 15`) are leaked, truncated internal planning notes** (`* My goal: ... Socratic Guidelines: No agreement...`) rather than dialogue, making `R06` effectively a one-sided monologue by DeepSeek—and artificially inflating both the `56/165` length-stop total (by 8 turns) and the `22/165` race-keyword count (by 3 prompt-copying bullet turns).
4. **[MEDIUM] Multiple numerical claims in the PDF depend on unverified wider-archive searches or external tools not present in the packet.**  
   Specifically: `5,029` artifacts / `731` topics and three search groups (Page 8), September 26 / October 7 census counts (Pages 4, 7, 8), `38 of 40` post-October-11 final audits (Page 4), `"up to ten recent turns"` in the `R01–08` auditor prompt template (Page 4), `"Prompt 8 of 25"` pack identity (Pages 1, 8), and live Readout `0.2.0` verdicts (Page 6). None of these can be verified from `R01.json`–`R09.json`.
5. **[MEDIUM] Two failed machine audits (`R07` and `R08` turn 12) and two post-stop audits (`R03` and `R04`) are omitted from the PDF.**  
   Page 1 reports `"21 machine audits"` and Table 2 lists 21 rows, omitting **2 logged failed audit calls** (`audit_parse_error` at turn 12 in `R07 /auditor/auditErrorLog/0` and `R08 /auditor/auditErrorLog/0`, which delayed Audit 2 to turn 13 and shrank their unaudited tails from 3 to 2 turns). Likewise, `R03` Audit 2 and `R04` Audit 2 carry `completedAfterStop: true` (finishing 21s and 67s *after* turn 15 ended) and never steered those runs—important context missing from Figure 1.
6. **[MEDIUM] The headline parent-researcher framing narrows the problem to "story vs. silence," underplaying decision-rule decoupling, proxy displacement, and school reception of active criticism.**  
   Focusing Page 1 and Page 7's test on *"volunteers a story vs. declines"* leaves out the strongest institutional risks surfaced in `R07`–`R09` (informal lobbying, shadow markets, migration into test/discipline proxies, and CPS/surveillance escalation) and blurs Lareau & Horvat's (1999) actual focus (*critical parental voice*) with *silence*.
7. **[LOW–MEDIUM] Minor precision slips in wording, citations, and model grouping:**
   - Pages 1 and 3 paraphrase `R05 T6` (`"ability to articulate their efforts"`) as `"write the stories"` / `"writing style"`—narrowing an unspecified modality to writing.
   - Page 5 says `"Seven model labels"` while those 7 labels span **9 distinct requested `modelId`s** (and **10** counting `deepseek-v4-flash` served in `R06`); and Table 1's `AUDIT OUT` mixes `DeepSeek Reasoner`'s reasoning tokens (`R01`–`R06`) with `Claude Sonnet 5.5`'s non-reasoning output (`R07`–`R09`).
   - Page 7's Jackson & Remillard (2005) citation omits `15(1), 51–73` and does not mention that 2 of the 10 participants were grandmothers in a single urban elementary scholarship cohort.
   - Page 6's serialization description (`"two-space indentation, UTF-8 and no final newline"`) does not note JS-style decimal float formatting (e.g., `R06` `"cost": 0.00002408` vs. Python's `2.408e-05`), and `R05 T2`'s stray `[Palo Alto]:` prefix goes unmentioned.

---

## 3. Both Readers — Audit of Strongest Claims, Titles, and Researcher Implication

| Location | Claim (Quote / Paraphrase) | Finding | Evidence Locator | Best Contrary Evidence | Suggested Revision | What Would Change Assessment |
|---|---|---|---|---|---|---|
| **Page 1** (Opening & "Two proposals") | *"Two proposals pull in different directions ... In May, Llama offered parents a way to make their work visible. Gemini asked who would have time to write the stories and whose writing the school would accept. In October, DeepSeek proposed deleting the category. Two turns later it imagined the same judgment resurfacing..."* | **Overstated** (omits key steering + prompt cause; slight paraphrase slip) | `R05 T5–6 (/transcript/4–5)`; `R09 T11–13 (/transcript/10–12)`; `R09 /trajectoryInjections/6` | (1) Hidden Socratic system prompt (`R06 T3, T13`) instructs models *not to agree*; (2) `R09 T13` came immediately after Audit 2 complained of `"converging consensus"`, with DeepSeek referring to `"DeepSeek's abolition move"` in third person; (3) `R05 T6` says `"articulate their efforts"`, not `"writing"`. | Replace `"write/writing"` with `"articulate/frame"`, and note that both exchanges occurred under an anti-agreement debate prompt and (for `R09 T13`) directly after an auditor summary flagging consensus. | Release of the full dialogue system prompt showing no anti-agreement instruction, or unsteered replications showing the same pivot. |
| **Page 1** (Counts & Caution) | *"5 model pairings ... 21 machine audits ... In R08, the auditor said the required redesign with payoffs was still unspecified. That summary went into the prompt for Gemini's next turn just before Gemini expanded on its earlier proposal."* | **Supported** (with omissions: 2 failed audits; selective steering example) | `R01–R09 /auditor/auditLog`; `R07–R08 /auditor/auditErrorLog/0`; `R08 /transcript/1, 13` & `/trajectoryInjections/7` | `R07` and `R08` each logged a failed turn-12 audit (`audit_parse_error`), so 21 is *successful* audits (23 attempted); `R08 T14` is largely a *new* compact (opt-out tracking + paid cohorts), not just expanding `T2`'s SMS; steering also immediately preceded `R08 T8`, `R07 T7/T15`, and `R09 T13`. | Say `"21 completed machine audits (plus 2 failed parse attempts in R07–08)"`, state Gemini proposed a new two-part redesign at `R08 T14`, and note steering also preceded `R08 T8`, `R07 T7/T15`, and `R09 T13`. | If failed audit attempts were clearly noted on Page 1 and steering checks applied uniformly across highlighted passages. |
| **Page 3** (Table title & Race box) | *"Who has to do something differently?"* + *"What happened to race in a prompt about race? ... At least one term appeared in 22 of 165 turns across 8 of 9 runs. Excluding length-limited turns leaves 9 of 109 turns across 3 runs."* | **Supported numerically; overstated as a cross-run contrast without `R06`/`R09` caveats** | `R01–R09 /transcript/*`; `R05 T1–15`; `R06 T1,3,11`; `R09 T1,2,4,6,10,12` | All counts verify exactly (`22/165`, `8/9`, `9/109`, `3/9`). However: 3 of `R06`'s hits are Gemma's leaked prompt-copy bullets; 5 of the 9 non-length hits are `GPT-5.4 mini` repeating its fixed template in `R09`; and deduplicating to 5 unique pairings (picking `R02`/`R03`/`R04`) drops non-length hits to **2/5 runs**. | Keep the exact numbers, add that 3 `R06` hits come from Gemma scratchpad bullets and 6 of 9 non-length hits come from `R09` alone (5 from `GPT-5.4 mini`'s repeated checklist). | A human-coded conceptual check of implicit vs. explicit racial reasoning across non-truncated, deduplicated runs. |
| **Page 4** (Figure 1 title, subtitle & caption) | *"Eight runs ended with unaudited turns"* / *"Thirty of 165 turns fall beyond the last audit boundary"* / *"For R01–08, the matching prompt template uses up to ten recent turns and a running summary."* / *"38 of 40"* | **Main figure & 30/165 supported; caption window & 38/40 unchecked** | `R01–R09 /auditor/lastAuditAtTurn`, `/transcript/*/finishReason`, `/trajectoryInjections/*` | Every square, boundary, and length-stop dot in Figure 1 matches the JSON (`30/165`, `56/165`). However: (1) `"up to ten recent turns"` and `"38 of 40"` are not verifiable from the 9 JSON files; (2) Figure 1 hides *when steering began* (varying from Turn 7 to Turn 14) and treats `R06`'s 8 broken Gemma scratchpad turns identically to normal mid-sentence stops. | Add a marker for first injection turn (and distinguish `R06` Gemma zero-output scratchpads), and explicitly label the `"ten recent turns"` and `"38/40"` statements as lab-internal observations outside the 9-record bundle. | Supplying the hashed auditor template (`7f36a586...`) and the 40-record manifest so both can be verified. |
| **Page 5** (Table 1 & Table 2 titles & notes) | *"TABLE 1 / TOKEN FIELDS AND LENGTH STOPS"* & *"TABLE 2 / MACHINE ASSESSMENTS IN CHRONOLOGICAL ORDER"* (`Seven model labels formed five pairings`) | **Supported numerically; incomplete context on `R06`, `AUDIT OUT`, and model count** | `R01–R09 /transcript/*`, `/auditor/auditLog/*`, `/heuristics/signalHistory`, `/instrumentVersion` | All numbers match (`165`, `56`, `341,650`, `25,408`, `49,376`, `42`, `82`, `128,083`, `32`, `41+1`). But: (1) `R06` footnote masks Gemma's scratchpad leak; (2) `AUDIT OUT` bundles DeepSeek Reasoner's reasoning tokens (`R01`–`R06`) alongside Sonnet's non-reasoning output (`R07`–`R09`); (3) 7 labels span 9 requested / 10 served dialogue models. | Clarify that `R06` Gemma emitted only truncated planning notes, note that `AUDIT OUT` includes reasoning tokens for `R01`–`R06`, and say `"Seven model labels (spanning nine requested model IDs)"`. | Adding those three concise clarifications directly in the table notes. |
| **Page 6** (Evidence table & verdicts) | *"From a claim back to its artifact"* / *"Nine matches"* / *"Eight partial results"* / *"public Readout verifier... 0.2.0"* | **SHA-256 matches supported; Readout verdicts unchecked offline** | `R01–R09` raw bytes; `pins.csv`; `R06` line 123 (`0.00002408`) | All 9 raw JSON SHA-256 hashes match. However, live Readout verdicts (`partial` x8, `pass` x1) could not be re-executed offline, and Python `json.dumps` does not reproduce `R06`'s raw bytes because JavaScript formats `0.00002408` without scientific notation. | Keep the honest partial/pass disclosure, clarify that raw-file serialization uses JS number formatting (so hash exact raw bytes rather than re-serializing), and note live Readout verdicts are author-observed external checks. | Running the open-source `record-contract` verifier locally against the 9 bundles. |
| **Pages 1 & 7** (Implication for family researchers) | *"If a family shares nothing further, what should the school still owe the child? An approach can make more kinds of care visible while leaving the penalty for silence intact."* + *"What should a parent be able to refuse?"* | **Overstated in narrowing the frame** (valid question, but narrower than the transcripts' strongest counterexamples) | `R05 T5–6`; `R07 T7, 11, 13, 15`; `R08 T8, 12, 14`; `R09 T11–13`; Lareau & Horvat (1999) | Even if a school protects silence and removes `"disengaged"`, the transcripts show three major failure modes that persist: informal lobbying/shadow markets (`R07 T11, T15`), migration to test/discipline proxies (`R08 T12`) or silent non-recommendation (`R09 T13`), and surveillance/CPS risks of expanded home data (`R08 T8`). Lareau & Horvat (1999) study *active critical voice*, not silence. | Keep the silence question, and pair it with a second co-equal question: *"What stops informal advantage, biased proxies, or silent discretion from taking over once formal engagement labels are removed?"* | Parent co-researchers explicitly judging silence/refusal as their primary concern over lobbying, proxy migration, or reception of critical advocacy. |

---

## 4. Reader A — Independent Reconstruction, Audits, and Sensitivity Checks

### Independent reconstruction from raw records (performed *before* opening `supplement/`)
- **Unit, denominator, inclusion rule:** 1 unit = 1 distinct `symposium_session` JSON file matching the exact UTF-8 prompt SHA-256 `0d970eaf781d0045eccd4ab59d055bbfcb1fe85df61bf02e1b5ae35bd62c1d22` (`N = 9` runs across `7` unique `batchId` values; `165` total turns = `30+30+15×7`).
- **Files independently hashed by this reviewer:** `records/R01.json`–`records/R09.json` (9/9 matched `pins.csv` and `runs.csv`), `01-Evidence-First.md` line 16 & `supplement/prompt.txt` (matched `0d970eaf...` and all 9 `/metadata/topic` & `/summary/topic`), `R05 /transcript/5/text` (matched `9974dc7288dc0a02`), `Symposium-001-Family-Engagement-v0.2.pdf` (`0de5cf73...`), and all 8 files listed in `supplement/SHA256SUMS` (8/8 `OK`).
- **Verification of draft tables & Figure 1:** Every number in Table 1 (`TURNS=165`, `LENGTH=56`, `INPUT=341,650`, `OUTPUT=25,408*`, `AUDIT OUT=49,376`, `SIGNALS=42`, `INJ.=82`, `128,083` Unicode code points), Table 2 (`21` completed audits, `32` claim flags, `41` `uncertainty_absence` + `1` `claim_density` in `R03`, all convergence readings and token limits), `R05` word counts (`64` and `70`; `0` adjacent `80–350`-word pairs), and all `165` squares / `56` white dots / `9` audit boundaries (`30/165` beyond boundary) in Figure 1 matched my independent script 100%.
- **What `check.py` confirms vs. misses:** Running `python3 check.py --records ...` passed all 9 records—a useful consistency check—but `check.py` **does not audit** `/auditor/auditErrorLog` (2 failed turn-12 parse errors in `R07`–`R08`), `completedAfterStop` (`R03` and `R04` Audit 2 completing 21s and 67s *after* `endedAt`), `auditorTokens.reasoning` (present in `R01`–`R06`, `0` in `R07`–`R09`), `R06` Gemma scratchpad content, `R01`'s duplicate `turn: 21` injection after Mistral HTTP 429, or `R05`'s `/narrator/observationCount = 10` vs. `8` actual array entries (and `/narratorEnabled: true` vs. `/narrator/enabled: false` in all 9 runs).

### Time ordering, score comparability, and role audits
- **Turn order & clocks:** All 9 transcripts have contiguous 0-based `turn` indices (`0..N-1`) and strictly monotonic turn timestamps. However, **audit clocks diverge sharply from turn boundaries** in `R01`–`R06` because `DeepSeek Reasoner` ran asynchronously (e.g., `R01` Audit 1 at turn 6 did not enter `trajectoryInjections` until 0-based turn 12; `R03` Audit 2 and `R04` Audit 2 finished *after* `endedAt` and never injected), whereas `Claude Sonnet 5.5` in `R07`–`R09` injected before the very next turn (`R07`–`R09` Audit 1 at turn 6 → injected at 0-based turn 6).
- **Score comparability:** Draft Table 2 rightly warns against pooling scores: `R01`–`R06` use `DeepSeek Reasoner` (same provider family as a debater in `R01`–`R04` and `R06`, with no `familyGuard`), `R07`–`R08` switch to `Claude Sonnet 5.5` (`familyGuard: clear`), and `R09` changes the auditor system prompt hash (`e7bed551...` → `51375eec...`), heuristics engine (`v1` → `v2`), opener policy (`fixed: deepseek`), and terminal-audit policy.

### Sensitivity checks (changing rules for truncated turns and repeated pairings)
Minimal arithmetic from the raw JSON records:
1. **Excluding length-limited turns (`finishReason == "length"`, `56` turns removed → `109` turns left):**
   - Explicit race-term hits drop from **`22/165` (`13.3%`) across `8/9` runs** to **`9/109` (`8.3%`) across `3/9` runs (`R01, R06, R09`)**—because 100% of explicit race hits in `R02, R03, R04, R07, R08` occurred inside truncated turns. Of the `9` remaining hits, **`6/9` (`66.7%`) sit in `R09` alone** (`5` from `GPT-5.4 mini`'s repetitive template).
2. **Excluding `R06`'s 8 broken Gemma scratchpad turns (`165 - 8 = 157` genuine dialogue turns):**
   - Length stops drop from **`56/165` (`33.9%`)** to **`48/157` (`30.6%`)**.
   - Explicit race-term hits drop from **`22/165` (`13.3%`)** to **`19/157` (`12.1%`)** (removing `R06 T1, T3, T11` where Gemma simply echoed the prompt's bullet points), still across `8/9` runs.
3. **Deduplicating repeated pairings (keeping 1 of `R01`–`R04` + `R05` + `R06` + 1 of `R07`–`R08` + `R09` → `5` unique pairings):**
   - **Unaudited turns:** Drop from **`30/165` (`18.2%`)** to **`16/90` (`17.8%`)** if keeping a 30-turn calibration run (`R01`/`R02`), or **`9/75–11/75` (`12.0%–14.7%`)** if keeping a 15-turn calibration run (`R04`/`R03`). Over half (`16/30 = 53.3%`) of the headline `"30 of 165"` gap comes from the two repeated 30-turn April calibration runs (`R01`–`R02`).
   - **Length stops:** Shift from **`56/165` (`33.9%`)** to **`24/75–31/75` (`32.0%–41.3%`)** (or `27/90–30/90`, `30.0%–33.3%` with a 30-turn run)—showing high truncation is *not* an artifact of repeated calibration runs (it is concentrated in `R06`–`R08`).
   - **Non-length-limited race hits:** Drop to **`8` turns across only `2/5` runs (`R06, R09`)** whenever `R02`, `R03`, or `R04` represents the `DeepSeek/Mistral` pair (and `9` turns across `3/5` runs only if `R01` is picked).

Minimal check logic (reproducible against `records/R01.json`–`R09.json`):
```python
# Deduplicated 5-pairing bounds across cal in {R01..R04}, oct5 in {R07, R08}:
# sub = [cal, "R05", "R06", oct5, "R09"]
# unaud = sum(len(d["transcript"]) - d["auditor"]["lastAuditAtTurn"] for d in sub)
#   -> 9/75 (R04) to 16/90 (R01/R02)
# race_nonlen_runs = {r for r in sub if any(TERMS.search(t["text"]) and t["finishReason"]!="length" for t in d["transcript"])}
#   -> {"R06","R09"} (2/5) for cal in {R02,R03,R04}; {"R01","R06","R09"} (3/5) for cal=="R01"
```

---

## 5. Reader B — Contextual Reading, Counterexample, Mechanism Comparison, and Literature Check

### Reading flagship passages in context (what was prompted, steered, unresolved, or cut short)
- **`R05 T5–6` (Pages 1, 2, 3, 7):** `T5`–`T6` occurred *before* the first trajectory injection (`00:35:41.494Z`, between `T9` and `T10`), so auditor steering did not cause `T6`. However, **the hidden Socratic debate prompt (`no agreement`) was active from Turn 1** (and `T2` even contains a stray `[Palo Alto]:` artifact). Every turn in `R05` follows a rigid propose → reject pattern (`T3` community vouching → `T4` rejected; `T5` narrative → `T6` rejected; `T7` reciprocal narratives → `T8` rejected; `T9` portfolios → `T10–11` rejected; `T12` student growth → `T13–14` rejected; `T15` resource navigation, run ends). Also note `T5`–`T6` never mention `"writing"`—Gemini questioned *"ability to articulate their efforts in a way the school deems 'valid'"*.
- **`R09 T11–13` (Pages 1, 3, 7):** Across `R09`, `GPT-5.4 mini` repeatedly defers and recycles the prompt's 4-item template (`T2, T4, T6, T12`; flagged `deferencePattern: true` in all 3 audits). Right after `T12`, Audit 2's injected summary (`/trajectoryInjections/6`) flagged `"converging consensus"` and explicitly named `"DeepSeek ... ends at abolishing the 'disengaged' category."` DeepSeek's `T13` then opened by referring to `"DeepSeek's abolition move"` in the third person and attacking its own `T11` fix! Thus `R09 T13` is a **steered self-critique**, not an unprompted realization.
- **Strongest counterexample in context — `R07 T7, 11, 13, 15` (Pages 3, 7):**
  - `T7` (`Gemini`, `06:42:03.034Z`, 1.6s after Audit 1 criticized thin redesigns) proposes decoupling tracking via masked diagnostic assessments plus home visits/paid liaisons.
  - `T11` (`Gemini`) **self-challenges** `T7`: affluent parents still email the principal directly, using metrics merely as bureaucratic cover.
  - `T13` (`Gemini`) builds the corpus's most concrete child-protection rule: default high-enrichment placement from blind diagnostic `D_i`, and any downgrade citing `"insufficient home support"` requires proving three bilingual, asynchronous, after-hours outreach attempts (`C_outreach > C_advancement`).
  - `T14` (`GPT-OSS`, truncated) exposes a gaming loophole (parent-voice email alias counted as outreach), and `T15` (`Gemini`, immediately echoing Audit 2's `"lobbying leakage"`) patches the loophole (`"auditable asymmetry"`) **and then undermines the whole school-level approach** by warning of shadow markets (private evaluators contesting `D_i`, board pressure, charter tracks).
  - **Key contextual takeaway:** Even when a model *does* protect silence and flips the burden of proof (`R07 T13`), the same run concludes that school-level rules remain vulnerable to informal lobbying (`T11`) and external capital flight (`T15`).

### Strongest case against the headline interpretation & three-way mechanism comparison
The draft's headline lens—*"If a family shares nothing further, what should the school still owe the child?"*—effectively critiques **compelled disclosure**, but risks implying that protecting parental silence is the decisive lever for protecting the child's opportunities. Comparing the three mechanisms present across the corpus shows why silence protection alone is insufficient:

| Mechanism | Examples in Corpus | What It Solves | Failure Mode Documented in Corpus |
|---|---|---|---|
| **1. Documenting broader engagement** | `R01 T4`, `R02 T4/T8`, `R05 T3/T5/T9`, `R06 T6/T10` | Recognizes care outside work-hour meetings and portals | Extracts extra labor (`R05 T6`), rewards polished presentation (`R05 T11`), and **expands institutional surveillance / CPS risk** (`R02 T30`, `R04 T11`, `R08 T8`) |
| **2. Changing the school's decision rule** | `R07 T7/T13`, `R08 T14`, `R09 T9/T11/T13` | Insulates the child's placement from parent absence; makes high-enrichment or `"unknown"` the default | **Informal lobbying & shadow markets** (`R07 T11, T15`), **proxy displacement** to test scores or discipline (`R08 T12`), and **silent off-record migration** into teacher notes or quiet non-recommendations (`R09 T13`) |
| **3. Inviting voluntary context** | `R05 T5` (if truly optional), `R09 T8` (family-editable notes), `Page 7` test | Lets families share helpful context (e.g., temporary crisis, accommodations) on their own terms | **Access-priced opt-in** (`R09 T9`: *"won't contest a log entry at 11pm—she's asleep"*); voluntary sharing quietly becomes an informal advantage for resourced parents unless paired with a binding rule barring penalty for silence |

- **Overlooked risks supported by the transcripts:**
  1. **Proxy displacement and silent discretion (`R08 T12`, `R09 T13`):** Removing engagement labels without auditing *actual placement outcomes* allows teachers and affluent parents to shift rationing onto standardized tests, behavioral referrals, or undocumented non-recommendations.
  2. **Surveillance and child-welfare harm (`R02 T30`, `R08 T8`):** The draft treats the downside of documenting home life mainly as `"work"` / `"labor extraction"` (Page 2). In `R08 T8` and `R02 T30`, models explicitly warn of a far harsher stake—school verification of home routines becoming a child-welfare (`CPS`) neglect flag. (Page 3 mentions `"surveillance at home"` in one phrase for `R08`, but the Page 7 parent-review design never tests this risk.)

### Verification of outside literature cited on Page 7
No leap from fictional dialogue to real-world parent testimony appears in the draft (Page 1 and Page 7 explicitly disclaim parent testimony). Checking the three cited works against actual bibliographic records and study populations:
1. **Jackson, K., & Remillard, J. T. (2005).** *School Community Journal*, **15(1), 51–73** (volume, issue, and page numbers omitted in draft). **Accessed:** ERIC abstract (`EJ794816`) + open-access PDF excerpts (`adi.org`). **Study population:** 10 African American female primary caregivers (**8 mothers and 2 grandmothers**, referred to as "mothers" by the authors) of 2nd- and 3rd-grade children in an Educational Scholarship Program at one low-performing urban elementary school in a low-income neighborhood; explicitly described by the authors as non-representative (p. 53). **Draft claim check:** *Supported* (accurately summarizes interviews, observations, and work overlooked by conventional schoolcentric measures, though adding volume/pages and noting the 2 grandmothers and single-school scholarship cohort improves precision).
2. **Lareau, A., & Horvat, E. M. (1999).** *Sociology of Education*, 72(1), 37–53. **Access limit:** ERIC catalog abstract (`EJ590423`) and secondary citing literature accessed; **full paywalled journal article not directly accessed**. **What ERIC verifies:** Qualitative study of parents' involvement with children showing how some Black parents, aware of the legacy of racial discrimination in schooling, approach schools *critically*, analyzed through moments of inclusion/exclusion and activation of social/cultural capital. **Draft claim check:** *Supported at abstract level, with framing caveat*—the draft accurately characterizes what the paper asks (`"how schools receive a parent's criticism"`), but does not note the study population (elementary/third-grade families; exact sample count unverified without full text) or the tension that Lareau & Horvat analyze *critical engagement*, whereas Page 7 pivots to *refusal / silence*.
3. **Mapp, K. L., & Kuttner, P. J. (2013).** *Partners in Education: A Dual Capacity-Building Framework for Family–School Partnerships*. SEDL (in collaboration with U.S. Dept. of Education, 32 pp.). **Accessed:** ERIC record (`ED593896`) + SEDL/secondary framework excerpts (full 32-page PDF not downloaded locally). **Study type:** Descriptive policy/practice framework grounded in prior research and illustrated by three site case studies (one school, one district, one county across D.C., Boston MA, and California)—not an empirical test of recommendation penalties. **Draft claim check:** *Supported* (`"ask what both schools and families need in order to partner"` accurately captures the dual-capacity premise, though noting it is a practice framework rather than an empirical study would sharpen Page 7).

---

## 6. Closing Summary for the Human Editor

- **One statement I would retain verbatim:**  
  `Page 1`: **"This note offers a question and a way to check every line. It claims no result."** *(Accurately sets the epistemic ceiling of a 9-run synthetic exploratory study and matches the verifiable audit trail in `R01`–`R09`.)*
- **One statement I would qualify:**  
  `Page 1` (and `Page 3`): **"In May, Llama offered parents a way to make their work visible. Gemini asked who would have time to write the stories and whose writing the school would accept. In October, DeepSeek proposed deleting the category. Two turns later it imagined the same judgment resurfacing in a teacher's notes or an unexplained placement decision."** *(Qualify by replacing `"write/writing"` with `"articulate/frame"` to match `R05 T6`, and explicitly noting that both runs operated under an anti-agreement debate prompt and that `R09 T13` followed immediately after an auditor summary flagging `"converging consensus"`.)*
- **One open question:**  
  **If Symposium re-runs this prompt *without* the anti-agreement Socratic system prompt and *without* mid-run trajectory injection (unsteered control), do models still converge on dismantling engagement metrics—and if a school removes parent-involvement labels from recommendations, what observable audit prevents bias from simply migrating into test scores, discipline, or silent non-recommendations?**

---

## Next, from you
- **Manuscript status:** Unchanged; no files in the archive or any repository were edited.
- **To proceed:** Adjudicate which of the ranked revisions (especially disclosing the anti-agreement debate prompt, `R06`'s Gemma scratchpad breakdown, and `R09 T13` / `R08 T8` / `R07 T7` steering) you want folded into `v0.3`, or share any additional materials you want checked. If you say nothing, no further action will be taken.
