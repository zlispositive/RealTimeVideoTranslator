#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""Audio capture module for the application."""

import time
import threading
import numpy as np
import sounddevice as sd
import wave
import tempfile


class AudioCapture:
    """Audio capture and processing.
    
    This class handles capturing audio from the system or microphone,
    buffering it, and sending it to the transcription model.
    Using sounddevice library instead of PyAudio for better compatibility.
    """
    
    def __init__(self, transcriber, translator, callback, config):
        """Initialize the audio capture.
        
        Args:
            transcriber: Transcription model.
            translator: Translation model.
            callback: Callback function to update the UI.
            config: Configuration object.
        """
        self.transcriber = transcriber
        self.translator = translator
        self.callback = callback
        self.config = config
        self.audio_settings = config.get_audio_settings()
        
        # Audio parameters
        self.sample_rate = self.audio_settings["sample_rate"]
        self.channels = self.audio_settings["channels"]
        self.chunk_size = self.audio_settings["chunk_size"]
        self.device_index = self.audio_settings["device_index"]
        self.recording_time = self.audio_settings["recording_time"]
        
        # Sounddevice stream
        self.stream = None
        
        # Audio buffer
        self.audio_buffer = []
        self.buffer_size = int(self.sample_rate * self.recording_time)
        
        # Threading
        self.running = False
        self.processing_thread = None
        self.lock = threading.Lock()
        self.process_event = threading.Event()
    
    def start_capture(self):
        """Start capturing audio."""
        self.running = True
        
        # List devices and find BlackHole or default to system default
        device_index = self._find_best_input_device()
        
        # Start processing thread
        self.processing_thread = threading.Thread(target=self._process_audio)
        self.processing_thread.daemon = True
        self.processing_thread.start()
        
        # Open audio stream with sounddevice
        self.stream = sd.InputStream(
            samplerate=self.sample_rate,
            device=device_index,
            channels=self.channels,
            blocksize=self.chunk_size,
            callback=self._audio_callback,
            dtype='int16'
        )
        
        # Start the stream
        self.stream.start()
        
        # Keep the main thread alive
        try:
            while self.running:
                time.sleep(0.1)
        except KeyboardInterrupt:
            self.stop_capture()
    
    def stop_capture(self):
        """Stop capturing audio."""
        self.running = False
        
        if self.stream:
            self.stream.stop()
            self.stream.close()
    
    def _audio_callback(self, indata, frames, time_info, status):
        """Audio stream callback for sounddevice.
        
        Args:
            indata: Input audio data as numpy array.
            frames: Number of frames.
            time_info: Time information.
            status: Status flags.
        """
        if status:
            print(f"Audio callback status: {status}")
        
        # Process the audio data
        with self.lock:
            # Convert to int16 numpy array if needed
            audio_chunk = indata.copy().ravel()
            
            # Add to audio buffer
            self.audio_buffer.extend(audio_chunk)
            
            # Limit buffer size
            if len(self.audio_buffer) > self.buffer_size:
                self.audio_buffer = self.audio_buffer[-self.buffer_size:]
        
        # Signal processing thread
        self.process_event.set()
    
    def _process_audio(self):
        """Process audio at regular intervals."""
        last_transcription_time = time.time()
        
        while self.running:
            # Wait for new audio data or timeout
            self.process_event.wait(timeout=0.5)
            self.process_event.clear()
            
            # Check if enough time has passed since last transcription
            current_time = time.time()
            if current_time - last_transcription_time >= 2.0:  # Process every 2 seconds
                try:
                    self._transcribe_and_translate()
                    last_transcription_time = current_time
                except Exception as e:
                    print(f"Error processing audio: {e}")
    
    def _transcribe_and_translate(self):
        """Transcribe and translate the audio in the buffer."""
        # Make a copy of the audio buffer to avoid threading issues
        with self.lock:
            if not self.audio_buffer:
                return
            
            audio_data = self.audio_buffer.copy()
        
        # Convert audio data to temporary WAV file for processing
        with tempfile.NamedTemporaryFile(suffix=".wav", delete=True) as temp_file:
            # Write WAV file
            wf = wave.open(temp_file.name, "wb")
            wf.setnchannels(self.channels)
            wf.setsampwidth(2)  # 16-bit audio (2 bytes)
            wf.setframerate(self.sample_rate)
            wf.writeframes(np.array(audio_data, dtype=np.int16).tobytes())
            wf.close()
            
            # Transcribe audio
            try:
                transcription = self.transcriber.transcribe(temp_file.name)
                
                # If we got a transcription, translate it
                if transcription and transcription.strip():
                    translation = self.translator.translate(transcription)
                    
                    # Update the UI
                    self.callback(transcription, translation)
            except Exception as e:
                print(f"Error during transcription/translation: {e}")
    
    def _find_best_input_device(self):
        """Find the best input device (BlackHole or default).
        
        Returns:
            Device index for the selected input device.
        """
        # If device index is specified in config, use it
        if self.device_index is not None:
            return self.device_index
        
        # Look for BlackHole device
        blackhole_keywords = ["blackhole", "black hole", "virtual"]
        
        try:
            # Get list of all available devices
            devices = sd.query_devices()
            
            # Search for BlackHole in device names
            for i, device in enumerate(devices):
                device_name = device['name'].lower()
                
                # Check if it's an input device and matches BlackHole keywords
                if (device['max_input_channels'] > 0 and
                        any(keyword in device_name for keyword in blackhole_keywords)):
                    print(f"Found BlackHole device: {device['name']}")
                    return i
            
            # Fall back to default input device
            default_device = sd.query_devices(kind='input')
            print(f"Using default input device: {default_device['name']}")
            return sd.default.device[0]  # Default input device
            
        except Exception as e:
            print(f"Error finding audio device: {e}")
            # Use system default
            return sd.default.device[0]
