# Contributing to Telegram Cloud Storage Manager

Thank you for your interest in contributing!  🎉

## How to Contribute

1. **Fork the repository**
2. **Create a new branch** for your feature or bugfix
   ```bash
   git checkout -b feature/your-feature-name
   ```
3. **Make your changes** and commit them with clear messages
4. **Write or update tests** if applicable
5. **Push to your fork** and submit a pull request

## Development Setup

1. Clone your fork: 
   ```bash
   git clone https://github.com/YOUR_USERNAME/tg-cloud.git
   cd tg-cloud
   ```

2. Create a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. Install dependencies including dev tools:
   ```bash
   pip install -e ".[dev]"
   ```

4. Run tests:
   ```bash
   pytest
   ```

## Code Style

- Follow PEP 8 guidelines
- Use meaningful variable and function names
- Add docstrings to functions and classes
- Keep functions focused and small

## Reporting Bugs

Please create an issue with: 
- Clear description of the bug
- Steps to reproduce
- Expected vs actual behavior
- Environment details (Python version, OS, etc.)

## Feature Requests

We welcome feature requests! Please create an issue describing: 
- The feature you'd like to see
- Why it would be useful
- Any implementation ideas you have

Thank you for contributing!  🙏
```