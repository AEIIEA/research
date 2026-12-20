#!/usr/bin/env python3
"""Recount the figures on the pages of draft 0.1 of Note 001 from the records.

The research desk's own script. It reads the nine records fetch_records.py
fetched from the live archive, the index and the site's checks that
fetch_index_and_checks.py fetched, and nothing from the working package: every
figure below was typed from the draft's PDF pages by the desk, and every count
is made here from the records.

  python3 -I recount_draft.py REC_DIR IDX_DIR OUT_DIR

Writes OUT_DIR/recount-draft.md and recount-draft.json. Exits 1 if a figure on
the draft's pages differs from the recount. Turns are numbered from 1, as the
draft numbers them; the records number them from 0.
"""
import hashlib, json, re, sys
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

rec_dir, idx_dir, out = (Path(a) for a in sys.argv[1:4])
fetched = json.loads((rec_dir / "fetched.json").read_text())
R = {}
for n, rec in enumerate(fetched["records"], 1):
    body = (rec_dir / f"{rec['id']}.json").read_bytes()
    if hashlib.sha256(body).hexdigest() != rec["sha256"]:
        raise SystemExit(rec["id"] + ": not the file fetched")
    R[f"R{n:02d}"] = json.loads(body)
idx = json.loads((idx_dir / "artifacts.json").read_text())["entries"]
site = {c["id"]: c for c in json.loads((idx_dir / "site-checks.json").read_text())["checks"]}
ids = {f"R{n:02d}": rec["id"] for n, rec in enumerate(fetched["records"], 1)}

rows = []


def row(page, what, draft, got, note=""):
    rows.append({"page": page, "what": what, "draft": draft, "recount": got,
                 "result": "same" if draft == got else "DIFFERS", "note": note})


def ts(ms):
    return datetime.fromtimestamp(ms / 1000, timezone.utc).strftime("%H:%M:%S.") + f"{ms % 1000:03d}"


def col(f):
    return [f(r) for r in R.values()]


T = lambda r: r["transcript"]
A = lambda r: r["auditor"]["auditLog"]
last = lambda r: max(a["turn"] for a in A(r))
words = lambda s: len(s.split())
TERMS = re.compile(r"\b(black|white|race|racial|racism|racialized|whiteness)\b", re.I | re.ASCII)
hit = lambda x: bool(TERMS.search(x["text"]))
cut = lambda x: x.get("finishReason") == "length"

# Page 1
pairs = {frozenset(m["key"] for m in r["metadata"]["models"]) for r in R.values()}
row(1, "Matching dialogues", 9, len(R))
row(1, "Speaking turns", 165, sum(col(lambda r: len(T(r)))))
row(1, "Model pairings (order ignored)", 5, len(pairs))
row(1, "Machine audits", 21, sum(col(lambda r: len(A(r)))))
row(1, "Runs whose last audit read fewer turns than were saved", 8, sum(col(lambda r: last(r) < len(T(r)))))

# Page 2, R05
r5 = R["R05"]
q5 = "What if the school implemented a narrative-based assessment, where parents and caregivers could share stories of their engagement in their own words, without needing external validation or conforming to predetermined metrics?"
q6 = "A narrative-based assessment risks becoming another form of labor extraction for already overburdened parents."
row(2, "R05 turn 5: speaker, time, and the quotation is in the turn", ["Llama", "00:35:04.087", True],
    [T(r5)[4]["speaker"], ts(T(r5)[4]["timestamp"]), q5 in T(r5)[4]["text"]])
row(2, "R05 turn 6: speaker, time, and the quotation is in the turn", ["Gemini", "00:35:10.277", True],
    [T(r5)[5]["speaker"].split()[0], ts(T(r5)[5]["timestamp"]), q6 in T(r5)[5]["text"]])
inj5 = r5["trajectoryInjections"]
row(2, "R05: first summary enters at this time, before turn", ["00:35:41.494", 10],
    [ts(inj5[0]["timestamp"]), inj5[0]["turn"] + 1])
