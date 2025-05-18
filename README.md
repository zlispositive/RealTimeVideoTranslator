# VideoTranslator

A translucent macOS desktop application that floats on top of other windows, transcribing and translating audio from videos in real-time.

## Features


- Translucent overlay that hovers on top of other applications
- Real-time audio transcription (Spanish)
- Live translation of transcription to English
- Resizable by dragging
- Captures system audio (requires BlackHole audio driver)

## Requirements

- macOS
- Python 3.11 (recommended - PyAudio has compatibility issues with Python 3.12)
- mise (for Python version management, formerly rtx)
- BlackHole Audio Driver (for capturing system audio)

## Setup

1. Install BlackHole Audio Driver from [GitHub](https://github.com/ExistentialAudio/BlackHole)

2. Install mise if you don't have it already:
   ```bash
   # Using Homebrew
   brew install mise
   
   # Or using the install script
   curl https://mise.jdx.dev/install.sh | sh
   ```

3. Run the setup script:
   ```bash
   # Make the script executable
   chmod +x run_app.sh
   
   # Run the setup script
   ./run_app.sh
   ```

The setup script will:
- Configure Python 3.11 using mise
- Create a virtual environment
- Install all dependencies including PyAudio with proper compiler flags
- Check for BlackHole audio driver
- Allow you to start the application

### Troubleshooting

If you encounter issues with Python or PyAudio:

1. Try using the restore script:
   ```bash
   chmod +x restore_python_version.sh
   ./restore_python_version.sh
   ```

2. For PyAudio issues:
   ```bash
   brew install portaudio
   export LDFLAGS="-L/opt/homebrew/lib"
   export CPPFLAGS="-I/opt/homebrew/include"
   pip install --no-binary :all: PyAudio
   ```

## Recent Updates

- Fixed model loading issues with Whisper transcription model
- Enhanced data type handling between model and inputs
- Improved error handling for unsupported data types

## License

MIT
