
# 🛡️ CyberIntel AI

An AI-powered Cyber Threat Intelligence Assistant built using Retrieval-Augmented Generation (RAG), local Large Language Models, and vector search.

## 📌 Project Overview

CyberIntel AI is a defensive cybersecurity assistant designed to provide knowledge-based answers about cybersecurity threats, prevention, detection, and incident response.

The application uses a locally hosted LLM through Ollama, without requiring a paid external LLM API.

## 🚀 Features

- AI-powered cybersecurity chatbot
- Retrieval-Augmented Generation (RAG)
- Local LLM integration using Ollama
- FAISS vector database
- Semantic similarity search
- Cybersecurity knowledge base
- CISA reference information
- Cybersecurity analytics dashboard
- AI performance evaluation dashboard
- Out-of-domain question filtering
- Persistent local chat history
- Downloadable PDF cybersecurity reports

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Programming language |
| Streamlit | User interface |
| Ollama | Local LLM execution |
| Qwen 2.5 7B | Language model |
| FAISS | Vector database |
| Sentence Transformers | Text embeddings |
| Pandas | Data analysis |
| ReportLab | PDF report generation |
| Requests | Website availability checks |
| JSON | Local data storage |

## 🏗️ System Architecture

```mermaid
flowchart TD
    A[User Question] --> B[Streamlit Interface]
    B --> C[Sentence Transformer]
    C --> D[FAISS Vector Search]
    E[Cybersecurity Knowledge Base] --> D
    D --> F[Relevant Documents]
    F --> G[Relevance Filtering]
    G --> H[Qwen 2.5 7B via Ollama]
    H --> I[AI Generated Response]
    I --> J[Streamlit Interface]
    I --> K[Local Chat History]
    I --> L[PDF Report]
```

## 📂 Project Structure

```text
CyberIntel_AI/
├── .streamlit/
├── data/
│   ├── cybersecurity.txt
│   └── threat_intelligence.txt
├── pages/
│   ├── 1_Dashboard.py
│   └── 2_Performance.py
├── vector_store/
│   ├── index.faiss
│   └── documents.json
├── app.py
├── embeddings.py
├── fetch_data.py
├── rag.py
├── report.py
├── history.py
├── test_llm.py
├── test_rag.py
├── evaluation_results.csv
├── requirements.txt
├── .gitignore
└── README.md
```

## 📊 Performance Evaluation

| Metric | Result |
|---|---|
| Knowledge Base Documents | 17 |
| Embedding Dimensions | 384 |
| Knowledge Base Files | 2 |
| Total Evaluation Tests | 8 |
| Passed Tests | 8 |
| Test Pass Rate | 100% |
| Average Response Time | 10.71 seconds |
| Fastest Response | 0.02 seconds |
| Slowest Response | 18.68 seconds |

These results represent a limited local evaluation.
They do not establish overall model accuracy.
Performance may vary depending on hardware and queries.

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone https://github.com/hamsinibanka/CyberIntel_AI.git
cd CyberIntel_AI
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the environment on Windows

```powershell
.\venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Install Ollama and download the model

```bash
ollama pull qwen2.5:7b
```

### 6. Generate the vector database

```bash
python embeddings.py
```

### 7. Run the application

```bash
python -m streamlit run app.py
```

## 💬 Example Questions

- What is phishing?
- How can ransomware be prevented?
- Explain the CIA Triad.
- What is network security?
- What is cryptography?
- What is the role of a SOC analyst?
- What is cyber threat intelligence?

## 🔮 Future Enhancements

- Automated threat intelligence updates
- Expanded cybersecurity knowledge base
- Defensive security log analysis
- Advanced semantic search
- Improved response evaluation
- Source citation improvements
- Docker integration

## ⚠️ Disclaimer

This project is developed for defensive cybersecurity education, awareness, and research.

AI-generated responses require independent verification.

## 👩‍💻 Developer

**B. Hamsini**

Computer Science and Engineering  
GITAM University, Hyderabad

- GitHub: https://github.com/hamsinibanka
- LinkedIn: https://www.linkedin.com/in/hamsinibanka/
