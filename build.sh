#!/bin/bash
# Build script for Audiobook Generator (macOS/Linux for development)

echo "========================================"
echo "Audiobook Generator - Build Script"
echo "========================================"
echo ""

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv venv
    echo ""
fi

# Activate virtual environment
echo "Activating virtual environment..."
source venv/bin/activate
echo ""

# Install dependencies
echo "Installing dependencies..."
pip install -r requirements.txt
pip install pyinstaller
echo ""

# Build executable
echo "Building executable with PyInstaller..."
pyinstaller audiobook_app.spec
echo ""

if [ -f "dist/AudiobookGenerator" ]; then
    echo "========================================"
    echo "Build successful!"
    echo "Executable location: dist/AudiobookGenerator"
    echo "========================================"
    echo ""
else
    echo "========================================"
    echo "Build failed! Check errors above."
    echo "========================================"
fi
