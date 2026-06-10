# 🎨 RAG Chat UI Documentation

## Overview

The RAG Chat UI is a Streamlit-based web application that provides a ChatGPT-like interface for interacting with your RAG (Retrieval-Augmented Generation) system. Users can ask questions about their documents, and the system will retrieve relevant passages and generate accurate answers.

## Features

### 💬 Chat Interface
- **Conversation History** - View your entire conversation with the AI
- **Message Styling** - Color-coded messages (blue for user, gray for assistant)
- **Streaming Responses** - Get responses in real-time
- **Clear History** - One-click button to start a new conversation

### 📚 Source Documents
- **View Sources** - Click "View Sources" to see the documents used to generate each answer
- **Document Preview** - See up to 500 characters of relevant passages
- **Source Count** - Adjust how many documents to retrieve (1-10)

### ⚙️ Settings Panel
Located in the left sidebar, includes:
- **Embedding Model Selection** - Choose between different embedding models
- **LLM Model Selection** - Select from multiple Groq LLM models
- **Source Count Slider** - Adjust number of relevant documents (1-10)
- **RAG System Status** - Shows initialization progress

### 💡 Example Queries
Quick-start buttons for common questions (visible on first load)

## UI Components Explained

### Top Bar
```
🤖 RAG Chat Assistant
*Powered by FAISS, Sentence Transformers, and Groq LLM*
```
Shows the application title and tech stack

### Sidebar (Left)
- **Settings Section** - All configuration options
- **Status Indicators** - Real-time feedback during initialization
- **Clear Conversation Button** - Reset chat history
- **Information Panel** - Quick tips about the system

### Main Chat Area
- **Conversation Display** - Messages with timestamps and styling
- **Source Viewer** - Expandable section showing retrieved documents
- **Input Box** - Text field to type your question
- **Send Button** - Submit your question

## How to Use

### 1. **Start the Application**
```powershell
streamlit run streamlit_app.py
```

### 2. **Wait for Initialization**
The sidebar will show "🔄 Initializing RAG system..." with a progress indicator

### 3. **Ask a Question**
- Type your question in the input box at the bottom
- Press Enter or click the Send button
- Wait for the response (marked with 🤔 Thinking...)

### 4. **View Sources**
- Click on "📚 View Sources" under any assistant response
- See the relevant passages used to answer your question

### 5. **Adjust Settings**
- Use the sidebar sliders to change:
  - Number of source documents
  - Embedding model
  - LLM model
- Changes apply to new queries

### 6. **Clear History**
- Click "🗑️ Clear Conversation" to start fresh
- This clears all messages and sources

## Configuration Options

### Embedding Models
| Model | Speed | Quality | Best For |
|-------|-------|---------|----------|
| `all-MiniLM-L6-v2` | Fast | Good | General use (default) |
| `all-mpnet-base-v2` | Medium | Excellent | Better quality needed |

### LLM Models (via Groq)
| Model | Speed | Quality | Best For |
|-------|-------|---------|----------|
| `gemma2-9b-it` | Fast | Good | Quick responses (default) |
| `mixtral-8x7b-32768` | Medium | Very Good | Balanced |
| `llama2-70b-4096` | Slower | Best | Complex questions |

### Source Count
- **Minimum (1)** - Fastest, least context
- **Default (5)** - Balanced speed and quality
- **Maximum (10)** - Most context, slowest

## User Interface Flow

```
┌─────────────────────────────────────────┐
│  🤖 RAG Chat Assistant                  │
│  Settings | Top Bar                     │
├─────────────────────────────────────────┤
│  📝 Previous Messages                   │
│  👤 User: "What is attention?"          │
│  🤖 Assistant: "Attention is..."        │
│     📚 View Sources [Expandable]        │
│                                         │
│  👤 User: "Explain transformers"        │
│  🤖 Assistant: "Transformers are..."    │
│     📚 View Sources [Expandable]        │
├─────────────────────────────────────────┤
│  [Text Input Box]             [Send]    │
└─────────────────────────────────────────┘

LEFT SIDEBAR:
┌─────────────────────┐
│ ⚙️ Settings         │
│ • Embeddings        │
│ • LLM Model         │
│ • Source Count      │
│                     │
│ 🔄 Status           │
│ ✅ System Ready     │
│                     │
│ [Clear Conversation]│
│                     │
│ 📖 About this Chat  │
└─────────────────────┘
```

