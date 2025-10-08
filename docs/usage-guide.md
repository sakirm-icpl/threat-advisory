# Usage Guide

This guide provides comprehensive instructions for using the Regex Intelligence Exchange pattern database and associated tools.

## Getting Started

### Prerequisites

- Python 3.6 or higher
- Git (for cloning the repository)
- Basic understanding of regular expressions

### Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/sakirm-icpl/threat-advisory.git
   cd threat-advisory
   ```

2. (Optional) Create a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. No additional dependencies are required for basic usage.

## Pattern Structure

Each pattern file follows a standardized JSON structure:

```json
{
  "patterns": [
    {
      "name": "Pattern Name",
      "category": "pattern_category",
      "pattern": "regex_pattern_with_capture_groups",
      "vendor": "Vendor Name",
      "product": "Product Name",
      "version_group": 1,
      "priority": 100,
      "confidence": 0.95,
      "metadata": {
        "author": "Your Name",
        "contributors": ["Contributor 1", "Contributor 2"],
        "created_at": "YYYY-MM-DD",
        "updated_at": "YYYY-MM-DD",
        "description": "Brief description of what this pattern detects",
        "tags": ["tag1", "tag2", "tag3"],
        "supported_engines": ["python", "javascript", "go"],
        "runtime_complexity": "O(n)",
        "false_positive_likelihood": "low",
        "false_negative_likelihood": "low",
        "platform_tags": ["web", "linux", "windows"],
        "test_cases": [
          {
            "input": "Sample input text that should match the pattern",
            "expected_version": "Expected version string"
          }
        ]
      }
    }
  ]
}
```

## Using Patterns

### Manual Usage

Patterns can be used manually in any programming language that supports regular expressions:

```python
import re

# Load pattern from JSON file
import json
with open('patterns/web/apache.json') as f:
    data = json.load(f)
    pattern_data = data['patterns'][0]
    regex = re.compile(pattern_data['pattern'])
    version_group = pattern_data['version_group']

# Use pattern to detect version
text = "Server: Apache/2.4.41 (Ubuntu)"
match = regex.search(text)
if match:
    version = match.group(version_group)
    print(f"Detected Apache version: {version}")
```

### Using Integration Libraries

#### Python Integration

```python
from tools.pattern_matcher import PatternMatcher

# Initialize matcher
matcher = PatternMatcher('patterns')

# Match patterns against text
results = matcher.match_text('Server: Apache/2.4.41 (Ubuntu)')

for result in results:
    print(f"Pattern: {result['pattern_name']}")
    print(f"Category: {result['category']}")
    print(f"Vendor: {result['vendor']}")
    print(f"Product: {result['product']}")
    print(f"Version: {result['version']}")
    print(f"Confidence: {result['confidence']}")
    print("---")
```

#### Batch Processing

```python
# Match patterns against multiple texts
texts = [
    'Server: Apache/2.4.41 (Ubuntu)',
    'X-Powered-By: PHP/7.4.3',
    'Database: MySQL 8.0.21'
]

batch_results = matcher.match_batch(texts)
for i, results in enumerate(batch_results):
    print(f"Text {i+1}: {texts[i]}")
    for result in results:
        print(f"  - {result['pattern_name']}: {result['version']}")
    print()
```

#### Stream Processing

```python
# Match patterns against a stream of texts
def text_generator():
    yield 'Server: Apache/2.4.41 (Ubuntu)'
    yield 'X-Powered-By: PHP/7.4.3'
    yield 'Database: MySQL 8.0.21'

for results in matcher.match_stream(text_generator()):
    for result in results:
        print(f"{result['pattern_name']}: {result['version']}")
