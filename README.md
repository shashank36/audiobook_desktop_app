# Audiobook Generator - Desktop Application

A user-friendly Windows desktop application for converting text files into audiobooks using Google's Gemini TTS API.

## Features

- 🌍 **Multi-language Support**: Hindi and English
- 📖 **Full Book Mode**: Convert entire books with automatic chapter detection
- ✍️ **Quick Text Mode**: Convert short text snippets to audio
- 🔄 **API Key Rotation**: Add multiple API keys for uninterrupted generation
- 🎵 **Background Music**: Add BGM to your audiobooks with adjustable volume
- 💾 **Resume Support**: Automatically resume interrupted generations
- 👴 **Senior-Friendly UI**: Large fonts, clear buttons, intuitive interface

## Installation

### Prerequisites

1. **Windows 10 or later** (Windows 11 recommended)
2. **FFmpeg** - Required for audio processing
   - Download from: https://ffmpeg.org/download.html
   - Extract and add to system PATH
   - Or use: `winget install ffmpeg` (Windows 11)

### Option 1: Use the Installer (Recommended)

1. Download `AudiobookGenerator_Setup.exe`
2. Run the installer
3. Follow the installation wizard
4. Launch from desktop shortcut or Start Menu

### Option 2: Run from Source

```bash
# Clone or download this folder
cd audiobook_desktop_app

# Create virtual environment
python -m venv venv
venv\Scripts\activate  # Windows

# Install dependencies
pip install -r requirements.txt

# Run the application
python audiobook_gui.py
```

## Getting Started

### 1. Get Your API Key

1. Visit [Google AI Studio](https://aistudio.google.com/apikey)
2. Sign in with your Google account
3. Click "Create API Key"
4. Copy the key (starts with `AIza...`)

### 2. Add API Key to Application

1. Launch Audiobook Generator
2. Select your language
3. Click "⚙️ API Keys & Settings"
4. Paste your API key and click "➕ Add API Key"
5. You can add multiple keys for faster generation

### 3. Generate Your First Audiobook

#### Full Book Mode:
1. Select "📖 Full Book"
2. Click "📁 Browse Files" and select your text file
3. Click "🔍 Validate Chapters" to check chapter separation
4. Select voices for narration
5. Click "🎵 Generate Audiobook"
6. Choose where to save the output
7. Wait for generation to complete

#### Quick Text Mode:
1. Select "✍️ Quick Text"
2. Paste or type your text (up to 500 words)
3. Select a voice
4. Click "🎵 Generate Audio"
5. Choose where to save the output

### 4. Add Background Music (Optional)

After generating an audiobook:
1. Click "Yes" when asked about adding BGM
2. Select your background music file
3. Adjust volume slider (default: 20%)
4. Click "✨ Apply Background Music"
5. Save the final audiobook

## Text File Format

For **Full Book Mode**, your text file should have chapter separators:

```
--- PAGE BREAK ---
Chapter 1 content here...
--- PAGE BREAK ---
Chapter 2 content here...
--- PAGE BREAK ---
```

**Custom Separators**: You can use any separator (e.g., `### CHAPTER ###`) by entering it in the "Custom separator" field.

## Tips for Best Results

1. **Multiple API Keys**: Add 2-3 API keys for faster generation and better reliability
2. **Chapter Length**: Keep chapters under 2000 words for best results
3. **Text Quality**: Clean, well-formatted text produces better audio
4. **BGM Volume**: Start with 15-20% for background music
5. **Voice Selection**: Try different voices to find your preferred narration style

## Troubleshooting

### "No chapters detected"
- Check if your text file has chapter separators
- Try using a custom separator
- Make sure separators are on their own lines

### "FFmpeg not found"
- Install FFmpeg and add to system PATH
- Restart the application after installing FFmpeg

### "API key failed"
- Verify your API key is correct
- Check your internet connection
- Ensure you haven't exceeded API quota
- Add additional API keys

### Generation is slow
- Add more API keys for rotation
- Check your internet speed
- Large books take time (estimate shown before generation)

## File Locations

- **Configuration**: `%APPDATA%\AudiobookGenerator\config.json`
- **Logs**: `%APPDATA%\AudiobookGenerator\logs\`
- **Chapter Audio**: `<output_filename>_audio_chapters\`

## Building from Source

### Create Executable

```bash
# Install PyInstaller
pip install pyinstaller

# Build executable
pyinstaller audiobook_app.spec

# Executable will be in: dist\AudiobookGenerator.exe
```

### Create Installer

1. Install [Inno Setup](https://jrsoftware.org/isinfo.php)
2. Open `installer_script.iss` in Inno Setup
3. Click "Compile"
4. Installer will be in: `installer_output\AudiobookGenerator_Setup.exe`

## Support

For issues or questions:
- Check the logs in `%APPDATA%\AudiobookGenerator\logs\`
- Ensure FFmpeg is properly installed
- Verify API keys are valid

## License

This project uses:
- Google Gemini API for text-to-speech
- CustomTkinter for the GUI
- PyDub for audio processing

---

**Made with ❤️ for creating audiobooks in Hindi and English**
