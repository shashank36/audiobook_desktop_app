"""
Language translations for the Audiobook Generator.
All user-facing text in Hindi and English.
"""

TRANSLATIONS = {
    "Hindi": {
        # Language Selection Screen
        "select_language": "भाषा चुनें",
        "choose_language": "अपनी पसंदीदा भाषा चुनें",
        
        # Mode Selection Screen
        "choose_mode": "मोड चुनें",
        "what_to_create": "आप क्या बनाना चाहते हैं?",
        "full_book": "पूरी किताब",
        "full_book_desc": "टेक्स्ट फ़ाइल से पूरी ऑडियोबुक",
        "quick_text": "त्वरित टेक्स्ट",
        "quick_text_desc": "छोटे टेक्स्ट को ऑडियो में बदलें",
        "api_settings": "API कुंजी और सेटिंग्स",
        "back": "वापस",
        
        # Full Book Mode
        "full_book_mode": "पूरी किताब मोड",
        "select_text_file": "टेक्स्ट फ़ाइल चुनें:",
        "browse_files": "📁 फ़ाइलें ब्राउज़ करें",
        "no_file_selected": "कोई फ़ाइल नहीं चुनी गई",
        "chapter_separator": "अध्याय विभाजक:",
        "separator_info": "डिफ़ॉल्ट: '--- PAGE BREAK ---' (डिफ़ॉल्ट के लिए खाली छोड़ें)",
        "custom_separator": "कस्टम विभाजक (वैकल्पिक)",
        "validate_chapters": "🔍 अध्यायों की जाँच करें",
        "select_voices": "आवाज़ें चुनें (बारी-बारी से बदलेंगी):",
        "voice_1": "आवाज़ 1:",
        "voice_2": "आवाज़ 2:",
        "generate_audiobook": "🎵 ऑडियोबुक बनाएं",
        "cancel": "रद्द करें",
        "ready": "तैयार",
        
        # Quick Text Mode
        "quick_text_mode": "त्वरित टेक्स्ट मोड",
        "enter_text": "अपना टेक्स्ट दर्ज या पेस्ट करें:",
        "select_voice": "आवाज़ चुनें:",
        "generate_audio": "🎵 ऑडियो बनाएं",
        
        # BGM Screen
        "add_bgm": "पृष्ठभूमि संगीत जोड़ें",
        "audiobook": "ऑडियोबुक:",
        "select_bgm": "पृष्ठभूमि संगीत चुनें:",
        "bgm_volume": "पृष्ठभूमि संगीत की आवाज़:",
        "apply_bgm": "✨ पृष्ठभूमि संगीत लगाएं",
        "skip": "छोड़ें",
        
        # Settings Screen
        "settings": "API कुंजी और सेटिंग्स",
        "api_keys": "API कुंजियाँ:",
        "active_keys": "सक्रिय कुंजियाँ:",
        "enter_api_key": "Gemini API कुंजी दर्ज करें (AIza... से शुरू होती है)",
        "add_api_key": "➕ API कुंजी जोड़ें",
        "stored_keys": "संग्रहीत कुंजियाँ (हटाने के लिए क्लिक करें):",
        "get_api_key": "यहाँ से API कुंजी प्राप्त करें: https://aistudio.google.com/apikey",
        
        # Progress messages
        "loading_audiobook": "ऑडियोबुक लोड हो रही है...",
        "loading_bgm": "पृष्ठभूमि संगीत लोड हो रहा है...",
        "adjusting_volume": "आवाज़ समायोजित की जा रही है",
        "looping_bgm": "पृष्ठभूमि संगीत लूप हो रहा है...",
        "applying_fade_in": "फ़ेड इन लगाया जा रहा है...",
        "applying_fade_out": "फ़ेड आउट लगाया जा रहा है...",
        "mixing_audio": "ऑडियो के साथ पृष्ठभूमि संगीत मिलाया जा रहा है...",
        "exporting_audio": "अंतिम ऑडियो निर्यात हो रहा है...",
        "complete": "पूर्ण!",
        "duration": "अवधि:",
        "combining_clips": "ऑडियो क्लिप्स जोड़ी जा रही हैं...",
        "synthesizing": "संश्लेषण हो रहा है",
        "loaded_chapter": "अध्याय लोड हुआ",
        "cancelled_by_user": "उपयोगकर्ता द्वारा रद्द किया गया",
        
        # Dialog messages
        "no_api_keys_title": "कोई API कुंजी नहीं",
        "no_api_keys_msg": "ऑडियोबुक बनाने से पहले कृपया सेटिंग्स में कम से कम एक API कुंजी जोड़ें।",
        "no_file_title": "कोई फ़ाइल नहीं",
        "no_file_msg": "कृपया पहले एक टेक्स्ट फ़ाइल चुनें।",
        "no_chapters_title": "कोई अध्याय नहीं मिला",
        "no_chapters_msg": "वर्तमान विभाजक के साथ कोई अध्याय नहीं मिला।\n\nकृपया:\n1. जाँचें कि आपकी टेक्स्ट फ़ाइल में अध्याय विभाजक हैं\n2. यदि '--- PAGE BREAK ---' का उपयोग नहीं कर रहे हैं तो कस्टम विभाजक दर्ज करें",
        "validation_success_title": "जाँच सफल",
        "validation_success_msg": "आपकी किताब में {count} अध्याय मिले।\n\nअनुमानित समय: ~{minutes} मिनट\n\n'ऑडियोबुक बनाएं' पर क्लिक करें।",
        "found_chapters": "✅ {count} अध्याय मिले",
        "preview": "पूर्वावलोकन:",
        "no_chapters_detected": "❌ कोई अध्याय नहीं मिला!\nकृपया अपना विभाजक जाँचें।",
        "success": "सफलता!",
        "audiobook_created": "ऑडियोबुक सफलतापूर्वक बनाई गई!\n\nसहेजा गया: {path}\n\nक्या आप पृष्ठभूमि संगीत जोड़ना चाहेंगे?",
        "generation_complete": "ऑडियोबुक बनाना पूर्ण!",
        "generation_failed_title": "बनाना विफल",
        "generation_failed_msg": "ऑडियोबुक बनाने में विफल। विवरण के लिए लॉग देखें।",
        "no_text_title": "कोई टेक्स्ट नहीं",
        "no_text_msg": "कृपया ऑडियो में बदलने के लिए कुछ टेक्स्ट दर्ज करें।",
        "text_too_long_title": "टेक्स्ट बहुत लंबा",
        "text_too_long_msg": "त्वरित टेक्स्ट मोड छोटे टेक्स्ट के लिए है (500 शब्दों तक)।\nलंबे टेक्स्ट के लिए, पूरी किताब मोड का उपयोग करें।",
        "audio_saved": "सफलता!",
        "audio_saved_msg": "ऑडियो सहेजा गया:\n{path}",
        "failed": "विफल",
        "failed_msg": "ऑडियो बनाने में विफल।",
        "no_bgm_file_title": "कोई BGM फ़ाइल नहीं",
        "no_bgm_file_msg": "कृपया एक पृष्ठभूमि संगीत फ़ाइल चुनें।",
        "bgm_success": "सफलता!",
        "bgm_success_msg": "पृष्ठभूमि संगीत के साथ ऑडियोबुक सहेजी गई:\n{path}",
        "bgm_failed": "विफल",
        "bgm_failed_msg": "पृष्ठभूमि संगीत लगाने में विफल।",
        "empty_key_title": "खाली कुंजी",
        "empty_key_msg": "कृपया एक API कुंजी दर्ज करें।",
        "invalid_format_title": "अमान्य प्रारूप",
        "invalid_format_msg": "API कुंजी का प्रारूप गलत लग रहा है।\nGemini API कुंजियाँ आमतौर पर 'AIza' से शुरू होती हैं और ~39 अक्षर लंबी होती हैं।\n\nफिर भी जोड़ें?",
        "key_added": "सफलता",
        "key_added_msg": "API कुंजी सफलतापूर्वक जोड़ी गई!",
        "duplicate_key": "डुप्लिकेट",
        "duplicate_key_msg": "यह API कुंजी पहले से जोड़ी गई है।",
        "confirm": "पुष्टि करें",
        "remove_key_msg": "इस API कुंजी को हटाएं?",
        "cancelled": "रद्द किया गया",
        "cancelled_msg": "बनाना रद्द किया गया। प्रगति सहेजी गई है।",
        "error": "त्रुटि",
        "file_error": "फ़ाइल त्रुटि",
        "file_read_error": "फ़ाइल पढ़ने में विफल:\n{error}",
        "validation_error": "जाँच त्रुटि",
        "validation_error_msg": "फ़ाइल की जाँच करने में विफल:\n{error}",
        
        # File dialogs
        "save_audiobook": "ऑडियोबुक को इस रूप में सहेजें",
        "save_audio": "ऑडियो को इस रूप में सहेजें",
        "save_with_bgm": "BGM के साथ ऑडियोबुक को इस रूप में सहेजें",
        "select_file": "फ़ाइल चुनें",
        "text_files": "टेक्स्ट फ़ाइलें",
        "audio_files": "ऑडियो फ़ाइलें",
        "all_files": "सभी फ़ाइलें",
    },
    
    "English": {
        # Language Selection Screen
        "select_language": "Select Language",
        "choose_language": "Choose your preferred language",
        
        # Mode Selection Screen
        "choose_mode": "Choose Mode",
        "what_to_create": "What would you like to create?",
        "full_book": "Full Book",
        "full_book_desc": "Complete audiobook from text file",
        "quick_text": "Quick Text",
        "quick_text_desc": "Convert short text to audio",
        "api_settings": "API Keys & Settings",
        "back": "Back",
        
        # Full Book Mode
        "full_book_mode": "Full Book Mode",
        "select_text_file": "Select Text File:",
        "browse_files": "📁 Browse Files",
        "no_file_selected": "No file selected",
        "chapter_separator": "Chapter Separator:",
        "separator_info": "Default: '--- PAGE BREAK ---' (leave empty for default)",
        "custom_separator": "Custom separator (optional)",
        "validate_chapters": "🔍 Validate Chapters",
        "select_voices": "Select Voices (will alternate):",
        "voice_1": "Voice 1:",
        "voice_2": "Voice 2:",
        "generate_audiobook": "🎵 Generate Audiobook",
        "cancel": "Cancel",
        "ready": "Ready",
        
        # Quick Text Mode
        "quick_text_mode": "Quick Text Mode",
        "enter_text": "Enter or paste your text:",
        "select_voice": "Select Voice:",
        "generate_audio": "🎵 Generate Audio",
        
        # BGM Screen
        "add_bgm": "Add Background Music",
        "audiobook": "Audiobook:",
        "select_bgm": "Select Background Music:",
        "bgm_volume": "Background Music Volume:",
        "apply_bgm": "✨ Apply Background Music",
        "skip": "Skip",
        
        # Settings Screen
        "settings": "API Keys & Settings",
        "api_keys": "API Keys:",
        "active_keys": "Active keys:",
        "enter_api_key": "Enter Gemini API key (starts with AIza...)",
        "add_api_key": "➕ Add API Key",
        "stored_keys": "Stored keys (click to remove):",
        "get_api_key": "Get your API key from: https://aistudio.google.com/apikey",
        
        # Progress messages
        "loading_audiobook": "Loading audiobook...",
        "loading_bgm": "Loading background music...",
        "adjusting_volume": "Adjusting volume",
        "looping_bgm": "Looping background music...",
        "applying_fade_in": "Applying fade in...",
        "applying_fade_out": "Applying fade out...",
        "mixing_audio": "Mixing audio with background music...",
        "exporting_audio": "Exporting final audio...",
        "complete": "Complete!",
        "duration": "Duration:",
        "combining_clips": "Combining audio clips...",
        "synthesizing": "Synthesizing",
        "loaded_chapter": "Loaded chapter",
        "cancelled_by_user": "Cancelled by user",
        
        # Dialog messages
        "no_api_keys_title": "No API Keys",
        "no_api_keys_msg": "Please add at least one API key in Settings before generating audiobooks.",
        "no_file_title": "No File",
        "no_file_msg": "Please select a text file first.",
        "no_chapters_title": "No Chapters Found",
        "no_chapters_msg": "No chapters were detected with the current separator.\n\nPlease:\n1. Check if your text file has chapter separators\n2. Enter a custom separator if not using '--- PAGE BREAK ---'",
        "validation_success_title": "Validation Successful",
        "validation_success_msg": "Found {count} chapters in your book.\n\nEstimated generation time: ~{minutes} minutes\n\nClick 'Generate Audiobook' to start.",
        "found_chapters": "✅ Found {count} chapters",
        "preview": "Preview:",
        "no_chapters_detected": "❌ No chapters detected!\nPlease check your separator.",
        "success": "Success!",
        "audiobook_created": "Audiobook created successfully!\n\nSaved to: {path}\n\nWould you like to add background music?",
        "generation_complete": "Audiobook generation complete!",
        "generation_failed_title": "Generation Failed",
        "generation_failed_msg": "Failed to generate audiobook. Check logs for details.",
        "no_text_title": "No Text",
        "no_text_msg": "Please enter some text to convert to audio.",
        "text_too_long_title": "Text Too Long",
        "text_too_long_msg": "Quick text mode is for short texts (up to 500 words).\nFor longer texts, use Full Book mode.",
        "audio_saved": "Success!",
        "audio_saved_msg": "Audio saved to:\n{path}",
        "failed": "Failed",
        "failed_msg": "Failed to generate audio.",
        "no_bgm_file_title": "No BGM File",
        "no_bgm_file_msg": "Please select a background music file.",
        "bgm_success": "Success!",
        "bgm_success_msg": "Audiobook with background music saved to:\n{path}",
        "bgm_failed": "Failed",
        "bgm_failed_msg": "Failed to apply background music.",
        "empty_key_title": "Empty Key",
        "empty_key_msg": "Please enter an API key.",
        "invalid_format_title": "Invalid Format",
        "invalid_format_msg": "API key format looks incorrect.\nGemini API keys typically start with 'AIza' and are ~39 characters.\n\nAdd anyway?",
        "key_added": "Success",
        "key_added_msg": "API key added successfully!",
        "duplicate_key": "Duplicate",
        "duplicate_key_msg": "This API key is already added.",
        "confirm": "Confirm",
        "remove_key_msg": "Remove this API key?",
        "cancelled": "Cancelled",
        "cancelled_msg": "Generation cancelled. Progress has been saved.",
        "error": "Error",
        "file_error": "File Error",
        "file_read_error": "Failed to read file:\n{error}",
        "validation_error": "Validation Error",
        "validation_error_msg": "Failed to validate file:\n{error}",
        
        # File dialogs
        "save_audiobook": "Save Audiobook As",
        "save_audio": "Save Audio As",
        "save_with_bgm": "Save Audiobook with BGM As",
        "select_file": "Select File",
        "text_files": "Text files",
        "audio_files": "Audio files",
        "all_files": "All files",
    }
}


def get_text(language: str, key: str, **kwargs) -> str:
    """
    Get translated text for the given language and key.
    
    Args:
        language: "Hindi" or "English"
        key: Translation key
        **kwargs: Format arguments for the text
    
    Returns:
        Translated text with formatting applied
    """
    if language not in TRANSLATIONS:
        language = "English"
    
    text = TRANSLATIONS[language].get(key, TRANSLATIONS["English"].get(key, key))
    
    # Apply formatting if kwargs provided
    if kwargs:
        try:
            text = text.format(**kwargs)
        except (KeyError, ValueError):
            pass
    
    return text