```

## Pattern Categories

The pattern database is organized into the following categories:

- **web**: Web servers and applications
- **database**: Database systems
- **networking**: Networking devices and protocols
- **cms**: Content management systems
- **framework**: Software frameworks
- **messaging**: Messaging systems
- **os**: Operating systems
- **secrets**: Secrets and sensitive data detection

## Security Best Practices

### ReDoS Prevention

When creating or modifying patterns, follow these guidelines to prevent ReDoS vulnerabilities:

1. **Limit Quantifier Ranges**: Use specific quantifiers instead of unbounded ones
   ```regex
   # Bad
   (a+)+b
   
   # Good
   (a{1,10})b
   ```

2. **Avoid Nested Quantifiers**: Don't use quantifiers within quantifiers
   ```regex
   # Bad
   (a*)*
   
   # Good
   a*
   ```

3. **Use Atomic Groups**: When possible, use atomic groups to prevent backtracking
   ```regex
   # Using atomic groups (syntax varies by engine)
   (?>a*)
   ```

### Performance Optimization

1. **Minimize Capturing Groups**: Only capture groups you need
2. **Use Non-Capturing Groups**: Use `(?:...)` for groups you don't need to capture
3. **Anchor Patterns**: Use `^` and `$` when appropriate to limit search scope
4. **Avoid Backtracking**: Structure patterns to minimize backtracking

### Test Case Coverage

Every pattern should include comprehensive test cases:

```json
"test_cases": [
  {
    "input": "Positive test case that should match",
    "expected_version": "Expected version string"
  },
  {
    "input": "Negative test case that should not match",
    "expected_version": null
  }
]
```

## Contributing Patterns

### Creating New Patterns

1. **Choose the Right Category**: Select the most appropriate category for your pattern
2. **Research Thoroughly**: Identify multiple examples of version strings
3. **Create Specific Patterns**: Make patterns specific enough to avoid false positives
4. **Include Capture Groups**: Use capture groups to extract version information
5. **Add Comprehensive Metadata**: Fill out all required metadata fields
6. **Write Test Cases**: Include both positive and negative test cases
7. **Validate Your Pattern**: Use the validation tools to ensure quality

### Pattern Template

Use the provided template when creating new patterns:

```bash
cp patterns/TEMPLATE.md my-new-pattern.json
# Edit my-new-pattern.json
```

### Validation Process

Before submitting a pull request, validate your pattern:

```bash
python tools/enhanced-validate-patterns.py my-new-pattern.json
```

### Pull Request Process

1. **Fork the Repository**: Create your own fork
2. **Create a Branch**: Create a new branch for your work
3. **Add Your Pattern**: Place your pattern file in the appropriate directory
4. **Validate**: Run validation tools to ensure quality
5. **Commit**: Use descriptive commit messages
6. **Push**: Push your changes to your fork
7. **Submit PR**: Create a pull request with a clear description

## Using the Dashboard

The repository includes an HTML dashboard that provides an overview of all patterns:

1. **Generate the Dashboard**:
   ```bash
   python tools/generate-dashboard.py
   ```

2. **Open the Dashboard**: Open `DASHBOARD.html` in a web browser

The dashboard shows:
- Summary metrics
- Patterns by category
- Patterns by vendor
- Detailed pattern information

## Community Engagement

### Issue Templates

When reporting issues or requesting features, use the appropriate template:

- **Bug Report**: For errors or issues with existing patterns
- **Feature Request**: For new features or improvements
- **Pattern Request**: For new patterns or pattern improvements
- **Security Vulnerability**: For security-related issues

### Pattern Review Sprints

Participate in our regular pattern review sprints:

1. **Monthly Validation Sprints**: Quick validation of new patterns
2. **Quarterly Security Audits**: Comprehensive security reviews
3. **Annual Refresh Sprints**: Full pattern database updates

### Contributor Recognition

We maintain a contributor leaderboard to recognize community contributions:

```bash
python tools/generate-leaderboard.py
```

## Advanced Usage

### Custom Pattern Matching

For custom pattern matching needs, you can extend the integration libraries:

```python
from tools.pattern_matcher import PatternMatcher

class CustomPatternMatcher(PatternMatcher):
    def custom_search(self, text, min_confidence=0.8):
        """Find matches with minimum confidence threshold"""
        results = self.match_text(text)
        return [r for r in results if r['confidence'] >= min_confidence]
```

### Performance Monitoring

Monitor pattern performance in your applications:

```python
import time
from tools.pattern_matcher import PatternMatcher

matcher = PatternMatcher('patterns')

start_time = time.time()
results = matcher.match_text('Server: Apache/2.4.41 (Ubuntu)')
end_time = time.time()

print(f"Matching took {end_time - start_time:.4f} seconds")
```

## Troubleshooting

### Common Issues

1. **Pattern Not Matching**: Check that your regex is correctly escaped and that test cases are accurate
2. **Validation Failures**: Ensure all required metadata fields are filled out
3. **Performance Issues**: Review patterns for potential ReDoS vulnerabilities

### Getting Help

1. **Check Documentation**: Review this usage guide and other documentation
2. **Search Issues**: Look for existing issues that might address your problem
3. **Ask Questions**: Use GitHub Discussions for general questions
4. **Report Bugs**: Use the bug report template for actual bugs

## Conclusion

The Regex Intelligence Exchange provides a powerful and flexible system for detecting software versions using regular expressions. By following the guidelines in this usage guide, you can effectively use, contribute to, and extend the pattern database to meet your security and version detection needs.