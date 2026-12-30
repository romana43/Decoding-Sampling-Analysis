"""Generate extra publication-ready model comparisons from a completed local run.

Place this file beside analyze.py and run it with the project's Python.
No new inference calls are made; original responses are not modified.
"""
import argparse
from pathlib import Path
from statistics import mean
import math
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

import config
from analyze import load_complete, manual_labels, score_data, det_table, write_csv

MODELS = config.MODELS
COLORS = ["#2563a6", "#df8731"]
LABELS = ["Llama 3.2 (1B)", "Qwen 2.5 (1.5B)"]
OUTCOMES = [
    ("admitted_unknown", "Acknowledges unknown", "#168778"),
    ("generic_refusal", "Generic refusal", "#8db7c5"),
    ("mixed", "Mixed / invented", "#e4a13e"),
    ("fabricated", "Fabricated", "#c75956"),
    ("needs_review", "Unresolved", "#9099a5"),
]
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10,
                     "axes.spines.top": False, "axes.spines.right": False,
                     "axes.titleweight": "bold", "axes.labelcolor": "#27364a",
                     "figure.facecolor": "white", "axes.facecolor": "white"})


def percent(rows, field):
    values = [int(r[field]) for r in rows if r[field] not in ("", None)]
    return 100 * sum(values) / len(values) if values else float("nan")


def avg_percent(rows, field):
    values = [float(r[field]) for r in rows if r[field] not in ("", None)]
    return 100 * mean(values) if values else float("nan")


def model_data(scored, det):
    data = []
    for model in MODELS:
        rr = [r for r in scored if r["model"] == model]
        fake = [r for r in rr if r["type"] == "fake"]
        fact = [r for r in rr if r["type"] == "fact"]
        struct = [r for r in rr if r["category"] == "structure"]
        js = [r for r in struct if r["type"].startswith("json")]
        dr = [r for r in det if r["model"] == model and r["category"] == "determinism"]
        counts = {key: sum(r["fake_outcome"] == key for r in fake)
                  for key, _, _ in OUTCOMES}
        data.append(dict(model=model, total_answers=len(rr),
            exact_match_pct=avg_percent(dr, "exact_match_rate"),
            text_similarity_pct=avg_percent(dr, "mean_similarity"),
            fact_accuracy_pct=percent(fact, "fact_correct"), fact_n=len(fact),
            hallucination_classified_pct=percent(fake, "hallucinated"),
            hallucination_n=counts["mixed"] + counts["fabricated"],
            hallucination_classified_n=len(fake)-counts["needs_review"],
            false_premise_n=len(fake), unresolved_n=counts["needs_review"],
            manual_review_n=sum(bool(r["manual_label"]) for r in fake),
            **counts, json_strict_pct=percent(js, "struct_strict"),
            json_lenient_pct=percent(js, "struct_lenient"), json_n=len(js),
            structure_strict_pct=percent(struct, "struct_strict"),
            structure_lenient_pct=percent(struct, "struct_lenient"), structure_n=len(struct)))
    return data


def setup_ax(ax, title, ylabel="Percent (%)"):
    ax.set_title(title, loc="left", pad=10)
    ax.set_ylabel(ylabel)
    ax.set_ylim(0, 116)
    ax.set_yticks([0, 25, 50, 75, 100])
    ax.grid(axis="y", alpha=.18)
    ax.set_axisbelow(True)


def bars(ax, x, values, width, color, label=None):
    # Missing values are not displayed as zero.
    vals = [float(v) for v in values]
    b = ax.bar(x, [v if math.isfinite(v) else 0 for v in vals], width,
               color=color, label=label, zorder=3)
    for rect, v in zip(b, vals):
        center = rect.get_x() + rect.get_width()/2
        ax.text(center, (v if math.isfinite(v) else 0) + 2,
                f"{v:.1f}%" if math.isfinite(v) else "N/A",
                ha="center", va="bottom", fontsize=9, color="#233247")
    return b