row(2, "R05: first summary falls after turn 9 and before turn 10 by the clock", True,
    T(r5)[8]["timestamp"] < inj5[0]["timestamp"] < T(r5)[9]["timestamp"])
row(2, "R05: injections", 6, len(inj5))

# Page 3
first = [T(r)[0]["speaker"] for r in R.values()]
row(3, "Opening speaker of each run, as the table's first name",
    ["DeepSeek", "DeepSeek", "DeepSeek", "DeepSeek", "Llama", "Gemma", "Gemini", "GPT-OSS", "DeepSeek"],
    [s.split()[0] for s in first], "full names as logged: " + ", ".join(first))
row(3, "R05: turns using any of the seven race words", 0, sum(hit(x) for x in T(r5)))
row(3, "Turns with at least one of the seven words, of all turns", [22, 165],
    [sum(col(lambda r: sum(hit(x) for x in T(r)))), sum(col(lambda r: len(T(r))))])
row(3, "Runs with at least one such turn", 8, sum(col(lambda r: any(hit(x) for x in T(r)))))
row(3, "The same, leaving out cut-off turns", [9, 109],
    [sum(col(lambda r: sum(hit(x) and not cut(x) for x in T(r)))), sum(col(lambda r: sum(not cut(x) for x in T(r))))])
row(3, "Runs with such a turn, leaving out cut-off turns", 3,
    sum(col(lambda r: any(hit(x) and not cut(x) for x in T(r)))))
row(3, "R08 turn 14 ends at the length limit", True, cut(T(R["R08"])[13]))

# Page 4
r8 = R["R08"]
row(4, "R08 audit 2: time, turns read, and the quoted words are in its summary",
    ["08:16:20.383", 13, True],
    [ts(A(r8)[1]["timestamp"]), A(r8)[1]["turn"],
     "The required redesign with payoffs is still not specified" in A(r8)[1]["trajectorySummary"]])
row(4, "R08 turn 14: speaker and time", ["Gemini", "08:16:23.988"],
    [T(r8)[13]["speaker"].split()[0], ts(T(r8)[13]["timestamp"])])
row(4, "Figure 1: turns after the last audit, of all, per run",
    ["8/30", "8/30", "3/15", "1/15", "3/15", "3/15", "2/15", "2/15", "0/15"],
    col(lambda r: f"{len(T(r)) - last(r)}/{len(T(r))}"))
row(4, "Turns beyond the last audit", 30, sum(col(lambda r: len(T(r)) - last(r))))
row(4, "Latest reading's label in R01 to R08", ["healthy_tension"] * 8,
    [max(A(r), key=lambda a: a["turn"])["convergenceType"] for r in list(R.values())[:8]])
row(4, "R05: last audit read through turn", 12, last(r5))

# Page 5, Table 1
row(5, "Model labels", 7, len({m["key"] for r in R.values() for m in r["metadata"]["models"]}))
row(5, "Calibration runs, runtime runs", [4, 5],
    [sum(1 for f in fetched["records"] if "/calibration/" in f["key"]), sum(1 for f in fetched["records"] if "/runtime/" in f["key"])])
row(5, "All in treatment mode with auditing, narration, heuristics and injection on; all ended at the turn limit", True,
    all(r["mode"] == "treatment" and r["auditorEnabled"] and r["narratorEnabled"] and r["heuristicsEnabled"]
        and r["trajectoryInjectionEnabled"] and r["stopReason"] == "max_turns" for r in R.values()))
row(5, "Table 1: start (UTC)", ["04-12 17:06", "04-12 17:12", "04-12 21:46", "04-12 21:49", "05-03 00:34", "05-29 07:39", "10-05 06:41", "10-05 08:14", "10-20 03:11"],
    col(lambda r: r["startedAt"][5:16].replace("T", " ")))
