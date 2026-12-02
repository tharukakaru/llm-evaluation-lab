import unittest
from evaluator import Evaluator, evaluate_answer


class MockClient:
    def generate(self, prompt):
        return {
            "answer": "42",
            "latency_ms": 10,
            "tokens": 2,
            "tokens_per_second": 20
        }


class TestEvaluation(unittest.TestCase):

    def test_exact(self):
        self.assertTrue(evaluate_answer("42", "42", "exact"))

    def test_incorrect(self):
        self.assertFalse(evaluate_answer("41", "42", "exact"))

    def test_contains(self):
        self.assertTrue(evaluate_answer(
            "The capital is Tokyo.", "Tokyo", "contains"
        ))

    def test_json(self):
        self.assertTrue(evaluate_answer(
            '{"a": 1}', '{"a":1}', "json"
        ))

    def test_invalid_json(self):
        self.assertFalse(evaluate_answer(
            "invalid", '{"a":1}', "json"
        ))

    def test_evaluator(self):
        report = Evaluator(MockClient()).run([{
            "category": "Math",
            "prompt": "Return 42",
            "expected": "42",
            "mode": "exact"
        }])

        self.assertEqual(report["accuracy"], 100)
        self.assertEqual(report["passed"], 1)

    def test_empty_dataset(self):
        with self.assertRaises(ValueError):
            Evaluator(MockClient()).run([])


if __name__ == "__main__":
    unittest.main()
