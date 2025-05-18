# Contributing to VideoTranslator

Thank you for your interest in contributing to VideoTranslator! This document provides guidelines and instructions for contributing.

## Development Setup

1. Fork and clone the repository:
   ```bash
   git clone https://github.com/yourusername/VideoTranslator.git
   cd VideoTranslator
   ```

2. Install dependencies:
   ```bash
   # Install BlackHole Audio Driver
   # Get it from: https://github.com/ExistentialAudio/BlackHole
   
   # Install mise (formerly rtx) for Python version management
   brew install mise
   
   # Setup the development environment
   chmod +x run_app.sh
   ./run_app.sh
   ```

## Making Changes

1. Create a new branch for your feature or bugfix:
   ```bash
   git checkout -b feature/your-feature-name
   ```

2. Make your changes and commit them with descriptive messages:
   ```bash
   git commit -m "Add feature: description of what you added"
   ```

3. Push to your fork:
   ```bash
   git push origin feature/your-feature-name
   ```

4. Open a Pull Request against the main branch.

## Code Style Guidelines

- Follow PEP 8 standards for Python code
- Use meaningful variable and function names
- Include docstrings for functions and classes
- Write tests for new features

## Testing

Run the test suite using:
```bash
chmod +x run_tests.sh
./run_tests.sh
```

## Pull Request Process

1. Update the README.md with details of changes if applicable
2. Update the documentation if you're changing functionality
3. The Pull Request will be merged once it's reviewed and approved

## Code of Conduct

- Be respectful and inclusive
- Focus on the technical merits of contributions
- Provide constructive feedback

Thank you for contributing to VideoTranslator!
