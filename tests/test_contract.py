import json
from pathlib import Path
import pytest
from jsonschema import Draft202012Validator
SCHEMA=json.loads((Path(__file__).parents[1]/'scripts/math_factory/bank.schema.json').read_text())
def test_schema_valid():
    Draft202012Validator.check_schema(SCHEMA)
@pytest.mark.parametrize('invalid', [[], {}, None, [{}]*120])
def test_reject_invalid_bank(invalid):
    assert not Draft202012Validator(SCHEMA).is_valid(invalid)
def test_topic_count():
    assert len(SCHEMA['items']['properties']['topic_id']['enum']) == 18
