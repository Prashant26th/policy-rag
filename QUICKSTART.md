# 🚀 Quick Start Guide - RAG Chat UI

## Installation

### 1. Install Dependencies
```powershell
uv pip install -r requirements.txt
```

### 2. Set Up Environment Variables
```powershell
# Copy the example file
Copy-Item .env.example .env

# Edit .env and add your Groq API key
# Get your API key from: https://console.groq.com/keys
```

### 3. Prepare Your Data
Place your documents in the `data/` folder:
- **PDF files** - `data/pdf/` or `data/` (supports PDFs)
- **Text files** - `data/` (TXT files)
- **CSV files** - `data/` (CSV files)
- **Excel files** - `data/` (XLSX files)
- **Word files** - `data/` (DOCX files)
- **JSON files** - `data/` (JSON files)

## Running the Application

### Using Streamlit (Recommended - ChatGPT-like UI)
```powershell
streamlit run streamlit_app.py
```
This opens a browser with a ChatGPT-style chat interface where you can:
- Ask questions about your documents
- View source documents used for answers
- Adjust settings (number of sources, models)
- Clear conversation history

**Features:**
- 💬 Chat-style interface
- 📚 View source documents
- ⚙️ Adjustable settings
- 🗑️ Clear history button
- 💡 Example queries

### Using Python Script
```powershell
python app.py
```
This runs the basic example script.

## Project Structure

```
├── streamlit_app.py         # ChatGPT-like UI (NEW)
├── app.py                   # Basic example
├── requirements.txt         # Python dependencies
├── .env.example             # Environment template
├── data/                    # Your documents folder
│   ├── pdf/                 # PDF documents
│   └── ...                  # Other supported formats
├── faiss_store/             # Vector store (auto-created)
│   ├── faiss.index         # FAISS index
│   └── metadata.pkl        # Document metadata
└── src/
    ├── data_loader.py       # Document loading
    ├── embedding.py         # Document chunking & embedding
    ├── vectorstore.py       # FAISS vector store
    └── search.py            # RAG search & summarization
```

## How It Works

1. **Document Loading** - Loads all documents from the `data/` folder
2. **Chunking** - Splits large documents into smaller chunks
3. **Embedding** - Converts text to embeddings using Sentence Transformers
4. **Indexing** - Stores embeddings in FAISS vector store
5. **Query Processing** - When you ask a question:
   - Embeds your query
   - Searches FAISS for relevant documents
   - Uses Groq LLM to generate an answer based on retrieved documents
   - Shows you the answer and source documents

## Configuration

### Embedding Model Options
- `all-MiniLM-L6-v2` (default) - Fast, good for general use
- `all-mpnet-base-v2` - Higher quality, slower

### LLM Model Options (via Groq)
- `gemma2-9b-it` (default) - Fast, good quality
- `mixtral-8x7b-32768` - More powerful
- `llama2-70b-4096` - Larger model

### Adjust in Streamlit UI
- Use the sidebar sliders and dropdowns to adjust settings in real-time

## Troubleshooting

### "No GROQ_API_KEY found"
Make sure your `.env` file has `GROQ_API_KEY` set. Get it from https://console.groq.com/keys

### "No documents found"
Check that your documents are in the `data/` folder. The app will create the vector store on first run.

### Slow performance
- Reduce the number of documents in the query results (sidebar slider)
- Use a smaller embedding model
- Use a faster LLM model

## Building the Vector Store

The vector store is automatically built on first run. To rebuild it:
```powershell
# Delete the old store
Remove-Item -Recurse -Force faiss_store

# Run the app again to rebuild
streamlit run streamlit_app.py
```

## Next Steps

- Modify `streamlit_app.py` to add custom styling
- Integrate additional document loaders
- Add conversation memory (currently stores in-session only)
- Deploy using Streamlit Cloud or Docker
