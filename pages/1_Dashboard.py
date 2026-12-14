
import streamlit as st
import pandas as pd
import faiss
import json
from pathlib import Path

st.set_page_config(
    page_title="CyberIntel Dashboard",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Cybersecurity Analytics Dashboard")
st.caption("CyberIntel AI - Knowledge Base Analysis")
st.divider()

index = faiss.read_index("vector_store/index.faiss")

with open("vector_store/documents.json", encoding="utf-8") as f:
    documents = json.load(f)

files = sorted(Path("data").glob("*.txt"))

col1, col2, col3 = st.columns(3)

col1.metric("Total Documents", index.ntotal)
col2.metric("Embedding Dimensions", index.d)
col3.metric("Knowledge Base Files", len(files))

st.divider()

records = []

for file in files:
    content = file.read_text(encoding="utf-8")

    count = len([
        chunk for chunk in content.split("\n\n")
        if chunk.strip()
    ])

    records.append({
        "File": file.name,
        "Documents": count
    })

df = pd.DataFrame(records)

st.subheader("📈 Knowledge Base Distribution")
st.bar_chart(df.set_index("File"))

st.subheader("📚 Knowledge Base Sources")
st.dataframe(df, use_container_width=True)

st.divider()

st.subheader("🛡️ Cybersecurity Topics")

topics = []

for document in documents:
    for line in document.splitlines():
        if line.startswith("Topic:"):
            topics.append(line.replace("Topic:", "").strip())
            break

st.metric("Unique Topics", len(set(topics)))

st.dataframe(
    pd.DataFrame({"Cybersecurity Topics": sorted(set(topics))}),
    use_container_width=True
)

st.divider()

st.subheader("🔒 Security Recommendations")

st.success("Enable multifactor authentication.")
st.info("Keep software and operating systems updated.")
st.warning("Avoid suspicious emails and unknown links.")
st.success("Maintain regular and secure data backups.")

st.caption("Defensive Cybersecurity | RAG | Local AI")
