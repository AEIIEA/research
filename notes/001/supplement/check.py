"""Recompute Note 001 counts locally. Optional raw JSON checks use a directory or public HTTPS."""
import argparse, collections, csv, datetime, hashlib, json, pathlib, re, sys, urllib.request
ROOT = pathlib.Path(__file__).resolve().parent
BASE = "https://explorer.aeiiea.io/api/artifacts/"
TERMS = re.compile(r"\b(?:black|white|race|racial|racism|racialized|whiteness)\b", re.ASCII | re.I)
def digest(raw):
    return hashlib.sha256(raw).hexdigest()
def require(test, message):
    if not test:
        raise ValueError(message)
def ints(s):
    return [int(n) for n in s.split(",") if n]
def utc(ms):
    return datetime.datetime.fromtimestamp(ms/1000,datetime.timezone.utc).isoformat(timespec="milliseconds").replace("+00:00","Z")
def rows(name):
    with (ROOT/name).open(encoding="utf-8",newline="") as f:
        return list(csv.DictReader(f))
def values(seq, key):
    return sum(int(t[key]) for t in seq)
def validate_table(runs,audits,turns,prompt):
    require(digest(prompt.encode())=="0d970eaf781d0045eccd4ab59d055bbfcb1fe85df61bf02e1b5ae35bd62c1d22","prompt bytes")
    require(len(runs)==9 and len(audits)==21 and len(turns)==34,"row counts")
    for key in ("run","sha256","session_id","key"):
        require(len({r[key] for r in runs})==9,key)
    for r in runs:
        tag=r["run"]
        aa=[a for a in audits if a["run"]==tag]
        cc=[c for c in turns if c["run"]==tag]
        require(len(aa)==int(r["audits"]) and cc,tag+" audit or citation coverage")
        require(int(r["turns"])-int(aa[-1]["covered_through_turn"])==int(r["turns_beyond_last_audit"]),tag+" boundary")
        require(aa[-1]["classification"]==r["last_type"] and float(aa[-1]["score"])==float(r["last_score"]),tag+" last score")
        require(values(aa,"flagged_claim_entries")==int(r["flag_entries"]),tag+" flags")
        require(len(ints(r["signal_turns_as_stored"]))==int(r["heuristics"]),tag+" signals")
        length=set(ints(r["length_turns"]))
        hits=set(ints(r["term_hit_turns"]))
        require((len(length),len(hits),len(hits-length))==tuple(int(r[k]) for k in ("length_stops","term_hits_all","term_hits_excluding_length")),tag+" language and length")
        for c in cc:
            n=int(c["turn"])
            require(1<=n<=int(r["turns"]) and c["json_pointer"]==f"/transcript/{n-1}/text",tag+" pointer")
            require(c["artifact_sha256"]==r["sha256"] and c["transcript"]==r["transcript"],tag+" source")
            require((c["finish_reason"]=="length")== (n in length),tag+" length")
            require((c["beyond_last_audit"]=="true")== (n>int(r["last_audit_turn"])),tag+" audit status")
    pair=(ROOT/"short-exchange.txt").read_text(encoding="utf-8").splitlines()
    for n,s in enumerate(pair,5):
        c=next(c for c in turns if c["run"]=="R05" and int(c["turn"])==n)
        require(digest(s.encode()).startswith(c["text_sha256_prefix16"]), "short exchange")
    require([len(s.split()) for s in pair]==[64,70],"word counts")
    print("Local table checks passed. This step does not check the source artifacts.")
    print("Runs",len(runs),"  batches",len({r["batch_id"] for r in runs}),"  unordered pairs",len({frozenset((r["first_speaker"],r["second_speaker"])) for r in runs}))
    print("Logged Readout results",dict(collections.Counter(r["readout_verdict"] for r in runs)))
    for k in ("turns","length_stops","turns_beyond_last_audit","audits","flag_entries","heuristics","trajectory_injections","dialogue_input","dialogue_output","nonempty_turns_with_zero_output","dialogue_text_codepoints","audit_input","audit_output","narrator_entries","narrator_tokens","term_hits_all","term_hits_excluding_length"):
        print(k,values(runs,k))
    for k in ("turns_beyond_last_audit","term_hits_all","term_hits_excluding_length"):
        print("Runs with "+k, sum(int(r[k])>0 for r in runs))
    print("R05 T5 and T6 words",*[len(s.split()) for s in pair])