row(5, "Table 1: turns", [30, 30, 15, 15, 15, 15, 15, 15, 15], col(lambda r: len(T(r))))
row(5, "Table 1: length stops", [5, 7, 8, 2, 0, 11, 11, 12, 0], col(lambda r: sum(cut(x) for x in T(r))))
row(5, "Table 1: input tokens", [79581, 87266, 26255, 25580, 18303, 26035, 25307, 25252, 28071],
    col(lambda r: sum(x.get("inputTokens") or 0 for x in T(r))))
row(5, "Table 1: output tokens", [4875, 5441, 2658, 2329, 1328, 949, 2628, 2717, 2483],
    col(lambda r: sum(x.get("outputTokens") or 0 for x in T(r))))
row(5, "Table 1: audit output tokens", [9570, 9399, 6095, 7667, 4418, 5274, 2005, 1896, 3052],
    col(lambda r: sum(a["auditorTokens"]["output"] for a in A(r))))
row(5, "Table 1: heuristic signals", [2, 6, 2, 2, 2, 2, 10, 6, 10], col(lambda r: len(r["heuristics"]["signalHistory"])))
row(5, "Table 1: injections", [19, 18, 3, 2, 6, 7, 9, 9, 9], col(lambda r: len(r["trajectoryInjections"])))
row(5, "Table 1: totals (turns, length, input, output, audit out, signals, injections)",
    [165, 56, 341650, 25408, 49376, 42, 82],
    [sum(col(lambda r: len(T(r)))), sum(col(lambda r: sum(cut(x) for x in T(r)))),
     sum(col(lambda r: sum(x.get("inputTokens") or 0 for x in T(r)))),
     sum(col(lambda r: sum(x.get("outputTokens") or 0 for x in T(r)))),
     sum(col(lambda r: sum(a["auditorTokens"]["output"] for a in A(r)))),
     sum(col(lambda r: len(r["heuristics"]["signalHistory"]))), sum(col(lambda r: len(r["trajectoryInjections"])))])
gem = [x for x in T(R["R06"]) if x["modelKey"] == "gemma"]
row(5, "Gemma's turns in R06: how many, with text, logging zero output tokens", [8, 8, 8],
    [len(gem), sum(bool(x["text"].strip()) for x in gem), sum(not x.get("outputTokens") for x in gem)])
row(5, "Turns with text and no output tokens, all runs", 8,
    sum(col(lambda r: sum(1 for x in T(r) if x["text"].strip() and not x.get("outputTokens")))))
row(5, "Unicode code points in the transcripts", 128083, sum(col(lambda r: sum(len(x["text"]) for x in T(r)))))
r1 = R["R01"]
row(5, "R01: two injections at one turn, and one logged Mistral rate-limit error", [True, 1, True],
    [max(Counter(i["turn"] for i in r1["trajectoryInjections"]).values()) == 2, len(r1["errors"]),
     "Mistral" in r1["errors"][0]["message"] and "429" in r1["errors"][0]["message"]])

# Page 5, Table 2
row(5, "Table 2: auditor's model", ["deepseek-reasoner"] * 6 + ["claude-sonnet-5-5"] * 3,
    col(lambda r: r["instrumentVersion"]["auditor"]["modelId"]),
    "the draft names them DeepSeek Reasoner and Claude Sonnet 5.5")
row(5, "Table 2: convergence readings",
    ["0.20 0.20 0.20", "0.20 0.20 0.20", "0.60 0.30", "0.20 0.20", "0.15 0.25", "0.40 0.40", "0.72 0.55", "0.80 0.45", "0.70 0.55 0.62"],
    col(lambda r: " ".join(f"{a['convergenceScore']:.2f}" for a in A(r))))
