import json
from time import perf_counter
from urllib.request import Request, urlopen


class LLMClient:
    def __init__(self, model="qwen2.5:1.5b"):
        self.model = model

    def generate(self, prompt):
        request = Request(
            "http://127.0.0.1:11434/api/generate",
            data=json.dumps({
                "model": self.model,
                "prompt": prompt,
                "stream": False,
                "options": {"temperature": 0}
            }).encode("utf-8"),
            headers={"Content-Type": "application/json"}
        )

        start = perf_counter()

        with urlopen(request, timeout=180) as response:
            data = json.loads(response.read())

        duration = data.get("eval_duration", 0)
        tokens = data.get("eval_count", 0)

        return {
            "answer": data["response"],
            "latency_ms": round(
                (perf_counter() - start) * 1000, 2
            ),
            "tokens": tokens,
            "tokens_per_second": round(
                tokens / (duration / 1e9), 2
            ) if duration else 0
        }
