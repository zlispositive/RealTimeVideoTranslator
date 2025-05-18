#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Setup script for AudioTranslator application.
"""

from setuptools import setup, find_packages

APP = ['src/main.py']
DATA_FILES = []
OPTIONS = {
    'argv_emulation': True,
    # 'iconfile': 'app_icon.icns', # File doesn't exist in repository
    'plist': {
        'CFBundleName': "AudioTranslator",
        'CFBundleDisplayName': "AudioTranslator",
        'CFBundleIdentifier': "com.audiotranslator.app",
        'CFBundleVersion': "0.1.0",
        'CFBundleShortVersionString': "0.1.0",
        'NSHumanReadableCopyright': "Copyright © 2025",
        'NSHighResolutionCapable': True,
        'LSBackgroundOnly': False,
    },
    'packages': [
        'PyQt6',
        'numpy',
        'torch',
        'transformers',
        'torchaudio',
        'sounddevice',
        'librosa',
        'sentencepiece',
        'tokenizers',
        'sacremoses',
        'accelerate',
    ],
    'includes': [
        'PyQt6.QtCore',
        'PyQt6.QtWidgets',
        'PyQt6.QtGui',
    ],
    'excludes': [
        'tkinter',
        'matplotlib',
        'PyQt5',
    ],
}

setup(
    name="AudioTranslator",
    version="0.1.0",
    description="Real-time audio transcription and translation application",
    author="",
    author_email="",
    url="",
    app=APP,
    data_files=DATA_FILES,
    packages=find_packages(),
    options={'py2app': OPTIONS},
    setup_requires=['py2app'],
    install_requires=[
        'PyQt6>=6.5.0',
        # PyAudio removed - using sounddevice instead
        'torch>=2.2.0',
        'torchaudio>=2.2.0',
        'transformers>=4.30.2',
        'numpy>=1.24.3',
        'sounddevice>=0.4.6',
        'SpeechRecognition>=3.10.0',
        'sentencepiece>=0.1.99',
        'tokenizers>=0.13.3',
        'sacremoses>=0.0.53',
        'protobuf>=4.23.3',
        'accelerate>=0.20.3',
        'librosa>=0.10.0',
        'cffi>=1.15.1',  # Required by sounddevice
    ],
)
