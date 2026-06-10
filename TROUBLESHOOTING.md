# 🔧 Troubleshooting Guide - RAG Chat UI

## Issue: Blank Page with Only Stop & Deploy Buttons

### What This Means
The Streamlit app is running but the interface isn't loading. This usually happens when:
1. The RAG system is failing to initialize
2. The vector store (FAISS) hasn't been built yet
3. There's a Python error in the app
4. Documents haven't been added to the `data/` folder

### Solution Steps

#### Step 1: Initialize the Vector Store
First, build the FAISS vector store from your documents:

```powershell
python init_rag.py
```

This script will:
- ✅ Check if documents exist in the `data/` folder
- ✅ Check if GROQ_API_KEY is set
- ✅ Build the vector store from documents
- ✅ Show you any errors that occur

**Expected Output:**
```
============================================================
🔨 RAG System Initialization
============================================================

✅ Found 1 documents:
   - PDFs: 1
   - TXT files: 0
   - CSV files: 0

✅ GROQ_API_KEY is set

🔄 Building vector store...
   This may take several minutes on first run...

📚 Loading documents...
✅ Loaded 42 document chunks

🔄 Building FAISS index...
✅ Vector store built successfully!

============================================================
✅ RAG System initialized successfully!
============================================================
```

#### Step 2: Check Your .env File
Make sure you have a `.env` file (not just `.env.example`):

```powershell
# Create .env if it doesn't exist
Copy-Item .env.example .env
```

Edit `.env` and add your GROQ API key:
```
GROQ_API_KEY=gsk_your_actual_key_here
```

**Important:** Get your API key from https://console.groq.com/keys

#### Step 3: Verify Documents
Make sure you have documents in the `data/` folder:

```powershell
# Check if data folder has PDFs
Get-ChildItem -Recurse data/*.pdf

# Should show at least one PDF file
```

If no documents are found, add PDF files to:
- `data/pdf/` - for PDF files
- `data/` - for TXT, CSV, or other supported formats

#### Step 4: Restart the Streamlit App
Once the vector store is built, restart the app:

```powershell
# Kill the current app (Ctrl+C in the terminal)

# Run it again
streamlit run streamlit_app.py
```

## Issue: "GROQ_API_KEY environment variable is not set"

### Solution:
1. Create a `.env` file from `.env.example`:
   ```powershell
   Copy-Item .env.example .env
   ```

2. Edit `.env` and add your API key:
   ```
   GROQ_API_KEY=gsk_your_key_here
   ```

3. Make sure there are NO quotes around the key:
   ```
   # ❌ WRONG
   GROQ_API_KEY='gsk_...'

   # ✅ CORRECT
   GROQ_API_KEY=gsk_...
   ```

## Issue: "No documents found" or "faiss_store not found"

### Solution:
1. Add PDF files to the `data/` folder
2. Run the initialization script:
   ```powershell
   python init_rag.py
   ```

## Issue: "pyproject.toml found" error with uv

### Solution:
The system automatically created a `pyproject.toml` file. Just reinstall dependencies:

```powershell
uv pip install -r requirements.txt
```

## Issue: Slow Performance

### Solutions:
1. **Reduce source count** - In the sidebar, lower the slider from 5 to 3
2. **Use faster models** - Select:
   - Embedding: `all-MiniLM-L6-v2`
   - LLM: `gemma2-9b-it`
3. **Check internet** - Groq API calls need stable connection

## Issue: App Crashes When Asking Questions

### Common Causes & Solutions:

**API Rate Limit:**
- Wait a few seconds between questions
- Groq has rate limits on free tier

**Out of Memory:**
- Restart the app
- Close other applications

**Document Error:**
- Try asking a different question
- Rebuild the vector store: `python init_rag.py`

## Issue: "No such file or directory" errors

### Solution:
```powershell
# Make sure you're in the right directory
cd C:\Users\hp\Downloads\RAG-Tutorials-main\RAG-Tutorials-main

# Then run
python init_rag.py
```

## Diagnostic Commands

### Check if dependencies are installed:
```powershell
pip list | grep -E "streamlit|langchain|faiss|sentence-transformers"
```

### Check if .env file exists:
```powershell
Test-Path .env
```

### List documents:
```powershell
Get-ChildItem -Recurse data/
```

### Check if vector store exists:
```powershell
Test-Path faiss_store/faiss.index
```

### See detailed error messages:
Look in the terminal where you ran `streamlit run streamlit_app.py`

## Step-by-Step Recovery

If the app is completely broken, follow these steps:

```powershell
# 1. Stop the app (Ctrl+C)

# 2. Reinstall dependencies
uv pip install -r requirements.txt

# 3. Delete the vector store (forces rebuild)
Remove-Item -Recurse -Force faiss_store

# 4. Initialize the system
python init_rag.py

# 5. Start the app
streamlit run streamlit_app.py
```

## Getting Help

If you're still having issues:

1. **Check the terminal output** - Look for error messages
2. **Run init_rag.py** - It provides detailed diagnostics
3. **Delete faiss_store folder** - Forces a rebuild
4. **Make sure documents are in data/ folder** - Most common issue

## Common Messages & What They Mean

| Message | Meaning | Solution |
|---------|---------|----------|
| "🔄 Initializing RAG system..." | System is building vector store | Wait - this is normal on first run |
| "⏳ RAG system is initializing..." | Still waiting for startup | Refresh the page, wait a moment |
| "❌ Error initializing RAG system" | Something failed during init | Check .env and run `python init_rag.py` |
| "No documents found" | No PDFs in data/ folder | Add PDFs to data/ folder |
| "GROQ_API_KEY not set" | Missing API key | Edit .env file |

## Success Indicators

✅ **You'll know everything is working when:**
1. You see the title "🤖 RAG Chat Assistant"
2. Input box appears at the bottom
3. Settings sidebar shows on the left
4. You can type and get responses
5. "View Sources" button shows relevant documents

That's it! You're ready to use the RAG Chat!
