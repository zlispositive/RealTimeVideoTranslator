#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Unit tests for AudioCapture class.
"""

import pytest
import numpy as np
from unittest.mock import MagicMock, patch
from src.audio.capture import AudioCapture


class TestAudioCapture:
    """Tests for the AudioCapture class."""
    
    def test_initialization(self, mock_config, mock_transcriber, mock_translator):
        """Test that AudioCapture initializes without errors."""
        # Create a mock callback
        mock_callback = MagicMock()
        
        # Create the audio capture object
        capture = AudioCapture(
            mock_transcriber,
            mock_translator,
            mock_callback,
            mock_config
        )
        
        # Check that attributes were properly initialized
        assert hasattr(capture, 'sample_rate')
        assert hasattr(capture, 'channels')
        assert hasattr(capture, 'chunk_size')
        assert hasattr(capture, 'device_index')
        assert hasattr(capture, 'recording_time')
        assert hasattr(capture, 'audio_buffer')
        assert hasattr(capture, 'buffer_size')
        assert not capture.running
        assert capture.stream is None
    
    def test_audio_callback(self, mock_config, mock_transcriber, mock_translator):
        """Test the audio callback method."""
        # Create a mock callback
        mock_callback = MagicMock()
        
        # Create the audio capture object
        capture = AudioCapture(
            mock_transcriber,
            mock_translator,
            mock_callback,
            mock_config
        )
        
        # Create test audio data (mono)
        test_data = np.ones((1024, 1), dtype=np.int16)
        
        # Call the audio callback
        capture._audio_callback(test_data, 1024, {}, None)
        
        # Check that the buffer was updated
        assert len(capture.audio_buffer) > 0
        
        # Check that the process_event was set
        assert capture.process_event.is_set()
    
    @pytest.mark.parametrize(
        "sample_rate, channels, recording_time, expected_buffer_size",
        [
            (16000, 1, 5, 80000),  # Default values
            (44100, 1, 3, 132300),  # Higher sample rate, shorter duration
            (8000, 2, 10, 80000),  # Lower sample rate, longer duration
        ]
    )
    def test_buffer_size_calculation(
        self, mock_transcriber, mock_translator,
        sample_rate, channels, recording_time, expected_buffer_size
    ):
        """Test that buffer size is calculated correctly."""
        # Create a mock callback
        mock_callback = MagicMock()
        
        # Create a mock config with custom audio settings
        mock_config = MagicMock()
        mock_config.get_audio_settings.return_value = {
            "sample_rate": sample_rate,
            "channels": channels,
            "chunk_size": 1024,
            "device_index": None,
            "recording_time": recording_time,
            "sensitivity": 0.5
        }
        
        # Create the audio capture object
        capture = AudioCapture(
            mock_transcriber,
            mock_translator,
            mock_callback,
            mock_config
        )
        
        # Check the buffer size
        assert capture.buffer_size == expected_buffer_size
    
    @patch('sounddevice.InputStream')
    def test_start_capture(self, mock_input_stream, mock_config, mock_transcriber, mock_translator):
        """Test the start_capture method."""
        # Create a mock callback
        mock_callback = MagicMock()
        
        # Create the audio capture object
        capture = AudioCapture(
            mock_transcriber,
            mock_translator,
            mock_callback,
            mock_config
        )
        
        # Mock the find_best_input_device method
        capture._find_best_input_device = MagicMock(return_value=0)
        
        # Mock the _process_audio method to avoid thread issues in testing
        capture._process_audio = MagicMock()
        
        # Make running False after the first check to break the loop
        def set_running_false():
            capture.running = False
            return MagicMock()
        
        mock_input_stream.return_value.start.side_effect = set_running_false
        
        # Call start_capture
        capture.start_capture()
        
        # Check that the stream was created and started
        assert mock_input_stream.called
        assert mock_input_stream.return_value.start.called
        assert capture._find_best_input_device.called
