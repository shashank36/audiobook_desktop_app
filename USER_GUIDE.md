# 📖 Audiobook Generator - User Guide

**Simple Guide for Creating Audio Books from Text**

---

## 📥 Part 1: Installing the Application

### Step 1: Install FFmpeg (Required - One Time Only)

FFmpeg is a free tool needed to create audio files.

**Windows Users:**

1. Download FFmpeg from: https://www.ffmpeg.org/download.html
2. Click on **"Windows"** and download the file
3. Extract the downloaded ZIP file
4. Copy the `ffmpeg.exe` file to `C:\Windows\System32`
5. Done! You won't need to do this again

**Simple Test:** Open Command Prompt (search "cmd" in Start menu) and type `ffmpeg`. If you see text appearing, it's installed correctly.

### Step 2: Install the Audiobook Generator

1. You received a file called **`AudiobookGenerator_Setup.exe`**
2. Double-click it to run
3. Click **"Next"** → **"Install"** → **"Finish"**
4. You'll see an icon on your Desktop: **🎙️ Audiobook Generator**
5. Double-click the icon to start the app

---

## 🔑 Part 2: Getting Your Google API Key (One Time Setup)

The app uses Google's AI to read your text. You need a special key (it's free).

### Step 1: Create Google API Key

1. Open your web browser
2. Go to: **https://aistudio.google.com/apikey**
3. Click **"Create API Key"**
4. Click **"Create API Key in new project"**
5. You'll see a long text like: `AIzaSyAbCdEf123456789...`
6. Click the **"Copy"** button next to it

⚠️ **Important:** Keep this key safe! Don't share it with others.

### Step 2: Add the Key to the App

1. Open the Audiobook Generator app
2. Choose your language (Hindi/हिंदी or English)
3. Click **⚙️ Settings** (gear icon in bottom-right)
4. Click **"Add API Key"**
5. **Paste** the key you copied (Right-click → Paste, or press Ctrl+V)
6. Click **"Add"**
7. You'll see: "API key added successfully"
8. Click **"← Back"**

**Tip:** You can add 2-3 API keys. The app will switch between them automatically to work faster.

---

## 📚 Part 3: Creating Your Audiobook

You have two ways to create audiobooks:

### Option A: Full Book (For Long Books with Chapters)

Use this when you have a complete book saved as a text file.

#### Step 1: Prepare Your Text File

Your text file must have chapter separators. Add this line between chapters:

```
--- PAGE BREAK ---
```

**Example:**
```
Chapter 1: The Beginning
This is the first chapter text...

--- PAGE BREAK ---

Chapter 2: The Journey
This is the second chapter text...

--- PAGE BREAK ---
```

**Important:** 
- Your file must be saved as `.txt` format
- Use Notepad to create/edit the file
- Make sure there's `--- PAGE BREAK ---` between every chapter

#### Step 2: Choose Full Book Mode

1. Open the app
2. Click **"📖 Full Book"** button

#### Step 3: Select Your Text File

1. Click **"Browse"** button
2. Find your text file (e.g., `my_book.txt`)
3. Click **"Open"**

#### Step 4: Validate Chapters

1. Click **"🔍 Validate Chapters"** button
2. You'll see how many chapters were found
3. You'll see a preview of first 5 chapters
4. If it shows the correct number of chapters, you're ready!

**If it says "No chapters detected":**
- Check that you have `--- PAGE BREAK ---` between chapters
- Make sure the spelling is exactly right (with spaces and hyphens)

#### Step 5: Choose Voices (Optional)

The app will read alternate chapters in different voices for variety.

1. Under **"Select Voices"**, you'll see two dropdown menus
2. **Voice 1**: Will read chapters 1, 3, 5, 7... (odd chapters)
3. **Voice 2**: Will read chapters 2, 4, 6, 8... (even chapters)
4. Default voices work great, but you can try different ones

#### Step 6: Choose Reading Style (Optional)

1. You'll see: **"Narration Style"**
2. Default is: "Read aloud in a warm and friendly tone"
3. You can change it to:
   - "Read dramatically"
   - "Speak calmly and slowly"
   - Or type your own style

#### Step 7: Generate the Audiobook

1. Click **"🎙️ Generate Audiobook"** (big blue button)
2. Choose where to save the final MP3 file
   - The app suggests the same name as your text file
   - Example: If your file is `my_book.txt`, it suggests `my_book.mp3`
3. Click **"Save"**
4. **Wait!** The app will now:
   - Show you which chapter it's working on
   - Show you the progress (e.g., "Chapter 5/20")
   - Tell you which voice it's using
   - Show waiting time between chapters

**How long does it take?**
- Depends on book length
- Usually 2-5 minutes per chapter
- A 20-chapter book might take 40-100 minutes

**Can I close the app?**
- **No!** Keep it open until it says "Complete"
- You can minimize it and do other work
- If you need to stop, click **"Cancel"** button

#### Step 8: Add Background Music (Optional)

When generation is complete, you'll see a message:

```
Audiobook created successfully!
Saved to: C:\Users\YourName\Documents\my_book.mp3

Chapter files saved in:
C:\Users\YourName\Documents\my_book_audio_chapters

Would you like to add background music?
```

1. If you want background music, click **"Yes"**
2. If not, click **"No"** - you're done!

**If you choose "Yes":**

1. Click **"Browse"** to select a music file (MP3, WAV, etc.)
2. The music should be calm, instrumental background music
3. Adjust **"Background Music Volume"** slider
   - Lower means softer music (30-40% is good)
   - Higher means louder music
