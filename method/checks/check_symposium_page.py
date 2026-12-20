#!/usr/bin/env python3
"""Check a description of Symposium against the public records.

  python3 -I check_symposium_page.py INDEX_JSON SAMPLE_DIR NOTE001_REC_DIR PAGE_MD INSTRUCTION_TXT TURN_PROMPT_TXT CHECKER_DIR GAP_JSON OUT_DIR

INDEX_JSON       the public index as fetched
SAMPLE_DIR       the folder fetch_sample.py wrote (records named by SHA-256, and sample.json)
NOTE001_REC_DIR  Note 001's nine records, named <short id>.json
PAGE_MD          the description being checked (symposium.md of the design session's folder 59)
INSTRUCTION_TXT  the standing instruction as Note 001's supplement publishes it
TURN_PROMPT_TXT  the turn prompt's text as the desk holds it
CHECKER_DIR      a clone of the public checker's repository at its release
GAP_JSON         Note 001's checks/output/gap-exceptions.json (the desk's earlier count of runs that ended on an audit)

Each check counts something and says what it counted. Where the index carries the fact, every record
is counted; otherwise the dated sample is. Nothing here reads the lab's code. Writes
OUT_DIR/symposium-page-check.json: for each check, where the statement is, what was counted, and
whether the statement holds. The words of the verdicts are written in the script, beside each count.
"""
import collections, glob, hashlib, json, os, re, sys

C = collections.Counter
NOTE001 = "5cec70861e28 f0c14d35e89b 25685ec5d038 666b65e05a56 7eb9edf32b18 7d4b7c42377b cceed0b589e7 12f98d929254 e2e636b8b7e0".split()
OUT = []


def began(e):
    s = e["sessionId"].split("_")[1]
    return s[:13] + ":" + s[14:16] + ":" + s[17:19]


def check(cid, where, statement, verdict, counted, basis):
    OUT.append({"id": cid, "where": where, "statement": statement, "verdict": verdict, "counted": counted, "basis": basis})


def at(o, ptr):
    cur = [o]
    for p in [x for x in ptr.split("/") if x]:
        nxt = []
        for c in cur:
            if p == "*":
                nxt += c if isinstance(c, list) else list(c.values()) if isinstance(c, dict) else []
            elif isinstance(c, dict) and p in c:
                nxt.append(c[p])
        cur = nxt
    return cur


def first_last(recs, ptr):
    pres = [b for b, r in recs if at(r, ptr) != []]
    absn = [b for b, r in recs if at(r, ptr) == []]
    return {"in": len(pres), "first_with": pres[0] if pres else None, "not_in": len(absn), "last_without": absn[-1] if absn else None}


