
import streamlit as st
import faiss
from pathlib import Path
from report import generate_report
from history import load_history, save_history, clear_history

st.set_page_config(
    page_title="CyberIntel AI",
    page_icon="🛡️",
    layout="wide"
)

@st.cache_resource
def load_rag():
    from rag import ask_ai
    return ask_ai

ask_ai = load_rag()

index = faiss.read_index("vector_store/index.faiss")

document_count = index.ntotal
embedding_dimensions = index.d
file_count = len(list(Path("data").glob("*.txt")))

st.title("🛡️ CyberIntel AI")
st.caption("AI-Powered Cyber Threat Intelligence Assistant")
st.divider()

if "messages" not in st.session_state:
    st.session_state.messages = load_history()

def show_report(question, answer, sources, key):

    report = generate_report(question, answer, sources)

    st.download_button(
        label="📄 Download PDF Report",
        data=report,
        file_name="CyberIntel_Report.pdf",
        mime="application/pdf",
        key=key,
        on_click="ignore"
    )

with st.sidebar:

    st.header("⚙️ System Information")
    st.success("Local AI configured")

    st.write("**LLM:** Qwen 2.5 7B")
    st.write("**Architecture:** RAG")
    st.write("**Vector Database:** FAISS")
    st.write("**Platform:** Ollama")

    st.metric("Knowledge Base Documents", document_count)
    st.metric("Embedding Dimensions", embedding_dimensions)
    st.metric("Knowledge Base Files", file_count)

    st.divider()

    st.subheader("📚 Data Sources")

    for file in sorted(Path("data").glob("*.txt")):
        st.write("📄", file.name)

    st.divider()

    st.subheader("💬 Chat History")

    st.metric(
        "Saved Conversations",
        sum(
            1 for message in st.session_state.messages
            if message["role"] == "assistant"
        )
    )

    st.caption("Conversations are saved locally.")

    if st.button("Clear Chat History", width="stretch"):
        clear_history()
        st.session_state.messages = []
        st.rerun()

    st.info(
        "Defensive cybersecurity education and awareness."
    )

if not st.session_state.messages:

    st.subheader("Welcome to CyberIntel AI")

    st.write(
        "Ask questions about cybersecurity threats, "
        "security concepts, prevention and incident response."
    )

    st.markdown("""
    **Example questions:**
    - What is phishing?
    - How can I prevent ransomware?
    - Explain the CIA Triad.
    - What is the role of a SOC analyst?
    - What is cyber threat intelligence?
    - What is CISA Secure Our World?
    """)

last_question = ""

for i, message in enumerate(st.session_state.messages):

    with st.chat_message(message["role"]):

        st.markdown(message["content"])

        if message["role"] == "user":
            last_question = message["content"]

        if "sources" in message:

            with st.expander("📚 Retrieved Information"):
                for source in message["sources"]:
                    st.write(source)
                    st.divider()

            show_report(
                message.get("question", last_question),
                message["content"],
                message["sources"],
                key=f"report_{i}"
            )

question = st.chat_input(
    "Ask a cybersecurity question..."
)

if question:

    st.session_state.messages.append({
        "role": "user",
        "content": question
    })

    save_history(st.session_state.messages)

    with st.chat_message("user"):
        st.write(question)

    with st.chat_message("assistant"):

        with st.spinner("Analyzing your question..."):

            try:

                answer, sources = ask_ai(question)

                st.markdown(answer)

                with st.expander("📚 Retrieved Information"):
                    for source in sources:
                        st.write(source)
                        st.divider()

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": answer,
                    "sources": sources,
                    "question": question
                })

                save_history(st.session_state.messages)

                show_report(
                    question,
                    answer,
                    sources,
                    key=f"report_{len(st.session_state.messages)-1}"
                )

            except Exception as e:
                st.error(f"Unable to generate response: {e}")
