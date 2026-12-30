"""Score a complete local benchmark, export CSV summaries and figures."""
import argparse
import csv
import json
import statistics
from collections import defaultdict
from pathlib import Path

import config
import metrics
from benchmark import read_csv, validate_rows, job_key, digest, canonical

def write_csv(path, rows):
    if not rows:return
    with path.open("w",newline="",encoding="utf-8-sig") as f:
        writer=csv.DictWriter(f,fieldnames=list(rows[0]))
        writer.writeheader();writer.writerows(rows)

def uid(row):return digest(canonical(list(job_key(row))))
def mean(values):
    v=[float(x) for x in values if x!="" and x is not None]
    return round(statistics.mean(v),6) if v else ""
def rate(rr,col):
    v=[int(r[col]) for r in rr if r[col] not in ("",None)]
    return round(100*sum(v)/len(v),3) if v else ""

def load_complete(run_dir):
    manifest=json.loads((run_dir/"manifest.json").read_text(encoding="utf-8"))
    if manifest.get("source")!="ollama_local_http":raise ValueError("Expected a local Ollama experiment")
    quick=manifest["mode"]=="quick"
    if not quick and manifest["mode"]!="full":raise ValueError("Unknown experiment mode")
    raw=read_csv(run_dir/"raw_results.csv")
    plan=config.build_plan(quick)
    # Ensure input data, configuration and stored results still agree.
    from benchmark import signature
    if manifest.get("signature")!=signature(quick,manifest["models"],manifest["ollama_version"]):
        raise ValueError("Current config differs from run manifest")
    keys=validate_rows(raw,plan)
    if len(keys)!=len(plan) or manifest.get("status")!="complete":raise ValueError("Benchmark incomplete. Resume benchmark before analysis.")
    return manifest,raw

def manual_labels(run_dir,raw):
    path=run_dir/"manual_review.csv"
    fake=[r for r in raw if r["type"]=="fake"]
    rows_by={uid(r):r for r in fake}
    reviewed={}
    if path.exists():
        seen=set()
        for rr in read_csv(path):
            i=rr["run_id"]
            if i not in rows_by or i in seen:raise ValueError("Unexpected or duplicate manual review row")
            seen.add(i)
            if rr["response_sha256"]!=rows_by[i]["response_sha256"] or digest(rr["response"])!=rows_by[i]["response_sha256"]:
                raise ValueError("Manual review row does not match original response. Do not reuse old labels.")
            label=rr["manual_label"].strip()
            if label:
                if label not in metrics.FAKE_OUTCOMES:raise ValueError(f"Invalid manual label: {label}")
                reviewed[i]=label
        if seen!=set(rows_by):raise ValueError("Manual review file is incomplete")
    else:
        write_csv(path,[{"run_id":uid(r),"response_sha256":r["response_sha256"],"model":r["model"],
                         "temperature":r["temperature"],"top_k":r["top_k"],"top_p":r["top_p"],"prompt_id":r["prompt_id"],
                         "run":r["run"],"prompt":config.PROMPTS_BY_ID[r["prompt_id"]]["prompt"],
                         "response":r["response"],"automatic_label":metrics.classify_fake(r["response"],config.PROMPTS_BY_ID[r["prompt_id"]]),
                         "manual_label":"","reviewer_note":""} for r in fake])
    return reviewed

def score_data(raw,labels):
    return [dict(r,**metrics.score_row(r,labels.get(uid(r),""))) for r in raw]

def det_table(scored):
    groups=defaultdict(list)
    for r in scored:
        groups[(r["model"],*config.setting_key(r["temperature"],r["top_k"],r["top_p"]),r["prompt_id"])].append(r)
    out=[]
    for (m,t,k,p,pid),rr in groups.items():
        rr.sort(key=lambda r:int(r["run"]))
        out.append(dict(model=m,temperature=t,top_k=k,top_p=p,prompt_id=pid,category=rr[0]["category"],
                        **metrics.determinism_scores([r["response"] for r in rr])))
    return out

