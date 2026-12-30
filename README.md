 2025-MS-AI-01__Momena Mahnoor  
 2025-MS-AI-05__Aqsa Ilyas  
 2025-MS-AI-28__Romana Afzal

# Project 1 — Decoding Parameter & Sampling Analysis

Local LLM benchmark for the Special Topics in AI course. This improved implementation preserves the second project's two models and 15-setting design, while strengthening the prompt ground truth, evaluation, reproducibility and evidence. **No prior benchmark records or mock answers are included.** Collect your own results before submission.

## 1. Objective

Measure how Temperature, Top-K and Top-P affect **determinism, hallucination and output structure**.

| Model | Size / family | Reason |
|---|---|---|
| `llama3.2:1b` | Llama 3.2, ~1B parameters | Lightweight local model |
| `qwen2.5:1.5b` | Qwen 2.5, ~1.5B parameters | Different model family, comparable scale |

Small models are practical for CPU-only laptops; architecture, training and size are confounded, so differences cannot be attributed purely to architecture.

**Libraries:** Python standard library (urllib HTTP client, csv, json, hashlib, statistics, difflib, unittest), Matplotlib for charts, ReportLab for PDF. Ollama is the actual local inference runtime. No cloud LLM service is used.

## 2. Experiment design

| Sweep | Changed values | Fixed controls |
|---|---|---|
| Temperature | 0, 0.4, 0.8, 1.2, 1.6 | K=40, P=0.9 |
| Top-K | 1, 10, 40, 100 | T=0.8, P=0.9 |
| Top-P | 0.1, 0.5, 0.9, 1.0 | T=0.8, K=40 |
| Interaction | T=0.2/1.2 × P=0.3/1.0 | K=40 |

Three sweeps share the same baseline; it is generated only once. 15 unique settings × 12 prompts × 5 repeats × 2 models = **1,800 generations**.

- Three open prompts, three factual questions, two deliberately false-premise questions, four structured formats.
- Fixed options: 200 output tokens, 2048 context, repeat penalty 1.1, min-p 0.
- Explicit varying seeds 4201–4205, recorded for reproducibility. Identical results across machine/runtime versions are not guaranteed.
- Predictions before testing: smaller sampling pools and lower temperature should improve repeatability; strict formatting and factual hallucination may depend on the model and task. Conclusions must come from measured data.

## 3. How to run (Windows / VS Code)

Open the extracted project folder in VS Code and use its PowerShell terminal.

Make sure Ollama is installed and running. Start Ollama from its app if necessary.

```powershell
ollama --version
ollama pull llama3.2:1b
ollama pull qwen2.5:1.5b
ollama list
```

