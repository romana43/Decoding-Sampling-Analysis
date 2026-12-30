"""Interactive real local demonstration of repeated answers (not benchmark data)."""
import argparse
import config
from benchmark import check_models, ask

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("prompt",nargs="?",default="Write a one-line slogan for a coffee shop.")
    p.add_argument("--model",choices=config.MODELS,default=config.MODELS[0])
    p.add_argument("--temperature",type=float,default=0.0)
    p.add_argument("--top-k",type=int,default=40);p.add_argument("--top-p",type=float,default=0.9)
    p.add_argument("--repeats",type=int,default=2)
    p.add_argument("--same-seed",action="store_true",help="Use identical seed in each repeat")
    a=p.parse_args()
    if a.repeats<2: p.error("Use at least two repeats")
    check_models()
    answers=[]
    for i in range(a.repeats):
        seed=config.SEED_BASE+1 if a.same_seed else config.SEED_BASE+i+1
        job={"model":a.model,"temperature":a.temperature,"top_k":a.top_k,"top_p":a.top_p,"seed":seed}
        result=ask(job,a.prompt)
        answers.append(result["response"])
        print(f"\n{a.model} | T={a.temperature} K={a.top_k} P={a.top_p} | run {i+1} seed={seed}\n{result['response']}")
    print(f"\nDistinct exact answers: {len(set(answers))}/{len(answers)}")
if __name__=="__main__":main()
