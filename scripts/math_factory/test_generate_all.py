import json
from pathlib import Path
import sympy as s
from generate_all import generate
from verify_bank import verify_structure
def test_all():
    items=generate()
    schema=json.loads((Path(__file__).parent/'bank.schema.json').read_text())
    counts=verify_structure(items,schema)
    assert len(items)==126 and len(counts)==18 and set(counts.values())=={7}
    x=s.Symbol('x',real=True)
    for i in items:
        a=int(i['id'].split('_')[-1])+1
        t=i['topic_id']
        if t not in ('m1_related_rates','m2_trig_sub','m2_arc_apps','m2_param_polar'): continue
        F=s.sympify(i['canonical_expr'].replace('^','**'),locals={'x':x})
        if t=='m2_trig_sub':
            assert s.simplify(s.diff(F,x)-1/s.sqrt(a*a-x*x))==0
        else:
            expected={'m1_related_rates':6*s.pi*a,'m2_arc_apps':s.sqrt(1+a*a),'m2_param_polar':s.pi*a*a}[t]
            assert s.simplify(F-expected)==0
