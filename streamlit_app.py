import streamlit as st
import os
import sys
import importlib
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Page configuration
st.set_page_config(
    page_title="RAG Chat Assistant",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling
st.markdown("""
    <style>
    .main {
        max-width: 1000px;
        margin: 0 auto;
    }
    .chat-message {
        padding: 1rem;
        margin-bottom: 1rem;
        border-radius: 0.5rem;
    }
    .chat-message.user {
        background-color: #e3f2fd;
        border-left: 4px solid #2196F3;
    }
    .chat-message.assistant {
        background-color: #f5f5f5;
        border-left: 4px solid #4CAF50;
    }
    .chat-message.system {
        background-color: #fff3e0;
        border-left: 4px solid #FF9800;
    }
    .source-text {
        font-size: 0.85rem;
        color: #666;
        margin-top: 0.5rem;
        padding: 0.5rem;
        background-color: #f9f9f9;
        border-radius: 0.25rem;
    }
    </style>
""", unsafe_allow_html=True)

# Initialize session state
if "rag_search" not in st.session_state:
    st.session_state.rag_search = None
    st.session_state.loading_rag = True
    st.session_state.rag_error = None
    st.session_state.init_attempted = False

if "messages" not in st.session_state:
    st.session_state.messages = []

if "sources" not in st.session_state:
    st.session_state.sources = {}

# Main chat interface - Show title first
st.title("🤖 RAG Chat Assistant")
st.markdown("*Powered by FAISS, Sentence Transformers, and Groq LLM*")

# Sidebar for settings
with st.sidebar:
    st.title("⚙️ Settings")
    
    top_k = st.slider(
        "Number of relevant documents",
        min_value=1,
        max_value=10,
        value=5,
        help="How many relevant documents to retrieve for context"
    )
    
    embedding_model = st.selectbox(
        "Embedding Model",
        ["all-MiniLM-L6-v2", "all-mpnet-base-v2"],
        help="Model used for embedding documents and queries"
    )
    
    st.divider()
    
    llm_provider = "groq"
    llm_model = "meta-llama/llama-4-scout-17b-16e-instruct"

    st.markdown("### ⚙️ LLM Configuration")
    st.info("🚀 **Using Groq (Llama 4 Scout)**\n\nMeta's Llama 4 Scout via Groq API — fast and optimized for RAG tasks!")
    
    # Initialize RAG system - only try once per session to avoid repeated errors
    if st.session_state.loading_rag and not st.session_state.init_attempted:
        status_placeholder = st.empty()
        status_placeholder.info("🔄 Initializing RAG system...\n\nThis may take 1-3 minutes on first run.")
        st.session_state.init_attempted = True
        
        try:
            # Use a longer timeout by wrapping the import in a function
            import timeout_decorator
        except:
            # If timeout_decorator is not available, use try-except with the import directly
            pass
        
        try:
            # Attempt import with a message
            with st.spinner("⏳ Loading modules (this may take a moment)..."):
                # Force reload of modules to bypass caching
                if 'src.vectorstore' in sys.modules:
                    importlib.reload(sys.modules['src.vectorstore'])
                if 'src.embedding' in sys.modules:
                    importlib.reload(sys.modules['src.embedding'])
                if 'src.search' in sys.modules:
                    importlib.reload(sys.modules['src.search'])
                
                from src.search import RAGSearch
                
                st.session_state.rag_search = RAGSearch(
                    persist_dir="faiss_store",
                    embedding_model=embedding_model,
                    llm_provider=llm_provider,
                    llm_model=llm_model
                )
            st.session_state.loading_rag = False
            st.session_state.rag_error = None
            status_placeholder.success("✅ RAG system ready!")
        except ModuleNotFoundError as e:
            error_msg = str(e)
            st.session_state.rag_error = error_msg
            st.session_state.loading_rag = False
            status_placeholder.error(f"❌ Module Error: {error_msg}")
        except ImportError as e:
            error_msg = str(e)
            st.session_state.rag_error = error_msg
            st.session_state.loading_rag = False
            status_placeholder.error(f"❌ Import Error: {error_msg}")
        except Exception as e:
            error_msg = str(e)
            st.session_state.rag_error = error_msg
            st.session_state.loading_rag = False
            # Check if it's a timeout or network-related error
            if "timeout" in error_msg.lower() or "connection" in error_msg.lower():
                status_placeholder.error(f"❌ Network/Timeout Error: System took too long to initialize")
            elif "api" in error_msg.lower() or "key" in error_msg.lower():
                status_placeholder.error(f"❌ API Error: {error_msg[:300]}")
            else:
                status_placeholder.error(f"❌ Error: {error_msg[:200]}")
    
    # Show error if it exists
    if st.session_state.rag_error and not st.session_state.loading_rag:
        with st.expander("📋 Detailed Error Info"):
            st.code(st.session_state.rag_error, language="python")
    
    
    # Clear conversation button
    if st.button("🗑️ Clear Conversation", use_container_width=True):
        st.session_state.messages = []
        st.session_state.sources = {}
        st.rerun()
    
    st.divider()
    st.info(
        "📖 **About this Chat**\n\n"
        "This is a RAG (Retrieval-Augmented Generation) chatbot. "
        "It retrieves relevant documents from your knowledge base and uses them to generate accurate responses."
    )

# Display conversation history
if st.session_state.messages:
    st.markdown("---")
    for i, message in enumerate(st.session_state.messages):
        if message["role"] == "user":
            st.markdown(f"""
            <div class="chat-message user">
                <b>You:</b><br>{message["content"]}
            </div>
            """, unsafe_allow_html=True)
        else:
            st.markdown(f"""
            <div class="chat-message assistant">
                <b>Assistant:</b><br>{message["content"]}
            </div>
            """, unsafe_allow_html=True)
            
            # Show sources if available
            if i in st.session_state.sources and st.session_state.sources[i]:
                with st.expander("📚 View Sources"):
                    sources = st.session_state.sources[i]
                    for j, source in enumerate(sources, 1):
                        st.markdown(f"**Source {j}:**")
                        st.text(source[:500] + "..." if len(source) > 500 else source)
    st.markdown("---")

# Input area and chat handling
if st.session_state.rag_search is not None:
    with st.form(key="chat_form", clear_on_submit=True):
        col1, col2 = st.columns([0.9, 0.1])
        with col1:
            user_input = st.text_input(
                "Ask a question...",
                placeholder="Type your question here and press Enter",
            )
        with col2:
            send_button = st.form_submit_button("Send", use_container_width=True)

    if send_button and user_input:
        # Add user message to history
        st.session_state.messages.append({
            "role": "user",
            "content": user_input
        })
        
        # Generate response
        with st.spinner("🤔 Thinking..."):
            try:
                # Get response from RAG system
                response = st.session_state.rag_search.search_and_summarize(
                    user_input,
                    top_k=top_k
                )
                
                # Store sources (retrieve them again for display)
                sources = st.session_state.rag_search.vectorstore.query(user_input, top_k=top_k)
                source_texts = [r["metadata"].get("text", "") for r in sources if r["metadata"]]
                
                # Add assistant message to history
                message_idx = len(st.session_state.messages)
                st.session_state.messages.append({
                    "role": "assistant",
                    "content": response
                })
                st.session_state.sources[message_idx] = source_texts
                
            except Exception as e:
                error_msg = f"Error processing your query: {str(e)}"
                st.session_state.messages.append({
                    "role": "assistant",
                    "content": error_msg
                })
                st.error(error_msg)
        
        st.rerun()

elif st.session_state.loading_rag:
    st.info("⏳ **RAG system is initializing...**\n\nPlease wait while we set up the system. This may take a moment on first run.")

elif st.session_state.rag_error:
    st.error("❌ **System Initialization Failed**")
    st.markdown(f"**Error:** {st.session_state.rag_error}")
    
    with st.expander("🔧 Troubleshooting Steps"):
        st.markdown("""
        1. **Check API Key**: Make sure `.env` file has `GROQ_API_KEY` set
           - Get your key from: https://console.groq.com/keys
        
        2. **Check Documents**: Make sure you have documents in the `data/` folder
           - Supported formats: PDF, TXT, CSV, XLSX, DOCX, JSON
        
        3. **Check Vector Store**: If you see "No such file or directory: 'faiss_store/...'":
           - Add documents to `data/` folder
           - Delete the `faiss_store` folder if it exists
           - Run the app again to rebuild
        
        4. **Restart Application**: Try running the app again
        """)

# Example queries section (show when no messages)
if not st.session_state.messages and st.session_state.rag_search is not None:
    st.markdown("---")
    st.subheader("💡 Try asking:")
    col1, col2, col3 = st.columns(3)
    
    example_queries = [
        "What is attention mechanism?",
        "Explain machine learning",
        "What is neural network?"
    ]
    
    with col1:
        if st.button(example_queries[0], use_container_width=True):
            st.session_state.messages.append({"role": "user", "content": example_queries[0]})
            st.rerun()
    
    with col2:
        if st.button(example_queries[1], use_container_width=True):
            st.session_state.messages.append({"role": "user", "content": example_queries[1]})
            st.rerun()
    
    with col3:
        if st.button(example_queries[2], use_container_width=True):
            st.session_state.messages.append({"role": "user", "content": example_queries[2]})
            st.rerun()
