"""
Initialize the RAG system by building the vector store from documents.
Run this script once before using the Streamlit app.
"""

import os
import sys
from pathlib import Path
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Add src to path
sys.path.insert(0, str(Path(__file__).parent))

def main():
    print("=" * 60)
    print("🔨 RAG System Initialization")
    print("=" * 60)
    print()
    
    # Check for documents
    data_dir = Path("data")
    if not data_dir.exists():
        print("❌ Error: 'data' folder not found!")
        print("   Please create a 'data' folder and add your documents.")
        return False
    
    # List documents
    pdf_files = list(data_dir.glob("**/*.pdf"))
    txt_files = list(data_dir.glob("**/*.txt"))
    csv_files = list(data_dir.glob("**/*.csv"))
    
    total_docs = len(pdf_files) + len(txt_files) + len(csv_files)
    
    if total_docs == 0:
        print("❌ Error: No documents found in 'data' folder!")
        print("   Please add PDF, TXT, or CSV files to the 'data' folder.")
        return False
    
    print(f"✅ Found {total_docs} documents:")
    print(f"   - PDFs: {len(pdf_files)}")
    print(f"   - TXT files: {len(txt_files)}")
    print(f"   - CSV files: {len(csv_files)}")
    print()
    
    # Check API key
    api_key = os.getenv("GROQ_API_KEY")
    if not api_key or api_key == "your_groq_api_key_here":
        print("❌ Error: GROQ_API_KEY not set in .env file!")
        print("   Get your key from: https://console.groq.com/keys")
        print("   Then update your .env file")
        return False
    
    print(f"✅ GROQ_API_KEY is set")
    print()
    
    # Build vector store
    print("🔄 Building vector store...")
    print("   This may take several minutes on first run...")
    print()
    
    try:
        from src.data_loader import load_all_documents
        from src.vectorstore import FaissVectorStore
        
        # Load documents
        print("📚 Loading documents...")
        docs = load_all_documents("data")
        print(f"✅ Loaded {len(docs)} document chunks")
        print()
        
        # Build vector store
        print("🔄 Building FAISS index...")
        store = FaissVectorStore("faiss_store")
        store.build_from_documents(docs)
        print("✅ Vector store built successfully!")
        print()
        
        print("=" * 60)
        print("✅ RAG System initialized successfully!")
        print("=" * 60)
        print()
        print("Next step: Run the Streamlit app")
        print("   streamlit run streamlit_app.py")
        print()
        
        return True
        
    except Exception as e:
        print()
        print("=" * 60)
        print(f"❌ Error building vector store: {str(e)}")
        print("=" * 60)
        print()
        print("Troubleshooting:")
        print("1. Make sure all dependencies are installed:")
        print("   uv pip install -r requirements.txt")
        print()
        print("2. Check your .env file has GROQ_API_KEY")
        print()
        print("3. Make sure you have PDF files in data/pdf/ folder")
        print()
        print(f"Full error:\n{e}")
        return False

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
