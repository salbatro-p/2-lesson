import sympy as s
from grader_variants import variants
from generate_ibp import generate
def test_variants():
    x=s.Symbol("x",real=True)
    items={i["id"]:i for i in generate()}
    rows=variants()
    assert len(rows)==14 and len({r["id"] for r in rows})==14
    for r in rows:
        item=items[r["question_id"]]
        a=int(item["id"].split("_")[-1])+1
        F=s.sympify(r["candidate_expr"],locals={"x":x})
        delta=s.simplify(s.diff(F,x)-x*s.exp(a*x))
        assert (delta!=0)==r["has_trap"]
        assert r["trap_line_index"]==(3 if r["has_trap"] else None)
        assert len(r["steps"])==4
        assert all(step["tr"] and step["ar"] for step in r["steps"])
    for q in items:
        pair=[r for r in rows if r["question_id"]==q]
        assert len(pair)==2
        assert pair[0]["steps"][:3]==pair[1]["steps"][:3]
        assert pair[0]["steps"][3]!=pair[1]["steps"][3]
