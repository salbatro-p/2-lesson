import json
from pathlib import Path
from collections import Counter
import sympy as s
from jsonschema import Draft202012Validator
from generate_candidates import generate
def test_candidate_families():
    items=generate()
    schema=json.loads((Path(__file__).parent/'bank.schema.json').read_text())['items']
    assert len(items)==35
    assert set(Counter(i['topic_id'] for i in items).values())=={7}
    assert len({i['id'] for i in items})==35
    x=s.Symbol('x',real=True)
    for i in items:
        Draft202012Validator(schema).validate(i)
        a=int(i['id'].split('_')[-1])+1
        F=s.sympify(i['canonical_expr'].replace('^','**'),locals={'x':x})
        t=i['topic_id']
        if t=='m1_limits': assert F==s.limit((x*x-a*a)/(x-a),x,a)
        elif t=='m1_deriv_core': assert s.simplify(F-s.diff(x**a+s.sin(x),x))==0
        else:
            f={'m1_integrals_intro':a*x*x+2*x,'m2_sub':2*x*(x*x+1)**a,'m2_ibp':x*s.exp(a*x)}[t]
            assert s.simplify(s.diff(F,x)-f)==0
