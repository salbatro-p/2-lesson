"""Deterministic preview bank, not a certified release."""
import json
import hashlib
from pathlib import Path
from copy import deepcopy
from diversity import diverse as generate
from grader_all import variants
from verify_bank import verify_structure
def build():
    originals=generate()
    by_id={i["id"]:i for i in originals}
    bank=deepcopy(originals)
    for v in variants():
        item=deepcopy(by_id[v["question_id"]])
        prefix,number=item["id"].rsplit("_",1)
        item["id"]=f"{prefix}_{int(number)+(200 if v['has_trap'] else 100):03}"
        item["mode_tags"]=["grader"]
        item["solution_steps"]=v["steps"]
        item["trap_data"]={k:v[k] for k in ("has_trap","trap_line_index","trap_category","reason_tr","reason_ar")}
        bank.append(item)
    schema=json.loads((Path(__file__).parent/"bank.schema.json").read_text())
    verify_structure(bank,schema)
    return bank
def serialize():
    return (json.dumps(build(),ensure_ascii=False,sort_keys=True,indent=2,allow_nan=False)+"\n").encode("utf-8")
if __name__=="__main__":
    import argparse
    parser=argparse.ArgumentParser()
    parser.add_argument("--output",required=True,type=Path)
    args=parser.parse_args()
    data=serialize()
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_bytes(data)
    print("Preview SHA256:",hashlib.sha256(data).hexdigest())
