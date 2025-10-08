# Tools and Utilities

This directory contains various tools and utilities for managing, validating, and using the Regex Intelligence Exchange pattern database.

## Validation Tools

### `enhanced-validate-patterns.py`
Advanced pattern validator with security checks including ReDoS detection, performance testing, and fuzz testing.

```bash
python enhanced-validate-patterns.py patterns/web/apache.json
python enhanced-validate-patterns.py all
```

### `audit-patterns-security.py`
Security auditor that identifies potential ReDoS vulnerabilities and other security issues.

```bash
python audit-patterns-security.py
```

### `validate-all-patterns.py`
Original validator that checks all patterns against the schema and runs test cases.

```bash
python validate-all-patterns.py
```

### `validate-pattern.py`
Original validator for individual pattern files.

```bash
python validate-pattern.py patterns/web/apache.json
```

## Management Tools

### `update-patterns-metadata.py`
Updates existing pattern files with new metadata fields required by enhanced validation tools.

```bash
python update-patterns-metadata.py
```

### `generate-pattern-summary.py`
Generates a statistical summary of all patterns in the database.

```bash
python generate-pattern-summary.py
```

### `generate-dashboard.py`
Creates an HTML dashboard showing pattern metrics and details.

```bash
python generate-dashboard.py
```

### `generate-leaderboard.py`
Generates a contributor leaderboard based on pattern metadata.

```bash
python generate-leaderboard.py
```

## Analysis Tools

### `explain-pattern.py`
Provides human-readable explanations of regex patterns.

```bash
python explain-pattern.py "Server: Apache/(\d+\.\d+\.\d+)"
python explain-pattern.py patterns/web/apache.json
```

## Integration Libraries

### `pattern_matcher.py`
Python library for programmatic pattern matching.

```python
from tools.pattern_matcher import PatternMatcher
matcher = PatternMatcher('patterns')
results = matcher.match_text('Server: Apache/2.4.41 (Ubuntu)')
```

### `pattern_matcher.go`
Go library for programmatic pattern matching.

```bash
go run pattern_matcher.go "Server: Apache/2.4.41 (Ubuntu)"
```

### `pattern_matcher.rb`
Ruby library for programmatic pattern matching.

```bash
ruby pattern_matcher.rb "Server: Apache/2.4.41 (Ubuntu)"
```

## Browser-Based Tools

### `pattern-tester.html`
Interactive web-based tool for testing regex patterns.

Open `docs/pattern-tester.html` in a web browser to use.

## Usage Examples

### Validating Patterns

```bash
# Validate a single pattern
python enhanced-validate-patterns.py patterns/web/apache.json

# Validate all patterns
python enhanced-validate-patterns.py all

# Generate security audit report
python audit-patterns-security.py
```

### Using the Python Integration Library

```python
from tools.pattern_matcher import PatternMatcher

# Initialize matcher
matcher = PatternMatcher('patterns')

# Match patterns against text
results = matcher.match_text('Server: Apache/2.4.41 (Ubuntu)')
for result in results:
    print(f"Pattern: {result['pattern_name']}")
    print(f"Version: {result['version']}")
    print(f"Confidence: {result['confidence']}")

# Match patterns against a batch of texts
texts = [
    'Server: Apache/2.4.41 (Ubuntu)',
    'X-Powered-By: PHP/7.4.3',
    'Database: MySQL 8.0.21'
]
batch_results = matcher.match_batch(texts)
```

### Using the Pattern Explainer

```bash
# Explain a regex pattern
python explain-pattern.py "Server: Apache/(\d+\.\d+\.\d+)"

# Explain patterns from a JSON file
python explain-pattern.py patterns/web/apache.json
```

## Contributing

To contribute new tools or improvements to existing tools:

1. Fork the repository
2. Create a new branch for your changes
3. Add your tool or modify existing tools
4. Update this README with documentation for your changes
5. Submit a pull request

## License

This project is licensed under the MIT License - see the [LICENSE](../LICENSE) file for details.