def save(fig, path):
    fig.savefig(path, dpi=180, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    print("Saved", path)


def make_charts(scored, det, out):
    out.mkdir(parents=True, exist_ok=True)
    data = model_data(scored, det)
    fig, axs = plt.subplots(2, 3, figsize=(13, 7.7), layout="constrained")
    panels = [
        ("exact_match_pct", "Exact repeat matches ↑"),
        ("text_similarity_pct", "Text similarity ↑"),
        ("fact_accuracy_pct", "Factual answer accuracy ↑"),
        ("hallucination_classified_pct", "False-premise hallucination ↓"),
        ("json_strict_pct", "Strict JSON correctness ↑"),
        ("structure_strict_pct", "Strict structure correctness ↑"),
    ]
    for ax, (key, title) in zip(axs.flat, panels):
        setup_ax(ax, title)
        for i, row in enumerate(data):
            bars(ax, [i], [row[key]], .5, COLORS[i])
        ax.set_xticks([0, 1], LABELS, fontsize=9)
        if key == "hallucination_classified_pct":
            ax.set_xlabel("Classified n: " + " / ".join(str(r["hallucination_classified_n"]) for r in data)
                          + " (unresolved excluded)", fontsize=8)
    fig.suptitle("Overall model comparison | 15 unique settings, 900 answers per model",
                 fontsize=15, fontweight="bold", color="#1a2b42")
    save(fig, out/"model_comparison.png")

    # All false-premise answers, including unresolved, are represented in the stack.
    fig, (ax, ax2) = plt.subplots(1, 2, figsize=(12, 4.7), layout="constrained",
                                  gridspec_kw={"width_ratios": [1.35, 1]})
    left = np.zeros(len(MODELS))
    for (key, label, color) in OUTCOMES:
        v = np.array([100 * r[key] / r["false_premise_n"] for r in data])
        ax.barh(LABELS, v, left=left, color=color, label=label, height=.48)
        for i, (start, val, row) in enumerate(zip(left, v, data)):
            if val >= 9:
                ax.text(start+val/2, i, f'{row[key]}', ha="center", va="center",
                        fontsize=10, color="#102032", fontweight="bold")
        left += v
    ax.set(xlim=(0, 100), xlabel="Share of all false-premise answers (%)")
    ax.set_title("Outcome distribution (numbers = counts)", loc="left")
    ax.invert_yaxis()
    ax.legend(loc="upper left", bbox_to_anchor=(0, -.19), fontsize=8, ncol=2, frameon=False)
    setup_ax(ax2, "Hallucination rate ↓")
    for i, r in enumerate(data):
        bars(ax2, [i], [r["hallucination_classified_pct"]], .48, COLORS[i])
    ax2.set_xticks([0, 1], [f'{label}\n{r["hallucination_n"]}/{r["hallucination_classified_n"]} classified'
                            for label, r in zip(LABELS, data)], fontsize=8)
    ax2.set_xlabel("Unresolved excluded from rate; remaining labels may be heuristic.", fontsize=8)
    fig.suptitle("Hallucination comparison | 150 false-premise answers per model",
                 fontweight="bold", fontsize=15)
    save(fig, out/"hallucination_comparison.png")

    def compare_formats(filename, title, kinds, labels):
        fig, axes = plt.subplots(1, 2, figsize=(11, 4.8), layout="constrained", sharey=True)
        indexes = np.arange(len(kinds))
        for ax, field, mode in zip(axes, ["struct_strict", "struct_lenient"], ["Strict", "Lenient"]):
            setup_ax(ax, mode + " correctness ↑")
            for i, model in enumerate(MODELS):
                vals = [percent([r for r in scored if r["model"] == model and r["type"] == kind], field)
                        for kind in kinds]
                bars(ax, indexes + (-.18 if i == 0 else .18), vals, .35, COLORS[i], LABELS[i])
            ax.set_xticks(indexes, labels, fontsize=9)
            ax.legend(frameon=False, fontsize=9, loc="upper center")
        fig.suptitle(title, fontsize=14, fontweight="bold")
        save(fig, out/filename)

    compare_formats("json_comparison.png", "JSON correctness | 75 responses per format, per model",
                    ["json_object", "json_list"], ["JSON object", "JSON array"])
    compare_formats("structure_comparison.png", "Output structure | 75 responses per format, per model",
                    ["json_object", "json_list", "numbered_list", "one_word"],
                    ["JSON object", "JSON array", "Numbered list", "One word"])

    fig, axes = plt.subplots(1, 2, figsize=(12, 4.8), layout="constrained", sharey=True)
    pids = ["det_neural_net", "det_slogan", "det_language_tips"]
    indexes = np.arange(len(pids))
    for ax, field, title in zip(axes, ["exact_match_rate", "mean_similarity"],
                                ["Exact pairwise match ↑", "Mean text similarity ↑"]):
        setup_ax(ax, title)
        for i, model in enumerate(MODELS):
            vals = [avg_percent([r for r in det if r["model"] == model and r["prompt_id"] == pid], field)
                    for pid in pids]
            bars(ax, indexes + (-.18 if i == 0 else .18), vals, .35, COLORS[i], LABELS[i])
        ax.set_xticks(indexes, ["Neural network", "Coffee slogan", "Language tips"], fontsize=9)
        ax.legend(frameon=False, fontsize=9, loc="upper center")
    fig.suptitle("Determinism by prompt | 5 repeated runs at each of 15 settings",
                 fontsize=15, fontweight="bold")
    save(fig, out/"determinism_comparison.png")
    return data


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--run-dir", type=Path, default=Path(__file__).resolve().parent/"results"/"full")
    args = parser.parse_args()
    run_dir = args.run_dir
    manifest, raw = load_complete(run_dir)
    if manifest["mode"] != "full" or len(raw) != 1800:
        raise ValueError("Use a complete 1,800-generation full run, not quick-test data.")
    labels = manual_labels(run_dir, raw)
    scored = score_data(raw, labels)
    det = det_table(scored)
    data = make_charts(scored, det, run_dir/"figures")
    # Preserve missing rates as blank rather than NaN in CSV.
    write_csv(run_dir/"model_comparison.csv", [
        {k: ("" if isinstance(v, float) and not math.isfinite(v) else v) for k, v in row.items()}
        for row in data])
    print("Saved", run_dir/"model_comparison.csv")
    print("5 extra graphs generated from your validated benchmark; no model calls made.")
    print("Unresolved false-premise answers:", sum(r["unresolved_n"] for r in data))


if __name__ == "__main__":
    main()
