import json, math
from pathlib import Path
from collections import Counter
import sympy as s
from jsonschema import Draft202012Validator
from generate_extended import generate
def test_extended():
    items=generate()
    schema=json.loads((Path(__file__).parent/'bank.schema.json').read_text())['items']
    assert len(items)==63
    assert len(Counter(i['topic_id'] for i in items))==9
    assert len({i['id'] for i in items})==63
    x=s.Symbol('x',real=True)
    for i in items:
        Draft202012Validator(schema).validate(i)
        a=int(i['id'].split('_')[-1])+1
        t=i['topic_id']
        F=s.sympify(i['canonical_expr'].replace('^','**'),locals={'x':x,'abs':s.Abs})
        if t=='m1_lhopital': assert F==s.limit((s.exp(a*x)-1-a*x)/x**2,x,0)
        elif t=='m2_improper': assert F==s.integrate(x**(-a),(x,1,s.oo))
        elif t=='m2_power_taylor':
            for k in range(4): assert s.diff(F,x,k).subs(x,0)==a**k
        elif t=='m2_partial_frac':
            assert len(i['sample_components'])==3
            for c in i['sample_components']:
                for q in c['points']:
                    assert math.isfinite(float(F.subs(x,q)))
                    assert abs(float((s.diff(F,x)-1/(x*(x+a))).subs(x,q)))<1e-8
