"""Structural and sampling gate; mathematical proof checks belong to generators."""
import json
import math
from collections import Counter
from pathlib import Path
from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parents[2]

def verify_structure(bank, schema):
    Draft202012Validator(schema).validate(bank)
    topics = schema["items"]["properties"]["topic_id"]["enum"]
    counts = Counter(item["topic_id"] for item in bank)
    assert all(counts[t] >= 6 for t in topics), "Insufficient topic coverage"
    assert len({i["id"] for i in bank}) == len(bank), "Duplicate IDs"
    for item in bank:
        assert item["topic_id"].startswith("m1_" if item["course"] == "mat1" else "m2_")
        ids = [o["id"] for o in item["method_options"]]
        assert len(set(ids)) == len(ids) and item["correct_method"] in ids
        if item["answer_type"] in ("expression", "antiderivative"):
            assert item["sample_components"], "Missing sample components"
        for component in item["sample_components"]:
            points = component["points"]
            assert len(set(points)) >= 8 and all(math.isfinite(p) for p in points)
        trap = item["trap_data"]
        if trap["has_trap"]:
            assert trap["trap_line_index"] is not None and trap["trap_category"]
        else:
            assert trap["trap_line_index"] is None
    return counts

if __name__ == "__main__":
    schema = json.loads((ROOT / "scripts/math_factory/bank.schema.json").read_text())
    bank = json.loads((ROOT / "public/data/bank_v1.json").read_text())
    print("Structural verification only:", verify_structure(bank, schema))
