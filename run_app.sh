#!/bin/bash

# Script to set up and run VideoTranslator application
# Uses sounddevice instead of PyAudio for audio capture

# Colors for terminal output
GREEN='\033[0;32m'
BLUE='\033[0;34m'
YELLOW='\033[1;33m'
RED='\033[0;31m'
NC='\033[0m' # No Color

echo -e "${BLUE}=====================================${NC}"
echo -e "${BLUE}     VideoTranslator Setup Script    ${NC}"
echo -e "${BLUE}=====================================${NC}"

# Check if mise is installed
if ! command -v mise &> /dev/null; then
    echo -e "${RED}mise is not installed. Please install it from https://mise.jdx.dev/getting-started.html${NC}"
    exit 1
fi

# Ensure Python 3.11 is active
echo -e "${YELLOW}Activating Python 3.11 with mise...${NC}"
eval "$(mise activate bash)"
mise use python@3.11
python_version=$(python --version)
echo -e "${GREEN}Using ${python_version}${NC}"

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo -e "${YELLOW}Creating virtual environment with Python 3.11...${NC}"
    python -m venv venv
    if [ $? -ne 0 ]; then
        echo -e "${RED}Failed to create virtual environment. Please check your Python installation.${NC}"
        exit 1
    fi
    echo -e "${GREEN}Virtual environment created successfully.${NC}"
else
    echo -e "${YELLOW}Existing virtual environment found.${NC}"
    echo -e "${YELLOW}Recreating for Python 3.11 compatibility...${NC}"
    rm -rf venv
    python -m venv venv
    if [ $? -ne 0 ]; then
        echo -e "${RED}Failed to create virtual environment. Please check your Python installation.${NC}"
        exit 1
    fi
    echo -e "${GREEN}Virtual environment created successfully.${NC}"
fi

# Activate virtual environment
echo -e "${YELLOW}Activating virtual environment...${NC}"
source venv/bin/activate
if [ $? -ne 0 ]; then
    echo -e "${RED}Failed to activate virtual environment.${NC}"
    exit 1
fi

# Check for Homebrew (may still need portaudio for some dependencies)
echo -e "${YELLOW}Checking for system dependencies...${NC}"
if command -v brew &> /dev/null; then
    if ! brew list portaudio &> /dev/null; then
        echo -e "${YELLOW}Installing portaudio via Homebrew...${NC}"
        brew install portaudio
        if [ $? -ne 0 ]; then
            echo -e "${RED}Failed to install portaudio. PyAudio may not work correctly.${NC}"
            echo -e "${YELLOW}Continuing with installation...${NC}"
        else
            echo -e "${GREEN}Portaudio installed successfully.${NC}"
        fi
    else
        echo -e "${GREEN}Portaudio is already installed.${NC}"
    fi
else
    echo -e "${YELLOW}Homebrew not found. If PyAudio installation fails, please install portaudio manually.${NC}"
fi

# Install requirements
echo -e "${YELLOW}Installing dependencies... This might take a while...${NC}"
# First try upgrading pip
pip install --upgrade pip

# Install all dependencies
pip install -r requirements.txt || {
    echo -e "${YELLOW}Some dependencies failed to install. Trying with CFFI flags...${NC}"
    export LDFLAGS="-L/opt/homebrew/lib"
    export CPPFLAGS="-I/opt/homebrew/include"
    pip install -r requirements.txt || {
        echo -e "${RED}Installation failed. Please check the error messages.${NC}"
        echo -e "${YELLOW}Continuing with setup...${NC}"
    }
}

echo -e "${GREEN}Dependencies installation completed.${NC}"

# Check for BlackHole audio driver using sounddevice
echo -e "${YELLOW}Checking for BlackHole audio driver...${NC}"
python -c "
try:
    import sounddevice as sd
    devices = sd.query_devices()
    found = False
    
    for device in devices:
        device_name = device['name'].lower()
        if 'blackhole' in device_name or 'black hole' in device_name:
            print('BlackHole audio driver found:', device['name'])
            found = True
            break
    
    if not found: 
        print('BlackHole audio driver not found. You may need to install it from https://github.com/ExistentialAudio/BlackHole')
        print('Instructions: https://github.com/ExistentialAudio/BlackHole/wiki')
except Exception as e:
    print('Error checking for BlackHole audio driver:', e)
    print('Please install BlackHole from: https://github.com/ExistentialAudio/BlackHole')
"

echo ""
echo -e "${YELLOW}Would you like to run the application now? (y/n)${NC}"
read -r choice

if [[ $choice == "y" || $choice == "Y" ]]; then
    echo -e "${BLUE}Starting VideoTranslator...${NC}"
    echo -e "${YELLOW}Note: The first run will download models, which may take some time.${NC}"
    echo ""
    # Run with Python 3.11
    python src/main.py
    exit_code=$?
    if [ $exit_code -ne 0 ]; then
        echo -e "${RED}Application exited with error code $exit_code.${NC}"
    fi
else
    echo -e "${BLUE}You can run the application later with:${NC}"
    echo "source venv/bin/activate && python src/main.py"
fi

# Deactivate virtual environment
deactivate

echo -e "${BLUE}=====================================${NC}"
echo -e "${GREEN}Setup completed!${NC}"
echo -e "${BLUE}=====================================${NC}"
