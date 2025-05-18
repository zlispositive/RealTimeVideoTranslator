#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Unit tests for MainWindow class.
"""

import pytest
from PyQt6.QtCore import Qt
from src.ui.main_window import MainWindow


class TestMainWindow:
    """Tests for the MainWindow class."""
    
    def test_initialization(self, app, mock_config):
        """Test that MainWindow initializes without errors."""
        # Create the window
        window = MainWindow(mock_config)
        
        # Check that attributes were properly initialized
        assert hasattr(window, 'original_text')
        assert hasattr(window, 'translated_text')
        assert window.original_text == "Esperando audio en español..."
        assert window.translated_text == "Waiting for Spanish audio..."
    
    def test_text_labels(self, app, mock_config):
        """Test that text labels are properly initialized."""
        # Create the window
        window = MainWindow(mock_config)
        
        # Check default text in labels
        assert window.original_text_label.text() == "Esperando audio en español..."
        assert window.translated_text_label.text() == "Waiting for Spanish audio..."
    
    def test_update_text(self, app, mock_config):
        """Test the update_text method."""
        # Create the window
        window = MainWindow(mock_config)
        
        # Test updating the text
        window.update_text("Texto de prueba", "Test text")
        
        # Check that attributes were updated
        assert window.original_text == "Texto de prueba"
        assert window.translated_text == "Test text"
        
        # Check that labels were updated
        assert window.original_text_label.text() == "Texto de prueba"
        assert window.translated_text_label.text() == "Test text"
    
    def test_window_properties(self, app, mock_config):
        """Test window properties."""
        # Create the window
        window = MainWindow(mock_config)
        
        # Check window flags
        assert bool(window.windowFlags() & Qt.WindowType.FramelessWindowHint)
        assert bool(window.windowFlags() & Qt.WindowType.WindowStaysOnTopHint)
        
        # Check window size
        assert window.width() == 800
        assert window.height() == 200
        
        # Check window position
        assert window.x() == 100
        assert window.y() == 100
