import json
from pathlib import Path
import sympy as s
from diversity import diverse
from verify_bank import verify_structure
def test_diversity():
    bank=diverse()
    schema=json.loads((Path(__file__).parent/"bank.schema.json").read_text())
    verify_structure(bank,schema)
    assert len(bank)==138
    x=s.Symbol("x",real=True)
    for i in bank[126:]:
        a=int(i["id"].split("_")[-1])-6
        F=s.sympify(i["canonical_expr"].replace("^","**"),locals={"x":x})
        t=i["topic_id"]
        if t=="m1_limits": assert F==a
        elif t=="m1_deriv_core": assert s.simplify(F-2*a*x/(1+x*x))==0
        elif t=="m2_sub": assert s.simplify(s.diff(F,x)-2*a*x/(1+x*x))==0
        else: assert F==a
