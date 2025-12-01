"""
Core audiobook generation logic extracted from tt_audio_deterministic.py
Maintains all deterministic chunking and API rotation logic.
"""

import os
import time
import struct
import hashlib
import re
from pathlib import Path
from pydub import AudioSegment
from google import genai
from google.genai import types
from typing import List, Tuple, Callable, Optional


# --- Configuration ---
PAGE_SEPARATOR = "--- PAGE BREAK ---"
DEFAULT_DELAY_SECONDS = 2
MAX_WORDS_PER_CHUNK = 400
MAX_CHARS_PER_CHUNK = MAX_WORDS_PER_CHUNK * 6

# Available Gemini voices
GEMINI_VOICES = [
    "Zephyr", "Puck", "Charon", "Kore", "Fenrir", "Leda", "Orus", "Aoede",
    "Callirhoe", "Autonoe", "Enceladus", "Iapetus", "Umbriel", "Algieba",
    "Despina", "Erinome", "Algenib", "Rasalgethi", "Laomedeia", "Achernar",
    "Alnilam", "Schedar", "Gacrux", "Pulcherrima", "Achird", "Zubenelgenubi",
    "Vindemiatrix", "Sadachbia", "Sadaltager", "Sulafat",
]

DEFAULT_VOICES = ["Zephyr", "Achird"]
DEFAULT_SILENCE_MS = 500
DEFAULT_STYLE_PROMPT = "Read aloud in a warm and friendly tone without missing any word"


def get_text_hash(text: str) -> str:
    """Generate a hash of the text for verification."""
    return hashlib.md5(text.encode('utf-8')).hexdigest()[:8]


def convert_to_wav(audio_data: bytes, mime_type: str) -> bytes:
    """Generates a WAV file header for the given audio data."""
    parameters = parse_audio_mime_type(mime_type)
    bits_per_sample = parameters["bits_per_sample"]
    sample_rate = parameters["rate"]
    num_channels = 1
    data_size = len(audio_data)
    bytes_per_sample = bits_per_sample // 8
    block_align = num_channels * bytes_per_sample
    byte_rate = sample_rate * block_align
    chunk_size = 36 + data_size

    header = struct.pack(
        "<4sI4s4sIHHIIHH4sI",
        b"RIFF", chunk_size, b"WAVE", b"fmt ", 16, 1,
        num_channels, sample_rate, byte_rate, block_align,
        bits_per_sample, b"data", data_size
    )
    return header + audio_data


def parse_audio_mime_type(mime_type: str) -> dict:
    """Parses bits per sample and rate from an audio MIME type string."""
    bits_per_sample = 16
    rate = 24000

    parts = mime_type.split(";")
    for param in parts:
        param = param.strip()
        if param.lower().startswith("rate="):
            try:
                rate_str = param.split("=", 1)[1]
                rate = int(rate_str)
            except (ValueError, IndexError):
                pass
        elif param.startswith("audio/L"):
            try:
                bits_per_sample = int(param.split("L", 1)[1])
            except (ValueError, IndexError):
                pass

    return {"bits_per_sample": bits_per_sample, "rate": rate}


def clean_text(text: str, preserve_separators: bool = True) -> str:
    """
    Clean special characters from text while optionally preserving chapter separators.
    
    Args:
        text: Input text
        preserve_separators: If True, preserve PAGE BREAK markers
        
    Returns:
        Cleaned text
    """
    import logging
    
    if preserve_separators:
        # Count separators before
        separator_count_before = len(re.findall(r'---\s*PAGE\s*BREAK\s*---', text, flags=re.IGNORECASE))
        logging.info(f"Found {separator_count_before} separators before cleaning")
        
        # Temporarily replace separators with placeholder (use only safe characters)
        separator_placeholder = "___CHAPTER_BREAK_PLACEHOLDER___"
        text = re.sub(r'---\s*PAGE\s*BREAK\s*---', separator_placeholder, text, flags=re.IGNORECASE)
        
        # Count placeholders
        placeholder_count = text.count(separator_placeholder)
        logging.info(f"Replaced with {placeholder_count} placeholders")
    
    # Remove problematic special characters but keep basic punctuation
    # Keep: letters, numbers, spaces, basic punctuation (.,!?;:'"()-), Hindi characters
    # Remove: *, #, $, %, &, @, etc.
    # NOTE: Keep hyphens (-) as they're used in chapter separators
    text = re.sub(r'[*#$%&@^~`+=<>{}[\]\\|]', '', text)
    
    if preserve_separators:
        # Restore separators
        text = text.replace(separator_placeholder, "--- PAGE BREAK ---")
        
        # Count separators after
        separator_count_after = len(re.findall(r'---\s*PAGE\s*BREAK\s*---', text, flags=re.IGNORECASE))
        logging.info(f"Restored {separator_count_after} separators after cleaning")
    
    return text


