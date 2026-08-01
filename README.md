# 🤖 Multi-Agent Research Assistant

An AI-powered **Multi-Agent Research Assistant** that generates professional research reports by combining **Hybrid Retrieval-Augmented Generation (RAG)** with **live web search** and **uploaded PDF knowledge**.

The application uses multiple AI agents to plan, retrieve, analyze, and generate structured research reports in Markdown and PDF formats.

---

## 🌐 Live Demo

🔗 https://multi-agent-research-assistant-mca2gv3oybh4fq5mbdc6em.streamlit.app/

---

## 📂 GitHub Repository

🔗 https://github.com/prernabagul/multi-agent-research-assistant

---

# ✨ Features

- 🤖 Multi-Agent AI Architecture
- 📄 Upload PDFs for document-based research
- 🌐 Live Web Search using DuckDuckGo
- 🧠 Hybrid RAG (PDF + Web)
- 🔍 Semantic Search using FAISS
- 📚 Sentence Transformer Embeddings
- 📝 Professional Research Report Generation
- 📥 Download Reports as Markdown
- 📄 Export Reports as PDF
- 📜 Session-based Research History
- 🎨 Clean Streamlit UI

---

# 🏗️ System Architecture

```text
                    User
                      │
                      ▼
              Streamlit Interface
                      │
        ┌─────────────┴─────────────┐
        │                           │
        ▼                           ▼
 Planner Agent              PDF Upload
        │                           │
        ▼                           ▼
 Query Expansion            RAG Pipeline
        │                           │
        ▼                           ▼
 DuckDuckGo Search      Chunking → Embeddings
        │                           │
        └─────────────┬─────────────┘
                      ▼
             Research Agent
                      │
                      ▼
           Gemini 2.5 Flash
                      │
                      ▼
          Professional Research Report
                      │
        ┌─────────────┴─────────────┐
        ▼                           ▼
 Markdown Download          PDF Download
```

---

# ⚙️ Tech Stack

## Programming Language

- Python

## Framework

- Streamlit

## AI Model

- Google Gemini 2.5 Flash

## Retrieval-Augmented Generation

- FAISS
- Sentence Transformers
- all-MiniLM-L6-v2

## PDF Processing

- PyMuPDF

## Web Search

- DuckDuckGo Search

## Report Generation

- ReportLab

---

# 📂 Project Structure

```text
multi-agent-research-assistant/

│── agents/
│     ├── planner.py
│     ├── researcher.py
│     ├── writer.py
│     └── query_expander.py
│
│── retrieval/
│     ├── pdf_loader.py
│     ├── chunker.py
│     ├── embeddings.py
│     ├── vector_store.py
│     ├── retriever.py
│     └── rag.py
│
│── tools/
│     └── search_tool.py
│
│── utils/
│     ├── gemini.py
│     ├── prompts.py
│     ├── file_handler.py
│     └── pdf_generator.py
│
│── data/
│── app.py
│── requirements.txt
│── README.md
```

---

# 🚀 Installation

Clone the repository

```bash
git clone https://github.com/prernabagul/multi-agent-research-assistant.git
```

Move into the project

```bash
cd multi-agent-research-assistant
```

Create a virtual environment

```bash
python -m venv venv
```

Activate it

### Windows

```bash
venv\Scripts\activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

Create a `.env` file

```text
GEMINI_API_KEY=YOUR_API_KEY
```

Run the application

```bash
streamlit run app.py
```

---

# 💻 How It Works

1. User enters a research topic.
2. Optionally uploads a PDF.
3. Planner Agent creates a research plan.
4. Research Agent retrieves:
   - Relevant PDF content (Hybrid RAG)
   - Live Web Search results
5. Gemini generates a professional report.
6. User downloads the report as Markdown or PDF.

---

# 📈 Future Improvements

- Persistent report history (SQLite)
- Report citations
- DOCX export
- Authentication
- Multi-PDF support
- Report streaming
- Better PDF formatting

---

# 👩‍💻 Author

**Prerna Bagul**

AI Engineering Student

GitHub:
https://github.com/prernabagul

---

⭐ If you found this project useful, consider giving it a star!
