"""
Main GUI application for Audiobook Generator.
User-friendly desktop app optimized for 50+ age group with Hindi/English support.
"""

import customtkinter as ctk
from pathlib import Path
import threading
import logging
from typing import Optional

from config_manager import ConfigManager
from core_logic import AudiobookGenerator, GEMINI_VOICES
from bgm_processor import apply_bgm_to_file
from translations import get_text
from ui_components import (
    LargeButton, LargeLabel, TitleLabel, FileSelector,
    ProgressFrame, VoiceSelector, VolumeSlider,
    show_info, show_error, show_warning, ask_yes_no,
    save_file_dialog, PADDING, MEDIUM_FONT, SMALL_FONT
)


# Set appearance
ctk.set_appearance_mode("system")
ctk.set_default_color_theme("dark-blue")


class AudiobookApp(ctk.CTk):
    """Main application window."""
    
    def __init__(self):
        super().__init__()
        
        # Initialize config
        self.config = ConfigManager()
        
        # Window setup
        self.title("Audiobook Generator")
        self.geometry("900x700")
        self.resizable(True, True)
        
        # Center window
        self.update_idletasks()
        width = self.winfo_width()
        height = self.winfo_height()
        x = (self.winfo_screenwidth() // 2) - (width // 2)
        y = (self.winfo_screenheight() // 2) - (height // 2)
        self.geometry(f'{width}x{height}+{x}+{y}')
        
        # State
        self.current_screen = None
        self.generator: Optional[AudiobookGenerator] = None
        self.generated_audiobook_path: Optional[str] = None
        self.language = "English"  # Default, will be set by user
        
        # Show language selection
        self.show_language_selection()
        
        logging.info("Application initialized")
    
    def t(self, key: str, **kwargs) -> str:
        """Get translated text for current language."""
        return get_text(self.language, key, **kwargs)
    
    def clear_screen(self):
        """Clear current screen."""
        if self.current_screen:
            self.current_screen.destroy()
            self.current_screen = None
    
    # ==================== Language Selection ====================
    def show_language_selection(self):
        """Show language selection screen."""
        self.clear_screen()
        
        frame = ctk.CTkFrame(self)
        frame.pack(fill="both", expand=True, padx=PADDING, pady=PADDING)
        self.current_screen = frame
        
        # Title
        title = TitleLabel(frame, text="🌍 Select Language / भाषा चुनें")
        title.pack(pady=(50, 30))
        
        # Subtitle
        subtitle = LargeLabel(
            frame,
            text="Choose your preferred language",
            font=MEDIUM_FONT
        )
        subtitle.pack(pady=(0, 50))
        
        # Language buttons
        btn_frame = ctk.CTkFrame(frame, fg_color="transparent")
        btn_frame.pack(pady=20)
        
        hindi_btn = LargeButton(
            btn_frame,
            text="हिंदी (Hindi)",
            command=lambda: self.select_language("Hindi"),
            width=300,
            height=80
        )
        hindi_btn.pack(pady=15)
        
        english_btn = LargeButton(
            btn_frame,
            text="English",
            command=lambda: self.select_language("English"),
            width=300,
            height=80
        )
        english_btn.pack(pady=15)
    
    def select_language(self, language: str):
        """Handle language selection."""
        self.language = language
        self.config.set_language(language)
        logging.info(f"Language selected: {language}")
        self.show_mode_selection()
    
    # ==================== Mode Selection ====================
    def show_mode_selection(self):
        """Show mode selection screen."""
        self.clear_screen()
        
        frame = ctk.CTkFrame(self)
        frame.pack(fill="both", expand=True, padx=PADDING, pady=PADDING)
        self.current_screen = frame
        
        # Title
        title = TitleLabel(frame, text=f"📚 {self.t('choose_mode')}")
        title.pack(pady=(50, 20))
        
        # Subtitle
        subtitle = LargeLabel(
            frame,
            text=self.t('what_to_create'),
            font=MEDIUM_FONT
        )
        subtitle.pack(pady=(0, 40))
        
        # Mode buttons
        btn_frame = ctk.CTkFrame(frame, fg_color="transparent")
        btn_frame.pack(pady=20)
        
        full_book_btn = LargeButton(
            btn_frame,
            text=f"📖 {self.t('full_book')}\n({self.t('full_book_desc')})",
            command=self.show_full_book_mode,
            width=350,
            height=100
        )
        full_book_btn.pack(pady=15)
        
        quick_text_btn = LargeButton(
            btn_frame,
            text=f"✍️ {self.t('quick_text')}\n({self.t('quick_text_desc')})",
            command=self.show_quick_text_mode,
            width=350,
            height=100
        )
        quick_text_btn.pack(pady=15)
        
        # Settings button
        settings_btn = ctk.CTkButton(
            frame,
            text=f"⚙️ {self.t('api_settings')}",
            command=self.show_settings,
            font=MEDIUM_FONT,
            height=40,
            width=200
        )
        settings_btn.pack(pady=(40, 0))
        
        # Back button
        back_btn = ctk.CTkButton(
            frame,
            text=f"← {self.t('back')}",
            command=self.show_language_selection,
            font=SMALL_FONT,
            height=35,
            width=100,
            fg_color="gray"
        )
        back_btn.pack(pady=(20, 0))
    
    # ==================== Full Book Mode ====================
    def show_full_book_mode(self):
        """Show full book mode screen."""
        # Check API keys first
        if not self.config.get_api_keys():
            show_warning(
                self.t('no_api_keys_title'),
                self.t('no_api_keys_msg')
            )
            self.show_settings()
            return
        
        self.clear_screen()
        
        frame = ctk.CTkFrame(self)
        frame.pack(fill="both", expand=True, padx=PADDING, pady=PADDING)
        self.current_screen = frame
        
        # Make frame scrollable
        canvas = ctk.CTkScrollableFrame(frame)
        canvas.pack(fill="both", expand=True)
        
        # Title
        title = TitleLabel(canvas, text=f"📖 {self.t('full_book_mode')}")
        title.pack(pady=(20, 10))
        
        # File selector
        self.book_file_selector = FileSelector(
            canvas,
            self.t('select_text_file'),
            [(self.t('text_files'), "*.txt"), (self.t('all_files'), "*.*")],
            on_file_selected=self.on_book_file_selected,
            browse_text=self.t('browse_files'),
            no_file_text=self.t('no_file_selected')
        )
        self.book_file_selector.pack(pady=20)
        
        # Chapter separator section
        sep_frame = ctk.CTkFrame(canvas)
        sep_frame.pack(pady=20, padx=20, fill="x")
        
        sep_label = LargeLabel(sep_frame, text=self.t('chapter_separator'))
        sep_label.pack(pady=(10, 5))
        
        sep_info = ctk.CTkLabel(
            sep_frame,
            text=self.t('separator_info'),
            font=SMALL_FONT,
            text_color="gray"
        )
        sep_info.pack()
        
        self.separator_entry = ctk.CTkEntry(
            sep_frame,
            placeholder_text=self.t('custom_separator'),
            font=MEDIUM_FONT,
            height=40,
            width=400
        )
        self.separator_entry.pack(pady=10)
        
        # Validate button
        self.validate_btn = LargeButton(
            sep_frame,
            text=self.t('validate_chapters'),
            command=self.validate_chapters,
            height=50,
            width=250
        )
        self.validate_btn.pack(pady=10)
        
        # Chapter preview
        self.chapter_preview_label = ctk.CTkLabel(
            sep_frame,
            text="",
            font=SMALL_FONT,
            justify="left"
        )
        self.chapter_preview_label.pack(pady=10)
        
        # Voice selector
        self.book_voice_selector = VoiceSelector(
            canvas,
            GEMINI_VOICES,
            self.config.get_default_voices(),
            self.language
        )
        self.book_voice_selector.pack(pady=20)
        
        # Style prompt section
        style_frame = ctk.CTkFrame(canvas)
        style_frame.pack(pady=20, padx=20, fill="x")
        
        style_label = LargeLabel(style_frame, text=self.t('style_prompt') if hasattr(self, 'language') else "Narration Style:")
        style_label.pack(pady=(10, 5))
        
        style_info = ctk.CTkLabel(
            style_frame,
            text="How should the AI read the text? (e.g., 'Read dramatically', 'Speak calmly')",
            font=SMALL_FONT,
            text_color="gray"
        )
        style_info.pack()
        
        self.style_prompt_entry = ctk.CTkEntry(
            style_frame,
            placeholder_text="Enter custom style or leave for default",
            font=MEDIUM_FONT,
            height=40,
            width=500
        )
        self.style_prompt_entry.pack(pady=10)
        self.style_prompt_entry.insert(0, self.config.get_style_prompt())
        
        # Generate button
        self.generate_book_btn = LargeButton(
            canvas,
            text=self.t('generate_audiobook'),
            command=self.start_book_generation,
            height=70,
            width=300,
            state="disabled"
        )
        self.generate_book_btn.pack(pady=20)
        
        # Progress
        self.book_progress = ProgressFrame(canvas)
        self.book_progress.pack(pady=20)
        
        # Cancel button
        self.cancel_btn = ctk.CTkButton(
            canvas,
            text=f"❌ {self.t('cancel')}",
            command=self.cancel_generation,
            font=MEDIUM_FONT,
            height=40,
            width=150,
            fg_color="red",
            state="disabled"
        )
        self.cancel_btn.pack(pady=10)
        
        # Back button
        back_btn = ctk.CTkButton(
            canvas,
            text=f"← {self.t('back')}",
            command=self.show_mode_selection,
            font=SMALL_FONT,
            height=35,
            width=100,
            fg_color="gray"
        )
        back_btn.pack(pady=20)
    
    def on_book_file_selected(self, filepath: str):
        """Handle book file selection."""
        # Reset validation
        self.chapter_preview_label.configure(text="")
        self.generate_book_btn.configure(state="disabled")
    
    def validate_chapters(self):
        """Validate chapter separation in selected file."""
        filepath = self.book_file_selector.get_file()
        if not filepath:
            show_error(self.t('no_file_title'), self.t('no_file_msg'))
            return
        
        try:
            with open(filepath, 'r', encoding='utf-8') as f:
                text = f.read()
            
            separator = self.separator_entry.get().strip() or None
            
            # Create temporary generator for validation
            temp_gen = AudiobookGenerator(["dummy"])
            is_valid, count, preview = temp_gen.validate_chapter_separator(text, separator)
            
            if count == 0:
                self.chapter_preview_label.configure(
                    text=self.t('no_chapters_detected'),
                    text_color="red"
                )
                self.generate_book_btn.configure(state="disabled")
                show_error(
                    self.t('no_chapters_title'),
                    self.t('no_chapters_msg')
                )
            else:
                # Show preview
                preview_text = self.t('found_chapters', count=count) + "\n\n"
                preview_text += self.t('preview') + "\n" + "\n".join(preview)
                
                self.chapter_preview_label.configure(
                    text=preview_text,
                    text_color="green"
                )
                self.generate_book_btn.configure(state="normal")
                
                # Estimate time
                temp_gen.voices = self.book_voice_selector.get_voices()
                estimated_min = temp_gen.estimate_time(text)
                
                show_info(
                    self.t('validation_success_title'),
                    self.t('validation_success_msg', count=count, minutes=estimated_min)
                )
        
        except Exception as e:
            logging.error(f"Validation error: {e}")
            show_error(self.t('validation_error'), self.t('validation_error_msg', error=str(e)))
    
    def start_book_generation(self):
        """Start audiobook generation in background thread."""
        filepath = self.book_file_selector.get_file()
        if not filepath:
            show_error(self.t('no_file_title'), self.t('no_file_msg'))
            return
        
        # Get default output filename from input file
        input_path = Path(filepath)
        default_filename = input_path.stem + ".mp3"
        
        # Get output path
        output_path = save_file_dialog(
            self.t('save_audiobook'),
            ".mp3",
            [("MP3 files", "*.mp3"), ("WAV files", "*.wav"), (self.t('all_files'), "*.*")],
            default_filename=default_filename
        )
        
        if not output_path:
            return
        
        # Read text
        try:
            with open(filepath, 'r', encoding='utf-8') as f:
                text = f.read()
        except Exception as e:
            show_error(self.t('file_error'), self.t('file_read_error', error=str(e)))
            return
        
        # Disable buttons
        self.generate_book_btn.configure(state="disabled")
        self.cancel_btn.configure(state="normal")
        self.book_progress.reset()
        
        # Get settings
        separator = self.separator_entry.get().strip() or None
        voices = self.book_voice_selector.get_voices()
        custom_style = self.style_prompt_entry.get().strip()
        style_prompt = custom_style if custom_style else self.config.get_style_prompt()
        
        # Create generator
        self.generator = AudiobookGenerator(
            api_keys=self.config.get_api_keys(),
            voices=voices,
            silence_ms=self.config.get_silence_ms(),
            delay_seconds=self.config.get_delay_seconds(),
            style_prompt=style_prompt
        )
        
        # Start generation in thread
        def generate():
            try:
                success = self.generator.generate_from_text(
                    text=text,
                    output_path=output_path,
                    separator=separator,
                    progress_callback=self.update_book_progress
                )
                
                if success:
                    self.generated_audiobook_path = output_path
                    self.after(0, lambda: self.on_generation_complete(output_path))
                else:
                    self.after(0, lambda: self.on_generation_failed())
            
            except Exception as e:
                logging.error(f"Generation error: {e}")
                self.after(0, lambda: show_error(self.t('error'), str(e)))
                self.after(0, lambda: self.generate_book_btn.configure(state="normal"))
                self.after(0, lambda: self.cancel_btn.configure(state="disabled"))
        
        thread = threading.Thread(target=generate, daemon=True)
        thread.start()
    
    def update_book_progress(self, current: int, total: int, message: str):
        """Update progress bar from background thread."""
        # current is the chapter number (1-based), total is total chapters
        # Calculate progress as (current-1)/total since current is 1-based
        progress = (current - 1) / total if total > 0 else 0
        self.after(0, lambda: self.book_progress.update(progress, message))
    
    def cancel_generation(self):
        """Cancel ongoing generation."""
        if self.generator:
            self.generator.cancel()
            self.cancel_btn.configure(state="disabled")
            show_info(self.t('cancelled'), self.t('cancelled_msg'))
    
    def on_generation_complete(self, output_path: str):
        """Handle successful generation."""
        self.generate_book_btn.configure(state="normal")
        self.cancel_btn.configure(state="disabled")
        
        # Get chapter folder path
        from pathlib import Path
        output_path_obj = Path(output_path)
        chapter_folder = output_path_obj.parent / f"{output_path_obj.stem}_audio_chapters"
        
        # Ask about BGM with detailed location info
        message = (
            f"{self.t('audiobook_created', path=output_path)}\n\n"
            f"Chapter files saved in:\n{chapter_folder}"
        )
        
        add_bgm = ask_yes_no(
            self.t('success'),
            message
        )
        
        if add_bgm:
            self.show_bgm_screen(output_path)
        else:
            show_info(self.t('complete'), self.t('generation_complete'))
    
    def on_generation_failed(self):
        """Handle failed generation."""
        self.generate_book_btn.configure(state="normal")
        self.cancel_btn.configure(state="disabled")
        show_error(self.t('generation_failed_title'), self.t('generation_failed_msg'))
    
    # ==================== Quick Text Mode ====================
    def show_quick_text_mode(self):
        """Show quick text mode screen."""
        # Check API keys first
        if not self.config.get_api_keys():
            show_warning(
                self.t('no_api_keys_title'),
                self.t('no_api_keys_msg')
            )
            self.show_settings()
            return
        
        self.clear_screen()
        
        frame = ctk.CTkFrame(self)
        frame.pack(fill="both", expand=True, padx=PADDING, pady=PADDING)
        self.current_screen = frame
        
        # Make scrollable
        canvas = ctk.CTkScrollableFrame(frame)
        canvas.pack(fill="both", expand=True)
        
        # Title
        title = TitleLabel(canvas, text=f"✍️ {self.t('quick_text_mode')}")
        title.pack(pady=(20, 10))
        
        # Text input
        text_label = LargeLabel(canvas, text=self.t('enter_text'))
        text_label.pack(pady=(10, 5))
        
        self.quick_text_box = ctk.CTkTextbox(
            canvas,
            font=MEDIUM_FONT,
            height=200,
            width=600
        )
        self.quick_text_box.pack(pady=10, padx=20)
        
        # Voice selection
        voice_label = LargeLabel(canvas, text=self.t('select_voice'))
        voice_label.pack(pady=(20, 5))
        
        self.quick_voice_var = ctk.StringVar(value=self.config.get_default_voices()[0])
        self.quick_voice_menu = ctk.CTkOptionMenu(
            canvas,
            values=GEMINI_VOICES,
            variable=self.quick_voice_var,
            font=MEDIUM_FONT,
            width=300,
            height=45
        )
        self.quick_voice_menu.pack(pady=10)
        
        # Style prompt
        style_label = LargeLabel(canvas, text="Narration Style (optional):")
        style_label.pack(pady=(20, 5))
        
        self.quick_style_entry = ctk.CTkEntry(
            canvas,
            placeholder_text="e.g., 'Read dramatically' or leave for default",
            font=MEDIUM_FONT,
            height=40,
            width=400
        )
        self.quick_style_entry.pack(pady=10)
        self.quick_style_entry.insert(0, self.config.get_style_prompt())
        
        # Generate button
        self.generate_quick_btn = LargeButton(
            canvas,
            text=self.t('generate_audio'),
            command=self.start_quick_generation,
            height=70,
            width=300
        )
        self.generate_quick_btn.pack(pady=30)
        
        # Progress
        self.quick_progress = ProgressFrame(canvas)
        self.quick_progress.pack(pady=20)
        
        # Back button
        back_btn = ctk.CTkButton(
            canvas,
            text=f"← {self.t('back')}",
            command=self.show_mode_selection,
            font=SMALL_FONT,
            height=35,
            width=100,
            fg_color="gray"
        )
        back_btn.pack(pady=20)
    
    def start_quick_generation(self):
        """Start quick text generation."""
        text = self.quick_text_box.get("1.0", "end-1c").strip()
        
        if not text:
            show_error(self.t('no_text_title'), self.t('no_text_msg'))
            return
        
        if len(text.split()) > 500:
            show_warning(
                self.t('text_too_long_title'),
                self.t('text_too_long_msg')
            )
            return
        
        # Get output path
        output_path = save_file_dialog(
            self.t('save_audio'),
            ".mp3",
            [("MP3 files", "*.mp3"), ("WAV files", "*.wav")]
        )
        
        if not output_path:
            return
        
        # Disable button
        self.generate_quick_btn.configure(state="disabled")
        self.quick_progress.reset()
        
        # Create generator
        voice = self.quick_voice_var.get()
        custom_style = self.quick_style_entry.get().strip()
        style_prompt = custom_style if custom_style else self.config.get_style_prompt()
        
        self.generator = AudiobookGenerator(
            api_keys=self.config.get_api_keys(),
            voices=[voice],
            style_prompt=style_prompt
        )
        
        # Generate in thread
        def generate():
            try:
                # Wrap text as single page
                wrapped_text = f"--- PAGE BREAK ---\n{text}\n--- PAGE BREAK ---"
                
                success = self.generator.generate_from_text(
                    text=wrapped_text,
                    output_path=output_path,
                    progress_callback=lambda c, t, m: self.after(0,
                        lambda: self.quick_progress.update(c/t if t > 0 else 0, m))
                )
                
                if success:
                    message = f"{self.t('audio_saved_msg', path=output_path)}\n\n✅ Generation complete!"
                    self.after(0, lambda: show_info(
                        self.t('audio_saved'),
                        message
                    ))
                else:
                    self.after(0, lambda: show_error(self.t('failed'), self.t('failed_msg')))
                
                self.after(0, lambda: self.generate_quick_btn.configure(state="normal"))
            
            except Exception as e:
                logging.error(f"Quick generation error: {e}")
                self.after(0, lambda: show_error(self.t('error'), str(e)))
                self.after(0, lambda: self.generate_quick_btn.configure(state="normal"))
        
        thread = threading.Thread(target=generate, daemon=True)
        thread.start()
    
    # ==================== BGM Screen ====================
    def show_bgm_screen(self, audiobook_path: str):
        """Show background music application screen."""
        self.clear_screen()
        
        frame = ctk.CTkFrame(self)
        frame.pack(fill="both", expand=True, padx=PADDING, pady=PADDING)
        self.current_screen = frame
        
        canvas = ctk.CTkScrollableFrame(frame)
        canvas.pack(fill="both", expand=True)
        
        # Title
        title = TitleLabel(canvas, text=f"🎵 {self.t('add_bgm')}")
        title.pack(pady=(20, 10))
        
        # Audiobook info
        info_label = LargeLabel(
            canvas,
            text=f"{self.t('audiobook')} {Path(audiobook_path).name}",
            font=SMALL_FONT
        )
        info_label.pack(pady=10)
        
        # BGM file selector
        self.bgm_file_selector = FileSelector(
            canvas,
            self.t('select_bgm'),
            [(self.t('audio_files'), "*.mp3 *.wav *.m4a"), (self.t('all_files'), "*.*")],
            browse_text=self.t('browse_files'),
            no_file_text=self.t('no_file_selected')
        )
        self.bgm_file_selector.pack(pady=20)
        
        # Volume slider
        self.bgm_volume_slider = VolumeSlider(
            canvas,
            self.t('bgm_volume'),
            default_value=self.config.get_bgm_volume(),
            min_value=0,
            max_value=50
        )
        self.bgm_volume_slider.pack(pady=20)
        
        # Apply button
        apply_btn = LargeButton(
            canvas,
            text=self.t('apply_bgm'),
            command=lambda: self.apply_bgm(audiobook_path),
            height=70,
            width=350
        )
        apply_btn.pack(pady=30)
        
        # Progress
        self.bgm_progress = ProgressFrame(canvas)
        self.bgm_progress.pack(pady=20)
        
        # Skip button
        skip_btn = ctk.CTkButton(
            canvas,
            text=self.t('skip'),
            command=self.show_mode_selection,
            font=MEDIUM_FONT,
            height=40,
            width=150,
            fg_color="gray"
        )
        skip_btn.pack(pady=10)
    
    def apply_bgm(self, audiobook_path: str):
        """Apply background music to audiobook."""
        bgm_path = self.bgm_file_selector.get_file()
        
        if not bgm_path:
            show_error(self.t('no_bgm_file_title'), self.t('no_bgm_file_msg'))
            return
        
        # Get output path
        original_path = Path(audiobook_path)
        
        output_path = save_file_dialog(
            self.t('save_with_bgm'),
            original_path.suffix,
            [(self.t('audio_files'), f"*{original_path.suffix}"), (self.t('all_files'), "*.*")]
        )
        
        if not output_path:
            return
        
        # Get settings
        volume = self.bgm_volume_slider.get_value()
        self.config.set_bgm_volume(volume)
        
        self.bgm_progress.reset()
        
        # Apply in thread
        def apply():
            try:
                success = apply_bgm_to_file(
                    audiobook_path=audiobook_path,
                    bgm_path=bgm_path,
                    output_path=output_path,
                    bgm_volume_percent=volume,
                    fade_in_duration=self.config.get_bgm_fade_in(),
                    fade_out_duration=self.config.get_bgm_fade_out(),
                    progress_callback=lambda p, m: self.after(0,
                        lambda: self.bgm_progress.update(p/100, m))
                )
                
                if success:
                    self.after(0, lambda: show_info(
                        self.t('bgm_success'),
                        self.t('bgm_success_msg', path=output_path)
                    ))
                    self.after(0, self.show_mode_selection)
                else:
                    self.after(0, lambda: show_error(self.t('bgm_failed'), self.t('bgm_failed_msg')))
            
            except Exception as e:
                logging.error(f"BGM application error: {e}")
                self.after(0, lambda: show_error(self.t('error'), str(e)))
        
        thread = threading.Thread(target=apply, daemon=True)
        thread.start()
    
    # ==================== Settings ====================
    def show_settings(self):
        """Show settings screen."""
        self.clear_screen()
        
        frame = ctk.CTkFrame(self)
        frame.pack(fill="both", expand=True, padx=PADDING, pady=PADDING)
        self.current_screen = frame
        
        canvas = ctk.CTkScrollableFrame(frame)
        canvas.pack(fill="both", expand=True)
        
        # Title
        title = TitleLabel(canvas, text=f"⚙️ {self.t('settings')}")
        title.pack(pady=(20, 10))
        
        # API Keys section
        api_frame = ctk.CTkFrame(canvas)
        api_frame.pack(pady=20, padx=20, fill="x")
        
        api_label = LargeLabel(api_frame, text=self.t('api_keys'))
        api_label.pack(pady=10)
        
        # Current keys count
        keys = self.config.get_api_keys()
        count_label = ctk.CTkLabel(
            api_frame,
            text=f"{self.t('active_keys')} {len(keys)}",
            font=MEDIUM_FONT,
            text_color="green" if keys else "red"
        )
        count_label.pack(pady=5)
        
        # Add key entry
        self.key_entry = ctk.CTkEntry(
            api_frame,
            placeholder_text=self.t('enter_api_key'),
            font=MEDIUM_FONT,
            height=40,
            width=500
        )
        self.key_entry.pack(pady=10)
        
        # Add button
        add_key_btn = ctk.CTkButton(
            api_frame,
            text=self.t('add_api_key'),
            command=self.add_api_key,
            font=MEDIUM_FONT,
            height=45,
            width=200
        )
        add_key_btn.pack(pady=10)
        
        # List of keys
        if keys:
            keys_label = ctk.CTkLabel(
                api_frame,
                text=self.t('stored_keys'),
                font=SMALL_FONT
            )
            keys_label.pack(pady=(20, 5))
            
            for key in keys:
                masked_key = key[:10] + "..." + key[-5:]
                key_btn = ctk.CTkButton(
                    api_frame,
                    text=f"🗑️ {masked_key}",
                    command=lambda k=key: self.remove_api_key(k),
                    font=SMALL_FONT,
                    height=30,
                    fg_color="darkred"
                )
                key_btn.pack(pady=2)
        
        # Help text
        help_text = ctk.CTkLabel(
            api_frame,
            text=self.t('get_api_key'),
            font=SMALL_FONT,
            text_color="blue",
            cursor="hand2"
        )
        help_text.pack(pady=10)
        
        # Back button
        back_btn = ctk.CTkButton(
            canvas,
            text=f"← {self.t('back')}",
            command=self.show_mode_selection,
            font=SMALL_FONT,
            height=35,
            width=100,
            fg_color="gray"
        )
        back_btn.pack(pady=20)
    
    def add_api_key(self):
        """Add new API key."""
        key = self.key_entry.get().strip()
        
        if not key:
            show_error(self.t('empty_key_title'), self.t('empty_key_msg'))
            return
        
        if not self.config.validate_api_key(key):
            if not ask_yes_no(
                self.t('invalid_format_title'),
                self.t('invalid_format_msg')
            ):
                return
        
        if self.config.add_api_key(key):
            self.key_entry.delete(0, 'end')
            show_info(self.t('key_added'), self.t('key_added_msg'))
            self.show_settings()  # Refresh
        else:
            show_warning(self.t('duplicate_key'), self.t('duplicate_key_msg'))
    
    def remove_api_key(self, key: str):
        """Remove API key."""
        if ask_yes_no(self.t('confirm'), self.t('remove_key_msg')):
            self.config.remove_api_key(key)
            self.show_settings()  # Refresh


def main():
    """Main entry point."""
    app = AudiobookApp()
    app.mainloop()


if __name__ == "__main__":
    main()
