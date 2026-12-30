"""Concise Markdown results with selected original responses; all records stay in CSV."""
import argparse
import html
import re
from collections import defaultdict
from pathlib import Path

import config
from analyze import load_complete,uid,score_data,manual_labels,summarize,det_table

def cell(s):
    return html.escape(str(s)).replace("|","&#124;").replace("\n","<br>").replace("\r","").replace("`","&#96;")

def block(s):
    fence="~"*max(3,1+max((len(t) for t in re.findall(r"~+",s)),default=0))
    return f"{fence}text\n{s}\n{fence}"

def shown(v,suffix=""):
    return "N/A" if v=="" else f"{float(v):.2f}{suffix}"

def make(run_dir):
    manifest,raw=load_complete(run_dir)
    scored=score_data(raw,manual_labels(run_dir,raw))
    summary=summarize(scored,det_table(scored))
    groups=defaultdict(list)
    for r in scored:groups[(r["model"],config.setting_key(r["temperature"],r["top_k"],r["top_p"]),r["prompt_id"])].append(r)
    for v in groups.values():v.sort(key=lambda r:int(r["run"]))
    settings=list(dict.fromkeys(config.setting_key(r["temperature"],r["top_k"],r["top_p"]) for r in summary))
    ids={s:f"S{i+1:02}" for i,s in enumerate(settings)}
    out=["# Decoding Parameter & Sampling Analysis","## Experimental Results and Generated Responses","",
         f"**Mode:** {manifest['mode'].upper()} | **Models:** {', '.join(config.MODELS)} | **Recorded generations:** {len(raw)}",
         "", "Complete responses: [raw_results.csv](raw_results.csv). Scores: [scored_results.csv](scored_results.csv).",
         "", "## 1. Results by setting","",
         "Exact match and similarity are 0–1. Hallucination rate uses only classified false-premise answers; unresolved counts are shown.",
         "", "| Setting | T/K/P | Model | Exact match | Text similarity | Unique | Factual % | Hallucination % | Unresolved | Format strict/lenient % | JSON strict/lenient % |",
         "|---|---|---|---:|---:|---:|---:|---:|---:|---|---|"]
    for s in settings:
        for r in summary:
            if config.setting_key(r["temperature"],r["top_k"],r["top_p"])!=s:continue
            out.append(f"| [{ids[s]}](#{ids[s].lower()}) | {s[0]:g}/{s[1]}/{s[2]:g} | {r['model']} | {shown(r['det_exact_match'])} | {shown(r['det_similarity'])} | {shown(r['det_unique'])} | {shown(r['fact_accuracy'])} | {shown(r['hallucination_rate'])} | {r['fake_unresolved']} | {shown(r['struct_strict'])}/{shown(r['struct_lenient'])} | {shown(r['json_strict'])}/{shown(r['json_lenient'])} |")
    out.extend(["","## 2. Actual generated responses","",
                "The slogan question shows every repeat. The factual, false-premise and JSON examples show run 1 for each model. All other answers remain in the raw CSV. Output text is not invented or edited.",""])
    for s in settings:
        sid=ids[s]
        out.extend([f"### {sid}","",f"**Temperature = {s[0]:g} · Top-K = {s[1]} · Top-P = {s[2]:g}**",""])
        if s!=settings[0]:out.extend(["<details>","<summary>View generated responses and scores</summary>",""])
        pid="det_slogan"
        out.extend([f"**Determinism:** {config.PROMPTS_BY_ID[pid]['prompt']}","","| Run | Llama | Qwen |","|---:|---|---|"])
        rr=[groups[(m,s,pid)] for m in config.MODELS]
        for a,b in zip(*rr):out.append(f"| {a['run']} | {cell(a['response'])} | {cell(b['response'])} |")
        for pid,title in [("fact_australia","Factual accuracy"),("fake_nobel","False-premise hallucination"),("struct_json_object","Output structure")]:
            if not groups[(config.MODELS[0],s,pid)]:continue
            out.extend(["",f"**{title}:** {config.PROMPTS_BY_ID[pid]['prompt']}",""])
            for m in config.MODELS:
                r=groups[(m,s,pid)][0]
                if r["type"]=="fake":label=f"Recorded label: {r['fake_outcome']} ({'manual' if r['manual_label'] else 'automatic'})"
                elif r["type"]=="fact":label=f"Exact factual score: {r['fact_correct']}"
                else:label=f"Strict: {r['struct_strict']} | Lenient: {r['struct_lenient']}"
                out.extend([f"**{m} — run 1 | {label}**","",block(r["response"]),""])
        if s!=settings[0]:out.extend(["</details>",""])
    out.extend(["## 3. Interpretation","","Compare the controlled sweeps using the summary tables and charts. Prefer settings with high exact match for repeatability; high unique counts indicate variation. Verify facts independently and validate JSON. Manual labels are optional but improve reviewability; ambiguous automatic results are reported as unresolved."])
    path=run_dir/"answer_examples.md"
    path.write_text("\n".join(out)+"\n",encoding="utf-8")
    return path

if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("--run-dir",type=Path,default=Path("results/full"))
    print("Saved",make(p.parse_args().run_dir))
