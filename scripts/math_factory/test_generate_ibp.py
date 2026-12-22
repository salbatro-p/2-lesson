import math
import sympy as s
from jsonschema import Draft202012Validator
from pathlib import Path
import json
from generate_ibp import generate
def test_candidates():
    items=generate()
    schema=json.loads((Path(__file__).parent/'bank.schema.json').read_text())['items']
    assert len(items)==7
    for item in items:
        Draft202012Validator(schema).validate(item)
        x=s.Symbol('x',real=True)
        F=s.sympify(item['canonical_expr'].replace('^','**'),locals={'x':x})
        a=int(item['id'].split('_')[-1])+1
        assert s.simplify(s.diff(F,x)-x*s.exp(a*x))==0
        assert all(math.isfinite(float(F.subs(x,p))) for p in item['sample_components'][0]['points'])
