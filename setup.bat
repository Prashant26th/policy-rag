@echo off
REM Setup script for RAG Chat UI on Windows

echo.
echo ========================================
echo  RAG Chat UI - Setup Script
echo ========================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo [ERROR] Python is not installed or not in PATH
    echo Please install Python from https://www.python.org/
    pause
    exit /b 1
)

echo [INFO] Python is installed
echo.

REM Check if uv is installed
uv --version >nul 2>&1
if %errorlevel% neq 0 (
    echo [WARNING] 'uv' package manager not found
    echo Installing uv...
    pip install uv
    if %errorlevel% neq 0 (
        echo [ERROR] Failed to install uv
        pause
        exit /b 1
    )
)

echo [INFO] uv package manager is ready
echo.

REM Install dependencies
echo [STEP 1/3] Installing dependencies...
uv pip install -r requirements.txt
if %errorlevel% neq 0 (
    echo [ERROR] Failed to install dependencies
    pause
    exit /b 1
)
echo [SUCCESS] Dependencies installed
echo.

REM Check if .env file exists
if not exist .env (
    echo [STEP 2/3] Setting up environment variables...
    copy .env.example .env
    echo [INFO] Created .env file
    echo [WARNING] Please edit .env and add your GROQ_API_KEY
    echo [INFO] Get your key from: https://console.groq.com/keys
    echo.
    pause
) else (
    echo [STEP 2/3] .env file already exists
)

REM Create data folder if it doesn't exist
if not exist data (
    echo [STEP 3/3] Creating data folder...
    mkdir data
    echo [INFO] Created data folder. Please add your documents here.
    echo.
) else (
    echo [STEP 3/3] Data folder already exists
)

echo.
echo ========================================
echo  Setup Complete!
echo ========================================
echo.
echo To start the chat UI, run:
echo   streamlit run streamlit_app.py
echo.
echo Then open your browser to: http://localhost:8501
echo.
pause