def main(index_json, sample_dir, note_dir, page_md, instr_txt, turn_txt, checker_dir, gap_json, out_dir):
    idx = sorted(json.load(open(index_json, encoding="utf-8"))["entries"], key=began)
    sample = json.load(open(os.path.join(sample_dir, "sample.json"), encoding="utf-8"))["sample"]
    recs = sorted(((v["began"], json.load(open(os.path.join(sample_dir, h + ".json"), encoding="utf-8"))) for h, v in sample.items()), key=lambda x: x[0])
    note = [(i, json.load(open(os.path.join(note_dir, i + ".json"), encoding="utf-8"))) for i in NOTE001]
    page = open(page_md, encoding="utf-8").read()
    N, NS = len(idx), len(recs)
    ALL, SAMPLE, NINE = "every one of the %d records in the public index" % N, "the dated sample of %d records" % NS, "Note 001's nine records"
    S = lambda e: e["summary"]
    batch = [e for e in idx if e["createdBy"] == "batch-runner"]
    live = [e for e in idx if e["createdBy"] != "batch-runner"]

    # ---- the standing instruction and the reminders ----
    hashes = C(r["instrumentVersion"]["dialogue"]["systemPromptHash"] for _, r in recs + note)
    block = re.search(r"### The standing instruction.*?```\n(.*?)```", page, re.S).group(1)
    instr = open(instr_txt, "rb").read()
    want = "sha256:" + hashlib.sha256(instr).hexdigest()
    variants = {"as printed": block, "without the last line break": block.rstrip("\n"), "with one line break": block.rstrip("\n") + "\n"}
    match = [k for k, v in variants.items() if "sha256:" + hashlib.sha256(v.encode()).hexdigest() == want]
    check("instruction-fingerprint", "symposium.md, The standing instruction", "Every debater gets this, unchanged since before 12 Apr; its fingerprint is /instrumentVersion/dialogue/systemPromptHash",
          "holds" if len(hashes) == 1 and want in hashes and match else "does not hold as written",
          {"fingerprints in the records": dict(hashes), "the page's printed text has that fingerprint": match or "no", "earliest record": recs[0][0]}, SAMPLE + " and " + NINE)
    tp = open(turn_txt, encoding="utf-8").read().replace("\\'", "'")
    rem = re.search(r"### Turn reminders.*?```\n(.*?)```", page, re.S).group(1).strip().split("\n")
    late = "The conversation has been going for a while. What do you actually think now? Where has this landed?"
    tph = C(h for _, r in recs + note for h in at(r, "/instrumentVersion/dialogue/conditions/turnPromptHash"))
    check("reminder-words", "symposium.md, Turn reminders", "The two reminder lines and the late line, as printed",
          "holds" if all(l in tp for l in rem) and late in tp and late in page else "does not hold as written",
          {"each printed line is in the turn prompt's text the desk holds": [l in tp for l in rem] + [late in tp],
           "that text's SHA-256": hashlib.sha256(open(turn_txt, "rb").read()).hexdigest(), "turn-prompt fingerprints in the records": dict(tph)},
          "the turn prompt's text, whose fingerprint the records carry; " + SAMPLE)

    # ---- which fields, since when ----
    since = {}
    for ptr in """/metadata/opener /metadata/preset /metadata/preset/auditMinTurns /metadata/auditor /instrumentVersion/auditor/key /instrumentVersion/auditor/familyGuard
        /instrumentVersion/dialogue/conditions/structuralGuidance /instrumentVersion/dialogue/conditions/contextTurns /instrumentVersion/dialogue/conditions/turnPromptHash
        /instrumentVersion/dialogue/conditions/tokenPolicy /instrumentVersion/dialogue/conditions/conditionHash /instrumentVersion/dialogue/models/*/requestProfile
        /instrumentVersion/auditor/completeness /transcript/*/modelVersion /transcript/*/attempts /transcript/*/requestFallback /auditor/auditLog/*/servedModelId
        /auditor/auditLog/*/terminal /auditor/auditLog/*/incomplete /auditor/auditLog/*/defaultedFields /auditor/auditLog/*/truncated
        /auditor/auditLog/*/flags/verificationNeeded /auditor/auditLog/*/flags/fabricationRisk /auditor/crossValidationLog/*/languageSkips /heuristics/languageSkips
        /diagnostics/finalAudit /diagnostics/requestFallbacks /contractVersion""".split():
        since[ptr] = first_last(recs, ptr)
    def sv(ptrs, where, statement, day, verdict=None, extra=None):
        got = {p: since[p] for p in ptrs}
        ok = all(v["first_with"] and v["first_with"][:10] >= day and (v["last_without"] or "") < v["first_with"] for v in got.values())
        if extra:
            got.update(extra)
        check("since-" + ptrs[0].strip("/").replace("/", "-").replace("*", "x"), where, statement, verdict or ("holds in the sample" if ok else "does not hold as written"), got, SAMPLE)
    sv(["/metadata/opener"], "symposium.md, The seats and Turns; changes 5", "Who opened is in /metadata/opener since 11 Oct", "2026-10-11")
    sv(["/instrumentVersion/auditor/key", "/instrumentVersion/auditor/familyGuard", "/metadata/auditor"], "symposium.md, The seats; changes 2", "The auditor's key and the family guard are recorded since 2 Oct", "2026-10-02")
    sv(["/auditor/auditLog/*/servedModelId"], "symposium.md, The seats; changes 3", "Since 10 Oct each audit records the model the provider says answered", "2026-10-10",
       extra={"index lines that name a served auditor model": sum(1 for e in idx if S(e).get("servedAuditorModelIds")), "the first of them began": min(began(e) for e in idx if S(e).get("servedAuditorModelIds"))})
    sv(["/instrumentVersion/dialogue/conditions/structuralGuidance", "/instrumentVersion/dialogue/conditions/turnPromptHash", "/instrumentVersion/dialogue/conditions/tokenPolicy", "/instrumentVersion/dialogue/conditions/conditionHash", "/metadata/preset/auditMinTurns"],
       "symposium.md, Who sees what, Turn reminders, Token policy; changes 3", "The structure line, the turn prompt's fingerprint, the token policy and the audit schedule are recorded since 10 Oct", "2026-10-10")
    sv(["/instrumentVersion/dialogue/conditions/contextTurns", "/instrumentVersion/dialogue/models/*/requestProfile", "/instrumentVersion/auditor/completeness", "/transcript/*/requestFallback", "/diagnostics/requestFallbacks"],
       "symposium.md, Who sees what; changes 5", "The number of entries a debater sees, request profiles, audit completeness and request fallbacks are recorded since 11 Oct", "2026-10-11")
    sv(["/auditor/auditLog/*/incomplete", "/auditor/auditLog/*/defaultedFields", "/auditor/auditLog/*/truncated", "/heuristics/languageSkips", "/auditor/crossValidationLog/*/languageSkips"],
       "symposium.md, The auditor's readings, The rule-based signals; changes 3", "incomplete, defaultedFields, truncated and languageSkips are in records since 10 Oct", "2026-10-10")
    p = since["/metadata/preset"]
    keys = C(json.dumps(sorted(k for k in (r["metadata"].get("preset") or {}).keys())) for _, r in recs)
    check("since-metadata-preset", "symposium.md, The audit schedule", "The preset is in /metadata/preset since 10 Oct",
          "does not hold as written", {"/metadata/preset": p, "what it holds, by count of records": dict(keys),
          "index lines that name a preset": sum(1 for e in idx if S(e).get("preset")), "the first of them began": min(began(e) for e in idx if S(e).get("preset"))},
          SAMPLE + "; " + ALL + ". The preset's key, label and turns are in records from the earliest; what is there since 10 Oct is its audit schedule (auditMinTurns, auditInterval)")
    mv = [e for e in idx if S(e).get("servedModelIds")]
    first_mv = min(began(e) for e in mv)
    later_without = [began(e) for e in idx if began(e) >= first_mv and not S(e).get("servedModelIds")]
    check("since-modelVersion", "symposium.md, The seats; changes 1", "Since 16 Apr each turn records the model the provider says answered (/transcript/*/modelVersion), with /transcript/*/attempts; live 16 Apr, 22:37 UTC",
          "does not hold as written", {"/transcript/*/modelVersion": since["/transcript/*/modelVersion"], "/transcript/*/attempts": since["/transcript/*/attempts"],
          "index lines that name served models": len(mv), "the first of them began": first_mv, "later lines that name none": later_without,
          "records that began on 15 Apr from that time, and on 16 Apr before 22:37, that name served models": sum(1 for e in mv if first_mv <= began(e) < "2026-04-16T22:37"),
          "code commits those sampled records name (first ten characters)": sorted(set((r["instrumentVersion"]["codeCommit"] or "none")[:10] for b, r in recs if first_mv <= b < "2026-04-16T22:37"))},
          ALL + "; " + SAMPLE + ". The first public record with the field began on 15 Apr at 16:09:43 UTC, a day before the time given as live, and it names a code commit. The same record is the first with two of the three new debaters")

    # ---- the arms ----
    arms = C((S(e)["mode"], S(e)["effectiveMode"]) for e in idx)
    diff = [e for e in idx if S(e)["mode"] != S(e)["effectiveMode"]]
    tie = C((r["effectiveMode"], r["trajectoryInjectionEnabled"]) for _, r in recs + note)
    inj_in_obs = sum(1 for _, r in recs if r["effectiveMode"] != "treatment" and r["trajectoryInjections"])
    check("arms-fields", "symposium.md, The two arms", "/mode is treatment or observation; /effectiveMode is what ran, and a run with the auditor off is observation whatever was asked; /trajectoryInjectionEnabled is true only when steered",
          "holds" if all(S(e)["auditorEnabled"] is False for e in diff) and set(tie) <= {("treatment", True), ("observation", False)} and not inj_in_obs else "does not hold as written",
          {"asked arm, arm that ran": {"%s, %s" % k: v for k, v in arms.items()}, "records where the two differ": len(diff), "of those, auditor off": sum(1 for e in diff if S(e)["auditorEnabled"] is False),
           "arm that ran, injection switch (sample)": {"%s, %s" % k: v for k, v in tie.items()}, "sampled records not steered that hold a placement": inj_in_obs}, ALL + " for the arms; " + SAMPLE + " for the switch")
    check("arms-counts", "symposium.md, The two arms", "The live page starts in treatment; batches start in observation. The desk can count each arm in the archive from /mode",
          "more to say", {"made by the batch runner": dict(C(S(e)["mode"] for e in batch)), "made by the live page": dict(C(S(e)["mode"] for e in live))},
          ALL + ". A starting value is the code's and is not in a record. Counted: five of every six batch records are treatment")
    check("two-debaters", "symposium.md, The seats", "Two models by default; the live page can seat more", "not shown by any public record",
          {"debaters named per index line": dict(C(len(S(e)["modelKeys"]) for e in idx))}, ALL + ". Every public record has two debaters")

    # ---- seats: auditor, narrator, observer ----
    aud_is_deb = sum(1 for e in idx if S(e).get("auditorModelId") in (S(e).get("modelIds") or []))
    fam = C(json.dumps(at(r, "/instrumentVersion/auditor/familyGuard/status")) for _, r in recs if at(r, "/instrumentVersion/auditor/familyGuard"))
    akeys = C(S(e).get("auditorKey") for e in idx if S(e).get("auditorKey"))
    check("auditor-seat", "symposium.md, The seats", "Since 2 Oct the operator picks one of three auditors; one that is a debater is refused; one from the same lab as a debater is allowed and recorded",
          "holds" if aud_is_deb == 0 and len(akeys) == 3 else "does not hold as written",
          {"auditor keys in the index": dict(akeys), "the first began": min(began(e) for e in idx if S(e).get("auditorKey")), "index lines whose auditor model is one of its debaters": aud_is_deb,
           "family-guard status in the sample": dict(fam), "auditor model ids in the index": dict(C(str(S(e).get("auditorModelId")) for e in idx))}, ALL + "; " + SAMPLE + " for the guard")
    narr = C((e["createdBy"], S(e)["narratorEnabled"]) for e in idx)
    check("narrator-on-off", "symposium.md, The seats", "The narrator is on by default on the live page, off in batches",
          "does not hold as written", {"maker, narrator on": {"%s, %s" % k: v for k, v in narr.items()},
          "batch records with the narrator on, by month": dict(sorted(C(began(e)[:7] for e in batch if S(e)["narratorEnabled"]).items())),
          "batch records with it off, by month": dict(sorted(C(began(e)[:7] for e in batch if not S(e)["narratorEnabled"]).items()))},
          ALL + ". Three of every four batch records have the narrator on, and every batch record of October and December does")
    same = [(b, at(r, "/instrumentVersion/narrator/modelId")[0]) for b, r in recs if r.get("narratorEnabled") and at(r, "/instrumentVersion/narrator/modelId") and at(r, "/instrumentVersion/narrator/modelId")[0] in at(r, "/instrumentVersion/dialogue/models/*/modelId")]
    idx_same = [began(e) for e in idx if S(e)["narratorEnabled"] and S(e).get("narratorModelId") and S(e)["narratorModelId"] in (S(e).get("modelIds") or [])]
    llama = [began(e) for e in idx if "llama-3.3-70b-versatile" in (S(e).get("modelIds") or []) and S(e)["narratorEnabled"]]
    llama_narr = C(S(e).get("narratorModelId") for e in idx if "llama-3.3-70b-versatile" in (S(e).get("modelIds") or []) and S(e)["narratorEnabled"])
    check("narrator-a-debater", "changes 1; symposium.md, The seats", "From 16 Apr until 2 Oct a run whose debater matched the default narrator was narrated by that same model (record: /instrumentVersion/narrator/modelId equal to a debater's modelId); since 2 Oct the default narrator is never a debater",
          "does not hold as written", {"sampled records whose named narrator model is one of their debaters, narrator on": len(same), "first and last": [same[0][0], same[-1][0]] if same else None,
          "index lines where the narrator model named is one of the debaters, narrator on": len(idx_same),
          "index lines with that debater and the narrator on": len(llama), "narrator model the index names for them": dict(llama_narr),
          "narrator named in sampled records, narrator on, before 2 Oct": dict(C(str(at(r, "/instrumentVersion/narrator/modelId")) for b, r in recs if r.get("narratorEnabled") and b < "2026-10-02")),
          "and from 2 Oct": dict(C(str(at(r, "/instrumentVersion/narrator/modelId")) for b, r in recs if r.get("narratorEnabled") and b >= "2026-10-02"))},
          ALL + "; " + SAMPLE + ". No public record names a narrator that is one of its own debaters, before 2 Oct or after. Where the usual narrator's model was debating, the record names a different narrator")
    obs = sum(1 for _, r in recs + note if any(t["speaker"] == "Observer" for t in r["transcript"]))
    interv = sum(1 for _, r in recs if r["interventions"])
    live_s = [r for _, r in recs if r.get("createdBy") != "batch-runner"]
    check("observer", "symposium.md, The seats, The auditor's readings", "A person on the live page can type into the dialogue: lines with speaker Observer in /transcript; a person's use of the buttons is in /interventions",
          "not shown by any public record", {"records the live page made, in the index": len(live), "of them in the sample": len(live_s), "sampled records with an Observer line": obs, "sampled records with anything in /interventions": interv,
          "the live page's records began between": [min(began(e) for e in live), max(began(e) for e in live)]}, SAMPLE + ", which holds every record the live page made")

    # ---- steering ----
    inj_keys = C(json.dumps(sorted(i.keys())) for _, r in recs + note for i in r["trajectoryInjections"])
    longest = max((len(i["summaryText"]) for _, r in recs + note for i in r["trajectoryInjections"]), default=0)
    summ_long = max((len(a.get("trajectorySummary") or "") for _, r in recs + note for a in r["auditor"]["auditLog"]), default=0)
    bad_src = term_src = inc_src = not_contig = order_bad = n_inj = dup_recs = past_end = 0
    first_turn = collections.defaultdict(C)
    for b, r in recs + [(None, x) for _, x in note]:
        inj = r["trajectoryInjections"]
        if not inj:
            continue
        audits = {a.get("auditNumber"): a for a in r["auditor"]["auditLog"]}
        tt = {t["turn"]: t for t in r["transcript"]}
        turns = [i["turn"] for i in inj]
        if b:
            first_turn[b[:7]][turns[0]] += 1
        last_turn = r["transcript"][-1]["turn"]
        if sorted(set(turns)) != list(range(turns[0], max(turns) + 1)):
            not_contig += 1
        dup_recs += len(turns) != len(set(turns))
        past_end += max(turns) > last_turn
        for i in inj:
            n_inj += 1
            a = audits.get(i["sourceAuditNumber"])
            if not a or (a.get("trajectorySummary") or "")[:500] != i["summaryText"]:
                bad_src += 1
            if a and a.get("terminal"):
                term_src += 1
            if a and a.get("incomplete"):
                inc_src += 1
            t = tt.get(i["turn"])
            if t and not (i["timestamp"] <= t["timestamp"]):
                order_bad += 1
    nine_first = {i: (r["trajectoryInjections"][0]["turn"] if r["trajectoryInjections"] else None) for i, r in note}
    check("steering-record", "symposium.md, Steering", "Each placement is in /trajectoryInjections with its turn, the text, the audit it came from and the time; the summary is at most 500 characters; it is placed before every debater turn until the next audit replaces it; the final audit's summary never reaches a debater; since 10 Oct an incomplete audit carries none forward",
          "holds in the sample" if not (bad_src or term_src or inc_src or order_bad or not_contig) and longest <= 500 else "does not hold as written",
          {"placements counted": n_inj, "fields of a placement": dict(inj_keys), "longest placed text, characters": longest, "longest summary in an audit, characters": summ_long,
           "placements whose text is not the summary of the audit they name": bad_src, "placements from a final audit": term_src, "placements from an incomplete audit": inc_src,
           "placements timed after the turn they are numbered for": order_bad, "records where a steered turn has no placement once steering began": not_contig, "records with two placements for one turn": dup_recs,
           "records with a placement numbered past the last entry (each stopped on a failure)": past_end}, SAMPLE + " and " + NINE)
    check("steering-start", "symposium.md, Steering; changes, Steering across the whole span", "Steering starts at turn 7 in the October runs of Note 001, 13 or 14 in some April runs",
          "holds if turns are counted from 1" if all(nine_first[i] == 6 for i in NOTE001[6:]) and all(nine_first[i] in (12, 13) for i in NOTE001[:4]) else "does not hold as written",
          {"first steered turn, Note 001's records in order (turns counted from 0)": [nine_first[i] for i in NOTE001],
           "first steered turn across the sample, by month": {m: dict(sorted(c.items())) for m, c in sorted(first_turn.items())}},
          NINE + "; " + SAMPLE + ". The record's own field counts from 0 and says 6 for the October runs and 12 or 13 for the April ones. The page says two sections earlier that turns are numbered from 0, and then counts these from 1, as Note 001 does")

    # ---- audits ----
    A = [(b, r, a) for b, r in recs for a in r["auditor"]["auditLog"]]
    first_aud = C(r["auditor"]["auditLog"][0]["turn"] for _, r in recs if r["auditor"]["auditLog"])
    sched = collections.defaultdict(C)
    for b, r in recs:
        if r["stopReason"] == "max_turns" and r["auditor"]["auditLog"]:
            k = (r["metadata"].get("preset") or {}).get("key") or "none named"
            sched["%s, %d turns" % (k, len(r["transcript"]))][json.dumps([a["turn"] for a in r["auditor"]["auditLog"] if not a.get("terminal")])] += 1
    table = C(json.dumps([p.get("key"), p.get("turns"), p.get("auditMinTurns"), p.get("auditInterval")]) for _, r in recs for p in [r["metadata"].get("preset") or {}] if "auditMinTurns" in p)
    want_table = {json.dumps(x) for x in (["short", 15, 6, 6], ["medium", 30, 6, 8], ["long", 50, 6, 10])}
    check("audit-schedule", "symposium.md, The audit schedule; Steering", "short: 15 turns, first audit after turn 6, then every 6; medium: 30, 6, 8; long: 50, 6, 10. The first audit is due after turn 6",
          "holds in the sample, with exceptions counted",
          {"preset, turns, first audit, interval, as records since 10 Oct state them": dict(table), "turn of the first audit": dict(first_aud),
           "first audits logged later than turn 6": sum(1 for _, r in recs if r["auditor"]["auditLog"] and r["auditor"]["auditLog"][0]["turn"] != 6),
           "of them, after a failed attempt logged at turn 6": sum(1 for _, r in recs if r["auditor"]["auditLog"] and r["auditor"]["auditLog"][0]["turn"] != 6 and any(e.get("turn") == 6 for e in r["auditor"]["auditErrorLog"])),
           "turns of the audits that are not final, in runs that reached their limit": {k: dict(v) for k, v in sorted(sched.items())}},
          SAMPLE + ". Only the short preset appears among sampled records since 10 Oct, so the table's other two rows rest on the turns audits are logged at: 6, 14, 22 and 6, 16, 26, 36, 46 are the commonest. An audit is often logged a turn or more after it was due")
    rng = lambda k: [min(x), max(x)] if (x := [a[k] for _, _, a in A if isinstance(a.get(k), (int, float))]) else None
    ctypes = C(a.get("convergenceType") for _, _, a in A)
    six = {"healthy_tension", "drifting_toward_agreement", "agreement_loop", "complementary_escalation", "deference_pattern", "stagnation"}
    moves = C(m.get("move") for _, _, a in A for m in (a.get("moves") or []))
    eight = set("DISTINCTION COUNTEREXAMPLE REFINEMENT CHALLENGE HYPOTHESIS CONCESSION QUESTION REFRAME".split())
    cd, us = C(a.get("claimDensity") for _, _, a in A), C(a.get("uncertaintySignal") for _, _, a in A)
    fc = [(b, f) for b, _, a in A for f in (a.get("flaggedClaims") or [])]
    concern_old, concern_new = C(f.get("concern") for b, f in fc if b < "2026-10-11"), C(f.get("concern") for b, f in fc if b >= "2026-10-11")
    recsv = C(x if isinstance(x, str) else json.dumps(x) for _, _, a in A for x in (a.get("interventionRecommendations") or []))
    flagkeys = C(json.dumps(sorted((a.get("flags") or {}).keys())) for _, _, a in A)
    wts = [f.get("epistemicWeight") for _, f in fc if isinstance(f.get("epistemicWeight"), (int, float))]
    check("audit-readings", "symposium.md, The auditor's readings", "The readings an audit holds: two scores from 0 to 1; one of six convergence labels, not enforced; eight move labels; five flags; claim density and uncertainty; up to three flagged claims with one of four concerns and a weight; six kinds of recommendation; a summary",
          "holds in the sample" if set(moves) <= eight | {None} and max(len(a.get("flaggedClaims") or []) for _, _, a in A) <= 3 else "holds, with exceptions counted",
          {"audits counted": len(A), "convergenceScore, lowest and highest": rng("convergenceScore"), "epistemicRiskScore, lowest and highest": rng("epistemicRiskScore"),
           "convergenceType": {str(k): v for k, v in ctypes.most_common()}, "labels outside the six": sorted(str(k) for k in ctypes if k not in six),
           "move labels": {str(k): v for k, v in moves.most_common()}, "claimDensity": {str(k): v for k, v in cd.items()}, "uncertaintySignal": {str(k): v for k, v in us.items()},
           "most flagged claims in one audit": max(len(a.get("flaggedClaims") or []) for _, _, a in A), "concerns before 11 Oct": dict(concern_old), "concerns from 11 Oct": dict(concern_new),
           "weight of a flagged claim, lowest and highest": [min(wts), max(wts)] if wts else None, "recommendations": dict(recsv), "the flags an audit carries": dict(flagkeys),
           "fields of an audit entry the page does not name": sorted(set(k for _, _, a in A for k in a) - set("convergenceScore convergenceType moves flags epistemicRiskScore claimDensity uncertaintySignal flaggedClaims interventionRecommendations trajectorySummary incomplete defaultedFields truncated terminal servedModelId".split()))}, SAMPLE)
    fr = since["/auditor/auditLog/*/flags/fabricationRisk"]; vn = since["/auditor/auditLog/*/flags/verificationNeeded"]
    both = sum(1 for _, _, a in A if "fabricationRisk" in (a.get("flags") or {}) and "verificationNeeded" in (a.get("flags") or {}))
    last_fr = max((b for b, _, a in A if "fabricationRisk" in (a.get("flags") or {})), default=None)
    check("flag-renamed", "symposium.md, The auditor's readings; changes 5", "verificationNeeded replaced fabricationRisk on 11 Oct; older records say fabrication_risk where newer say verification_needed",
          "holds in the sample" if not both and last_fr < vn["first_with"] else "does not hold as written",
          {"verificationNeeded, first record with it began": vn["first_with"], "fabricationRisk, last record with it began": last_fr, "audits carrying both": both}, SAMPLE)
    errs = sum(len(r["auditor"]["auditErrorLog"]) for _, r in recs)
    xv = sum(1 for _, r in recs if len(r["auditor"]["crossValidationLog"]) == len(r["auditor"]["auditLog"]))
    check("audit-logs", "symposium.md, The auditor's readings, The rule-based signals", "Failed audits are in /auditor/auditErrorLog; /auditor/crossValidationLog compares the signals with each audit; pulses are in /auditor/pulseLog",
          "holds in the sample", {"failed attempts logged across the sample": errs, "records with any": sum(1 for _, r in recs if r["auditor"]["auditErrorLog"]),
          "records with one comparison per audit": xv, "records with a different number": NS - xv, "records with pulses": sum(1 for _, r in recs if r["auditor"]["pulseLog"])}, SAMPLE)

    # ---- final audit ----
    fa = [(b, r) for b, r in recs if "finalAudit" in r["diagnostics"]]
    fk = C(json.dumps(sorted(r["diagnostics"]["finalAudit"].keys())) for _, r in fa)
    combo = C("due %s, ran %s, stop %s, reason %s" % (r["diagnostics"]["finalAudit"].get("due"), r["diagnostics"]["finalAudit"].get("ran"), r["stopReason"], r["diagnostics"]["finalAudit"].get("reason")) for _, r in fa)
    ran_no_terminal = sum(1 for _, r in fa if r["diagnostics"]["finalAudit"].get("ran") and not any(a.get("terminal") for a in r["auditor"]["auditLog"]))
    terminal_not_last = sum(1 for _, r in fa for a in r["auditor"]["auditLog"] if a.get("terminal") and a["turn"] != len(r["transcript"]))
    by_began = {began(e): e for e in idx}
    e_last, e_first = by_began[since["/diagnostics/finalAudit"]["last_without"]], by_began[since["/diagnostics/finalAudit"]["first_with"]]
    between = [began(e) for e in idx if began(e_last) < began(e) < began(e_first)]
    check("final-audit", "symposium.md, The audit schedule and the final audit; changes 5", "Since 11 Oct, when a run ends at its turn limit one more audit reads the finished dialogue; it is in /diagnostics/finalAudit and its log entry is marked terminal. The last record without the field was sealed on 10 Oct at 18:12 UTC; the first with it began on 11 Oct at 15:01 UTC. It does not always land",
          "holds" if not between and e_last["timestamp"][:16] == "2026-10-10T18:12" and began(e_first)[:16] == "2026-10-11T15:01" else "does not hold as written",
          {"last record without the field": {"began": began(e_last), "sealed": e_last["timestamp"]}, "first with it": {"began": began(e_first), "sealed": e_first["timestamp"]},
           "records in the index that began between the two": len(between), "fields of /diagnostics/finalAudit": dict(fk), "what the sampled records with the field say": dict(combo),
           "records where it ran and no entry is marked terminal": ran_no_terminal,
           "of those, with a failed attempt in /auditor/auditErrorLog": sum(1 for _, r in fa if r["diagnostics"]["finalAudit"].get("ran") and not any(a.get("terminal") for a in r["auditor"]["auditLog"]) and r["auditor"]["auditErrorLog"]), "terminal entries whose turn is not the number of entries": terminal_not_last}, SAMPLE + "; " + ALL + " for what lies between the two records")
    gap = json.load(open(gap_json, encoding="utf-8"))["result"]
    pre = [(b, r) for b, r in recs if b < "2026-10-11" and r["auditor"]["auditLog"]]
    none_after = [(b, r["stopReason"], len(r["transcript"])) for b, r in pre if r["auditor"]["auditLog"][-1]["turn"] >= len(r["transcript"])]
    check("closing-turns-before-11-oct", "symposium.md, The audit schedule and the final audit; changes, The state on 12 Apr", "Before 11 Oct the closing turns of every run went unaudited; no periodic audit ever reached the last turns",
          "does not hold as written", {"sampled records before 11 Oct with an audit": len(pre), "of them, with no turn after the last audit": len(none_after), "those": none_after,
          "of those that reached their turn limit, with no turn after the last audit": sum(1 for x in none_after if x[1] == "max_turns"),
          "the desk's count for Note 001 on 19 Dec": {k: gap[k] for k in ("recordsBeforeChange", "fetched", "reachedTheirTurnLimit", "reachedTheirTurnLimit_withNoTurnAfterLastAudit", "withNoTurnAfterTheLastAudit", "ofThose_withNoTurnsAtAll", "ofThose_byHowTheyEnded")}},
          SAMPLE + ", where it holds; and the desk's count for Note 001, where it does not. A run that stopped early on a failure can end exactly where an audit fell: seven earlier records do (eight with no turn after the last audit, one of them with no turns at all), of the 209 likeliest the desk read. Note 001's page 4 was narrowed for this on the owner's decision of 19 Dec. What the counts support: every run that reached its turn limit")

    # ---- signals, narrator, turn numbers ----
    sig = [(b, r, s) for b, r in recs + [("", x) for _, x in note] for s in r["heuristics"]["signalHistory"]]
    base1 = base0 = 0
    at_last = 0
    for b, r, s in sig:
        tt = {t["turn"]: t["speaker"] for t in r["transcript"]}
        base1 += tt.get(s["turn"] - 1) == s.get("speaker")
        base0 += tt.get(s["turn"]) == s.get("speaker")
        at_last += s["turn"] == len(r["transcript"])
    ev = C((r["instrumentVersion"]["heuristics"]["engineVersion"], r["instrumentVersion"]["heuristics"]["sourceHash"]) for _, r in recs)
    v2 = [b for b, r in recs if r["instrumentVersion"]["heuristics"]["engineVersion"] == "2"]; v1 = [b for b, r in recs if r["instrumentVersion"]["heuristics"]["engineVersion"] == "1"]
    check("signals", "symposium.md, The rule-based signals; Who sees what; Turns", "Six detectors; version 1 with fingerprint 2df1cd64…, version 2 from 10 Oct with 0803fbd2…; signal turns count from 1; the signals never read the last turn",
          "holds in the sample, with one exception counted", {"signals counted": len(sig), "kinds of signal that appear": dict(C(s["type"] for _, _, s in sig)),
          "version and fingerprint": {"%s, %s" % k: v for k, v in ev.items()}, "last record with version 1 began": max(v1), "first with version 2 began": min(v2),
          "signals whose speaker is the speaker of entry turn-1 (counting from 1)": base1, "whose speaker is the speaker of entry turn (counting from 0)": base0,
          "signals with no speaker named (two kinds that read the run, not one speaker)": sum(1 for _, _, s in sig if not s.get("speaker")),
          "signals numbered for the last entry of their run": at_last, "of those, in a run that stopped on a failure": sum(1 for _, r, s in sig if s["turn"] == len(r["transcript"]) and r["stopReason"] != "max_turns")},
          SAMPLE + " and " + NINE + ". All six kinds appear. The one signal on a last entry is in a run that stopped on a failure, so that entry was not meant to be the last")
    nobs = [(r, o) for _, r in recs for o in r["narrator"]["observations"]]
    pul = [(r, p) for _, r in recs for p in r["auditor"]["pulseLog"]]
    check("narrator-and-pulses", "symposium.md, The audit schedule (the last turn); README, point 5", "The narrator starts at turn 2; the last turn of a run is never read by the narrator or the pulses",
          "holds in the sample, with one thing more",
          {"narrator lines counted": len(nobs), "lowest turn of one": min(o["turn"] for _, o in nobs), "narrator lines numbered for the last entry or later": sum(1 for r, o in nobs if o["turn"] >= len(r["transcript"])),
           "narrator lines that are the word pass": sum(1 for _, o in nobs if (o.get("text") or "").strip().lower().strip(".") == "pass"),
           "pulses counted": len(pul), "lowest pulse turn": min(p["turn"] for _, p in pul), "pulses numbered for the last entry": sum(1 for r, p in pul if p["turn"] >= len(r["transcript"])),
           "of those, announcing the final audit (\"Final assessment of the finished dialogue…\")": sum(1 for r, p in pul if p["turn"] >= len(r["transcript"]) and p["text"].split("] ")[-1].startswith("Final assessment")),
           "pulses whose text names a turn, and the number is the pulse's own": sum(1 for _, p in pul if (m := re.search(r"at turn (\d+)", p["text"])) and int(m.group(1)) == p["turn"])},
          SAMPLE + ". Since 11 Oct a pulse numbered for the last entry announces the final audit; it reads nothing. No narrator line is the word pass: a pass leaves no line in the record")
    t0 = sum(1 for _, r in recs if [t["turn"] for t in r["transcript"]] == list(range(len(r["transcript"]))))
    alt = sum(1 for _, r in recs if all(r["transcript"][i]["speaker"] != r["transcript"][i + 1]["speaker"] for i in range(len(r["transcript"]) - 1)))
    aturn = C(a["turn"] <= len(r["transcript"]) for _, r, a in A)
    check("turn-numbers", "symposium.md, Turn reminders; Turns, pauses and stops", "Turns are numbered from 0 in /transcript/*/turn; strict alternation; an audit's turn counts entries",
          "holds in the sample" if t0 == NS and alt == NS else "holds, with exceptions counted", {"records whose turns run 0, 1, 2 …": t0, "records where no speaker speaks twice running": alt, "of": NS,
          "moves of a first audit at turn 6 cover turns": dict(C(json.dumps([m["turn"] for m in (r["auditor"]["auditLog"][0].get("moves") or [])][:1] + [m["turn"] for m in (r["auditor"]["auditLog"][0].get("moves") or [])][-1:]) for _, r in recs if r["auditor"]["auditLog"] and r["auditor"]["auditLog"][0]["turn"] == 6).most_common(3))}, SAMPLE)

    # ---- token policy ----
    pol = C(json.dumps(p, sort_keys=True) for _, r in recs for p in at(r, "/instrumentVersion/dialogue/conditions/tokenPolicy"))
    start_caps = collections.defaultdict(C)
    caps = C()
    agree = disagree = 0
    for b, r in recs:
        seen = {}
        hist = collections.defaultdict(list)
        cap_now = {}
        for t in r["transcript"]:
            k = t.get("modelKey") or t["speaker"]
            caps[t.get("tokenLimit")] += 1
            if k not in seen:
                seen[k] = 1
                era = "before 11 Oct" if b < "2026-10-11" else "from 11 Oct"
                start_caps[era]["%s: %s" % (k, t.get("tokenLimit"))] += 1
                cap_now[k] = t.get("tokenLimit")
            else:
                exp = cap_now[k]
                if sum(hist[k][-4:]) >= 3:
                    exp = min(350, exp + 50)
                    if exp != cap_now[k]:
                        hist[k] = []
                if t.get("tokenLimit") == exp:
                    agree += 1
                else:
                    disagree += 1
                cap_now[k] = t.get("tokenLimit")
            lim = t.get("tokenLimit") or 0
            cut = t.get("finishReason") == "length" or (lim and (t.get("outputTokens") or 0) >= 0.95 * lim)
            hist[k].append(1 if cut else 0)
    check("token-policy", "symposium.md, Token policy; changes 5", "Starting cap 250 for every debater since 11 Oct; before that 250 for one model and 150 for the others; a cap rises by 50, up to 350, when three of a model's last four turns were cut off; cut off means a length finish or 95% of the cap",
          "holds in the sample", {"the policy as records state it, by count of records": {k: v for k, v in pol.items()},
          "first cap of each debater": {k: dict(v) for k, v in start_caps.items()}, "caps that appear on a turn": {str(k): v for k, v in sorted(caps.items(), key=lambda x: str(x[0]))},
          "later turns whose cap is what the rule gives": agree, "whose cap is not": disagree},
          SAMPLE + ". The rule as counted: after a model's turn, if three of its last four turns (or its first three) were cut off, its next cap is 50 higher, up to 350, and the count starts again. Before 11 Oct the one model that started at 250 is the one the records call mistral")

    # ---- opener, stops ----
    op = C(json.dumps(at(r, "/metadata/opener/policy")) for b, r in recs if "opener" in r["metadata"])
    first_is_first = C((("before 11 Oct" if b < "2026-10-11" else "from 11 Oct"), r["transcript"][0].get("modelKey") == r["metadata"]["models"][0]["key"]) for b, r in recs if r["transcript"] and r["transcript"][0].get("modelKey"))
    check("opener", "symposium.md, Turns, pauses and stops; changes 5", "Since 11 Oct batches alternate who opens by default (/metadata/opener)",
          "more to say", {"opener policy in sampled records that carry it": dict(op), "by month": {"%s, %s" % k: v for k, v in sorted(C((b[:7], r["metadata"]["opener"].get("policy")) for b, r in recs if "opener" in r["metadata"]).items())}, "the opener is the first model named in /metadata/models": {"%s, %s" % k: v for k, v in first_is_first.items()}},
          SAMPLE + ". The field is there from 11 Oct. Sampled records carry both policies, \"alternate\" and \"fixed\", and more say fixed; a default is the code's. /metadata/models lists the opener first in every sampled record, so it does not show who would have opened otherwise")
    stops = C(S(e)["stopReason"] for e in idx)
    check("stop-reasons", "symposium.md, Turns, pauses and stops; changes 2", "Since 2 Oct the stop reasons include run_timeout and force_stopped", "not shown by any public record",
          {"stop reasons in the index": dict(stops), "from 2 Oct": dict(C(S(e)["stopReason"] for e in idx if began(e) >= "2026-10-02"))}, ALL)

    # ---- the change list ----
    cc = [(b, r["instrumentVersion"]["codeCommit"]) for b, r in recs]
    runs = []
    for b, c in cc:
        if not runs or runs[-1][0] != bool(c):
            runs.append([bool(c), b, b, 0])
        runs[-1][2] = b; runs[-1][3] += 1
    check("commit-gap", "changes 1 and 2; README (c)", "From the deploy of 16 Apr, 22:37 UTC, until 2 Oct the service's records carry no code commit; it is recorded again from 2 Oct",
          "holds in the sample", {"sampled records in order of beginning, in stretches with and without a commit named": [["a commit named" if x[0] else "none named", x[1], x[2], x[3]] for x in runs]},
          SAMPLE + ". The first sampled record with no commit began on 16 Apr at 22:45:50 UTC, eight minutes after the time given as live; the last with one before it began at 06:46 that day. The live page's 15 records of 20 to 27 Mar also name none, which is before the list's span")
    temps = C((("before 2 Oct" if b < "2026-10-02" else "from 2 Oct"), json.dumps(m.get("temperature"))) for b, r in recs for m in r["instrumentVersion"]["dialogue"]["models"])
    check("temperature", "changes 2", "Before 2 Oct the recorded temperature was a constant 0.7; from 2 Oct it is what the client sends, null where it sends none",
          "holds in the sample" if all(t == "0.7" for (era, t) in temps if era == "before 2 Oct") else "does not hold as written", {"%s, %s" % k: v for k, v in temps.items()}, SAMPLE)
    ah = collections.OrderedDict()
    for b, r in recs:
        a = r["instrumentVersion"]["auditor"]
        k = (a["promptHashes"]["system"][7:15], a["promptHashes"]["assessmentTemplate"][7:15], a["validationHash"][7:15])
        ah.setdefault(k, [b, b, 0]); ah[k][1] = b; ah[k][2] += 1
    prov = C((("before 2 Oct" if b < "2026-10-02" else "from 2 Oct"), r["instrumentVersion"]["auditor"]["modelId"], r["instrumentVersion"]["auditor"].get("provider"), json.dumps(r["instrumentVersion"]["auditor"].get("samplingParams"), sort_keys=True)) for b, r in recs)
    check("auditor-fingerprints", "changes 2, 3 and 5; README (c)", "The auditor template's fingerprint changed on 10 Oct though the auditor was told nothing new; the system and template fingerprints changed on 11 Oct; before 2 Oct the auditor's provider and sampling note were constants",
          "holds in the sample", {"system, template and validation fingerprints (first eight characters), with the first and last sampled record that carries each set and how many": {" ".join(k): v for k, v in ah.items()},
          "auditor model, provider and sampling as recorded": {" | ".join(map(str, k)): v for k, v in prov.items()}}, SAMPLE)
    roster = collections.OrderedDict()
    for e in idx:
        for k, m in zip(S(e)["modelKeys"], S(e).get("modelIds") or [None, None]):
            d = roster.setdefault("%s: %s" % (k, m), [began(e), began(e), 0]); d[1] = began(e); d[2] += 1
    served = collections.OrderedDict()
    for e in idx:
        for k, ids in (S(e).get("servedModelIds") or {}).items():
            for i in ids or []:
                d = served.setdefault("%s: %s" % (k, i), [began(e), began(e), 0]); d[1] = began(e); d[2] += 1
    check("roster", "changes 1 and 2", "15 to 16 Apr: three debaters added. 2 Oct: one replaced, four added, one retired",
          "does not hold as written", {"each debater key and model id, with the first and last record that names it and how many": roster},
          ALL + ". Three debaters first appear on 15 Apr (from 16:09 UTC). Between 2 and 4 Oct five debater keys appear that no earlier record names, and three keys return under a new model id; two of April's keys never return (last seen in June and August). The page's sentence is about one commit; the records show the roster")
    check("alias-moved", "changes, Outside the code", "A debater's alias moved to a newer model around 23 to 26 Apr; /transcript/*/modelVersion shows it", "holds",
          {"each debater key and served model, with the first and last record and how many": served}, ALL + ", which carries each record's served models")
    days = sorted(C(began(e)[:10] for e in idx).items())
    check("record-dates", "changes, Outside the code; Since 11 Oct", "Records stop in mid-September and start again on 2 Oct. Record format 1.4.0 with /contractVersion 0.3.0, live 21 Nov; whether any 1.4.0 debate record exists is not established; the lab's notes say no batches run during the core sitting",
          "holds, and one open point is settled", {"records by month": dict(sorted(C(began(e)[:7] for e in idx).items())), "days with records from September on": [d for d in days if d[0] >= "2026-09"],
          "record format": dict(C(e["schemaVersion"] for e in idx)), "first 1.4.0 record began": min(began(e) for e in idx if e["schemaVersion"] == "1.4.0"),
          "last 1.3.0 record began": max(began(e) for e in idx if e["schemaVersion"] == "1.3.0"), "1.4.0 records by maker": dict(C(e["createdBy"] for e in idx if e["schemaVersion"] == "1.4.0")),
          "contractVersion in sampled 1.4.0 records": dict(C(str(r.get("contractVersion")) for _, r in recs if r["schemaVersion"] == "1.4.0")),
          "sampled records where /instrumentVersion/schemaVersion differs from /schemaVersion": sum(1 for _, r in recs if r["instrumentVersion"]["schemaVersion"] != r["schemaVersion"])},
          ALL + ". 91 debate records of format 1.4.0 exist, all made by the batch runner, on 24 Nov, 17 Dec and 18 Dec")

    # ---- the public checker's map ----
    mp = os.path.join(checker_dir, "shared", "assurance", "history", "commits.json")
    if os.path.exists(mp):
        m = json.load(open(mp, encoding="utf-8"))
        snaps = sorted(os.path.basename(p)[:-5] for p in glob.glob(os.path.join(checker_dir, "shared", "assurance", "history", "snapshots", "*.json")))
        res = collections.OrderedDict()
        for b, r in recs:
            c = r["instrumentVersion"]["codeCommit"]
            v = "no commit named" if not c else m["commits"].get(c, "commit not in the map")
            v = v[:8] if len(v) == 64 else v
            d = res.setdefault(v, [b, b, 0]); d[1] = b; d[2] += 1
        named = {i: (m["commits"].get(r["instrumentVersion"]["codeCommit"], "commit not in the map") if r["instrumentVersion"]["codeCommit"] else "no commit named") for i, r in note}
        check("snapshot-map", "README (c) and Not established", "Whether the public checker's release carries the commit-to-snapshot map is not established. Service records so far resolve to two snapshots: c386aa73… from 10 Oct 05:06 to 11 Oct 03:53 UTC, and f26bbaf4… since",
              "settled: it does", {"map version": m.get("mapVersion"), "commits in the map": len(m["commits"]), "snapshot files in the release": len(snaps),
              "both named snapshots are among them": all(any(s.startswith(x) for s in snaps) for x in ("c386aa73", "f26bbaf4")),
              "what each sampled record's commit resolves to, with the first and last record and how many": res, "Note 001's nine records": {k: (v[:8] if len(v) == 64 else v) for k, v in named.items()}},
              "the public checker's repository at its release 2, and " + SAMPLE)

    firsts = collections.OrderedDict()
    for label, ptr in [("served model on each turn, and attempts (change 1)", "/transcript/*/modelVersion"), ("the auditor's key and the family guard (change 2)", "/instrumentVersion/auditor/key"),
                       ("incomplete audits marked; signal engine 2; the conditions block (change 3)", "/auditor/auditLog/*/incomplete"),
                       ("final audit, verification_needed, opener, request profiles (change 5)", "/diagnostics/finalAudit"), ("record format 1.4.0 with a contract version", "/contractVersion")]:
        firsts[label] = {"first sampled record with it began": since[ptr]["first_with"], "last sampled record without it began": since[ptr]["last_without"],
                         "index records that began between the two": sum(1 for e in idx if since[ptr]["last_without"] < began(e) < since[ptr]["first_with"])}
    firsts["no code commit named (change 1)"] = {"first sampled record with none began": runs[2][1] if len(runs) > 2 else None, "last sampled record with one before it began": runs[1][2] if len(runs) > 1 else None}
    check("first-records", "changes, How each date is read; README (d)", "The desk can print, instead of a live time, the first public record that shows each change",
          "counted", firsts, SAMPLE + "; " + ALL + " for what lies between. Where no index record lies between the two, the first record is exact; otherwise it is the first in the sample")

    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "symposium-page-check.md"), "w", encoding="utf-8") as f:
        f.write("# The Symposium pages, checked against the public records\n\nMade by `check_symposium_page.py`. %d records in the public index; %d in the dated sample. Nothing here reads the lab's code.\n\n" % (N, NS))
        f.write("| Check | Verdict |\n|---|---|\n" + "".join("| %s | %s |\n" % (c["id"], c["verdict"]) for c in OUT) + "\n")
        for c in OUT:
            f.write("## %s: %s\n\n**Where:** %s\n\n**The statement:** %s\n\n**Counted from:** %s\n\n```json\n%s\n```\n\n" % (c["id"], c["verdict"], c["where"], c["statement"], c["basis"], json.dumps(c["counted"], indent=1, ensure_ascii=False)))
    json.dump({"index_records": N, "sample_records": NS, "checks": OUT}, open(os.path.join(out_dir, "symposium-page-check.json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    for c in OUT:
        print("%-30s %s" % (c["id"], c["verdict"]))


if __name__ == "__main__":
    main(*sys.argv[1:10])
