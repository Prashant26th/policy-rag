#!/bin/bash

# Setup script for RAG Chat UI on Linux/Mac

echo ""
echo "========================================"
echo "  RAG Chat UI - Setup Script"
echo "========================================"
echo ""

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "[ERROR] Python3 is not installed"
    echo "Please install Python from https://www.python.org/"
    exit 1
fi

echo "[INFO] Python3 is installed"
echo ""

# Check if uv is installed
if ! command -v uv &> /dev/null; then
    echo "[WARNING] 'uv' package manager not found"
    echo "Installing uv..."
    pip install uv
    if [ $? -ne 0 ]; then
        echo "[ERROR] Failed to install uv"
        exit 1
    fi
fi

echo "[INFO] uv package manager is ready"
echo ""

# Install dependencies
echo "[STEP 1/3] Installing dependencies..."
uv pip install -r requirements.txt
if [ $? -ne 0 ]; then
    echo "[ERROR] Failed to install dependencies"
    exit 1
fi
echo "[SUCCESS] Dependencies installed"
echo ""

# Check if .env file exists
echo "[STEP 2/3] Setting up environment variables..."
if [ ! -f .env ]; then
    cp .env.example .env
    echo "[INFO] Created .env file"
    echo "[WARNING] Please edit .env and add your GROQ_API_KEY"
    echo "[INFO] Get your key from: https://console.groq.com/keys"
    echo ""
    read -p "Press Enter to continue after updating .env..."
else
    echo "[INFO] .env file already exists"
fi

# Create data folder if it doesn't exist
echo "[STEP 3/3] Creating data folder..."
if [ ! -d data ]; then
    mkdir -p data
    echo "[INFO] Created data folder. Please add your documents here."
    echo ""
else
    echo "[INFO] Data folder already exists"
fi

echo ""
echo "========================================"
echo "  Setup Complete!"
echo "========================================"
echo ""
echo "To start the chat UI, run:"
echo "  streamlit run streamlit_app.py"
echo ""
echo "Then open your browser to: http://localhost:8501"
echo ""