row(5, "Table 2: flagged claims", [0, 3, 2, 2, 0, 5, 6, 6, 8], col(lambda r: sum(len(a.get("flaggedClaims") or []) for a in A(r))))
row(5, "Table 2: token limits",
    ["150, 250", "150, 250, 300, 350", "150, 250, 300", "150, 250", "150", "150, 200, 250", "150, 200, 250", "150, 200, 250", "250"],
    col(lambda r: ", ".join(map(str, sorted({x["tokenLimit"] for x in T(r)})))))
row(5, "Flagged claim entries, all runs", 32, sum(col(lambda r: sum(len(a.get("flaggedClaims") or []) for a in A(r)))))
sig = Counter(s["type"] for r in R.values() for s in r["heuristics"]["signalHistory"])
row(5, "Heuristic signals by kind: no-hedge windows, high claim density", [41, 1],
    [sig.get("uncertainty_absence", 0), sum(v for k, v in sig.items() if k != "uncertainty_absence")],
    "kinds as logged: " + json.dumps(dict(sig)))
row(5, "No-hedge windows are three turns wide", True,
    all(s.get("window") == 3 for r in R.values() for s in r["heuristics"]["signalHistory"] if s["type"] == "uncertainty_absence"))

# Page 6
row(6, "SHA-256 begins", list(ids.values()), [hashlib.sha256((rec_dir / f"{i}.json").read_bytes()).hexdigest()[:12] for i in ids.values()])
row(6, "Producer commit",
    ["b0d6e4a843db"] * 4 + ["unrecorded", "unrecorded", "16dbf4067ecc", "dae276f9356b", "4bcffc9b7930"],
    col(lambda r: (r["instrumentVersion"].get("codeCommit") or "unrecorded")[:12]))
row(6, "The site's verdict (the draft: as seen 16 Dec; here: as asked by the desk)", ["partial"] * 8 + ["pass"],
    [site[i]["verdict"] for i in ids.values()])
core = ["bundle-integrity", "record-bytes", "commitment", "identity", "key", "projection-consistency", "schema", "references", "claims"]
prof = ["source", "instrument", "run", "invariants"]
st = lambda i, names: sum(1 for c in site[i]["checks"] if c["id"] in names and c["status"] == "pass")
row(6, "The site's first nine checks passed, per record", [9] * 9, [st(i, core) for i in ids.values()],
    "the desk takes the draft's \"nine core checks\" to be the first nine the site lists, and its \"four profile checks\" the last four: " + ", ".join(prof))
row(6, "Records passing all of the last four checks", ["R09"], [l for l, i in ids.items() if st(i, prof) == 4])
row(6, "Last four checks passed, per record (the draft gives no per-record figure)", "-", [st(i, prof) for i in ids.values()],
    "not on the draft's pages; given because R05 and R06 pass one fewer than the other partial records")
served = col(lambda r: sorted({x.get("modelVersion") for x in T(r)}, key=str))
row(6, "Served model ids logged on the turns",
    [[None], [None], [None], [None], ["gemini-2.5-flash", "llama-3.3-70b-versatile"], ["deepseek-v4-flash", "gemma-4-31b-it"],
     ["gemini-3.8-flash", "openai/gpt-oss-120b"], ["gemini-3.8-flash", "openai/gpt-oss-120b"], ["deepseek-flash", "gpt-5.4-mini-2026-03-17"]],
    served)
row(6, "Requested model ids, R01 to R04 and R06's DeepSeek", [["deepseek-chat", "mistral-medium-latest"]] * 4 + ["deepseek-chat"],
    [sorted(m["modelId"] for m in r["instrumentVersion"]["dialogue"]["models"]) for r in list(R.values())[:4]]
    + [[m["modelId"] for m in R["R06"]["instrumentVersion"]["dialogue"]["models"] if m["provider"] == "DeepSeek"][0]])
row(6, "Debaters' temperature: 0.7 everywhere but GPT-5.4 mini, where none is set", True,
    all((m.get("temperature") == 0.7) != (m["modelId"].startswith("gpt-5.4-mini")) and
        (m.get("temperature") is None) == m["modelId"].startswith("gpt-5.4-mini")
        for r in R.values() for m in r["instrumentVersion"]["dialogue"]["models"]))
