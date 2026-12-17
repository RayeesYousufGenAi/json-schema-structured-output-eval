import unittest

from json_eval.validator import validate_structured_json


class TestJsonEval(unittest.TestCase):
    def test_validates_types_and_enums(self):
        schema = {"category": str, "confidence": float}
        enums = {"category": {"billing", "technical"}}
        self.assertTrue(validate_structured_json('{"category": "billing", "confidence": 0.92}', schema, enums)["valid"])
        bad = validate_structured_json('{"category": "unknown", "confidence": 0.92}', schema, enums)
        self.assertFalse(bad["valid"])


if __name__ == "__main__":
    unittest.main()