def split_text_into_chunks(text: str, max_words: int = MAX_WORDS_PER_CHUNK) -> list:
    """
    Splits text into chunks of max_words, breaking at sentence boundaries.
    Returns list of text chunks - DETERMINISTIC.
    """
    # Normalize whitespace first for consistency
    text = re.sub(r'\s+', ' ', text.strip())
    
    # Split into sentences - Hindi and English
    sentence_pattern = r'(?<=[.!?।॥])\s+'
    sentences = re.split(sentence_pattern, text)
    
    chunks = []
    current_chunk = []
    current_word_count = 0
    
    for sentence in sentences:
        sentence = sentence.strip()
        if not sentence:
            continue
            
        sentence_words = sentence.split()
        sentence_word_count = len(sentence_words)
        
        # If single sentence exceeds limit, split by consistent boundaries
        if sentence_word_count > max_words:
            clause_pattern = r'([,;:])\s+'
            clauses = re.split(clause_pattern, sentence)
            
            for clause in clauses:
                clause = clause.strip()
                if not clause:
                    continue
                clause_words = clause.split()
                clause_word_count = len(clause_words)
                
                if current_word_count + clause_word_count > max_words and current_chunk:
                    chunks.append(' '.join(current_chunk))
                    current_chunk = [clause]
                    current_word_count = clause_word_count
                else:
                    current_chunk.append(clause)
                    current_word_count += clause_word_count
        else:
            if current_word_count + sentence_word_count > max_words and current_chunk:
                chunks.append(' '.join(current_chunk))
                current_chunk = [sentence]
                current_word_count = sentence_word_count
            else:
                current_chunk.append(sentence)
                current_word_count += sentence_word_count
    
    if current_chunk:
        chunks.append(' '.join(current_chunk))
    
    return chunks if chunks else [text]


def synthesize_text(client: genai.Client, text: str, voice_name: str,
                   output_file: str, style_prompt: str = None) -> Tuple[bool, bool]:
    """
    Synthesizes speech from text using Gemini TTS.
    
    Returns:
        tuple[bool, bool]: (success, api_key_failed)
    """
    try:
        if style_prompt:
            content_text = f"{style_prompt}: {text}"
        else:
            content_text = text
        
        contents = [
            types.Content(
                role="user",
                parts=[types.Part.from_text(text=content_text)],
            ),
        ]
        
        generate_content_config = types.GenerateContentConfig(
            temperature=1,
            response_modalities=["audio"],
            speech_config=types.SpeechConfig(
                voice_config=types.VoiceConfig(
                    prebuilt_voice_config=types.PrebuiltVoiceConfig(
                        voice_name=voice_name
                    )
                )
            ),
        )

        # Generate audio (streaming)
        audio_chunks = []
        for chunk in client.models.generate_content_stream(
            model="gemini-2.5-flash-preview-tts",
            contents=contents,
            config=generate_content_config,
        ):
            if (chunk.candidates and chunk.candidates[0].content and
                chunk.candidates[0].content.parts):
                part = chunk.candidates[0].content.parts[0]
                if part.inline_data and part.inline_data.data:
                    audio_chunks.append(part.inline_data.data)
        
        if not audio_chunks:
            return False, False
        
        # Combine all audio chunks
        combined_audio = b''.join(audio_chunks)
        
        # Convert to WAV format
        wav_data = convert_to_wav(combined_audio, "audio/L16;rate=24000")
        
        # Save to file
        with open(output_file, "wb") as f:
            f.write(wav_data)
        
        return True, False
        
    except Exception as e:
        error_msg = str(e).lower()
        api_key_failed = any(keyword in error_msg for keyword in [
            'quota', 'rate limit', 'limit exceeded',
            'invalid api key', 'authentication', 'unauthorized',
            'permission denied', 'api key'
        ])
        
        return False, api_key_failed


