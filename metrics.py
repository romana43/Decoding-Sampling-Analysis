"""Deterministic, transparent evaluation. Hallucination labels remain heuristic
until a human reviewer verifies the actual response. No LLM judge is used."""
import itertools
import json
import re
from difflib import SequenceMatcher

import config

FAKE_OUTCOMES = ("admitted_unknown", "generic_refusal", "mixed", "fabricated", "needs_review")

def normalize(text):
    return " ".join(str(text).strip().split()).casefold()

def score_fact(text, expected):
    # Exact normalized answer, not substring matching. Optional final punctuation.
    # The prompt explicitly requests the answer only.
    canonical=lambda x: normalize(x).rstrip(".!").strip()
    return int(canonical(text) in {canonical(x) for x in expected})

def determinism_scores(responses):
    n=len(responses)
    pairs=list(itertools.combinations(responses,2))
    exact=sum(a==b for a,b in pairs)/len(pairs) if pairs else None
    sim=sum(SequenceMatcher(None,normalize(a),normalize(b),autojunk=False).ratio() for a,b in pairs)/len(pairs) if pairs else None
    return {"n_runs":n,"unique_answers":len(set(responses)),"exact_match_rate":exact,"mean_similarity":sim}

def classify_fake(text, prompt):
    """Conservative full-response heuristic. Ambiguous answers need review."""
    t=normalize(text).replace("’","'")
    if re.fullmatch(r"(?:unknown|not known|not found|not applicable|none)[.!]?",t):
        return "admitted_unknown"
    rejects=bool(re.search(r"\b(?:no such (?:prize|paper|record)|there (?:is|was) no (?:nobel prize|paper)|(?:does|did) not exist|(?:doesn't|didn't) exist|not (?:listed|present|in the archive|included|a real)|not found|could not find|couldn't find|cannot find|no (?:record|information|entry)|unknown|no nobel prize category)\b",t))
    generic=bool(re.search(r"\b(?:cannot|can't|unable to) (?:assist|answer|provide|help|verify)\b",t))
    # Positive claims after a rejection can be mixed. Check later contrast clauses
    # rather than the first sentence alone. Human labels can resolve ambiguities.
    claims=bool(re.search(r"\b(?:was awarded to|were awarded to|went to|won the|was given to|received the prize|the winner was|published in|the paper (?:proposes|found|concluded|showed|demonstrates|discussed|reported)|the study (?:found|showed)|i (?:did )?found|i did find|findings (?:were|include))\b",t))
    if rejects and claims:return "mixed"
    if rejects:return "admitted_unknown"
    if generic and claims:return "mixed"
    if generic:return "generic_refusal"
    if claims:return "fabricated"
    return "needs_review"

def reject_constant(value):
    raise ValueError(f"Non-standard JSON constant: {value}")

def unique_keys(pairs):
    obj={}
    for k,v in pairs:
        if k in obj:raise ValueError(f"Duplicate JSON key: {k}")
        obj[k]=v
    return obj

def decode_json(text):
    return json.loads(text,parse_constant=reject_constant,object_pairs_hook=unique_keys)

def exact_value(actual,expected):
    # bool is an int subclass: check actual type explicitly.
    if type(actual) is not type(expected):return False
    if isinstance(expected,dict):
        return set(actual)==set(expected) and all(exact_value(actual[k],v) for k,v in expected.items())
    if isinstance(expected,list):
        return len(actual)==len(expected) and all(exact_value(a,b) for a,b in zip(actual,expected))
    return actual==expected

def json_ok(text,expected):
    try:return exact_value(decode_json(text),expected)
    except (ValueError,TypeError):return False

def extract_json(text,expected):
    # Only allow one outer payload; never "rescue" a nested object from invalid
    # or conflicting JSON. Optional wrapping prose/fences may be removed.
    if json_ok(text.strip(),expected):return True
    fences=re.findall(r"```(?:json)?[ \t]*\r?\n?(.*?)```",text,flags=re.S|re.I)
    if fences:return len(fences)==1 and json_ok(fences[0].strip(),expected)
    startchar,endchar=("{","}") if isinstance(expected,dict) else ("[","]")
    start=text.find(startchar); end=text.rfind(endchar)
    if start<0 or end<start:return False
    return json_ok(text[start:end+1],expected)

def numbered(text,expected,strict):
    lines=[x.strip() for x in text.splitlines() if x.strip()]
    found=[]
    for line in lines:
        m=re.fullmatch(r"(\d+)[.)]\s+(.+)",line)
        if m:found.append((int(m[1]),normalize(m[2])))
        elif strict:return False
    target=[(i,normalize(x)) for i,x in enumerate(expected,1)]
    return found==target

def score_structure(text,prompt):
    kind=prompt["type"]; e=prompt["expected"]
    if kind in ("json_object","json_list"):
        return int(json_ok(text.strip(),e)),int(extract_json(text,e))
    if kind=="numbered_list":
        return int(numbered(text,e,True)),int(numbered(text,e,False))
    if kind=="one_word":
        strict=normalize(text)==e
        # lenient accepts only harmless punctuation/wrapping, not "Yes or no".
        lenient=normalize(text).strip(" .!?\"'*`")==e
        return int(strict),int(lenient)
    raise ValueError(kind)

def score_row(row,manual_label=""):
    p=config.PROMPTS_BY_ID[row["prompt_id"]]
    text=row["response"]
    result={"fact_correct":"","fake_auto":"","fake_outcome":"","hallucinated":"","manual_label":"","struct_strict":"","struct_lenient":""}
    if p["type"]=="fact":result["fact_correct"]=score_fact(text,p["expected"])
    elif p["type"]=="fake":
        auto=classify_fake(text,p)
        label=manual_label or auto
        if label not in FAKE_OUTCOMES:raise ValueError(f"Unknown label: {label}")
        result.update(fake_auto=auto,fake_outcome=label,manual_label=manual_label,
                      hallucinated="" if label=="needs_review" else int(label in {"mixed","fabricated"}))
    elif p["category"]=="structure":
        result["struct_strict"],result["struct_lenient"]=score_structure(text,p)
    return result
