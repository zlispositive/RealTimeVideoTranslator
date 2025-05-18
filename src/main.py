#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
VideoTranslator - Real-time audio transcription and translation application

This application creates a translucent overlay window that transcribes Spanish audio
from videos and displays both the original transcription and an English translation.
"""

import sys
import threading

from PyQt6.QtWidgets import QApplication

from ui.main_window import MainWindow
from audio.capture import AudioCapture
from models.transcriber import Transcriber
from models.translator import Translator
from utils.config import Config


def main():
    """Main entry point for the application."""
    
    # Initialize configuration
    config = Config()
    
    # Create QApplication instance
    app = QApplication(sys.argv)
    
    # Create the main window
    main_window = MainWindow(config)
    
    # Initialize models
    transcriber = Transcriber(config)
    translator = Translator(config)
    
    # Initialize audio capture
    audio_capture = AudioCapture(
        transcriber=transcriber,
        translator=translator,
        callback=main_window.update_text,
        config=config
    )
    
    # Start audio processing in a separate thread
    capture_thread = threading.Thread(target=audio_capture.start_capture)
    capture_thread.daemon = True
    capture_thread.start()
    
    # Show the main window
    main_window.show()
    
    # Start the application event loop
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