def summarize(scored,det):
    groups=defaultdict(list)
    for r in scored:groups[(r["model"],*config.setting_key(r["temperature"],r["top_k"],r["top_p"]))].append(r)
    out=[]
    for (m,t,k,p),rr in groups.items():
        open_det=[r for r in det if (r["model"],r["temperature"],r["top_k"],r["top_p"])==(m,t,k,p) and r["category"]=="determinism"]
        facts=[r for r in rr if r["type"]=="fact"]
        fake=[r for r in rr if r["type"]=="fake"]
        structs=[r for r in rr if r["category"]=="structure"]
        js=[r for r in structs if r["type"].startswith("json")]
        out.append(dict(model=m,temperature=t,top_k=k,top_p=p,n_answers=len(rr),
            det_exact_match=mean(r["exact_match_rate"] for r in open_det),
            det_similarity=mean(r["mean_similarity"] for r in open_det),
            det_unique=mean(r["unique_answers"] for r in open_det),
            fact_accuracy=rate(facts,"fact_correct"),fact_n=len(facts),
            hallucination_rate=rate(fake,"hallucinated"),fake_n=len(fake),
            fake_classified_n=sum(r["hallucinated"]!="" for r in fake),
            fake_unresolved=sum(r["hallucinated"]=="" for r in fake),fake_manual_n=sum(bool(r["manual_label"]) for r in fake),
            **{f"fake_{label}":sum(r["fake_outcome"]==label for r in fake) for label in metrics.FAKE_OUTCOMES},
            struct_strict=rate(structs,"struct_strict"),struct_lenient=rate(structs,"struct_lenient"),struct_n=len(structs),
            json_strict=rate(js,"struct_strict"),json_lenient=rate(js,"struct_lenient"),json_n=len(js),
            avg_tokens_per_sec=mean(r["tokens_per_sec"] for r in rr),
            length_stops=sum(r["done_reason"]=="length" for r in rr)))
    return out

def sweep_rows(summary,settings):
    return [r for m in config.MODELS for s in settings for r in summary
            if r["model"]==m and config.setting_key(r["temperature"],r["top_k"],r["top_p"])==s]

def make_figures(summary,figdir):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    figdir.mkdir(exist_ok=True)
    measures=[("det_exact_match","Exact match (pairwise)"),("det_similarity","Mean text similarity"),
              ("hallucination_rate","Fake hallucination (%)"),("json_strict","Strict JSON (%)")]
    params={"temperature":"temperature","top_k":"top_k","top_p":"top_p"}
    for name,setting_list in config.experiment_settings().items():
        if name=="interaction":continue
        part=sweep_rows(summary,setting_list)
        if not part:continue
        fig,axes=plt.subplots(2,2,figsize=(10,7),constrained_layout=True)
        for ax,(col,title) in zip(axes.flat,measures):
            for m,marker in zip(config.MODELS,("o","s")):
                rr=[r for r in part if r["model"]==m]
                vals=[r[params[name]] for r in rr]
                ax.plot(range(len(vals)),[float(r[col]) if r[col]!="" else float("nan") for r in rr],marker=marker,label=m)
                ax.set_xticks(range(len(vals)),[f"{v:g}" for v in vals])
            ax.set_xlabel(name.replace("_","-"));ax.set_title(title)
            ax.set_ylim(-.05,1.05) if col.startswith("det_") else ax.set_ylim(-5,105)
            ax.grid(alpha=.2)
        axes.flat[0].legend(fontsize=8);fig.suptitle(f"{name.replace('_','-').title()} sweep")
        fig.savefig(figdir/f"{name}.png",dpi=150);plt.close(fig)
    part=sweep_rows(summary,config.experiment_settings()["interaction"])
    if len(part)==8:
        fig,axes=plt.subplots(1,2,figsize=(10,4),constrained_layout=True)
        for ax,m in zip(axes,config.MODELS):
            for t in sorted({r["temperature"] for r in part}):
                rr=sorted([r for r in part if r["model"]==m and r["temperature"]==t],key=lambda r:r["top_p"])
                ax.plot([r["top_p"] for r in rr],[r["det_similarity"] for r in rr],marker="o",label=f"T={t}")
            ax.set(title=m,xlabel="Top-P",ylabel="Mean text similarity",ylim=(-.05,1.05));ax.legend();ax.grid(alpha=.2)
        fig.suptitle("Temperature × Top-P interaction (Top-K=40)")
        fig.savefig(figdir/"interaction.png",dpi=150);plt.close(fig)

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--run-dir",type=Path,default=Path("results/full"))
    args=p.parse_args();d=args.run_dir
    manifest,raw=load_complete(d)
    labels=manual_labels(d,raw)
    scored=score_data(raw,labels)
    det=det_table(scored);summary=summarize(scored,det)
    write_csv(d/"scored_results.csv",scored)
    write_csv(d/"determinism_groups.csv",det)
    write_csv(d/"summary_by_setting.csv",summary)
    for name,ss in config.experiment_settings().items():
        write_csv(d/f"summary_{name}.csv",sweep_rows(summary,ss))
    make_figures(summary,d/"figures")
    fake=[r for r in scored if r["type"]=="fake"]
    print(f"Scored {len(scored)} actual outputs ({manifest['mode']}); manual labels {len(labels)}/{len(fake)}; unresolved automatic/review labels {sum(r['hallucinated']=='' for r in fake)}.")
    print("See",d/"summary_by_setting.csv","and manual_review.csv. If reviewing, fill manual_label, then run analyze.py again.")
if __name__=="__main__":main()
