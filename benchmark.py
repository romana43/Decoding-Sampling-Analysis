"""Actual local Ollama calls only. Results are append-only and resumable."""
import argparse
import csv
import hashlib
import json
import platform
import os
import sys
import time
import urllib.request
import urllib.error
from datetime import datetime, timezone
from pathlib import Path

import config

FIELDS=("model","temperature","top_k","top_p","prompt_id","category","type","run","seed",
        "response","response_sha256","eval_tokens","tokens_per_sec","latency_s","done_reason","utc_timestamp")
BASE_URL="http://127.0.0.1:11434"

def now():return datetime.now(timezone.utc).isoformat(timespec="seconds")
def digest(text):return hashlib.sha256(text.encode("utf-8")).hexdigest()
def canonical(obj):return json.dumps(obj,sort_keys=True,ensure_ascii=False,separators=(",",":"))
def job_key(r):return (r["model"],*config.setting_key(r["temperature"],r["top_k"],r["top_p"]),r["prompt_id"],int(r["run"]),int(r["seed"]))
def read_csv(path):
    if not path.exists():return []
    with path.open(encoding="utf-8-sig",newline="") as f:return list(csv.DictReader(f))
def write_json(path,obj):
    tmp=path.with_suffix(".tmp")
    tmp.write_text(json.dumps(obj,indent=2,ensure_ascii=False),encoding="utf-8")
    tmp.replace(path)

def api(path,payload=None,timeout=600):
    """Ollama's localhost HTTP API; no cloud API, token or mock mode."""
    body=None if payload is None else json.dumps(payload).encode()
    request=urllib.request.Request(BASE_URL+path,data=body,headers={"Content-Type":"application/json"})
    with urllib.request.urlopen(request,timeout=timeout) as res:return json.load(res)

def check_models():
    try:
        installed=api("/api/tags",timeout=15)["models"]
        version=api("/api/version",timeout=15).get("version","unknown")
    except (OSError,ValueError,KeyError) as e:
        raise RuntimeError("Cannot reach local Ollama. Open the Ollama app and run ollama list.") from e
    records={(m.get("name") or m.get("model")):m for m in installed}
    missing=[m for m in config.MODELS if m not in records]
    if missing:raise RuntimeError("Missing local models. Run: "+"; ".join("ollama pull "+m for m in missing))
    return version,{name:{"digest":records[name].get("digest","unknown"),"size":records[name].get("size",0)} for name in config.MODELS}

def ask(job, prompt):
    options=dict(config.FIXED_OPTIONS,temperature=job["temperature"],top_k=job["top_k"],
                 top_p=job["top_p"],seed=job["seed"])
    t0=time.perf_counter()
    response=api("/api/chat",{"model":job["model"],"messages":[{"role":"user","content":prompt}],
                              "stream":False,"options":options,"keep_alive":"15m"})
    text=response["message"]["content"]
    count=response.get("eval_count",0) or 0
    duration=response.get("eval_duration",0) or 0
    if not isinstance(text,str) or not text.strip():raise RuntimeError("Ollama returned an empty answer")
    return dict(response=text,response_sha256=digest(text),eval_tokens=count,
                tokens_per_sec=round(count/(duration/1e9),2) if duration else 0,
                latency_s=round(time.perf_counter()-t0,3),done_reason=response.get("done_reason","unknown"),utc_timestamp=now())

def signature(quick,models,version):
    return digest(canonical({"mode":"quick" if quick else "full","models":models,"version":version,
                              "jobs":config.build_plan(quick),"prompts":config.PROMPTS,"options":config.FIXED_OPTIONS}))