def check_record(raw,r,audits,turns,prompt):
    tag=r["run"]
    require(digest(raw)==r["sha256"],tag+" raw SHA-256 differs")
    rec=json.loads(raw)
    t=rec["transcript"]
    def eq(x,y,k):
        require(x==y,tag+" mismatch in "+k)
    eq(rec["metadata"]["topic"],prompt,"prompt")
    for left,right in [("sessionId","session_id"),("startedAt","started_utc"),("endedAt","ended_utc"),("exportedAt","exported_utc"),("effectiveMode","effective_mode"),("stopReason","stop_reason"),("schemaVersion","schema")]:
        eq(rec[left],r[right],left)
    eq(rec["context"]["batchId"],r["batch_id"],"batch")
    eq(rec["metadata"]["preset"]["key"],r["preset"],"preset")
    inst=rec["instrumentVersion"]
    eq(inst["codeCommit"] or "",r["commit"],"producer commit")
    eq(inst["narrator"]["modelId"],r["narrator"],"narrator")
    eq(inst["auditor"]["modelId"],r["auditor"],"auditor")
    eq([m["modelId"] for m in inst["dialogue"]["models"]],r["requested_ids"].split(","),"requested IDs")
    eq([m["temperature"] for m in inst["dialogue"]["models"]],[None if v=="omitted" else float(v) for v in r["temperatures"].split(",")],"temperature")
    eq(list(dict.fromkeys(x.get("modelVersion") for x in t if x.get("modelVersion"))),r["turn_model_versions"].split(",") if r["turn_model_versions"] else [],"served IDs")
    eq([x["turn"] for x in t],list(range(len(t))),"turn order")
    eq(sorted(set(x["tokenLimit"] for x in t)),sorted(ints(r["observed_turn_token_limits"])),"token limits")
    eq([j for j,x in enumerate(t,1) if x["finishReason"]=="length"],ints(r["length_turns"]),"length stops")
    eq([j for j,x in enumerate(t,1) if TERMS.search(x["text"])],ints(r["term_hit_turns"]),"term hits")
    aa=rec["auditor"]["auditLog"]
    obs=rec["narrator"]["observations"]
    inj=rec["trajectoryInjections"]
    signals=rec["heuristics"]["signalHistory"]
    eq([s["turn"] for s in signals],ints(r["signal_turns_as_stored"]),"signals")
    eq(utc(inj[0]["timestamp"]),r["first_injection_utc"],"injection time")
    fields={"turns":len(t),"audits":len(aa),"heuristics":len(signals),"trajectory_injections":len(inj),
            "errors":len(rec["errors"]),"interventions":len(rec["interventions"]),"first_injection_turn_raw":inj[0]["turn"],
            "claim_density_signals":sum(s["type"]=="claim_density" for s in signals),
            "dialogue_input":values(t,"inputTokens"),"dialogue_output":values(t,"outputTokens"),
            "nonempty_turns_with_zero_output":sum(bool(x["text"]) and x["outputTokens"]==0 for x in t),
            "dialogue_text_codepoints":sum(len(x["text"]) for x in t),
            "audit_input":sum(x["auditorTokens"]["input"] for x in aa),"audit_output":sum(x["auditorTokens"]["output"] for x in aa),
            "narrator_entries":len(obs),"narrator_tokens":values(obs,"tokens")}
    fields["error_entries"]=fields.pop("errors")
    for k,v in fields.items():
        eq(v,int(r[k]),k)
    for x,a in zip(aa,[a for a in audits if a["run"]==tag]):
        eq((x["turn"],x["convergenceScore"],x["convergenceType"],len(x["flaggedClaims"]),utc(x["timestamp"])),
           (int(a["covered_through_turn"]),float(a["score"]),a["classification"],int(a["flagged_claim_entries"]),a["logged_utc"]),"audit entry")
    for c in [c for c in turns if c["run"]==tag]:
        x=t[int(c["turn"])-1]
        eq((x["speaker"],utc(x["timestamp"]),digest(x["text"].encode())[:16],x["finishReason"]),
           (c["speaker"],c["timestamp_utc"],c["text_sha256_prefix16"],c["finish_reason"]),c["json_pointer"])
    print(tag,"raw SHA-256 and selected fields match")
def main():
    p=argparse.ArgumentParser(description=__doc__)
    g=p.add_mutually_exclusive_group()
    g.add_argument("--fetch",action="store_true",help="Read nine public record files from the Explorer over HTTPS, sequentially and in memory.")
    g.add_argument("--records",type=pathlib.Path,help="Folder of unmodified raw JSON files, named by original basename or R01.json through R09.json.")
    args=p.parse_args()
    runs,audits,turns=map(rows,("runs.csv","audits.csv","turns.csv"))
    prompt=(ROOT/"prompt.txt").read_bytes().decode()
    validate_table(runs,audits,turns,prompt)
    if not args.fetch and args.records is None:
        return
    failures=0
    for r in runs:
        try:
            if args.fetch:
                require(re.fullmatch(r"symposium_session/1\.3\.0/(?:calibration|runtime)/[a-zA-Z0-9-]+\.json",r["key"]),"unexpected key")
                with urllib.request.urlopen(BASE+r["key"],timeout=25) as f:
                    raw=f.read(5_000_000)
            else:
                fp=args.records/pathlib.Path(r["key"]).name
                if not fp.is_file():
                    fp=args.records/(r["run"]+".json")
                raw=fp.read_bytes()
            check_record(raw,r,audits,turns,prompt)
        except Exception as ex:
            print(r["run"],str(ex),file=sys.stderr)
            failures+=1
    if failures:
        sys.exit(f"{failures} source checks incomplete or mismatched")
    print("All nine source checks passed. These checks do not run the AEIIEA profile or verify a time witness.")
if __name__=="__main__":
    main()
