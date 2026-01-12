import unittest
from guardrails import Guardrail


class TestGuardrails(unittest.TestCase):

    def test_detect_random(self):
        g = Guardrail()
        with self.assertRaises(ValueError):
            g.static_scan("import random")

    def test_detect_if(self):
        g = Guardrail()
        with self.assertRaises(ValueError):
            g.static_scan("if x > 0: pass")

    def test_schema_validation(self):
        g = Guardrail()
        with self.assertRaises(ValueError):
            g.validate_input_schema("not a list")


if __name__ == "__main__":
    unittest.main()
