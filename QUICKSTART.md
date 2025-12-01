# Quick Start Guide - Audiobook Generator

## For Users (Non-Technical)

### Step 1: Install the Application
1. Download `AudiobookGenerator_Setup.exe`
2. Double-click to run the installer
3. Follow the installation wizard
4. Click "Finish"

### Step 2: Install FFmpeg (One-time setup)
1. Open Command Prompt as Administrator
2. Type: `winget install ffmpeg`
3. Press Enter and wait for installation
4. Restart your computer

### Step 3: Get Your Free API Key
1. Open your web browser
2. Go to: https://aistudio.google.com/apikey
3. Sign in with your Google account
4. Click "Create API Key"
5. Click "Copy" to copy the key

### Step 4: Add API Key to Application
1. Open Audiobook Generator from your desktop
2. Select "Hindi" or "English"
3. Click "⚙️ API Keys & Settings"
4. Paste your API key in the box
5. Click "➕ Add API Key"
6. Click "← Back"

### Step 5: Create Your First Audiobook
1. Click "📖 Full Book" or "✍️ Quick Text"
2. For Full Book:
   - Click "📁 Browse Files"
   - Select your text file
   - Click "🔍 Validate Chapters"
   - Click "🎵 Generate Audiobook"
3. For Quick Text:
   - Paste your text
   - Click "🎵 Generate Audio"
4. Wait for generation to complete
5. Your audiobook is ready!

---

## For Developers

### Quick Setup
```bash
cd audiobook_desktop_app
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
python audiobook_gui.py
```

### Build Executable
```bash
# Windows
build.bat

# macOS/Linux (for testing)
./build.sh
```

### Create Installer (Windows only)
1. Install Inno Setup: https://jrsoftware.org/isinfo.php
2. Open `installer_script.iss`
3. Click "Compile"
4. Installer will be in `installer_output/`

### Project Structure
```
audiobook_desktop_app/
├── audiobook_gui.py          # Main GUI application
├── core_logic.py              # Audiobook generation logic
├── config_manager.py          # Configuration & persistence
├── bgm_processor.py           # Background music processing
├── ui_components.py           # Reusable UI widgets
├── requirements.txt           # Python dependencies
├── audiobook_app.spec         # PyInstaller config
├── installer_script.iss       # Inno Setup config
├── build.bat                  # Windows build script
├── build.sh                   # Unix build script
└── README.md                  # Full documentation
```

### Testing
```bash
# Test on development machine
python audiobook_gui.py

# Test executable
dist/AudiobookGenerator.exe

# Test on clean Windows VM (recommended)
# - No Python installed
# - Fresh Windows 10/11
# - Install FFmpeg
# - Run installer
```

---

## Troubleshooting

### Application won't start
- Make sure FFmpeg is installed
- Check logs: `%APPDATA%\AudiobookGenerator\logs\`

### "No API keys" error
- Add at least one API key in Settings
- Verify key starts with "AIza"

### "No chapters detected"
- Check your text file has separators
- Default separator: `--- PAGE BREAK ---`
- Use custom separator if needed

### Generation fails
- Check internet connection
- Verify API key is valid
- Try adding more API keys
- Check logs for detailed errors

---

## Tips

✅ **Add 2-3 API keys** for faster generation  
✅ **Keep chapters under 2000 words** for best results  
✅ **Use 15-20% BGM volume** for background music  
✅ **Clean text files** produce better audio  
✅ **Test with short text first** before long books  

---

**Need Help?**  
Check the full README.md for detailed documentation.
