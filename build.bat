@echo off
REM Build script for Audiobook Generator Windows Application

echo ========================================
echo Audiobook Generator - Build Script
echo ========================================
echo.

REM Check if virtual environment exists
if not exist "venv" (
    echo Creating virtual environment...
    python -m venv venv
    echo.
)

REM Activate virtual environment
echo Activating virtual environment...
call venv\Scripts\activate.bat
echo.

REM Install dependencies
echo Installing dependencies...
pip install -r requirements.txt
pip install pyinstaller
echo.

REM Build executable
echo Building executable with PyInstaller...
pyinstaller audiobook_app.spec
echo.

if exist "dist\AudiobookGenerator.exe" (
    echo ========================================
    echo Build successful!
    echo Executable location: dist\AudiobookGenerator.exe
    echo ========================================
    echo.
    echo To create installer:
    echo 1. Install Inno Setup from https://jrsoftware.org/isinfo.php
    echo 2. Open installer_script.iss in Inno Setup
    echo 3. Click Compile
    echo.
) else (
    echo ========================================
    echo Build failed! Check errors above.
    echo ========================================
)

pause
