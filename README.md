# LLM Evaluation Lab

![Python](https://img.shields.io/badge/Python-3.12-blue)
![Ollama](https://img.shields.io/badge/Ollama-Local_AI-black)
![Streamlit](https://img.shields.io/badge/Streamlit-Dashboard-red)
![CI](https://github.com/tharukakaru/llm-evaluation-lab/actions/workflows/ci.yml/badge.svg)

An experimental local language model evaluation framework.

## Features

- Local Ollama model integration
- Arithmetic and factual knowledge evaluation
- Basic instruction-following evaluation
- Structured JSON output evaluation
- Automated pass/fail scoring
- Response latency measurement
- Token generation throughput
- Interactive evaluation dashboard
- Exportable JSON benchmark reports
- Automated unit tests and CI

## Architecture

```mermaid
flowchart LR
    A[Benchmark Dataset] --> B[Ollama LLM]
    B --> C[Evaluation Engine]
    C --> D[Accuracy Metrics]
    C --> E[Performance Metrics]
    D --> F[Dashboard]
    E --> F
    F --> G[JSON Report]
```

## Installation

```bash
git clone https://github.com/tharukakaru/llm-evaluation-lab.git
cd llm-evaluation-lab
pip install -r requirements.txt
ollama pull qwen2.5:1.5b
```

Install and start Ollama separately.

## Benchmark

```bash
python benchmark.py
```

## Dashboard

```bash
python -m streamlit run app.py
```

## Testing

```bash
python -m unittest discover -v
```

## Limitations

The eight-question benchmark is a demonstration dataset.
String matching does not fully measure semantic correctness.
Exact matching currently ignores capitalization.
Latency varies by hardware and model loading state.
Results should not be interpreted as general LLM accuracy.

## Roadmap

- Multi-model comparisons
- Larger benchmark datasets
- Semantic evaluation
- Hallucination detection
- Regression testing
- Historical benchmark tracking
