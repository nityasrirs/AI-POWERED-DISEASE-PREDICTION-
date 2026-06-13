# Contributing Guidelines

Thank you for your interest in contributing to the AI-Powered Multi-Disease Prediction System!

## How to Contribute

### Reporting Bugs

If you find a bug, please create an issue with:
- Clear title and description
- Steps to reproduce
- Expected vs actual behavior
- Screenshots (if applicable)
- Your environment (OS, Python version, browser)

### Suggesting Features

We welcome feature suggestions! Please:
- Check existing issues first
- Describe the feature clearly
- Explain the use case
- Consider implementation complexity

### Code Contributions

#### Setup Development Environment

1. Fork the repository
2. Clone your fork
```bash
git clone https://github.com/your-username/multi-disease-prediction.git
cd multi-disease-prediction
```

3. Create a virtual environment
```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate     # Windows
```

4. Install dependencies
```bash
pip install -r requirements.txt
```

5. Train models
```bash
python train_all_models.py
```

#### Making Changes

1. Create a feature branch
```bash
git checkout -b feature/your-feature-name
```

2. Make your changes
3. Test thoroughly
4. Commit with clear messages

```bash
git commit -m "Add: Brief description of changes"
```

5. Push to your fork
```bash
git push origin feature/your-feature-name
```

6. Create a Pull Request

#### Commit Message Guidelines

Use clear, descriptive commit messages:
- `Add:` for new features
- `Fix:` for bug fixes
- `Update:` for updates to existing features
- `Remove:` for removing code/features
- `Docs:` for documentation changes
- `Style:` for formatting changes
- `Refactor:` for code refactoring
- `Test:` for adding tests

Examples:
```
Add: Heart rate monitoring feature
Fix: Database connection timeout issue
Update: Improve prediction accuracy
Docs: Add API authentication examples
```

### Code Style

#### Python
- Follow PEP 8 style guide
- Use meaningful variable names
- Add docstrings to functions
- Keep functions small and focused
- Maximum line length: 100 characters

Example:
```python
def calculate_risk_score(features, model):
    """
    Calculate disease risk score using ML model.
    
    Args:
        features (array): Input feature array
        model: Trained ML model
        
    Returns:
        float: Risk probability percentage
    """
    prediction = model.predict_proba(features)
    return round(prediction[0][1] * 100, 2)
```

#### JavaScript
- Use ES6+ syntax
- Use meaningful variable names
- Add comments for complex logic
- Use async/await for promises

Example:
```javascript
async function predictDisease(formData) {
    try {
        const response = await fetch('/predict/heart', {
            method: 'POST',
            headers: {'Content-Type': 'application/json'},
            body: JSON.stringify(formData)
        });
        return await response.json();
    } catch (error) {
        console.error('Prediction failed:', error);
        throw error;
    }
}
```

#### HTML/CSS
- Use semantic HTML5 elements
- Keep CSS organized and modular
- Use Bootstrap classes when possible
- Make responsive design a priority

### Testing

Before submitting:
1. Test all prediction forms
2. Verify authentication flow
3. Check responsive design
4. Test on multiple browsers
5. Verify API endpoints

### Areas for Contribution

#### High Priority
- [ ] Add more ML algorithms
- [ ] Implement PDF report generation
- [ ] Add data visualization improvements
- [ ] Improve model accuracy
- [ ] Add input validation

#### Medium Priority
- [ ] Add email notifications
- [ ] Implement data export features
- [ ] Add multi-language support
- [ ] Create mobile app
- [ ] Add more health metrics

#### Low Priority
- [ ] Add dark/light theme toggle
- [ ] Create admin panel
- [ ] Add social media sharing
- [ ] Implement chatbot
- [ ] Add voice input

### Documentation

When adding features:
- Update README.md
- Update API_DOCUMENTATION.md if adding endpoints
- Add inline code comments
- Update QUICKSTART.md if needed

### Pull Request Process

1. **Before submitting:**
   - Update documentation
   - Add/update tests
   - Ensure code follows style guide
   - Test thoroughly

2. **PR Description should include:**
   - What changes were made
   - Why the changes were necessary
   - How to test the changes
   - Screenshots (for UI changes)
   - Related issue numbers

3. **Review process:**
   - Maintainers will review your PR
   - Address feedback promptly
   - Make requested changes
   - Once approved, PR will be merged

### Code Review Checklist

- [ ] Code follows project style guide
- [ ] All tests pass
- [ ] Documentation updated
- [ ] No security vulnerabilities
- [ ] Performance impact considered
- [ ] Backward compatible
- [ ] Responsive design maintained

### Security

If you discover a security vulnerability:
- **Do NOT** create a public issue
- Email: security@healthai.com
- Include detailed description
- Provide steps to reproduce

### Questions?

- Create a discussion in GitHub Discussions
- Email: support@healthai.com
- Check existing documentation

### License

By contributing, you agree that your contributions will be licensed under the same license as the project (MIT License).

### Recognition

Contributors will be:
- Listed in CONTRIBUTORS.md
- Mentioned in release notes
- Credited in documentation

## Thank You!

Your contributions help make healthcare technology more accessible!

---

**Version:** 1.0.0  
**Last Updated:** 2024
