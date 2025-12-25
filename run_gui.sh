#!/bin/bash

echo "Starting Telegram Cloud Storage Manager GUI..."
echo

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv venv
    source venv/bin/activate
    echo "Installing dependencies..."
    pip install -r requirements.txt
else
    source venv/bin/activate
fi

# Check if .env exists
if [ ! -f ".env" ]; then
    echo
    echo "WARNING: .env file not found!"
    echo "Please copy .env.example to .env and add your bot token."
    echo
    read -p "Press enter to continue..."
    exit 1
fi

# Run the GUI application
python main_gui.py