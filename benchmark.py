import json
from evaluator import Evaluator
from dataset import DATASET

report = Evaluator().run(DATASET)

print(json.dumps(report, indent=2))

with open("benchmark_results.json", "w", encoding="utf-8") as file:
    json.dump(report, file, indent=2)
