"""
Simple vector store builder - avoids langchain-community hanging issue
Reads PDF directly and builds FAISS index
"""
import os
import sys
import pickle
import faiss
import numpy as np
from pathlib import Path
from sentence_transformers import SentenceTransformer
from dotenv import load_dotenv

load_dotenv()

def build_simple_vectorstore(pdf_path: str, output_dir: str = "faiss_store"):
    """Build a simple FAISS vector store from a PDF"""
    print("=" * 60)
    print("🔨 Simple RAG Vector Store Builder")
    print("=" * 60)
    print()
    
    if not os.path.exists(pdf_path):
        print(f"❌ PDF not found: {pdf_path}")
        return False
    
    print(f"📄 Loading PDF: {pdf_path}")
    
    try:
        from pypdf import PdfReader
        print("✅ Using pypdf library to read PDF")
    except:
        try:
            from PyPDF2 import PdfReader
            print("✅ Using PyPDF2 library to read PDF")
        except:
            print("❌ Neither pypdf nor PyPDF2 found. Install with: pip install pypdf")
            return False
    
    # Extract text from PDF
    try:
        pdf = PdfReader(pdf_path)
        documents = []
        for page_num, page in enumerate(pdf.pages):
            text = page.extract_text()
            if text:
                documents.append({
                    "text": text,
                    "page": page_num + 1,
                    "source": os.path.basename(pdf_path)
                })
        
        print(f"✅ Extracted text from {len(documents)} pages")
        
    except Exception as e:
        print(f"❌ Error reading PDF: {e}")
        return False
    
    if not documents:
        print("❌ No text extracted from PDF")
        return False
    
    # Split text into chunks
    print()
    print("✂️  Splitting text into chunks...")
    
    chunk_size = 1000
    chunk_overlap = 200
    chunks = []
    
    for doc in documents:
        text = doc["text"]
        # Simple chunking
        for i in range(0, len(text), chunk_size - chunk_overlap):
            chunk = text[i:i + chunk_size]
            if chunk.strip():
                chunks.append({
                    "text": chunk,
                    "page": doc["page"],
                    "source": doc["source"]
                })
    
    print(f"✅ Created {len(chunks)} text chunks")
    print()
    
    # Create embeddings
    print("🧠 Creating embeddings...")
    model_name = "all-MiniLM-L6-v2"
    try:
        model = SentenceTransformer(model_name)
        print(f"✅ Loaded embedding model: {model_name}")
    except Exception as e:
        print(f"❌ Error loading embedding model: {e}")
        return False
    
    try:
        texts = [c["text"] for c in chunks]
        embeddings = model.encode(texts, show_progress_bar=True)
        embeddings = np.array(embeddings).astype('float32')
        print(f"✅ Created embeddings with shape: {embeddings.shape}")
    except Exception as e:
        print(f"❌ Error creating embeddings: {e}")
        return False
    
    # Build FAISS index
    print()
    print("🗂️  Building FAISS index...")
    
    try:
        dim = embeddings.shape[1]
        index = faiss.IndexFlatL2(dim)
        index.add(embeddings)
        print(f"✅ Built FAISS index with {len(embeddings)} vectors")
    except Exception as e:
        print(f"❌ Error building FAISS index: {e}")
        return False
    
    # Save vectorstore
    print()
    print("💾 Saving vector store...")
    
    try:
        os.makedirs(output_dir, exist_ok=True)
        
        faiss_path = os.path.join(output_dir, "faiss.index")
        meta_path = os.path.join(output_dir, "metadata.pkl")
        
        faiss.write_index(index, faiss_path)
        with open(meta_path, "wb") as f:
            pickle.dump(chunks, f)
        
        print(f"✅ Saved FAISS index to: {faiss_path}")
        print(f"✅ Saved metadata to: {meta_path}")
        
    except Exception as e:
        print(f"❌ Error saving vector store: {e}")
        return False
    
    print()
    print("=" * 60)
    print("✅ Vector store built successfully!")
    print("=" * 60)
    return True

if __name__ == "__main__":
    pdf_path = "data/pdf/berklee-online-songwriting-handbook.pdf"
    
    if os.path.exists(pdf_path):
        success = build_simple_vectorstore(pdf_path)
        sys.exit(0 if success else 1)
    else:
        print(f"❌ PDF not found at: {pdf_path}")
        print("   Check that the PDF is in the data/pdf/ folder")
        sys.exit(1)