4. Click **"🎵 Add Background Music"**
5. Wait 2-5 minutes
6. Done! Your audiobook now has background music

#### Step 9: Find Your Files

You'll have TWO folders/files:

1. **Final Audiobook**: `my_book.mp3` (or `my_book_with_bgm.mp3` if you added music)
   - This is your complete audiobook
   - Copy this to your phone/tablet to listen

2. **Chapter Files Folder**: `my_book_audio_chapters`
   - Contains individual chapter audio files
   - You can delete this folder after getting your final MP3
   - OR keep it to re-generate without waiting (the app remembers completed chapters)

---

### Option B: Quick Text (For Short Text Pieces)

Use this for:
- Short stories
- Single chapters
- Articles
- Test runs

#### Steps:

1. Click **"📝 Quick Text"** button
2. In the big text box, type or paste your text
3. Choose a voice from dropdown
4. (Optional) Change the reading style
5. Click **"🎙️ Generate Audio"**
6. Choose where to save the MP3 file
7. Click **"Save"**
8. Wait 1-3 minutes
9. Done! Your audio is saved

---

## 🎯 Part 4: Tips for Best Results

### Text File Tips:

✅ **DO:**
- Use plain text (.txt) files
- Add `--- PAGE BREAK ---` between chapters (for full books)
- Use Notepad or simple text editors
- Save with UTF-8 encoding (for Hindi text)

❌ **DON'T:**
- Don't use Word documents (.doc, .docx) - convert to .txt first
- Don't use special formatting (bold, italics won't work)
- Don't add too many special symbols like *, #, $

### For Hindi Text:

1. Your text file should be in Devanagari script (हिंदी में)
2. No special setup needed - the app handles Hindi automatically
3. The AI will pronounce Hindi correctly

### Voice Tips:

**Good voice combinations:**
- **Zephyr + Charon** (one deeper, one lighter)
- **Puck + Kore** (clear and distinct)
- Try different combinations to find what you like!

### Background Music Tips:

- Use calm, instrumental music
- Avoid music with lyrics (it will compete with narration)
- Volume around 30-40% works best
- Music will loop automatically if it's shorter than audiobook

---

## 🔄 Part 5: Resuming Interrupted Generations

**What if I accidentally closed the app or my computer shut down?**

Good news! The app remembers what it completed.

### To Resume:

1. Open the app again
2. Select the **same text file**
3. Save with the **same output filename** (e.g., `my_book.mp3`)
4. Click **"Generate Audiobook"**
5. The app will:
   - Check which chapters are already done
   - Skip completed chapters
   - Continue from where it stopped
6. You'll see messages like: "Loaded existing: Chapter 5/20"

**Important:** Don't delete the `my_book_audio_chapters` folder until you're completely done!

---

## ❓ Part 6: Common Problems & Solutions

### Problem: "No API keys configured"

**Solution:**
1. Go to Settings (⚙️ icon)
2. Add your Google API key (see Part 2)

### Problem: "No chapters detected" or "Only 1 chapter found"

**Solution:**
1. Open your text file in Notepad
2. Make sure there's `--- PAGE BREAK ---` between chapters
3. Check spelling - it must be exactly: `--- PAGE BREAK ---`
   - Three hyphens, space, PAGE, space, BREAK, space, three hyphens

### Problem: "FFmpeg not found"

**Solution:**
1. You need to install FFmpeg (see Part 1, Step 1)
2. Make sure `ffmpeg.exe` is in `C:\Windows\System32`
3. Restart your computer after installing

### Problem: App is very slow / stuck

**Solution:**
1. Wait patiently - generating audio takes time
2. Check your internet connection (the app needs internet)
3. If truly stuck for 10+ minutes on one chapter:
   - Click "Cancel"
   - Close app
   - Try again after 5 minutes

### Problem: "API key failed" or quota errors

**Solution:**
1. Google gives you free quota daily
2. If you've used it up today, wait until tomorrow
3. Or create 2-3 API keys and add all of them to the app

### Problem: Audio quality is poor

**Solution:**
- The AI quality is set by Google, it's generally very good
- Try different voices - some may sound better for your content
- Make sure your text doesn't have too many typos

---

## 📞 Part 7: Getting Help

### Before Asking for Help:

1. Check if FFmpeg is installed
2. Check if you have an API key added
3. Check if you have internet connection
4. Try closing and reopening the app

### When Asking for Help, Tell Us:

1. What button you clicked
2. What error message you saw (take a screenshot if possible)
3. Are you using Full Book or Quick Text mode?
4. How many chapters in your book?

---

## 🎓 Quick Start Summary

**For experienced users, here's the ultra-quick version:**

1. **One-time setup:**
   - Install FFmpeg
   - Get Google API key from https://aistudio.google.com/apikey
   - Add key in Settings

2. **To create audiobook:**
   - Full Book: Prepare .txt with `--- PAGE BREAK ---` separators
   - Select file → Validate → Generate → Wait
   - Optional: Add BGM

3. **Files are saved:**
   - Final MP3: Where you chose
   - Chapters: In `filename_audio_chapters` folder

---

## 🙏 Final Notes

- **First time will feel slow** - but you'll get the hang of it quickly!
- **Be patient** - AI audio generation takes time, but quality is excellent
- **Keep the chapter files folder** until you're happy with the final result
- **Back up your text files** - always keep original text safe

**Enjoy creating your audiobooks!** 🎧📚

---

*Questions? Feedback? This app was created to help make audiobook creation accessible to everyone.*