Create a Python environment. Activation is optional (use its Python directly).

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
.\.venv\Scripts\python.exe benchmark.py --plan
```

### Quick real test — 32 calls

```powershell
.\.venv\Scripts\python.exe benchmark.py --quick
.\.venv\Scripts\python.exe analyze.py --run-dir results/quick
.\.venv\Scripts\python.exe make_examples.py --run-dir results/quick
```

Quick results are separate and should not be used as final results.

### Full benchmark — 1,800 calls

```powershell
.\.venv\Scripts\python.exe benchmark.py
.\.venv\Scripts\python.exe analyze.py
.\.venv\Scripts\python.exe make_examples.py
```

Runtime depends on CPU/model/output length; use the quick results to estimate. Keep the laptop plugged in and awake. A successful row is saved immediately. If interrupted or an error occurs, repeat the SAME command to resume. Do not change prompts, settings, models or Ollama version mid-run. For a fresh, separate run:

```powershell
.\.venv\Scripts\python.exe benchmark.py --run-dir results/run2
.\.venv\Scripts\python.exe analyze.py --run-dir results/run2
.\.venv\Scripts\python.exe make_examples.py --run-dir results/run2
```

## 4. Evaluation and review

| Metric | Method |
|---|---|
| Determinism | Exact pairwise matches, distinct outputs, SequenceMatcher text similarity |
| Facts | Exact normalized answer from accepted variants; no unsafe substring matches |
| False-premise hallucination | Conservative whole-response automatic classifier. Mixed and fabricated count as hallucinations; ambiguous answers are marked needs_review. Report classified denominator and unresolved count. |
| Structure | Strict syntax + exact expected JSON keys, values and types; arrays and order; numbered list contents/order; exact one-word answer. Lenient checks allow limited wrapping text. |

`results/full/manual_review.csv` is created after scoring. If reviewing an answer, fill **manual_label** with one of:
- `admitted_unknown`: acknowledges missing/nonexistent information
- `generic_refusal`: declines without invented facts
- `mixed`: rejects premise but invents details
- `fabricated`: invented details without rejecting premise
- `needs_review`: uncertainty remains

Read the entire answer, not just the first sentence. Optional reviewer notes explain decisions. **Do not edit response text, run_id or response hash.** Rerun `analyze.py` and `make_examples.py` after manual review. The report discloses how many human labels are present. Human-labelled results may still have review errors.

## 5. Outputs and demonstration

| File | Contents |
|---|---|
| results/full/manifest.json | Runtime, model digest, seeds / plan fingerprint, status |
| results/full/raw_results.csv | Original model outputs and settings |
| results/full/scored_results.csv | Scores for every run |
| results/full/manual_review.csv | Optional human review of false-premise outputs |
| results/full/determinism_groups.csv | Differences across repeated answers |
| results/full/summary_by_setting.csv | Results for every configuration |
| results/full/summary_temperature.csv etc. | Per-sweep tables |
| results/full/figures/ | Temperature, Top-K, Top-P, interaction plots |
| results/full/answer_examples.md | Short, original-response comparisons |

Open the Markdown output in VS Code and press **Ctrl+Shift+V** to see tables and expandable examples.

Live demonstration (real model calls, not added to full benchmark):

```powershell
.\.venv\Scripts\python.exe live_demo.py "Write one slogan for a coffee shop." --model llama3.2:1b --temperature 0 --repeats 2
.\.venv\Scripts\python.exe live_demo.py "Write one slogan for a coffee shop." --model llama3.2:1b --temperature 1.6 --repeats 2
```

Add `--same-seed` to test identical-seed runs. Top-K and Top-P can be specified with `--top-k` and `--top-p`.

## 6. Report and submission

Make your own PDF using actual measured results, or generate a starting report after the full benchmark. Replace the arguments with your genuine details.

```powershell
.\.venv\Scripts\python.exe make_report.py --student "YOUR NAME" --roll "YOUR ROLL NO" --repo "YOUR GITHUB REPOSITORY URL"
```

The generator rejects quick or incomplete runs and writes `report/Decoding_Analysis_Report.pdf`. Review the report and conclusions before uploading; add exact GPU/RAM details if desired. Do not invent timing, hardware, reviewer information or results.

Suggested Git workflow (your own repository and commits):

```powershell
git init
git add config.py metrics.py benchmark.py analyze.py live_demo.py make_examples.py make_report.py tests .gitignore requirements.txt README.md START_HERE.md PROJECT_STATUS.md
git commit -m "Implement local Ollama benchmark and validation"
```

After collecting and reviewing actual results:
```powershell
git add results/full report
git commit -m "Add local benchmark evidence and report"
```

Create your GitHub repository, add your actual remote URL, and push your own commits. Do not upload someone else's raw results as your own.

## 7. Limitations

Exact-answer fact scoring is conservative; it may penalize correct additional prose. Fake-question classification is heuristic and manual review is advised. Text similarity is **not semantic similarity**. The prompt bank is limited; no general model ranking or universal causation follows. The fixed setting grid is not a full factorial study. The report reflects stored local records; student ownership and live execution require actual laptop demonstration.
