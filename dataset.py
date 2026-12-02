DATASET = [
    {
        "category": "Arithmetic",
        "prompt": "What is 12 multiplied by 8? Return only the number.",
        "expected": "96",
        "mode": "exact"
    },
    {
        "category": "Arithmetic",
        "prompt": "What is 144 divided by 12? Return only the number.",
        "expected": "12",
        "mode": "exact"
    },
    {
        "category": "Knowledge",
        "prompt": "What is the capital of Japan?",
        "expected": "Tokyo",
        "mode": "contains"
    },
    {
        "category": "Knowledge",
        "prompt": "Which planet is known as the Red Planet?",
        "expected": "Mars",
        "mode": "contains"
    },
    {
        "category": "Instruction Following",
        "prompt": "Return only the word hello in uppercase.",
        "expected": "HELLO",
        "mode": "exact"
    },
    {
        "category": "Instruction Following",
        "prompt": "Return only the number 42.",
        "expected": "42",
        "mode": "exact"
    },
    {
        "category": "Structured Output",
        "prompt": 'Return only JSON: {"status":"success"}',
        "expected": '{"status":"success"}',
        "mode": "json"
    },
    {
        "category": "Structured Output",
        "prompt": 'Return only a JSON array containing 1, 2 and 3.',
        "expected": "[1,2,3]",
        "mode": "json"
    }
]
