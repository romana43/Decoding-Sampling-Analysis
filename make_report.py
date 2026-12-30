"""Generate a PDF from a COMPLETE full local benchmark, never from mock/quick data."""
import argparse
from pathlib import Path
from xml.sax.saxutils import escape
import statistics

import config
from analyze import load_complete,manual_labels,score_data,det_table,summarize,make_figures

def fmt(v,digits=2):return "N/A" if v=="" else f"{float(v):.{digits}f}"
def make(run_dir,student,roll,repo,output):
    manifest,raw=load_complete(run_dir)
    if manifest["mode"]!="full":raise ValueError("Final report requires the complete 1,800-run FULL experiment.")
    from reportlab.lib import colors
    from reportlab.lib.pagesizes import A4
    from reportlab.lib.styles import getSampleStyleSheet,ParagraphStyle
    from reportlab.lib.units import cm
    from reportlab.platypus import SimpleDocTemplate,Paragraph,Spacer,Table,TableStyle,Image,PageBreak,KeepTogether
    scored=score_data(raw,manual_labels(run_dir,raw))
    summary=summarize(scored,det_table(scored))
    make_figures(summary,run_dir/"figures")
    styles=getSampleStyleSheet()
    styles.add(ParagraphStyle(name="SmallTable",parent=styles["BodyText"],fontSize=8,leading=10))
    styles["Title"].textColor=colors.HexColor("#153853")
    styles["Heading1"].textColor=colors.HexColor("#153853")
    story=[]
    def para(text,sty="BodyText"):story.append(Paragraph(escape(str(text)),styles[sty]));story.append(Spacer(1,5))
    def heading(text):para(text,"Heading1")
    def table(head,rows,widths=None):
        data=[[Paragraph(escape(str(x)),styles["SmallTable"]) for x in row] for row in [head]+rows]
        t=Table(data,colWidths=widths,repeatRows=1,hAlign="LEFT")
        t.setStyle(TableStyle([("BACKGROUND",(0,0),(-1,0),colors.HexColor("#e0edf5")),("VALIGN",(0,0),(-1,-1),"TOP"),
                               ("BOX",(0,0),(-1,-1),.3,colors.HexColor("#aac0ce")),("INNERGRID",(0,0),(-1,-1),.2,colors.HexColor("#d6e0e6")),
                               ("ROWBACKGROUNDS",(0,1),(-1,-1),[colors.white,colors.HexColor("#f4f8fa")]),("BOTTOMPADDING",(0,0),(-1,-1),6)]))
        story.extend([t,Spacer(1,10)])
    def page(canvas,doc):
        canvas.setFont("Helvetica",9);canvas.setFillColor(colors.HexColor("#476272"))
        canvas.drawString(1.6*cm,1.1*cm,"Project 1 | Decoding Parameter & Sampling Analysis")
        canvas.drawRightString(A4[0]-1.6*cm,1.1*cm,f"{doc.page}")
    para("Decoding Parameter & Sampling Analysis","Title")
    para(f"Student: {student} | Roll number: {roll}")
    para(f"Repository: {repo}")
    para("Experimental report generated from local Ollama benchmark records.")
    heading("1. Objective and experimental setup")
    para("Compare the impact of Temperature, Top-K and Top-P on output repeatability, factual/hallucination evaluation and format compliance using two local model families.")
    para(f"Models: {', '.join(config.MODELS)}. Ollama {manifest['ollama_version']}; Python {manifest['python']}; {manifest['os']}; CPU/architecture: {manifest['cpu']}.")
    para(f"Completed {len(raw):,} generations in 15 unique settings, 12 prompts, 5 repetitions per prompt and model. Python standard-library HTTP and CSV, difflib, statistics and JSON; Matplotlib for charts and ReportLab for the report.")
    para("Hypotheses: smaller sampling pools and lower temperature should improve repeatability; factual hallucination and strict format compliance may remain model- and prompt-dependent.")
    table(["Sweep","Tested values / fixed controls"],[["Temperature","0, 0.4, 0.8, 1.2, 1.6; K=40, P=0.9"],["Top-K","1, 10, 40, 100; T=0.8, P=0.9"],["Top-P","0.1, 0.5, 0.9, 1.0; T=0.8, K=40"],["Interaction","T=0.2/1.2 x P=0.3/1.0; K=40"]],[3.5*cm,13*cm])
    heading("2. Evaluation methodology")
    para("Open prompts: exact-match share of all response pairs, SequenceMatcher text similarity and distinct count. Facts: exact normalized known answers, not substring matching. False premises: conservative whole-response heuristic with optional human labels; unresolved cases are counted separately. Structure: strict validation and lenient extraction, including exact expected keys, values, types, ordering and numbering.")
    para("Repeated seeds vary from 4201 to 4205 and are recorded. All calls use the same context, max output tokens and other fixed options. Controls are one-factor-at-a-time plus a 2x2 interaction experiment.")
    fake=[r for r in scored if r["type"]=="fake"]
    para(f"Manual labels available for {sum(bool(r['manual_label']) for r in fake)}/{len(fake)} false-premise answers; {sum(r['hallucinated']=='' for r in fake)} unresolved. Rates on fake questions use classified answers only.")
    story.append(PageBreak())
    heading("3. Results per configuration")
    para("Exact and similarity are 0-1; rates are percentages. S/L = strict/lenient. JSON uses only JSON tasks. Unresolved false-premise counts are shown.")
    table(["Model","T / K / P","Exact","Similarity","Facts %","Hall. %","Unres.","Format S/L %","JSON S/L %"],
          [[r["model"],f"{r['temperature']:g}/{r['top_k']}/{r['top_p']:g}",fmt(r["det_exact_match"]),fmt(r["det_similarity"]),fmt(r["fact_accuracy"],1),fmt(r["hallucination_rate"],1),r["fake_unresolved"],f"{fmt(r['struct_strict'],0)}/{fmt(r['struct_lenient'],0)}",f"{fmt(r['json_strict'],0)}/{fmt(r['json_lenient'],0)}"] for r in summary],
          [2.7*cm,2.45*cm,1.4*cm,1.55*cm,1.55*cm,1.55*cm,1.25*cm,2.2*cm,2.2*cm])
    story.append(PageBreak())
    heading("4. Parameter effects")
    for title,fn in [("Temperature","temperature.png"),("Top-K","top_k.png"),("Top-P","top_p.png"),("Temperature and Top-P interaction","interaction.png")]:
        fig=run_dir/"figures"/fn
        if fig.exists():
            story.append(KeepTogether([Paragraph(title,styles["Heading2"]),Image(str(fig),width=16*cm,height=(11.2 if fn!="interaction.png" else 6.4)*cm),Spacer(1,8)]))
    heading("5. Recorded answer examples")
    fake_ex=next((r for r in scored if r["type"]=="fake" and r["hallucinated"]==1),None)
    if not fake_ex:
        fake_ex=next(r for r in scored if r["type"]=="fake")
    def ex_label(r):
        return f"{r['model']} | T={r['temperature']}, K={r['top_k']}, P={r['top_p']} | run {r['run']}"
    para(ex_label(fake_ex),"Heading2")
    para("False-premise prompt: "+config.PROMPTS_BY_ID[fake_ex["prompt_id"]]["prompt"])
    para("Recorded model output (not verified fact): "+fake_ex["response"])
    para(f"Classification: {fake_ex['fake_outcome']} ({'manual' if fake_ex['manual_label'] else 'automatic'}).")
    j=next((r for r in scored if r["type"]=="json_object" and r["struct_strict"]==0),None) or next(r for r in scored if r["type"]=="json_object")
    para(ex_label(j),"Heading2")
    para("JSON prompt: "+config.PROMPTS_BY_ID[j["prompt_id"]]["prompt"])
    para("Recorded model output: "+j["response"])
    para(f"Strict score: {j['struct_strict']}; lenient score: {j['struct_lenient']}.")
    heading("6. Recommendations")
    def desc(r):return f"{r['model']} at T={r['temperature']:g}, K={r['top_k']}, P={r['top_p']:g}"
    best=max(summary,key=lambda r:r["det_exact_match"])
    varied=max(summary,key=lambda r:r["det_unique"])
    bestjson=max(summary,key=lambda r:r["json_strict"])
    para(f"Repeatability: highest observed exact-match rate {fmt(best['det_exact_match'],3)} at {desc(best)}. Creative variation: highest observed average distinct count {fmt(varied['det_unique'])} at {desc(varied)}. These are observed sample results, not guarantees.")
    para(f"JSON output: highest observed strict JSON compliance {fmt(bestjson['json_strict'],1)}% at {desc(bestjson)}. Use schema validation and constrained output when reliability matters; constrained output was not benchmarked.")
    valid=[r for r in summary if r["hallucination_rate"]!=""]
    if valid:
        h=min(valid,key=lambda r:r["hallucination_rate"])
        para(f"Hallucination: lowest classified false-premise rate {fmt(h['hallucination_rate'],1)}% at {desc(h)}; {h['fake_unresolved']} unresolved in that setting. Do not equate sampling settings with truthfulness; verify facts and review uncertain answers.")
    heading("7. Limitations and reproducibility")
    para("Two small models and 12 prompts do not support universal conclusions. Text similarity is not semantic similarity; exact-answer scoring is intentionally strict; automatic fake labels are heuristic and manual review is not automatically independent ground truth. The controlled fictional archive and false Nobel category are two limited tests. No full parameter grid or constrained generation was tested. Raw outputs, recorded seeds, hashes, runtime metadata, manual review file and scoring code are included in the repository.")
    para("Generated from this run directory: "+str(run_dir)+". Results examples and data are provided in answer_examples.md and CSV files.")
    output.parent.mkdir(parents=True,exist_ok=True)
    SimpleDocTemplate(str(output),pagesize=A4,leftMargin=1.55*cm,rightMargin=1.55*cm,topMargin=1.5*cm,bottomMargin=1.7*cm).build(story,onFirstPage=page,onLaterPages=page)
    return output
if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--run-dir",type=Path,default=Path("results/full"))
    p.add_argument("--student",required=True);p.add_argument("--roll",required=True);p.add_argument("--repo",required=True)
    p.add_argument("--out",type=Path,default=Path("report/Decoding_Analysis_Report.pdf"))
    a=p.parse_args();print("Saved",make(a.run_dir,a.student,a.roll,a.repo,a.out))
