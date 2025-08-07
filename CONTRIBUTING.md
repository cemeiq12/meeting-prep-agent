# Contributing to Meeting Prep AI Agent

Thank you for your interest in contributing to the Meeting Prep AI Agent! This document provides guidelines and information for contributors.

## Getting Started

1. Fork the repository on GitHub
2. Clone your fork locally:
   ```bash
   git clone https://github.com/yourusername/meeting-prep-agent.git
   cd meeting-prep-agent
   ```
3. Create a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```
4. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
5. Run the setup test:
   ```bash
   python test_setup.py
   ```

## Development Guidelines

### Code Style

- Follow PEP 8 Python style guidelines
- Use meaningful variable and function names
- Add docstrings to all functions and classes
- Keep functions focused and concise
- Use type hints where appropriate

### Code Formatting

We use the following tools for code formatting:

- **Black**: Code formatter
- **isort**: Import sorting
- **flake8**: Linting

Run these before submitting:
```bash
black .
isort .
flake8 .
```

### Testing

- Run the setup test before submitting: `python test_setup.py`
- Ensure all imports work correctly
- Test with different Python versions if possible (3.8+)

## Making Changes

1. Create a new branch for your feature:
   ```bash
   git checkout -b feature/your-feature-name
   ```

2. Make your changes following the guidelines above

3. Test your changes:
   ```bash
   python test_setup.py
   ```

4. Commit your changes:
   ```bash
   git add .
   git commit -m "Add: brief description of your changes"
   ```

5. Push to your fork:
   ```bash
   git push origin feature/your-feature-name
   ```

6. Create a Pull Request on GitHub

## Types of Contributions

### Bug Reports

When reporting bugs, please include:
- Python version
- Operating system
- Steps to reproduce
- Expected vs actual behavior
- Error messages (if any)

### Feature Requests

For new features, please:
- Describe the use case
- Explain why it would be valuable
- Provide examples if possible
- Consider backward compatibility

### Code Contributions

Areas where contributions are welcome:
- New search tools and data sources
- Additional agent capabilities
- Improved error handling
- Performance optimizations
- Documentation improvements
- Test coverage expansion

## Project Structure

```
meeting-prep-agent/
├── main.py              # Main application entry point
├── agents.py            # AI agent definitions
├── tasks.py             # Task definitions
├── tools/               # Search and utility tools
│   ├── __init__.py
│   └── search_tools.py
├── tests/               # Test files (future)
├── docs/                # Documentation (future)
└── examples/            # Usage examples (future)
```

## Commit Message Guidelines

Use clear, descriptive commit messages:

- `Add: new feature or functionality`
- `Fix: bug fixes`
- `Update: changes to existing features`
- `Docs: documentation changes`
- `Style: formatting, no code changes`
- `Refactor: code restructuring`
- `Test: adding or updating tests`

## Pull Request Process

1. Ensure your code follows the style guidelines
2. Update documentation if needed
3. Add tests for new functionality
4. Ensure all tests pass
5. Update the README if needed
6. Submit the pull request with a clear description

## Questions?

If you have questions about contributing:
- Open an issue on GitHub
- Check existing issues and discussions
- Review the README and documentation

## Code of Conduct

Please be respectful and constructive in all interactions. We want to maintain a welcoming environment for all contributors.

## License

By contributing, you agree that your contributions will be licensed under the same MIT License that covers the project.