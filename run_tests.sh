#!/bin/bash

# Script to run AudioTranslator tests

# Colors for terminal output
GREEN='\033[0;32m'
BLUE='\033[0;34m'
YELLOW='\033[1;33m'
RED='\033[0;31m'
NC='\033[0m' # No Color

echo -e "${BLUE}=====================================${NC}"
echo -e "${BLUE}     AudioTranslator Test Runner    ${NC}"
echo -e "${BLUE}=====================================${NC}"

# Check if mise is installed
if command -v mise &> /dev/null; then
    echo -e "${YELLOW}Activating Python with mise...${NC}"
    eval "$(mise activate bash)"
    python_version=$(python --version)
    echo -e "${GREEN}Using ${python_version}${NC}"
fi

# Activate virtual environment
echo -e "${YELLOW}Activating virtual environment...${NC}"
if [ -d "venv" ]; then
    source venv/bin/activate
    if [ $? -ne 0 ]; then
        echo -e "${RED}Failed to activate virtual environment.${NC}"
        exit 1
    fi
    echo -e "${GREEN}Virtual environment activated.${NC}"
else
    echo -e "${RED}Virtual environment not found. Run run_app.sh first to create it.${NC}"
    exit 1
fi

# Install pytest and plugins if not already installed
echo -e "${YELLOW}Checking for pytest...${NC}"
if ! pip show pytest &> /dev/null; then
    echo -e "${YELLOW}Installing pytest and plugins...${NC}"
    pip install pytest pytest-qt pytest-mock
    if [ $? -ne 0 ]; then
        echo -e "${RED}Failed to install pytest.${NC}"
        exit 1
    fi
    echo -e "${GREEN}Pytest installed.${NC}"
else
    echo -e "${GREEN}Pytest already installed.${NC}"
fi

# Run the tests
echo -e "${BLUE}Running tests...${NC}"
echo ""

pytest -xvs tests/
test_exit_code=$?

echo ""
if [ $test_exit_code -eq 0 ]; then
    echo -e "${GREEN}All tests passed!${NC}"
else
    echo -e "${RED}Tests failed with exit code $test_exit_code.${NC}"
fi

# Deactivate virtual environment
deactivate

echo -e "${BLUE}=====================================${NC}"
