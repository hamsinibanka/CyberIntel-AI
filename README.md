# 🛡️ CyberIntel AI

An AI-powered Cyber Threat Intelligence Assistant built using Retrieval-Augmented Generation (RAG), local Large Language Models, and vector search.

![Python](https://img.shields.io/badge/Python-3.12-blue)
![Streamlit](https://img.shields.io/badge/Streamlit-Framework-red)
![Ollama](https://img.shields.io/badge/Ollama-Local_AI-black)
![FAISS](https://img.shields.io/badge/FAISS-Vector_Search-orange)
![RAG](https://img.shields.io/badge/Architecture-RAG-green)
![Tests](https://img.shields.io/badge/Tests-8%2F8_Passed-brightgreen)

---

## 📌 Project Overview

CyberIntel AI is a defensive cybersecurity assistant designed to provide knowledge-based answers about cybersecurity threats, prevention, detection, and incident response.

The application combines Retrieval-Augmented Generation (RAG), semantic similarity search, and a locally hosted Large Language Model through Ollama.

It operates without requiring a paid external LLM API.

The project demonstrates the integration of Artificial Intelligence, Machine Learning, Natural Language Processing, and Cybersecurity.

---

## 🚀 Features

- AI-powered cybersecurity chatbot
- Retrieval-Augmented Generation (RAG)
- Local LLM integration using Ollama
- Qwen 2.5 7B language model
- FAISS vector database
- Semantic similarity search
- Cybersecurity knowledge base
- CISA reference information
- Cybersecurity analytics dashboard
- AI performance evaluation dashboard
- Out-of-domain question filtering
- Persistent local chat history
- Downloadable PDF cybersecurity reports
- Automated response evaluation
- Privacy-focused local AI processing

---

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Programming language |
| Streamlit | User interface |
| Ollama | Local LLM execution |
| Qwen 2.5 7B | Language model |
| FAISS | Vector database |
| Sentence Transformers | Text embeddings |
| all-MiniLM-L6-v2 | Embedding model |
| Pandas | Data analysis |
| ReportLab | PDF report generation |
| Requests | Website availability checks |
| JSON | Local data storage |
| Git | Version control |
| GitHub | Project hosting |

---

## 🏗️ System Architecture

```mermaid
flowchart TD
    A[User Question] --> B[Streamlit Interface]
    B --> C[Sentence Transformer]
    C --> D[384-Dimensional Query Embedding]
    D --> E[FAISS Vector Search]
    K[Cybersecurity Knowledge Base] --> E
    E --> F{Relevant Information Found?}
    F -->|Yes| G[RAG Context Retrieval]
    F -->|No| H[Out-of-Domain Response]
    G --> I[Ollama - Qwen 2.5 7B]
    I --> J[AI-Generated Response]
    J --> L[Retrieved Information]
    J --> M[Persistent Chat History]
    J --> N[Downloadable PDF Report]
```

---

## 🧠 How It Works

1. The user enters a cybersecurity-related question.
2. The Sentence Transformer converts the question into a numerical embedding.
3. FAISS searches the knowledge base for relevant information.
4. The retrieved information is supplied as context to the local language model.
5. Qwen 2.5 7B generates a cybersecurity-focused response.
6. Questions without sufficiently relevant information receive a fallback response.
7. The application displays the answer and retrieved information.
8. Conversations are stored locally.
9. Users can download cybersecurity reports in PDF format.

---

## 📂 Project Structure

```text
CyberIntel-AI/
│
├── .streamlit/
│   └── config.toml
│
├── data/
│   ├── cybersecurity.txt
│   └── threat_intelligence.txt
│
├── pages/
│   ├── 1_Dashboard.py
│   └── 2_Performance.py
│
├── screenshots/
│   ├── chatbot.png
│   ├── dashboard.png
│   ├── filtering.png
│   ├── performance.png
│   └── report.png
│
├── vector_store/
│   ├── index.faiss
│   └── documents.json
│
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

---

## 📚 Knowledge Base

The knowledge base contains 17 documents covering defensive cybersecurity concepts and threat awareness.

| Data Source | Documents |
|---|---:|
| cybersecurity.txt | 14 |
| threat_intelligence.txt | 3 |
| Total | 17 |

### Cybersecurity Topics

- Phishing
- Malware
- Ransomware
- Network Security
- Cloud Security
- Cryptography
- CIA Triad
- Security Operations Center (SOC)
- Cyber Threat Intelligence
- Cybersecurity Awareness
- Incident Response

### Reference Source

Cybersecurity and Infrastructure Security Agency (CISA):

https://www.cisa.gov/secure-our-world

---

## 📊 Performance Evaluation

| Metric | Result |
|---|---:|
| Knowledge Base Documents | 17 |
| Embedding Dimensions | 384 |
| Knowledge Base Files | 2 |
| Total Evaluation Tests | 8 |
| Passed Tests | 8 |
| Tests Needing Review | 0 |
| Test Pass Rate | 100% |
| Average Response Time | 10.71 seconds |
| Fastest Response | 0.02 seconds |
| Slowest Response | 18.68 seconds |

### Evaluation Coverage

- Cybersecurity knowledge retrieval
- Phishing awareness
- Ransomware prevention
- CIA Triad explanation
- SOC analyst responsibilities
- Cyber threat intelligence
- Cryptography
- Out-of-domain question filtering

These results represent a limited local evaluation of eight test questions. They do not establish overall model accuracy or guarantee the correctness of every response.

Performance may vary depending on hardware, model configuration, and user queries.

---

## 📸 Project Screenshots

### 1. AI Cybersecurity Chatbot

The chatbot provides cybersecurity-focused responses with retrieved supporting information.

![Cybersecurity Chatbot](screenshots/chatbot.png)

### 2. Cybersecurity Analytics Dashboard

Displays knowledge base statistics, document distribution, and cybersecurity topics.

![Analytics Dashboard](screenshots/dashboard.png)

### 3. AI Performance Dashboard

Displays automated evaluation results, response times, and test pass rates.

![Performance Dashboard](screenshots/performance.png)

### 4. Out-of-Domain Question Filtering

Provides a fallback response when the knowledge base does not contain sufficiently relevant information.

![Question Filtering](screenshots/filtering.png)

### 5. PDF Report Generation

Allows users to download cybersecurity reports containing AI-generated responses and supporting information.

![PDF Report](screenshots/report.png)

---

## ⚙️ Installation and Setup

### Prerequisites

- Python 3.12
- Git
- Ollama
- Sufficient RAM to run the local language model
- Internet connection for initial dependency and model downloads

Download Ollama:

https://ollama.com/download

### Step 1: Clone the Repository

```bash
git clone https://github.com/hamsinibanka/CyberIntel-AI.git
cd CyberIntel-AI
```

### Step 2: Create a Virtual Environment

```bash
python -m venv venv
```

### Step 3: Activate the Virtual Environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

Linux or macOS:

```bash
source venv/bin/activate
```

### Step 4: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 5: Download the Local AI Model

```bash
ollama pull qwen2.5:7b
```

Ensure Ollama is running before launching the application.

### Step 6: Generate the Vector Database

```bash
python embeddings.py
```

### Step 7: Run the Application

```bash
python -m streamlit run app.py
```

Open the application in your browser using the local URL displayed in the terminal.

Default URL:

http://localhost:8501

---

## 🧪 Running Automated Tests

### Test the Local Language Model

```bash
python test_llm.py
```

### Evaluate the RAG System

```bash
python test_rag.py
```

The evaluation results are stored in:

```text
evaluation_results.csv
```

The Performance Dashboard displays the saved evaluation results.

---

## 💬 Example Questions

- What is phishing?
- How can ransomware be prevented?
- Explain the CIA Triad.
- What is network security?
- What is cryptography?
- What is the role of a SOC analyst?
- What is cyber threat intelligence?
- What is CISA Secure Our World?
- How can I improve cybersecurity awareness?

---

## 🔐 Privacy and Security

- Local language model execution through Ollama
- No paid external LLM API required
- Local conversation storage
- Defensive cybersecurity-focused responses
- Out-of-domain question filtering
- Private chat history excluded from version control
- Environment files and credentials excluded from version control

Initial model downloads and website availability checks may require internet access.

---

## 🎯 Project Objectives

- Integrate Artificial Intelligence with defensive cybersecurity.
- Understand Retrieval-Augmented Generation.
- Implement semantic similarity search using vector embeddings.
- Develop applications using locally hosted language models.
- Reduce unsupported responses through knowledge retrieval.
- Evaluate AI response performance.
- Build interactive analytics dashboards.
- Generate downloadable cybersecurity reports.

---

## 🔮 Future Enhancements

- Automated threat intelligence updates
- Expanded cybersecurity knowledge base
- Defensive security log analysis
- Advanced semantic search
- Improved response evaluation
- Source citation improvements
- Larger evaluation datasets
- Docker integration
- Improved user interface
- Enhanced knowledge base management

---

## ⚠️ Disclaimer

This project is developed for defensive cybersecurity education, awareness, and research.

AI-generated responses require independent verification.

The application is not a replacement for professional cybersecurity tools, security audits, or incident response services.

---

## 👩‍💻 Developer

**B. Hamsini**

GitHub: https://github.com/hamsinibanka

---

## ⭐ Project Status

- Core application: Completed
- RAG integration: Completed
- Local LLM integration: Completed
- Analytics dashboard: Completed
- Performance dashboard: Completed
- Automated evaluation: Completed
- PDF report generation: Completed
- Persistent chat history: Completed
- GitHub documentation: Completed

---

**CyberIntel AI | Artificial Intelligence | Cybersecurity | RAG | Local LLM**
