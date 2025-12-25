@echo off
echo Starting Telegram Cloud Storage Manager GUI...
echo.

REM Check if virtual environment exists
if not exist "venv\" (
    echo Creating virtual environment...
    python -m venv venv
    call venv\Scripts\activate. bat
    echo Installing dependencies...
    pip install -r requirements.txt
) else (
    call venv\Scripts\activate.bat
)

REM Check if . env exists
if not exist ".env" (
    echo. 
    echo WARNING: .env file not found! 
    echo Please copy .env.example to .env and add your bot token. 
    echo. 
    pause
    exit /b
)

REM Run the GUI application
python main_gui.py

pause