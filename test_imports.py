#!/usr/bin/env python
"""Test script to verify all imports work correctly"""

import sys
import os

print("Python version:", sys.version)
print("Current directory:", os.getcwd())
print("Python path:", sys.path)
print()

try:
    print("Testing import: from src.data_loader import load_all_documents")
    from src.data_loader import load_all_documents
    print("✅ SUCCESS: src.data_loader imported")
except Exception as e:
    print(f"❌ FAILED: {e}")
    sys.exit(1)

try:
    print("Testing import: from src.embedding import EmbeddingPipeline")
    from src.embedding import EmbeddingPipeline
    print("✅ SUCCESS: src.embedding imported")
except Exception as e:
    print(f"❌ FAILED: {e}")
    sys.exit(1)

try:
    print("Testing import: from src.vectorstore import FaissVectorStore")
    from src.vectorstore import FaissVectorStore
    print("✅ SUCCESS: src.vectorstore imported")
except Exception as e:
    print(f"❌ FAILED: {e}")
    sys.exit(1)

try:
    print("Testing import: from src.search import RAGSearch")
    from src.search import RAGSearch
    print("✅ SUCCESS: src.search imported")
except Exception as e:
    print(f"❌ FAILED: {e}")
    sys.exit(1)

print()
print("=" * 60)
print("✅ ALL IMPORTS SUCCESSFUL!")
print("=" * 60)
