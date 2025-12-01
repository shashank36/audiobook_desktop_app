"""
Configuration and persistence manager for the audiobook desktop app.
Handles API keys, user preferences, and logging setup.
"""

import json
import os
import logging
from pathlib import Path
from typing import List, Dict, Any
from datetime import datetime


class ConfigManager:
    """Manages application configuration and persistence."""
    
    def __init__(self):
        """Initialize config manager with app data directory."""
        # Get app data directory based on OS
        if os.name == 'nt':  # Windows
            app_data = os.getenv('APPDATA')
            self.app_dir = Path(app_data) / "AudiobookGenerator"
        else:  # macOS/Linux (for development)
            home = Path.home()
            self.app_dir = home / ".audiobook_generator"
        
        self.app_dir.mkdir(parents=True, exist_ok=True)
        self.config_file = self.app_dir / "config.json"
        self.log_dir = self.app_dir / "logs"
        self.log_dir.mkdir(exist_ok=True)
        
        self.config = self._load_config()
        self._setup_logging()
    
    def _load_config(self) -> Dict[str, Any]:
        """Load configuration from file."""
        if self.config_file.exists():
            try:
                with open(self.config_file, 'r', encoding='utf-8') as f:
                    return json.load(f)
            except Exception as e:
                logging.error(f"Failed to load config: {e}")
                return self._default_config()
        return self._default_config()
    
    def _default_config(self) -> Dict[str, Any]:
        """Return default configuration."""
        return {
            "api_keys": [],
            "language": "Hindi",
            "default_voices": ["Zephyr", "Achird"],
            "silence_ms": 500,
            "delay_seconds": 2,
            "style_prompt": "Read aloud in a warm and friendly tone without missing any word",
            "bgm_volume": 20,  # Percentage (0-100)
            "bgm_fade_in": 3000,  # milliseconds
            "bgm_fade_out": 3000,  # milliseconds
            "last_output_dir": "",
            "custom_separator": "",
        }
    
    def _save_config(self):
        """Save configuration to file."""
        try:
            with open(self.config_file, 'w', encoding='utf-8') as f:
                json.dump(self.config, f, indent=2, ensure_ascii=False)
        except Exception as e:
            logging.error(f"Failed to save config: {e}")
    
    def _setup_logging(self):
        """Setup logging to file."""
        log_file = self.log_dir / f"app_{datetime.now().strftime('%Y%m%d')}.log"
        
        # Configure logging
        logging.basicConfig(
            level=logging.INFO,
            format='%(asctime)s - %(levelname)s - %(message)s',
            handlers=[
                logging.FileHandler(log_file, encoding='utf-8'),
                logging.StreamHandler()  # Also log to console
            ]
        )
        
        # Rotate old logs (keep last 10 files)
        self._rotate_logs()
        
        logging.info("Application started")
        logging.info(f"Config directory: {self.app_dir}")
    
    def _rotate_logs(self):
        """Keep only the last 10 log files."""
        try:
            log_files = sorted(self.log_dir.glob("app_*.log"))
            if len(log_files) > 10:
                for old_log in log_files[:-10]:
                    old_log.unlink()
        except Exception as e:
            logging.error(f"Failed to rotate logs: {e}")
    
    # API Key Management
    def get_api_keys(self) -> List[str]:
        """Get list of API keys."""
        return self.config.get("api_keys", [])
    
    def add_api_key(self, key: str) -> bool:
        """Add a new API key."""
        keys = self.config.get("api_keys", [])
        key = key.strip()
        
        if not key:
            return False
        
        if key not in keys:
            keys.append(key)
            self.config["api_keys"] = keys
            self._save_config()
            logging.info(f"Added new API key (total: {len(keys)})")
            return True
        return False
    
    def remove_api_key(self, key: str) -> bool:
        """Remove an API key."""
        keys = self.config.get("api_keys", [])
        if key in keys:
            keys.remove(key)
            self.config["api_keys"] = keys
            self._save_config()
            logging.info(f"Removed API key (remaining: {len(keys)})")
            return True
        return False
    
    def clear_api_keys(self):
        """Clear all API keys."""
        self.config["api_keys"] = []
        self._save_config()
        logging.info("Cleared all API keys")
    
    # Preferences
    def get_language(self) -> str:
        """Get selected language."""
        return self.config.get("language", "Hindi")
    
    def set_language(self, language: str):
        """Set language preference."""
        self.config["language"] = language
        self._save_config()
        logging.info(f"Language set to: {language}")
    
    def get_default_voices(self) -> List[str]:
        """Get default voices."""
        return self.config.get("default_voices", ["Zephyr", "Achird"])
    
    def set_default_voices(self, voices: List[str]):
        """Set default voices."""
        self.config["default_voices"] = voices
        self._save_config()
    
    def get_silence_ms(self) -> int:
        """Get silence duration in milliseconds."""
        return self.config.get("silence_ms", 500)
    
    def set_silence_ms(self, ms: int):
        """Set silence duration."""
        self.config["silence_ms"] = ms
        self._save_config()
    
    def get_delay_seconds(self) -> int:
        """Get API delay in seconds."""
        return self.config.get("delay_seconds", 2)
    
    def set_delay_seconds(self, seconds: int):
        """Set API delay."""
        self.config["delay_seconds"] = seconds
        self._save_config()
    
    def get_style_prompt(self) -> str:
        """Get narration style prompt."""
        return self.config.get("style_prompt",
                              "Read aloud in a warm and friendly tone without missing any word")
    
    def set_style_prompt(self, prompt: str):
        """Set style prompt."""
        self.config["style_prompt"] = prompt
        self._save_config()
    
    def get_bgm_volume(self) -> int:
        """Get BGM volume percentage (0-100)."""
        return self.config.get("bgm_volume", 20)
    
    def set_bgm_volume(self, volume: int):
        """Set BGM volume percentage."""
        self.config["bgm_volume"] = max(0, min(100, volume))
        self._save_config()
    
    def get_bgm_fade_in(self) -> int:
        """Get BGM fade in duration in milliseconds."""
        return self.config.get("bgm_fade_in", 3000)
    
    def set_bgm_fade_in(self, ms: int):
        """Set BGM fade in duration."""
        self.config["bgm_fade_in"] = ms
        self._save_config()
    
    def get_bgm_fade_out(self) -> int:
        """Get BGM fade out duration in milliseconds."""
        return self.config.get("bgm_fade_out", 3000)
    
    def set_bgm_fade_out(self, ms: int):
        """Set BGM fade out duration."""
        self.config["bgm_fade_out"] = ms
        self._save_config()
    
    def get_last_output_dir(self) -> str:
        """Get last used output directory."""
        return self.config.get("last_output_dir", "")
    
    def set_last_output_dir(self, directory: str):
        """Set last used output directory."""
        self.config["last_output_dir"] = directory
        self._save_config()
    
    def get_custom_separator(self) -> str:
        """Get custom chapter separator."""
        return self.config.get("custom_separator", "")
    
    def set_custom_separator(self, separator: str):
        """Set custom chapter separator."""
        self.config["custom_separator"] = separator
        self._save_config()
    
    # Validation
    @staticmethod
    def validate_api_key(key: str) -> bool:
        """Basic validation for API key format."""
        key = key.strip()
        # Gemini API keys typically start with 'AIza' and are 39 characters
        return len(key) >= 30 and key.startswith('AIza')
    
    @staticmethod
    def validate_file_path(path: str) -> bool:
        """Validate file path exists."""
        return Path(path).exists()
    
    @staticmethod
    def validate_text_file(path: str) -> bool:
        """Validate text file exists and is readable."""
        try:
            p = Path(path)
            if not p.exists():
                return False
            with open(p, 'r', encoding='utf-8') as f:
                f.read(100)  # Try reading first 100 chars
            return True
        except Exception:
            return False
