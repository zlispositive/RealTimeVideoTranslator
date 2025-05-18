#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""Configuration handler for the application."""

import os
import json
from pathlib import Path


class Config:
    """Configuration manager for the application."""
    
    DEFAULT_CONFIG = {
        # Window settings
        "window": {
            "opacity": 0.8,
            "width": 800,
            "height": 200,
            "font_size": 14,
            "position": [100, 100],  # [x, y] coordinates
            "always_on_top": True,
        },
        
        # Audio settings
        "audio": {
            "sample_rate": 16000,
            "channels": 1,
            "chunk_size": 1024,
            "device_index": None,  # Auto-select
            "recording_time": 5,  # Seconds to buffer for transcription
            "sensitivity": 0.5,  # Sensitivity for voice activity detection
        },
        
        # Model settings
        "models": {
            "transcription": {
                "model_name": "openai/whisper-base",
                "source_language": "es",
                "compute_type": "int8",
                "device": "auto",  # 'cpu', 'cuda', 'mps', or 'auto'
            },
            "translation": {
                "model_name": "facebook/nllb-200-distilled-600M",
                "source_language": "spa_Latn",  # Spanish (Latin script)
                "target_language": "eng_Latn",  # English (Latin script)
                "compute_type": "int8",
                "device": "auto",  # 'cpu', 'cuda', 'mps', or 'auto'
            }
        },
        
        # UI settings
        "ui": {
            "transcription_text_color": "#FFFFFF",  # White
            "translation_text_color": "#AAFFAA",    # Light green
            "background_color": "#000000",          # Black
            "show_controls": True,
            "auto_hide_controls": True,
        }
    }
    
    def __init__(self, config_file=None):
        """Initialize the configuration.
        
        Args:
            config_file: Path to the config file. If None, use default.
        """
        self.config_dir = Path.home() / ".videotranslator"
        self.config_path = self.config_dir / "config.json"
        
        # Create config directory if it doesn't exist
        os.makedirs(self.config_dir, exist_ok=True)
        
        # Load config from file or create default
        if os.path.exists(self.config_path):
            self.load_config()
        else:
            self.config = self.DEFAULT_CONFIG
            self.save_config()
    
    def load_config(self):
        """Load configuration from disk."""
        with open(self.config_path, "r") as f:
            loaded_config = json.load(f)
            
        # Update with default values if keys are missing
        self.config = self.DEFAULT_CONFIG.copy()
        self._update_dict_recursive(self.config, loaded_config)
    
    def save_config(self):
        """Save configuration to disk."""
        with open(self.config_path, "w") as f:
            json.dump(self.config, f, indent=2)
    
    def _update_dict_recursive(self, target_dict, source_dict):
        """Recursively update dictionary, preserving nested structure."""
        for key, value in source_dict.items():
            if key in target_dict and isinstance(target_dict[key], dict) and isinstance(value, dict):
                self._update_dict_recursive(target_dict[key], value)
            else:
                target_dict[key] = value
    
    def get(self, section, key=None):
        """Get a configuration value.
        
        Args:
            section: The configuration section.
            key: The specific key within the section. If None, return the entire section.
            
        Returns:
            The configuration value.
        """
        if section not in self.config:
            return None
        
        if key is None:
            return self.config[section]
        
        if key not in self.config[section]:
            return None
        
        return self.config[section][key]
    
    def set(self, section, key, value):
        """Set a configuration value.
        
        Args:
            section: The configuration section.
            key: The specific key within the section.
            value: The value to set.
        """
        if section not in self.config:
            self.config[section] = {}
        
        self.config[section][key] = value
        self.save_config()
    
    def get_window_settings(self):
        """Get window settings.
        
        Returns:
            Dictionary of window settings.
        """
        return self.config["window"]
    
    def get_audio_settings(self):
        """Get audio settings.
        
        Returns:
            Dictionary of audio settings.
        """
        return self.config["audio"]
    
    def get_transcription_settings(self):
        """Get transcription model settings.
        
        Returns:
            Dictionary of transcription settings.
        """
        return self.config["models"]["transcription"]
    
    def get_translation_settings(self):
        """Get translation model settings.
        
        Returns:
            Dictionary of translation settings.
        """
        return self.config["models"]["translation"]
    
    def get_ui_settings(self):
        """Get UI settings.
        
        Returns:
            Dictionary of UI settings.
        """
        return self.config["ui"]