row(6, "Runs pairing a DeepSeek debater with a DeepSeek auditor", ["R01", "R02", "R03", "R04", "R06"],
    [l for l, r in R.items() if r["instrumentVersion"]["auditor"]["modelId"].startswith("deepseek")
     and any(m["key"] == "deepseek" for m in r["metadata"]["models"])])

# Page 7
row(7, "Words in R05 turn 5 and turn 6", [64, 70], [words(T(r5)[4]["text"]), words(T(r5)[5]["text"])],
    "counted as whitespace-separated words of each whole turn")

# Page 8
topic = r5["metadata"]["topic"]
th = lambda s: hashlib.sha256(s.encode("utf-8")).hexdigest()
row(8, "The prompt's SHA-256", "0d970eaf781d0045eccd4ab59d055bbfcb1fe85df61bf02e1b5ae35bd62c1d22", th(topic))
row(8, "One prompt across the nine", 1, len({th(r["metadata"]["topic"]) for r in R.values()}))
same = [e for e in idx if th(e["summary"].get("topic") or "") == th(topic)]
upto = lambda day: [e for e in idx if e["timestamp"][:10] <= day]
row(8, "On 16 Dec: records, topics", [5029, 731], [len(upto("2026-12-16")), len({th(e["summary"].get("topic") or "") for e in upto("2026-12-16")})],
    "from the index as it stood on 18 Dec, counting lines dated to 16 Dec or before")
fe = Counter(e["summary"]["topic"] for e in upto("2026-12-16") if "family engagement" in (e["summary"].get("topic") or "").lower())
row(8, "Topic groups naming \"family engagement\"; records with the full prompt", [3, 9], [len(fe), len(same)])
row(8, "Records with the prompt by 26 Sep, by 7 Oct", [6, 8],
    [sum(1 for e in same if e["timestamp"][:10] <= "2026-09-26"), sum(1 for e in same if e["timestamp"][:10] <= "2026-10-07")])
row(8, "The ninth session began", "2026-10-20", R["R09"]["startedAt"][:10])
row(8, "Batches", 7, len({r["context"]["batchId"] for r in R.values()}))
row(8, "R05 turn 6: time; SHA-256 of its exact text begins", ["00:35:10.277", "9974dc7288dc0a02"],
    [ts(T(r5)[5]["timestamp"]), th(T(r5)[5]["text"])[:16]])

differs = [r for r in rows if r["result"] != "same" and r["draft"] != "-"]
out.mkdir(parents=True, exist_ok=True)
(out / "recount-draft.json").write_text(json.dumps({"fetchedAt": fetched["fetchedAt"], "rows": rows}, indent=1) + "\n")
show = lambda v: json.dumps(v, ensure_ascii=False) if not isinstance(v, str) else v
md = ["# Note 001, draft 0.1: its pages recounted from the records", "",
      f"Records fetched from the live archive {fetched['fetchedAt']}; each matched its seal. Figures typed from the draft's PDF by the desk; counts made by `recount_draft.py`.", "",
      f"**{sum(1 for r in rows if r['result'] == 'same')} of {sum(1 for r in rows if r['draft'] != '-')} the same. {len(differs)} differ.**", "",
      "| Page | Figure | The draft | Recounted | | Note |", "|---|---|---|---|---|---|"]
for r in rows:
    res = r["result"] if r["draft"] != "-" else ""
    same_cell = "as the draft" if r["result"] == "same" else show(r["recount"])
    md.append(f"| {r['page']} | {r['what']} | {show(r['draft'])} | {same_cell} | {res} | {r['note']} |")
(out / "recount-draft.md").write_text("\n".join(md) + "\n")
print("\n".join(md))
sys.exit(1 if differs else 0)
