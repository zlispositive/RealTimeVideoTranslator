#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""Main window for the translucent overlay application."""

from PyQt6.QtWidgets import (
    QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, QLabel,
    QPushButton, QSizeGrip, QFrame
)
from PyQt6.QtCore import Qt, QPoint
from PyQt6.QtGui import QColor


class MainWindow(QMainWindow):
    """Main application window with translucent overlay."""
    
    def __init__(self, config):
        """Initialize the main window.
        
        Args:
            config: Configuration object.
        """
        super().__init__()
        
        self.config = config
        self.window_settings = config.get_window_settings()
        self.ui_settings = config.get_ui_settings()
        
        # Window settings
        self.setWindowTitle("AudioTranslator")
        self.setWindowFlags(
            Qt.WindowType.FramelessWindowHint | 
            Qt.WindowType.WindowStaysOnTopHint
        )
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)
        
        # Set initial window geometry
        self.resize(
            self.window_settings["width"], 
            self.window_settings["height"]
        )
        self.move(
            self.window_settings["position"][0], 
            self.window_settings["position"][1]
        )
        
        # Default text - moved before setup_ui() to fix initialization order
        self.original_text = "Esperando audio en español..."
        self.translated_text = "Waiting for Spanish audio..."
        
        # Setup UI
        self.setup_ui()
        
        # Variables for window dragging
        self.dragging = False
        self.drag_position = QPoint()
        
        # Update the text display
        self.update_text(self.original_text, self.translated_text)
    
    def setup_ui(self):
        """Set up the user interface."""
        # Create central widget and main layout
        self.central_widget = QWidget()
        self.setCentralWidget(self.central_widget)
        
        # Main layout
        self.main_layout = QVBoxLayout(self.central_widget)
        self.main_layout.setContentsMargins(10, 10, 10, 10)
        self.main_layout.setSpacing(5)
        
        # Background frame with opacity
        self.bg_frame = QFrame(self.central_widget)
        bg_color = QColor(self.ui_settings["background_color"])
        bg_color.setAlpha(int(self.window_settings["opacity"] * 255))
        
        # Set stylesheet for the frame
        self.bg_frame.setStyleSheet(
            f"background-color: rgba({bg_color.red()}, {bg_color.green()}, "
            f"{bg_color.blue()}, {bg_color.alpha() / 255.0});"
            f"border-radius: 10px;"
        )
        
        self.bg_layout = QVBoxLayout(self.bg_frame)
        self.bg_layout.setContentsMargins(15, 15, 15, 15)
        self.bg_layout.setSpacing(10)
        
        # Header with controls
        self.header_layout = QHBoxLayout()
        
        # Close button
        self.close_button = QPushButton("×")
        self.close_button.setFixedSize(20, 20)
        self.close_button.setStyleSheet(
            "QPushButton {"
            "   background-color: #FF5555;"
            "   border-radius: 10px;"
            "   color: white;"
            "   font-weight: bold;"
            "}"
            "QPushButton:hover {"
            "   background-color: #FF0000;"
            "}"
        )
        self.close_button.clicked.connect(self.close)
        
        # Minimize button
        self.minimize_button = QPushButton("_")
        self.minimize_button.setFixedSize(20, 20)
        self.minimize_button.setStyleSheet(
            "QPushButton {"
            "   background-color: #FFAA55;"
            "   border-radius: 10px;"
            "   color: white;"
            "   font-weight: bold;"
            "}"
            "QPushButton:hover {"
            "   background-color: #FF8800;"
            "}"
        )
        self.minimize_button.clicked.connect(self.showMinimized)
        
        # Settings button
        self.settings_button = QPushButton("⚙")
        self.settings_button.setFixedSize(20, 20)
        self.settings_button.setStyleSheet(
            "QPushButton {"
            "   background-color: #55AAFF;"
            "   border-radius: 10px;"
            "   color: white;"
            "   font-weight: bold;"
            "}"
            "QPushButton:hover {"
            "   background-color: #0088FF;"
            "}"
        )
        self.settings_button.clicked.connect(self.show_settings)
        
        # Title label (drag area)
        self.title_label = QLabel("AudioTranslator")
        self.title_label.setStyleSheet("color: white; font-weight: bold;")
        self.title_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        
        # Add buttons and title to header
        self.header_layout.addWidget(self.close_button)
        self.header_layout.addWidget(self.minimize_button)
        self.header_layout.addWidget(self.settings_button)
        self.header_layout.addStretch(1)
        self.header_layout.addWidget(self.title_label)
        self.header_layout.addStretch(1)
        
        # Add header to background layout
        self.bg_layout.addLayout(self.header_layout)
        
        # Create labels for original (Spanish) text
        self.original_label = QLabel("Español:")
        self.original_label.setStyleSheet(
            f"color: {self.ui_settings['transcription_text_color']};"
            f"font-weight: bold;"
        )
        self.bg_layout.addWidget(self.original_label)
        
        self.original_text_label = QLabel(self.original_text)
        self.original_text_label.setWordWrap(True)
        self.original_text_label.setStyleSheet(
            f"color: {self.ui_settings['transcription_text_color']};"
            f"font-size: {self.window_settings['font_size']}px;"
        )
        self.bg_layout.addWidget(self.original_text_label)
        
        # Create labels for translated (English) text
        self.translated_label = QLabel("English:")
        self.translated_label.setStyleSheet(
            f"color: {self.ui_settings['translation_text_color']};"
            f"font-weight: bold;"
        )
        self.bg_layout.addWidget(self.translated_label)
        
        self.translated_text_label = QLabel(self.translated_text)
        self.translated_text_label.setWordWrap(True)
        self.translated_text_label.setStyleSheet(
            f"color: {self.ui_settings['translation_text_color']};"
            f"font-size: {self.window_settings['font_size']}px;"
        )
        self.bg_layout.addWidget(self.translated_text_label)
        
        # Add the background frame to the main layout
        self.main_layout.addWidget(self.bg_frame)
        
        # Add size grip for resizing (bottom right corner)
        self.size_grip = QSizeGrip(self.central_widget)
        self.size_grip.setStyleSheet("background-color: transparent;")
        
        # Position the size grip in the bottom right corner
        self.size_grip_layout = QHBoxLayout()
        self.size_grip_layout.setContentsMargins(0, 0, 0, 0)
        self.size_grip_layout.addStretch(1)
        self.size_grip_layout.addWidget(self.size_grip)
        self.main_layout.addLayout(self.size_grip_layout)
    
    def show_settings(self):
        """Show the settings dialog."""
        # This will be implemented later
        pass
    
    def update_text(self, original_text, translated_text):
        """Update the displayed text.
        
        Args:
            original_text: Original (Spanish) text.
            translated_text: Translated (English) text.
        """
        self.original_text = original_text
        self.translated_text = translated_text
        
        self.original_text_label.setText(original_text)
        self.translated_text_label.setText(translated_text)
    
    def mousePressEvent(self, event):
        """Handle mouse press events for window dragging.
        
        Args:
            event: Mouse event.
        """
        if event.button() == Qt.MouseButton.LeftButton:
            # Allow dragging from anywhere in the window
            self.dragging = True
            self.drag_position = event.position().toPoint() - self.frameGeometry().topLeft()
            event.accept()
    
    def mouseReleaseEvent(self, event):
        """Handle mouse release events.
        
        Args:
            event: Mouse event.
        """
        if event.button() == Qt.MouseButton.LeftButton:
            self.dragging = False
            
            # Save the new position to configuration
            pos = self.pos()
            self.config.set("window", "position", [pos.x(), pos.y()])
            
            event.accept()
    
    def mouseMoveEvent(self, event):
        """Handle mouse move events for window dragging.
        
        Args:
            event: Mouse event.
        """
        if self.dragging and event.buttons() & Qt.MouseButton.LeftButton:
            self.move(event.position().toPoint() - self.drag_position)
            event.accept()
    
    def resizeEvent(self, event):
        """Handle resize events.
        
        Args:
            event: Resize event.
        """
        # Save the new size to configuration
        new_size = event.size()
        self.config.set("window", "width", new_size.width())
        self.config.set("window", "height", new_size.height())
        
        super().resizeEvent(event)
    
    def closeEvent(self, event):
        """Handle window close events.
        
        Args:
            event: Close event.
        """
        # Save window position and size before closing
        pos = self.pos()
        size = self.size()
        
        self.config.set("window", "position", [pos.x(), pos.y()])
        self.config.set("window", "width", size.width())
        self.config.set("window", "height", size.height())
        
        super().closeEvent(event)