## Keyboard Shortcuts

| Shortcut | Action |
|----------|--------|
| `Enter` | Send message |
| `Ctrl+L` (Cmd+L on Mac) | Clear input |

## Styling & Colors

### Message Colors
- **User Messages** - Light blue (#e3f2fd) with blue border
- **Assistant Messages** - Light gray (#f5f5f5) with green border
- **System Messages** - Light orange (#fff3e0) with orange border
- **Source Text** - Very light gray (#f9f9f9)

## Error Handling

### Common Errors

**"GROQ_API_KEY environment variable is not set"**
- Solution: Edit `.env` file and add your Groq API key

**"No documents found in vector store"**
- Solution: Add documents to `data/` folder and rebuild the vector store

**"Failed to initialize RAG system"**
- Solution: Check API key and ensure dependencies are installed

### Error Display
Errors appear as red alert boxes with 🔴 icon and explanation

## Performance Tips

### Optimize for Speed
1. Reduce source count slider (set to 3-5)
2. Use `gemma2-9b-it` model
3. Use `all-MiniLM-L6-v2` embedding model

### Optimize for Quality
1. Increase source count (set to 7-10)
2. Use `mixtral-8x7b-32768` or `llama2-70b-4096`
3. Use `all-mpnet-base-v2` embedding model

## Session Management

### What's Stored in Session
- Chat history (messages and responses)
- Source documents for each response
- Current settings (model choices)
- RAG system instance

### What's NOT Stored
- Conversation history persists only during one session
- Closing the browser or refreshing clears history
- Use the "Clear Conversation" button to manually reset

## Troubleshooting

### UI Not Loading
1. Check if Streamlit is installed: `pip list | grep streamlit`
2. Verify Python version: `python --version` (3.8+)
3. Run again: `streamlit run streamlit_app.py`

### Responses Are Slow
1. Check network connection
2. Reduce source count
3. Try a faster LLM model
4. Check Groq API status

### Sources Not Showing
1. Ensure documents are properly loaded
2. Rebuild vector store
3. Check that `data/` folder has documents

## Customization

### Change Welcome Message
Edit `streamlit_app.py`, find the sidebar info section:
```python
st.info(
    "📖 **About this Chat**\n\n"
    "Your custom message here..."
)
```

### Change Colors
Edit the CSS in the markdown section at the top of `streamlit_app.py`

### Add New Example Queries
Modify the example queries section near the bottom:
```python
example_queries = [
    "Your query 1",
    "Your query 2",
    "Your query 3"
]
```

### Modify Layout
- Change `layout="wide"` to `layout="centered"` in `st.set_page_config()`
- Adjust sidebar width or position

## Deployment

### Local Deployment
```powershell
streamlit run streamlit_app.py
# Access at http://localhost:8501
```

### Remote Deployment (Streamlit Cloud)
1. Push code to GitHub
2. Go to https://streamlit.io/cloud
3. Deploy directly from GitHub repository

### Docker Deployment
Create a `Dockerfile`:
```dockerfile
FROM python:3.11-slim
WORKDIR /app
COPY . .
RUN pip install -r requirements.txt
CMD ["streamlit", "run", "streamlit_app.py"]
```

Run with:
```bash
docker build -t rag-chat .
docker run -p 8501:8501 rag-chat
```

## Support & Contributing

For issues or suggestions, please open an issue on the GitHub repository.

## License

See LICENSE file in the project root.
