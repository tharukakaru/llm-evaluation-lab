import json
import streamlit as st

from evaluator import Evaluator
from dataset import DATASET
from llm_client import LLMClient

st.set_page_config(
    page_title="LLM Evaluation Lab",
    layout="wide"
)

st.title("LLM Evaluation Lab")
st.caption("Local language model benchmarking")

model = st.sidebar.text_input(
    "Ollama model", "qwen2.5:1.5b"
)

st.sidebar.metric("Benchmark Tasks", len(DATASET))

if st.button("Run Evaluation", type="primary"):
    try:
        with st.spinner("Evaluating model..."):
            st.session_state.report = Evaluator(
                LLMClient(model)
            ).run(DATASET)
    except Exception as exc:
        st.error(str(exc))

if "report" in st.session_state:
    report = st.session_state.report

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("Task Accuracy", f'{report["accuracy"]}%')
    c2.metric("Passed", f'{report["passed"]}/{report["total"]}')
    c3.metric("Avg Latency", f'{report["avg_latency_ms"]} ms')
    c4.metric("Tokens/sec", report["avg_tokens_per_second"])

    st.subheader("Benchmark Results")
    st.dataframe(report["results"], use_container_width=True)

    st.download_button(
        "Download JSON Report",
        json.dumps(report, indent=2),
        "evaluation_report.json",
        "application/json"
    )