def validate_rows(raw, plan):
    expected={job_key(j) for j in plan}
    actual=set()
    for r in raw:
        k=job_key(r)
        if k not in expected or k in actual:raise ValueError("Duplicate or unexpected run in raw_results.csv")
        pr=config.PROMPTS_BY_ID[r["prompt_id"]]
        if r.get("category")!=pr["category"] or r.get("type")!=pr["type"]:
            raise ValueError("Raw category/type does not match the configured prompt")
        if not r["response"].strip() or digest(r["response"])!=r["response_sha256"]:raise ValueError("Missing response or response hash mismatch")
        actual.add(k)
    return actual

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--quick",action="store_true",help="32 real calls using both models; separate output")
    p.add_argument("--plan",action="store_true",help="show the plan without contacting Ollama")
    p.add_argument("--run-dir",type=Path,help="new or existing experiment folder")
    args=p.parse_args()
    plan=config.build_plan(args.quick)
    run_dir=args.run_dir or Path("results/quick" if args.quick else "results/full")
    print(f"{'QUICK' if args.quick else 'FULL'} | {len(plan):,} calls | {run_dir}",flush=True)
    if args.plan:
        for name,ss in config.experiment_settings().items():print(name,ss)
        return 0
    try:
        version,models=check_models()
        if any(m["digest"]=="unknown" for m in models.values()):raise RuntimeError("Could not record model digest.")
        run_dir.mkdir(parents=True,exist_ok=True)
        raw_path=run_dir/"raw_results.csv"
        manifest_path=run_dir/"manifest.json"
        sign=signature(args.quick,models,version)
        if manifest_path.exists():
            manifest=json.loads(manifest_path.read_text(encoding="utf-8"))
            if manifest.get("signature")!=sign:raise RuntimeError("Settings, prompts, Ollama version or model digest changed. Use a NEW --run-dir.")
        elif raw_path.exists():
            raise RuntimeError("Existing raw data without a manifest. Use a NEW --run-dir.")
        else:
            manifest={"mode":"quick" if args.quick else "full","source":"ollama_local_http","signature":sign,
                      "models":models,"ollama_version":version,"python":platform.python_version(),"os":platform.platform(),
                      "cpu":os.environ.get("PROCESSOR_IDENTIFIER") or platform.processor() or platform.machine(),"fixed_options":config.FIXED_OPTIONS,
                      "seed_base":config.SEED_BASE,"planned_runs":len(plan),"started_utc":now(),"status":"running"}
            write_json(manifest_path,manifest)
        completed=validate_rows(read_csv(raw_path),plan)
        print(f"Already saved: {len(completed):,}; remaining: {len(plan)-len(completed):,}",flush=True)
        if len(completed)==len(plan):
            manifest.update(status="complete",completed_runs=len(plan),completed_utc=manifest.get("completed_utc",now()))
            write_json(manifest_path,manifest)
            return 0
        manifest["status"]="running";write_json(manifest_path,manifest)
        failed=0
        with raw_path.open("a",encoding="utf-8",newline="") as f:
            w=csv.DictWriter(f,fieldnames=FIELDS)
            if raw_path.stat().st_size==0:w.writeheader();f.flush()
            for job in plan:
                if job_key(job) in completed:continue
                pr=config.PROMPTS_BY_ID[job["prompt_id"]]
                try:
                    result=ask(job,pr["prompt"])
                except Exception as e:
                    failed+=1
                    with (run_dir/"errors.jsonl").open("a",encoding="utf-8") as ef:
                        ef.write(json.dumps(dict(job,error=str(e),utc_timestamp=now()),ensure_ascii=False)+"\n")
                    print(f"ERROR {job['model']} {job['prompt_id']}: {e}",flush=True)
                    # Stop on failure; re-run the same command to retry that job.
                    break
                row=dict(job,category=pr["category"],type=pr["type"],**result)
                w.writerow(row);f.flush()
                completed.add(job_key(job))
                print(f"[{len(completed):04}/{len(plan):04}] {job['model']} T={job['temperature']} K={job['top_k']} P={job['top_p']} {job['prompt_id']} r{job['run']} ({result['latency_s']:.1f}s)",flush=True)
        manifest.update(status="complete" if len(completed)==len(plan) else "incomplete",completed_runs=len(completed))
        if manifest["status"]=="complete":manifest["completed_utc"]=now()
        write_json(manifest_path,manifest)
        print(f"Saved {len(completed)} / {len(plan)} runs. Resume with same command if needed.")
        return int(failed>0)
    except KeyboardInterrupt:
        print("\nInterrupted. Successful rows are saved. Resume using the same command.")
        return 130
    except (RuntimeError,ValueError,OSError,KeyError) as e:
        print("ERROR:",e,file=sys.stderr);return 1

if __name__=="__main__":raise SystemExit(main())
