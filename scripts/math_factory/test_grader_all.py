import sympy as s
from collections import Counter
from diversity import diverse as generate
from grader_all import variants
def test_all_variants():
    x=s.Symbol("x",real=True)
    items={i["id"]:i for i in generate()}
    rows=variants()
    assert len(rows)==276 and len({r["id"] for r in rows})==276
    assert set(Counter(r["question_id"] for r in rows).values())=={2}
    assert sum(r["has_trap"] for r in rows)==138
    for r in rows:
        i=items[r["question_id"]]
        F=s.sympify(i["canonical_expr"].replace("^","**"),locals={"x":x,"abs":s.Abs})
        G=s.sympify(r["candidate_expr"],locals={"x":x})
        delta=s.simplify(s.diff(G-F,x) if i["requires_plus_c"] else G-F)
        assert (delta!=0)==r["has_trap"]
        assert r["trap_line_index"]==(len(r["steps"])-1 if r["has_trap"] else None)
        assert all(t["tr"] and t["ar"] and t["latex"] for t in r["steps"])
    for q in items:
        good,bad=sorted((r for r in rows if r["question_id"]==q),key=lambda r:r["has_trap"])
        assert good["steps"][:-1]==bad["steps"][:-1]
        assert good["steps"][-1]["latex"]!=bad["steps"][-1]["latex"]

    assert sum(r["trap_category"]=="missing_chain_factor" for r in rows)==3
    assert sum(r["trap_category"]=="substitution_factor" for r in rows)==3