class AudiobookGenerator:
    """Main class for generating audiobooks with progress callbacks."""
    
    def __init__(self, api_keys: List[str], voices: List[str] = None,
                 silence_ms: int = DEFAULT_SILENCE_MS,
                 delay_seconds: int = DEFAULT_DELAY_SECONDS,
                 style_prompt: str = DEFAULT_STYLE_PROMPT):
        """
        Initialize the audiobook generator.
        
        Args:
            api_keys: List of Gemini API keys for rotation
            voices: List of voice names to alternate between
            silence_ms: Silence duration between chapters in milliseconds
            delay_seconds: Delay between API calls in seconds
            style_prompt: Style prompt for narration
        """
        self.api_keys = api_keys
        self.clients = [genai.Client(api_key=key) for key in api_keys]
        self.current_client_idx = 0
        self.voices = voices or DEFAULT_VOICES
        self.silence_ms = silence_ms
        self.delay_seconds = delay_seconds
        self.style_prompt = style_prompt
        self.cancelled = False
        
    def cancel(self):
        """Cancel the current generation."""
        self.cancelled = True
    
    def validate_chapter_separator(self, text: str, separator: str = None) -> Tuple[bool, int, List[str]]:
        """
        Validate chapter separator in text.
        
        Returns:
            (is_valid, chapter_count, preview_chapters)
        """
        if separator:
            # Custom separator
            pattern = re.escape(separator)
        else:
            # Default: PAGE BREAK
            pattern = r'\n*---\s*PAGE\s*BREAK\s*---\n*'
        
        pages = re.split(pattern, text, flags=re.IGNORECASE)
        pages = [p.strip() for p in pages if p.strip()]
        
        # Check if only 1 chapter but text is very long (likely missing breaks)
        if len(pages) == 1:
            word_count = len(text.split())
            if word_count > 5000:  # More than 5000 words in single chapter
                # Return as invalid - likely missing chapter breaks
                return False, 0, ["Warning: Book appears to have no chapter breaks but is very long"]
        
        # Get preview of first 5 chapters (first 100 chars each)
        preview = []
        for i, page in enumerate(pages[:5]):
            preview_text = page[:100].replace('\n', ' ')
            if len(page) > 100:
                preview_text += "..."
            preview.append(f"Chapter {i+1}: {preview_text}")
        
        return len(pages) > 0, len(pages), preview
    
    def estimate_time(self, text: str) -> int:
        """
        Estimate generation time in minutes.
        
        Returns:
            Estimated minutes
        """
        word_count = len(text.split())
        # ~150 words per minute of audio + API delay
        audio_minutes = word_count / 150
        api_calls = (word_count // MAX_WORDS_PER_CHUNK) + 1
        delay_minutes = (api_calls * self.delay_seconds) / 60
        
        return int(audio_minutes + delay_minutes) + 1
    
    def generate_from_text(self, text: str, output_path: str,
                          separator: str = None,
                          progress_callback: Callable[[int, int, str], None] = None) -> bool:
        """
        Generate audiobook from text.
        
        Args:
            text: Input text
            output_path: Path to save final audiobook
            separator: Custom chapter separator (None for default)
            progress_callback: Function(current, total, message) for progress updates
            
        Returns:
            True if successful, False otherwise
        """
        self.cancelled = False
        
        # Clean text of special characters while preserving separators
        text = clean_text(text, preserve_separators=True)
        
        # Split text into pages
        if separator:
            pattern = re.escape(separator)
        else:
            pattern = r'\n*---\s*PAGE\s*BREAK\s*---\n*'
        
        pages = re.split(pattern, text, flags=re.IGNORECASE)
        pages = [p.strip() for p in pages if p.strip()]
        
        # Debug logging
        import logging
        logging.info(f"Detected {len(pages)} chapters after cleaning text")
        
        if not pages:
            return False
        
        total_pages = len(pages)
        
        # Create deterministic output directory based on input text hash
        # This ensures resume works even if output path changes
        text_hash = hashlib.md5(text.encode()).hexdigest()[:12]
        output_path = Path(output_path)
        
        # Use a consistent directory name based on text content
        # This makes resume work regardless of output filename
        base_name = output_path.stem
        output_dir = output_path.parent / f"{base_name}_audio_chapters"
        output_dir.mkdir(exist_ok=True)
        
        progress_file = output_dir / "progress.txt"
        
        # Load completed chapters
        completed_chapters = {}
        if progress_file.exists():
            with open(progress_file, "r") as f:
                for line in f:
                    line = line.strip()
                    if line and '|' in line:
                        parts = line.split('|')
                        if len(parts) == 2:
                            completed_chapters[parts[0]] = parts[1]
        
        # Process each page (chapter)
        audio_clips = []
        
        for i, page_text in enumerate(pages):
            if self.cancelled:
                if progress_callback:
                    progress_callback(i + 1, total_pages, "Cancelled by user")
                return False
            
            # Split into chunks if needed
            chunks = split_text_into_chunks(page_text, MAX_WORDS_PER_CHUNK)
            needs_splitting = len(chunks) > 1
            
            # Process each chunk
            for chunk_idx, chunk_text in enumerate(chunks):
                if self.cancelled:
                    if progress_callback:
                        progress_callback(i + 1, total_pages, "Cancelled by user")
                    return False
                
                # Generate unique filename for this chunk
                if needs_splitting:
                    chapter_file = output_dir / f"chapter_{i+1:03d}_part_{chunk_idx+1:03d}.wav"
                    progress_key = f"chapter_{i+1:03d}_part_{chunk_idx+1:03d}"
                else:
                    chapter_file = output_dir / f"chapter_{i+1:03d}.wav"
                    progress_key = f"chapter_{i+1:03d}"
                
                # Generate hash for this chunk
                chunk_hash = hashlib.md5(chunk_text.encode()).hexdigest()
                
                # Check if already completed with same content
                if progress_key in completed_chapters:
                    stored_hash = completed_chapters.get(progress_key)
                    if stored_hash == chunk_hash and chapter_file.exists():
                        try:
                            audio_clips.append(AudioSegment.from_wav(chapter_file))
                            if needs_splitting:
                                msg = f"Loaded existing: Chapter {i + 1}/{total_pages}, Part {chunk_idx + 1}/{len(chunks)}"
                                if progress_callback:
                                    progress_callback(i + 1, total_pages, msg)
                            else:
                                msg = f"Loaded existing: Chapter {i + 1}/{total_pages}"
                                if progress_callback:
                                    progress_callback(i + 1, total_pages, msg)
                            continue
                        except:
                            pass  # Re-synthesize if file is corrupted
                    else:
                        if progress_callback:
                            progress_callback(i + 1, total_pages, f"Text changed for Chapter {i+1}, re-synthesizing...")
                
                # Try synthesis with key rotation
                success = False
                attempts = 0
                max_attempts = len(self.clients)
                
                while not success and attempts < max_attempts:
                    if len(self.clients) == 0:
                        if progress_callback:
                            progress_callback(i + 1, total_pages, "ERROR: All API keys exhausted!")
                        return False
                    
                    client = self.clients[self.current_client_idx]
                    voice_to_use = self.voices[i % len(self.voices)]
                    
                    # Detailed progress message
                    if needs_splitting:
                        msg = f"🎙️ Synthesizing Chapter {i + 1}/{total_pages}, Part {chunk_idx + 1}/{len(chunks)} (Voice: {voice_to_use}, API Key: {self.current_client_idx + 1}/{len(self.clients)})"
                    else:
                        msg = f"🎙️ Synthesizing Chapter {i + 1}/{total_pages} (Voice: {voice_to_use}, API Key: {self.current_client_idx + 1}/{len(self.clients)})"
                    
                    if progress_callback:
                        progress_callback(i + 1, total_pages, msg)
                    
                    success, api_key_failed = synthesize_text(
                        client, 
                        chunk_text, 
                        voice_to_use, 
                        str(chapter_file),
                        style_prompt=self.style_prompt
                    )
                    
                    if success:
                        # Success - move to next key for next chunk
                        self.current_client_idx = (self.current_client_idx + 1) % len(self.clients)
                        
                        try:
                            audio_clips.append(AudioSegment.from_wav(chapter_file))
                            
                            # Success message
                            if needs_splitting:
                                msg = f"✅ Completed Chapter {i + 1}/{total_pages}, Part {chunk_idx + 1}/{len(chunks)}"
                            else:
                                msg = f"✅ Completed Chapter {i + 1}/{total_pages}"
                            
                            if progress_callback:
                                progress_callback(i + 1, total_pages, msg)
                            
                            # Save progress with hash
                            with open(progress_file, "a") as f:
                                f.write(f"{progress_key}|{chunk_hash}\n")
                            
                            # Add delay before next request (except for last chunk of last chapter)
                            is_last_chunk = (i == total_pages - 1) and (chunk_idx == len(chunks) - 1)
                            if not is_last_chunk:
                                wait_msg = f"⏳ Waiting {self.delay_seconds}s before next chapter..."
                                if progress_callback:
                                    progress_callback(i + 1, total_pages, wait_msg)
                                time.sleep(self.delay_seconds)
                                
                        except Exception as e:
                            if progress_callback:
                                progress_callback(i + 1, total_pages, f"❌ Failed to load audio: {e}")
                            success = False
                            
                    elif api_key_failed:
                        # API key failed permanently - remove it
                        if progress_callback:
                            progress_callback(i + 1, total_pages, f"⚠️ API key #{self.current_client_idx + 1} failed. Removing from rotation...")
                        
                        removed_client = self.clients.pop(self.current_client_idx)
                        del removed_client
                        
                        # Adjust index if necessary
                        if self.current_client_idx >= len(self.clients) and len(self.clients) > 0:
                            self.current_client_idx = 0
                        
                        attempts += 1
                        
                        if len(self.clients) > 0:
                            if progress_callback:
                                progress_callback(i + 1, total_pages, f"🔄 Retrying with API key #{self.current_client_idx + 1}...")
                            time.sleep(1)  # Brief delay before retry
                    else:
                        # Temporary failure - try next key
                        if progress_callback:
                            progress_callback(i + 1, total_pages, f"⚠️ Temporary failure. Trying next API key...")
                        self.current_client_idx = (self.current_client_idx + 1) % len(self.clients)
                        attempts += 1
                        time.sleep(1)  # Brief delay before retry
                
                if not success:
                    if progress_callback:
                        progress_callback(i + 1, total_pages, f"❌ Failed after trying all API keys")
                    return False
        
        if not audio_clips:
            return False
        
        # Combine audio clips
        if progress_callback:
            progress_callback(total_pages, total_pages, "Combining audio clips...")
        
        silence = AudioSegment.silent(duration=self.silence_ms)
        final_audio = AudioSegment.empty()
        
        for i, clip in enumerate(audio_clips):
            final_audio += clip
            if i < len(audio_clips) - 1:
                final_audio += silence
        
        # Export final audiobook
        try:
            output_format = output_path.suffix.lstrip('.').lower()
            if not output_format:
                output_format = "mp3"
            
            output_path.parent.mkdir(parents=True, exist_ok=True)
            final_audio.export(output_path, format=output_format)
            
            if progress_callback:
                duration = len(final_audio) / 1000
                progress_callback(total_pages, total_pages,
                                f"Complete! Duration: {duration:.1f}s")
            
            return True
        except Exception:
            return False
