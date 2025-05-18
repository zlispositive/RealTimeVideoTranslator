#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Test fixtures for AudioTranslator tests.
"""

import pytest
from unittest.mock import MagicMock
from PyQt6.QtWidgets import QApplication

# Create a fixture for the QApplication instance
@pytest.fixture
def app():
    """Create a QApplication instance."""
    app = QApplication([])
    yield app
    app.quit()


# Create a mock config fixture
@pytest.fixture
def mock_config():
    """Create a mock Config object."""
    config = MagicMock()
    
    # Configure window settings
    config.get_window_settings.return_value = {
        "width": 800,
        "height": 200,
        "font_size": 14,
        "position": [100, 100],
        "opacity": 0.8,
        "always_on_top": True
    }
    
    # Configure UI settings
    config.get_ui_settings.return_value = {
        "transcription_text_color": "#FFFFFF",
        "translation_text_color": "#AAFFAA",
        "background_color": "#000000",
        "show_controls": True,
        "auto_hide_controls": True
    }
    
    # Configure audio settings
    config.get_audio_settings.return_value = {
        "sample_rate": 16000,
        "channels": 1,
        "chunk_size": 1024,
        "device_index": None,
        "recording_time": 5,
        "sensitivity": 0.5
    }
    
    # Configure transcription settings
    config.get_transcription_settings.return_value = {
        "model_name": "openai/whisper-base",
        "source_language": "es",
        "compute_type": "int8",
        "device": "auto"
    }
    
    # Configure translation settings
    config.get_translation_settings.return_value = {
        "model_name": "facebook/nllb-200-distilled-600M",
        "source_language": "spa_Latn",
        "target_language": "eng_Latn",
        "compute_type": "int8",
        "device": "auto"
    }
    
    return config


# Mock for transcriber
@pytest.fixture
def mock_transcriber():
    """Create a mock Transcriber object."""
    transcriber = MagicMock()
    transcriber.transcribe.return_value = "Texto en español para pruebas."
    return transcriber


# Mock for translator
@pytest.fixture
def mock_translator():
    """Create a mock Translator object."""
    translator = MagicMock()
    translator.translate.return_value = "English text for testing."
    return translator
