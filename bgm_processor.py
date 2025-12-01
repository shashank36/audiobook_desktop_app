"""
Background music processor for audiobook files.
Refactored from add_bgm.py with progress callback support.
"""

from pathlib import Path
from pydub import AudioSegment
from typing import Callable, Optional
import logging


def apply_bgm_to_file(
    audiobook_path: str,
    bgm_path: str,
    output_path: str,
    bgm_volume_percent: int = 20,
    fade_in_duration: int = 3000,
    fade_out_duration: int = 3000,
    loop_bgm: bool = True,
    progress_callback: Callable[[int, str], None] = None
) -> bool:
    """
    Adds background music to an audiobook.
    
    Args:
        audiobook_path: Path to the audiobook file
        bgm_path: Path to the background music file
        output_path: Path to save the final output
        bgm_volume_percent: BGM volume as percentage (0-100), voice will be 100-this
        fade_in_duration: Fade in duration for BGM in milliseconds
        fade_out_duration: Fade out duration for BGM in milliseconds
        loop_bgm: Whether to loop the BGM to match audiobook length
        progress_callback: Function(progress_percent, message) for updates
        
    Returns:
        True if successful, False otherwise
    """
    try:
        # Load audiobook
        if progress_callback:
            progress_callback(10, "Loading audiobook...")
        
        logging.info(f"Loading audiobook from: {audiobook_path}")
        audiobook = AudioSegment.from_file(audiobook_path)
        audiobook_duration = len(audiobook)
        logging.info(f"Audiobook duration: {audiobook_duration / 1000:.2f} seconds")
        
        # Load BGM
        if progress_callback:
            progress_callback(20, "Loading background music...")
        
        logging.info(f"Loading background music from: {bgm_path}")
        bgm = AudioSegment.from_file(bgm_path)
        bgm_duration = len(bgm)
        logging.info(f"BGM duration: {bgm_duration / 1000:.2f} seconds")
        
        # Adjust BGM volume
        # Convert percentage to dB: 20% -> -14dB, 15% -> -16.5dB
        bgm_volume_db = -20 + (bgm_volume_percent / 5)
        
        if progress_callback:
            progress_callback(30, f"Adjusting BGM volume to {bgm_volume_percent}%...")
        
        logging.info(f"Adjusting BGM volume to {bgm_volume_percent}% ({bgm_volume_db:.1f} dB)")
        bgm = bgm + bgm_volume_db
        
        # Loop or trim BGM to match audiobook length
        if loop_bgm and bgm_duration < audiobook_duration:
            if progress_callback:
                progress_callback(40, "Looping background music...")
            
            loops_needed = (audiobook_duration // bgm_duration) + 1
            bgm = bgm * loops_needed
            logging.info(f"Created {loops_needed} loops of BGM")
        
        # Trim BGM to exact audiobook length
        bgm = bgm[:audiobook_duration]
        logging.info(f"BGM trimmed to: {len(bgm) / 1000:.2f} seconds")
        
        # Apply fade in and fade out to BGM
        if fade_in_duration > 0:
            if progress_callback:
                progress_callback(50, "Applying fade in...")
            
            logging.info(f"Applying {fade_in_duration}ms fade in to BGM")
            bgm = bgm.fade_in(fade_in_duration)
        
        if fade_out_duration > 0:
            if progress_callback:
                progress_callback(60, "Applying fade out...")
            
            logging.info(f"Applying {fade_out_duration}ms fade out to BGM")
            bgm = bgm.fade_out(fade_out_duration)
        
        # Overlay BGM onto audiobook
        if progress_callback:
            progress_callback(70, "Mixing audio with background music...")
        
        logging.info("Mixing audiobook with background music")
        final_audio = audiobook.overlay(bgm)
        
        # Export the final audiobook with BGM
        if progress_callback:
            progress_callback(90, "Exporting final audio...")
        
        output_format = Path(output_path).suffix.lstrip('.').lower()
        if not output_format:
            output_format = "mp3"
        
        logging.info(f"Exporting final audiobook to: {output_path}")
        final_audio.export(output_path, format=output_format)
        
        duration = len(final_audio) / 1000
        logging.info(f"Successfully created audiobook with BGM (duration: {duration:.2f}s)")
        
        if progress_callback:
            progress_callback(100, f"Complete! Duration: {duration:.1f}s")
        
        return True
        
    except Exception as e:
        logging.error(f"Failed to apply BGM: {e}")
        if progress_callback:
            progress_callback(0, f"Error: {str(e)}")
        return False


def create_preview(audiobook_path: str, duration_seconds: int = 30) -> Optional[AudioSegment]:
    """
    Create a preview of the audiobook (first N seconds).
    
    Args:
        audiobook_path: Path to audiobook file
        duration_seconds: Duration of preview in seconds
        
    Returns:
        AudioSegment preview or None if failed
    """
    try:
        audio = AudioSegment.from_file(audiobook_path)
        preview_duration_ms = duration_seconds * 1000
        
        if len(audio) > preview_duration_ms:
            return audio[:preview_duration_ms]
        return audio
    except Exception as e:
        logging.error(f"Failed to create preview: {e}")
        return None
