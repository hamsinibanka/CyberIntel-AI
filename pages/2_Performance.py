import streamlit as st
import pandas as pd
from pathlib import Path

st.set_page_config(
    page_title="CyberIntel AI Performance",
    page_icon="📊",
    layout="wide"
)

st.title("📊 AI Performance Dashboard")
st.caption("CyberIntel AI - Automated Evaluation Results")

file = Path(__file__).resolve().parents[1] / "evaluation_results.csv"

if not file.exists():
    st.warning("Run test_rag.py to generate evaluation results.")
    st.stop()

df = pd.read_csv(file)

if df.empty:
    st.warning("No evaluation results available.")
    st.stop()

total = len(df)
passed = int((df["Result"] == "PASS").sum())
review = total - passed
rate = passed / total * 100
average = df["Response Time"].mean()

if st.button("🔄 Refresh Results"):
    st.rerun()

st.divider()

c1, c2, c3, c4 = st.columns(4)

c1.metric("Total Tests", total)
c2.metric("Passed", passed)
c3.metric("Needs Review", review)
c4.metric("Test Pass Rate", f"{rate:.1f}%")

st.divider()

c1, c2, c3 = st.columns(3)

c1.metric("Average Response Time", f"{average:.2f} sec")

c2.metric(
    "Fastest Response",
    f"{df['Response Time'].min():.2f} sec"
)

c3.metric(
    "Slowest Response",
    f"{df['Response Time'].max():.2f} sec"
)

st.divider()

st.subheader("📈 Response Time Analysis")

st.bar_chart(
    df.set_index("Question")["Response Time"]
)

st.subheader("🎯 Evaluation Results")

status = pd.DataFrame({
    "Result": ["PASS", "REVIEW"],
    "Count": [passed, review]
})

st.bar_chart(status.set_index("Result"))

st.divider()

st.subheader("📚 Document Retrieval Analysis")

st.bar_chart(
    df.set_index("Question")["Retrieved Documents"]
)

st.divider()

st.subheader("📋 Detailed Evaluation Report")

st.dataframe(df, use_container_width=True)

st.download_button(
    label="⬇️ Download Evaluation Report",
    data=df.to_csv(index=False).encode("utf-8"),
    file_name="CyberIntel_AI_Evaluation.csv",
    mime="text/csv"
)

st.divider()

if review == 0:
    st.success("All evaluation tests passed successfully!")
else:
    st.warning(f"{review} tests require review.")

st.caption(
    "CyberIntel AI | RAG | FAISS | Performance Evaluation"
)