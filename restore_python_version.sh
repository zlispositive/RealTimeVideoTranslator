#!/bin/bash

# Script to restore the original Python version setup for VideoTranslator

# Colors for terminal output
GREEN='\033[0;32m'
BLUE='\033[0;34m'
YELLOW='\033[1;33m'
RED='\033[0;31m'
NC='\033[0m' # No Color

echo -e "${BLUE}=====================================${NC}"
echo -e "${BLUE}  VideoTranslator Restore Script     ${NC}"
echo -e "${BLUE}=====================================${NC}"

# Remove the mise configuration
if [ -f ".mise.toml" ]; then
    echo -e "${YELLOW}Removing .mise.toml configuration...${NC}"
    rm .mise.toml
    echo -e "${GREEN}Removed .mise.toml${NC}"
fi

# Remove the existing virtual environment to start fresh
if [ -d "venv" ]; then
    echo -e "${YELLOW}Removing existing virtual environment...${NC}"
    rm -rf venv
    echo -e "${GREEN}Removed virtual environment${NC}"
fi

# Create a new virtual environment with system Python
echo -e "${YELLOW}Creating new virtual environment with system Python...${NC}"
python3 -m venv venv
if [ $? -ne 0 ]; then
    echo -e "${RED}Failed to create virtual environment. Please check your Python installation.${NC}"
    exit 1
fi
echo -e "${GREEN}Virtual environment created successfully.${NC}"

# Activate the environment
echo -e "${YELLOW}Activating virtual environment...${NC}"
source venv/bin/activate
if [ $? -ne 0 ]; then
    echo -e "${RED}Failed to activate virtual environment.${NC}"
    exit 1
fi

# Show Python version
echo -e "${YELLOW}Current Python version:${NC}"
python --version

echo -e "${GREEN}Restoration completed. You can now try to reinstall dependencies with:${NC}"
echo -e "${BLUE}./run_app.sh${NC}"
echo -e "${YELLOW}Note: You may need to modify the run_app.sh script to use your system Python instead of mise.${NC}"

# Deactivate the virtual environment
deactivate

echo -e "${BLUE}=====================================${NC}"
