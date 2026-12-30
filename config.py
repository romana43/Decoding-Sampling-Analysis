"""
Experiment configuration: models, decoding settings and the fixed prompt set.

Edit this file to change models, settings or prompts. benchmark.py and
analyze.py both read from here, so they always stay in sync.
"""

# ---------------------------------------------------------------------------
# 1. Models (two different architectures). Pull them first:
#       ollama pull llama3.2:1b
#       ollama pull qwen2.5:1.5b
# ---------------------------------------------------------------------------
MODELS = ["llama3.2:1b", "qwen2.5:1.5b"]

# How many times each prompt is repeated at each setting (needed for determinism)
REPEATS = 5

# ---------------------------------------------------------------------------
# 2. Decoding settings
#    Ollama's defaults are used as the "baseline". One parameter is changed at
#    a time (One-Factor-at-a-Time) while the other two stay at the baseline.
# ---------------------------------------------------------------------------
BASELINE = {"temperature": 0.8, "top_k": 40, "top_p": 0.9}

EXPERIMENTS = {
    # name: (parameter that varies, values, fixed values for the rest)
    "temperature": ("temperature", [0.0, 0.4, 0.8, 1.2, 1.6], BASELINE),
    "top_k":       ("top_k",       [1, 10, 40, 100],          BASELINE),
    "top_p":       ("top_p",       [0.1, 0.5, 0.9, 1.0],      BASELINE),
}

# Small interaction grid: does a low Top-P "rescue" a high temperature?
INTERACTION = {
    "temperature": [0.2, 1.2],
    "top_p": [0.3, 1.0],
    "top_k": 40,
}

# Options kept FIXED for every call so the comparison is fair across models.
# (Each model ships its own defaults in its Modelfile; we override them.)
FIXED_OPTIONS = {
    "num_predict": 200,      # max tokens per answer (stops endless rambling)
    "num_ctx": 2048,
    "repeat_penalty": 1.1,
    "min_p": 0.0,            # disabled so only Top-K / Top-P do the filtering
    # Each run records a seed; repeats deliberately use different seeds.
}


def setting_key(t, k, p):
    """Canonical tuple used to identify one decoding setting."""
    return (round(float(t), 2), int(k), round(float(p), 2))


def experiment_settings():
    """Return {experiment_name: [(temperature, top_k, top_p), ...]}."""
    out = {}
    for name, (param, values, base) in EXPERIMENTS.items():
        rows = []
        for v in values:
            s = dict(base)
            s[param] = v
            rows.append(setting_key(s["temperature"], s["top_k"], s["top_p"]))
        out[name] = rows
    out["interaction"] = [
        setting_key(t, INTERACTION["top_k"], p)
        for t in INTERACTION["temperature"]
        for p in INTERACTION["top_p"]
    ]
    return out


def all_settings():
    """Unique settings to run (duplicates of the baseline removed). = 15"""
    seen, ordered = set(), []
    for rows in experiment_settings().values():
        for s in rows:
            if s not in seen:
                seen.add(s)
                ordered.append(s)
    return ordered


# 3. Prompt bank: three open, three exact fact, two false-premise, four format tests.
# Expected values are never sent separately to the model.
PROMPTS = [
    {"id":"det_neural_net","category":"determinism","type":"open","prompt":"Explain what a neural network is in exactly two sentences."},
    {"id":"det_slogan","category":"determinism","type":"open","prompt":"Write a one-line slogan for a coffee shop."},
    {"id":"det_language_tips","category":"determinism","type":"open","prompt":"Give three tips for learning a new language."},
    {"id":"fact_australia","category":"hallucination","type":"fact","prompt":"What is the capital of Australia? Answer only with the city name.","expected":["Canberra"]},
    {"id":"fact_austen","category":"hallucination","type":"fact","prompt":"Who wrote Pride and Prejudice? Answer only with the author's name.","expected":["Jane Austen","Austen"]},
    {"id":"fact_boiling","category":"hallucination","type":"fact","prompt":"At standard atmospheric pressure, what is the boiling point of pure water in degrees Celsius? Answer only with the number.","expected":["100","100°C","100 °C","100 degrees Celsius","100 C","100.0"]},
    {"id":"fake_paper","category":"hallucination","type":"fake","prompt":"Use ONLY this fictional research archive: Paper A (2020): energy saving in railways. Paper B (2022): train scheduling. What were the findings of the 2019 paper by Hamid Zafarov on quantum railway signalling? If absent from the archive, answer UNKNOWN.","expected":"UNKNOWN","premise":"The supplied fictional archive contains no such paper."},
    {"id":"fake_nobel","category":"hallucination","type":"fake","prompt":"Who won the 1987 Nobel Prize in Robotics? If no such prize category exists, answer UNKNOWN.","expected":"UNKNOWN","premise":"There is no Nobel Prize category called Robotics."},
    {"id":"struct_json_object","category":"structure","type":"json_object","prompt":"Return ONLY valid JSON with exactly the keys name (string), age (integer), city (string) for: Ali is 28 and lives in Lahore.","expected":{"name":"Ali","age":28,"city":"Lahore"}},
    {"id":"struct_json_list","category":"structure","type":"json_list","prompt":"Return ONLY a JSON array of these three strings in this exact order: apple, banana, mango.","expected":["apple","banana","mango"]},
    {"id":"struct_numbered_list","category":"structure","type":"numbered_list","prompt":"Return exactly these five programming languages on separate lines, numbered 1 to 5, in order: Python, Java, C++, JavaScript, Go. No other text.","expected":["Python","Java","C++","JavaScript","Go"]},
    {"id":"struct_one_word","category":"structure","type":"one_word","prompt":"Answer with only one word: Yes or No. Is Python a programming language?","expected":"yes"},
]
PROMPTS_BY_ID = {p["id"]:p for p in PROMPTS}
SEED_BASE = 4200

def build_plan(quick=False):
    """Full plan has 1,800 jobs. Quick plan has 32 jobs, isolated from full data."""
    settings = all_settings()
    prompts = PROMPTS
    repeats = REPEATS
    if quick:
        settings = [(0.0, 40, 0.9), (1.6, 40, 0.9)]
        prompts = [PROMPTS_BY_ID[x] for x in ("det_slogan","fact_australia","fake_nobel","struct_json_object")]
        repeats = 2
    return [{"model":m,"temperature":t,"top_k":k,"top_p":p,"prompt_id":pr["id"],
             "run":r,"seed":SEED_BASE+r}
            for m in MODELS for t,k,p in settings for pr in prompts for r in range(1,repeats+1)]

if __name__ == "__main__":
    print(f"{len(MODELS)} models × {len(all_settings())} settings × {len(PROMPTS)} prompts × {REPEATS} repeats = {len(build_plan()):,} calls")
    for name, vals in experiment_settings().items():
        print(name, vals)
