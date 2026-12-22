import json
from pathlib import Path
from collections import Counter
import sympy as s
from jsonschema import Draft202012Validator
from generate_more import generate
def test_more():
    items=generate()
    schema=json.loads((Path(__file__).parent/'bank.schema.json').read_text())['items']
    assert len(items)==98
    assert len(Counter(i['topic_id'] for i in items))==14
    assert len({i['id'] for i in items})==98
    for i in items:
        Draft202012Validator(schema).validate(i)
        a=int(i['id'].split('_')[-1])+1
        expected={'m1_precalc':a,'m1_extrema_mvt':s.Rational(a,2),'m1_optimization':a,'m2_volumes':s.pi*a*a/3,'m2_sequences_series':s.Rational(a,a-1)}
        if i['topic_id'] in expected:
            assert s.simplify(s.sympify(i['canonical_expr'])-expected[i['topic_id']])==0
