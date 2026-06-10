#!/usr/bin/env python
"""Simple import test - test each import separately"""

print("1. Testing langchain imports...")
try:
    from langchain_community.document_loaders import PyPDFLoader, TextLoader, CSVLoader
    print("   ✅ PyPDFLoader, TextLoader, CSVLoader imported")
except Exception as e:
    print(f"   ❌ FAILED: {e}")

print("2. Testing src.data_loader (function definition only)...")
try:
    import src.data_loader
    print("   ✅ src.data_loader module loaded")
    print(f"   Functions in module: {[x for x in dir(src.data_loader) if not x.startswith('_')]}")
except Exception as e:
    print(f"   ❌ FAILED: {e}")

print("3. Done!")
