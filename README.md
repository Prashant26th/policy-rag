# 🤖 RAG-Tutorials - Retrieval-Augmented Generation System

A comprehensive tutorial and implementation of **Retrieval-Augmented Generation (RAG)** with multiple interfaces:
- 💬 **ChatGPT-like UI** (Streamlit web app)
- 🐍 **Python CLI** (command-line interface)
- 📓 **Jupyter Notebooks** (educational tutorials)

Query your documents using natural language and get AI-powered answers with source citations!

---

## 📋 Prerequisites

- **Python 3.8+** (tested on Python 3.11)
- **pip** or **uv** package manager
- **API Keys** (choose one):
  - [Groq API Key](https://console.groq.com/keys) (FREE - recommended)
  - [OpenAI API Key](https://platform.openai.com/api-keys) (paid)

---

## ⚡ Quick Setup (2 minutes)

### 1. Install Dependencies

Using **uv** (fast):
```bash
uv pip install -r requirements.txt
```

Or using **pip**:
```bash
pip install -r requirements.txt
```

Or on **Windows PowerShell**:
```powershell
python -m pip install -r requirements.txt
```

### 2. Configure Environment

Copy the template and add your API key:
```bash
# On Windows
Copy-Item .env.example .env

# On Mac/Linux
cp .env.example .env
```

Then edit `.env` and add your API key:
```ini
GROQ_API_KEY=your_groq_key_here
# or
OPENAI_API_KEY=your_openai_key_here
```

### 3. Add Your Documents

Place files in the `data/` folder:
```
data/
├── documents.pdf          # PDF files
├── article.txt            # Text files
├── dataset.csv            # CSV files
└── spreadsheet.xlsx       # Excel files
```

**Supported formats:** PDF, TXT, CSV, Excel (XLSX), Word (DOCX), JSON

---

## 🚀 Running the Applications

### **Option 1: ChatGPT-like Web UI (Recommended)**

Start the Streamlit web application:

**Windows PowerShell:**
```powershell
streamlit run streamlit_app.py
```

**Mac/Linux/WSL:**
```bash
streamlit run streamlit_app.py
```

**With custom settings:**
```bash
streamlit run streamlit_app.py --logger.level=debug
```

**Access the app:**
- Local: http://localhost:8501
- Network: http://192.168.1.x:8501 (check sidebar for IP)

**Default Configuration:**
- 🤖 **LLM Provider:** Groq (free)
- 🚀 **Model:** llama-3.1-70b-versatile (optimized for RAG)
- ⚡ **Speed:** Fast inference
- 💰 **Cost:** Free (no billing required)

**Features:**
- 💬 Interactive chat interface
- 📚 View source documents inline
- 🎛️ Adjust retrieval settings (number of documents)
- 🗑️ Clear conversation history
- 🌍 Access from any network device

---

### **Option 2: Python CLI (Simple & Fast)**

Run the command-line version:

**Windows PowerShell:**
```powershell
python app.py
```

**Mac/Linux/WSL:**
```bash
python app.py
```

**What it does:**
- Loads documents from `data/` folder
- Asks a sample query: "What is attention mechanism?"
- Returns AI-generated answer with sources
- Exits (non-interactive)

---

### **Option 3: Jupyter Notebooks (Learning)**

Launch Jupyter to explore tutorials:

```bash
jupyter notebook
```

Then open one of these notebooks:

| Notebook | Purpose |
|----------|---------|
| `1-rag_evaluation.ipynb` | Evaluate RAG system performance |
| `PageIndex_Vectorless_RAG_CrashCourse (1).ipynb` | Vectorless RAG techniques |
| `typesense.ipynb` | Using Typesense search engine |
| `notebook/document.ipynb` | Document processing tutorial |
| `notebook/pdf_loader.ipynb` | PDF loading techniques |
| `agenticrag/1-agenticrag.ipynb` | Agentic RAG patterns |

---

## 🔧 Advanced Commands

### Build Vector Store Manually

If you need to rebuild the FAISS index:

```bash
python build_vectorstore.py
```

### Test Module Imports

Verify all dependencies are installed:

```bash
python test_imports.py
```

### Run Setup Script

**Windows:**
```powershell
.\setup.bat
```

**Mac/Linux:**
```bash
bash setup.sh
```

---

## 📁 Project Structure

```
RAG-Tutorials/
├── 📄 README.md                          # This file
├── ⚙️ QUICKSTART.md                       # Quick start guide
├── 🐛 TROUBLESHOOTING.md                  # Common issues & fixes
├── 📖 UI_DOCUMENTATION.md                # Streamlit UI details
│
├── 🎯 streamlit_app.py                   # ⭐ Main ChatGPT-like UI
├── 🐍 app.py                             # CLI version
├── 🔨 build_vectorstore.py               # Vector store builder
│
├── 📓 Notebooks (Educational)
│   ├── 1-rag_evaluation.ipynb
│   ├── PageIndex_Vectorless_RAG_CrashCourse (1).ipynb
│   ├── typesense.ipynb
│   ├── agenticrag/1-agenticrag.ipynb
│   └── notebook/*.ipynb
│
├── 📚 data/                              # Your documents (add here)
│   ├── pdf/
│   ├── sample.txt
│   └── books.jsonl
│
├── 🔍 faiss_store/                       # Vector store (auto-created)
│   ├── faiss.index
│   └── metadata.pkl
│
├── 🛠️ src/                               # Core RAG modules
│   ├── __init__.py
│   ├── data_loader.py                   # Load & parse documents
│   ├── embedding.py                     # Chunking & embeddings
│   ├── vectorstore.py                   # FAISS operations
│   └── search.py                        # RAG pipeline
│
├── ⚙️ Configuration Files
│   ├── requirements.txt                 # Python dependencies
│   ├── pyproject.toml                   # Project metadata
│   ├── .env.example                     # API key template
│   ├── setup.bat                        # Windows setup
│   └── setup.sh                         # Mac/Linux setup
│
└── 📋 Other
    ├── LICENSE
    ├── uv.lock
    ├── test_imports.py
    └── test_imports_simple.py
```

---

## 🎯 How It Works

### RAG Pipeline:

```
1. Document Loading
   └─ Load PDFs, TXT, CSV, Excel, etc.

2. Text Chunking
   └─ Split into 1000-char chunks (200-char overlap)

3. Embedding Generation
   └─ Convert chunks to vectors (all-MiniLM-L6-v2 or all-mpnet-base-v2)

4. Vector Storage
   └─ Store embeddings in FAISS index

5. Query Processing
   ├─ Embed user question
   ├─ Find similar documents (FAISS search)
   ├─ Retrieve top-K results
   └─ Pass to LLM for answer generation

6. Response Generation
   └─ LLM generates answer with source citations
```

---

## 🔌 API Providers

### **Groq (Recommended - FREE)**
- ✅ No credit card required
- ✅ Fast inference
- ✅ Great for development
- Models: Mixtral, Llama 3.1, Llama 2

**Get API Key:** https://console.groq.com/keys

### **OpenAI (Paid)**
- 💰 Requires billing
- ✅ Most capable models
- Models: GPT-4, GPT-4 Turbo, GPT-3.5

**Get API Key:** https://platform.openai.com/api-keys

---

## 🐛 Troubleshooting

Common issues and solutions:

| Issue | Solution |
|-------|----------|
| "ModuleNotFoundError" | Run: `pip install -r requirements.txt` |
| "No such file: .env" | Run: `Copy-Item .env.example .env` |
| Port 8501 already in use | Run: `streamlit run streamlit_app.py --server.port=8502` |
| API quota exceeded | Switch provider in UI or add billing |
| Documents not loading | Ensure files are in `data/` folder and format supported |
| Slow first query | First run builds FAISS index (1-3 min), subsequent queries are fast |

**For detailed troubleshooting:** See [TROUBLESHOOTING.md](TROUBLESHOOTING.md)

---

## 📚 Documentation

- **[QUICKSTART.md](QUICKSTART.md)** - 2-minute setup guide
- **[UI_DOCUMENTATION.md](UI_DOCUMENTATION.md)** - Streamlit UI features
- **[TROUBLESHOOTING.md](TROUBLESHOOTING.md)** - Common issues & fixes

---

## 🎓 Learning Resources

- [RAG Fundamentals](https://docs.llamaindex.ai/en/stable/use_cases/q_and_a/)
- [FAISS Vector Search](https://github.com/facebookresearch/faiss)
- [LangChain RAG](https://python.langchain.com/docs/use_cases/question_answering/)
- [Groq API Docs](https://console.groq.com/docs)
- [OpenAI API Docs](https://platform.openai.com/docs)

---

## 📝 License

See [LICENSE](LICENSE) file for details.

---

## 💡 Tips & Best Practices

1. **Groq is pre-configured** - No API keys needed (just set `GROQ_API_KEY` in .env)
2. **llama-3.1-70b-versatile is the default model** - Optimized for retrieval-augmented generation
3. **Upload small PDFs first** - Test with 10-50 pages before large documents
4. **Adjust `top_k` in UI** - Higher values = more context but slower (default: 5)
5. **Use clear questions** - "What is X?" works better than vague queries
6. **Check source documents** - Always verify the sources in the UI
7. **Clear history between sessions** - Click the trash icon to reset

---

## 🤝 Contributing

Found a bug or want to improve? Feel free to submit issues and PRs!

---

**Built with ❤️ using LangChain, FAISS, Streamlit, and LLMs**