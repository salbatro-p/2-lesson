from collections import Counter
from export_preview import build,serialize
def test_preview():
    bank=build()
    assert len(bank)==414
    assert len({i["id"] for i in bank})==414
    assert set(Counter(i["topic_id"] for i in bank).values())=={21,30}
    grader=[i for i in bank if i["mode_tags"]==["grader"]]
    assert len(grader)==276
    assert sum(i["trap_data"]["has_trap"] for i in grader)==138
    by_id={i["id"]:i for i in bank}
    for i in grader:
        prefix,num=i["id"].rsplit("_",1)
        original=by_id[f"{prefix}_{int(num)%100:03}"]
        assert i["canonical_expr"]==original["canonical_expr"]
        assert i["prompt_latex"]==original["prompt_latex"]
        if i["trap_data"]["has_trap"]:
            assert i["trap_data"]["trap_line_index"]==len(i["solution_steps"])-1
    assert serialize()==serialize()
