import json
import re
from statistics import mean
from llm_client import LLMClient


def normalize(text):
    return re.sub(r"\s+", " ", text.strip().lower())


def evaluate_answer(answer, expected, mode):
    if mode == "exact":
        return normalize(answer) == normalize(expected)

    if mode == "contains":
        return normalize(expected) in normalize(answer)

    if mode == "json":
        try:
            return json.loads(answer) == json.loads(expected)
        except (ValueError, TypeError):
            return False

    raise ValueError("Unknown evaluation mode")


class Evaluator:
    def __init__(self, client=None):
        self.client = client or LLMClient()

    def run(self, dataset):
        if not dataset:
            raise ValueError("Dataset cannot be empty")

        results = []

        for sample in dataset:
            response = self.client.generate(sample["prompt"])

            passed = evaluate_answer(
                response["answer"],
                sample["expected"],
                sample["mode"]
            )

            results.append({
                "category": sample["category"],
                "prompt": sample["prompt"],
                "expected": sample["expected"],
                "passed": passed,
                **response
            })

        return {
            "total": len(results),
            "passed": sum(r["passed"] for r in results),
            "accuracy": round(
                mean(r["passed"] for r in results) * 100, 2
            ),
            "avg_latency_ms": round(
                mean(r["latency_ms"] for r in results), 2
            ),
            "avg_tokens_per_second": round(
                mean(r["tokens_per_second"] for r in results), 2
            ),
            "results": results
        }
