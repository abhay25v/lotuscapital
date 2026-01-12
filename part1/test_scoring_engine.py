import unittest
from scoring_engine import ScoringEngine


class TestScoringEngine(unittest.TestCase):

    def test_basic_scoring(self):
        engine = ScoringEngine()
        data = [
            {"ticker": "A", "raw_score": 10, "confidence": 1.0, "sector": "Tech"},
            {"ticker": "B", "raw_score": 20, "confidence": 1.0, "sector": "Tech"}
        ]
        result = engine.score(data)
        self.assertEqual(len(result), 2)

    def test_confidence_filter(self):
        engine = ScoringEngine()
        data = [{"ticker": "A", "raw_score": 10, "confidence": 0.1, "sector": "Tech"}]
        result = engine.score(data)
        self.assertTrue(result[0]["excluded"])

    def test_stddev_zero(self):
        engine = ScoringEngine()
        data = [
            {"ticker": "A", "raw_score": 10, "confidence": 1.0, "sector": "Tech"},
            {"ticker": "B", "raw_score": 10, "confidence": 1.0, "sector": "Tech"}
        ]
        result = engine.score(data)
        self.assertTrue(result[0]["excluded"])

    def test_invalid_confidence(self):
        engine = ScoringEngine()
        with self.assertRaises(ValueError):
            engine.score([{"ticker": "A", "raw_score": 1, "confidence": 2.0, "sector": "X"}])


if __name__ == "__main__":
    unittest.main()
