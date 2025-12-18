#!/bin/bash

# Battleship Paper Print generator
# Handles virtual environment and dependencies automatically

echo "🚢 Starting script that will generate pdf for printing ..."

# Get the directory where this script is located
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$SCRIPT_DIR"

# Check if Python 3 is available
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is not installed or not in PATH"
    echo "Please install Python 3 and try again"
    exit 1
fi

echo "✅ Python 3 found: $(python3 --version)"

# Create virtual environment if it doesn't exist
if [ ! -d "venv" ]; then
    echo "📦 Creating virtual environment..."
    python3 -m venv venv
fi

# Activate virtual environment
echo "🔧 Activating virtual environment..."
if [[ "$OSTYPE" == "msys" ]] || [[ "$OSTYPE" == "win32" ]]; then
    # Windows
    source venv/Scripts/activate
else
    # macOS/Linux
    source venv/bin/activate
fi

# Upgrade pip
echo "⬆️  Upgrading pip..."
python -m pip install --upgrade pip

# Install requirements
echo "📦 Installing requirements..."
pip install reportlab

# Check if installation was successful
if [ $? -eq 0 ]; then
    echo "✅ All requirements installed successfully!"
else
    echo "❌ Failed to install requirements"
    exit 1
fi

# Run the script
echo "🎮 Starting script..."
echo "=================================="

echo "📋 Running battleship_pdf_to_print.py..."
if python battleship_pdf_to_print.py; then
    echo "✅ Script started successfully!"
else
    echo "⚠️  Runtime error, please check console for more details..."
fi

# Deactivate virtual environment
deactivate

echo "🏁 Game session ended."
