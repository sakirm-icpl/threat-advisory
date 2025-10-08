# Tools and Utilities

This document provides comprehensive documentation for all the tools and utilities included in the Regex Intelligence Exchange repository.

## Pattern Validation Tools

### Enhanced Pattern Validator (`enhanced-validate-patterns.py`)

The enhanced pattern validator is an advanced tool that validates pattern files against our schema and includes additional security checks.

#### Features

- **Schema Validation**: Validates JSON structure and required fields
- **Regex Compilation**: Ensures all regex patterns compile correctly
- **Test Case Execution**: Runs all test cases to verify pattern accuracy
- **ReDoS Detection**: Identifies potential ReDoS vulnerabilities
- **Performance Testing**: Tests regex performance to detect backtracking issues
- **Fuzz Testing**: Performs fuzz testing to identify edge cases
- **False Positive Analysis**: Analyzes potential false positive issues

#### Usage

```bash
# Validate a specific pattern file
python tools/enhanced-validate-patterns.py patterns/web/apache.json

# Validate all pattern files
python tools/enhanced-validate-patterns.py all
```

#### Security Checks

The validator performs several security checks:

1. **ReDoS Detection**: Identifies patterns with nested quantifiers, ambiguous quantifiers, and overlapping alternations
2. **Performance Testing**: Tests regex execution time to detect potential backtracking issues
3. **Fuzz Testing**: Generates random inputs to test pattern robustness
4. **False Positive Analysis**: Ensures adequate negative test cases are provided

### Pattern Security Auditor (`audit-patterns-security.py`)

The pattern security auditor performs a comprehensive security analysis of all patterns in the repository.

#### Features

- **ReDoS Vulnerability Detection**: Identifies patterns susceptible to ReDoS attacks
- **Performance Analysis**: Analyzes regex performance characteristics
- **False Positive Assessment**: Evaluates test case coverage

#### Usage

```bash
# Audit all patterns for security issues
python tools/audit-patterns-security.py
```

#### Output

The auditor generates a detailed security audit report (`SECURITY_AUDIT_REPORT.md`) that includes:

- Patterns with potential ReDoS vulnerabilities
- Performance issues
- Test case coverage gaps

## Pattern Management Tools

### Pattern Metadata Updater (`update-patterns-metadata.py`)

The pattern metadata updater adds new metadata fields to existing pattern files to ensure compatibility with enhanced validation tools.

#### Features

- **Metadata Field Addition**: Adds missing metadata fields to pattern files
- **Date Format Normalization**: Ensures consistent date formatting
- **Platform Tag Inference**: Automatically adds platform tags based on category

#### Usage

```bash
# Update all pattern files with new metadata fields
python tools/update-patterns-metadata.py
```

### Pattern Summary Generator (`generate-pattern-summary.py`)

The pattern summary generator creates a statistical summary of all patterns in the database.

#### Features

- **Pattern Counting**: Counts total patterns and patterns by category
- **Vendor Analysis**: Analyzes vendor distribution
- **Test Case Statistics**: Provides test case coverage metrics

#### Usage

```bash
# Generate pattern summary
python tools/generate-pattern-summary.py
```

## Dashboard and Reporting Tools

### Dashboard Generator (`generate-dashboard.py`)

The dashboard generator creates an HTML dashboard showing pattern metrics and details.

#### Features

- **Summary Metrics**: Displays total patterns, test cases, and contributors
- **Category Distribution**: Shows patterns by category
- **Vendor Distribution**: Shows patterns by vendor
- **Pattern Details**: Provides detailed information for each pattern

#### Usage

```bash
# Generate HTML dashboard
python tools/generate-dashboard.py
```

### Contributor Leaderboard Generator (`generate-leaderboard.py`)

The contributor leaderboard generator creates a leaderboard of contributors based on pattern metadata.

#### Features

- **Contribution Tracking**: Tracks patterns contributed by each individual
- **Category Coverage**: Shows category diversity of contributions
- **Vendor Coverage**: Shows vendor diversity of contributions

#### Usage

```bash
# Generate contributor leaderboard
python tools/generate-leaderboard.py
```

## Pattern Analysis Tools

### Pattern Explainer (`explain-pattern.py`)

The pattern explainer provides human-readable explanations of regex patterns.

#### Features

- **Pattern Breakdown**: Explains regex components in plain language
- **Component Identification**: Identifies capture groups, quantifiers, and character classes
- **JSON Pattern Support**: Explains patterns from JSON pattern files

#### Usage

```bash
# Explain a regex pattern
python tools/explain-pattern.py "Server: Apache/(\d+\.\d+\.\d+)"

# Explain patterns from a JSON file
python tools/explain-pattern.py patterns/web/apache.json
```

## Integration Libraries

### Python Integration Library (`pattern_matcher.py`)

The Python integration library provides a programmatic interface for pattern matching.

#### Features

- **Batch Matching**: Match patterns against multiple text strings
- **Stream Matching**: Match patterns against streaming text data
- **Category Filtering**: Filter patterns by category
- **Vendor Filtering**: Filter patterns by vendor
- **Pattern Search**: Search patterns by name, vendor, or product

#### Usage

```python
from tools.pattern_matcher import PatternMatcher

# Initialize matcher
matcher = PatternMatcher('patterns')

# Match patterns against text
results = matcher.match_text('Server: Apache/2.4.41 (Ubuntu)')

# Match patterns against a batch of texts
texts = ['text1', 'text2', 'text3']
batch_results = matcher.match_batch(texts)

# Get patterns by category
web_patterns = matcher.get_patterns_by_category('web')

# Search patterns
results = matcher.search_patterns('Apache')
```

### Go Integration Library (`pattern_matcher.go`)

The Go integration library provides a programmatic interface for pattern matching in Go.

#### Features

- **Pattern Loading**: Loads patterns from JSON files
- **Text Matching**: Matches patterns against text strings
- **Category Filtering**: Filter patterns by category
- **Vendor Filtering**: Filter patterns by vendor

#### Usage

```go
// Initialize matcher
matcher, err := NewPatternMatcher("patterns")
if err != nil {
    log.Fatal(err)
}

// Match patterns against text
results := matcher.MatchText("Server: Apache/2.4.41 (Ubuntu)")

// Get patterns by category
webPatterns := matcher.GetPatternsByCategory("web")

// Get patterns by vendor
apachePatterns := matcher.GetPatternsByVendor("Apache")
```

### Ruby Integration Library (`pattern_matcher.rb`)

The Ruby integration library provides a programmatic interface for pattern matching in Ruby.

#### Features

- **Pattern Loading**: Loads patterns from JSON files
- **Text Matching**: Matches patterns against text strings
- **Category Filtering**: Filter patterns by category
- **Vendor Filtering**: Filter patterns by vendor
- **Pattern Search**: Search patterns by name, vendor, or product

#### Usage

```ruby
require './tools/pattern_matcher'

# Initialize matcher
matcher = PatternMatcher.new('patterns')

# Match patterns against text
results = matcher.match_text('Server: Apache/2.4.41 (Ubuntu)')

# Get patterns by category
web_patterns = matcher.get_patterns_by_category('web')

# Search patterns
results = matcher.search_patterns('Apache')
```

## Browser-Based Tools

### Pattern Tester (`pattern-tester.html`)

The pattern tester is a browser-based tool for testing regex patterns against text.

#### Features

- **Interactive Testing**: Test patterns in real-time
- **Match Visualization**: Visualize match results
- **Version Extraction**: Extract version information from matches
- **Pattern Explanation**: Basic pattern component identification

#### Usage

Open `docs/pattern-tester.html` in a web browser and:

1. Enter a regex pattern
2. Enter text to test
3. Specify the version capture group
4. Click "Test Pattern" to see results

## CI/CD Integration

### GitHub Actions Workflow

The repository includes a GitHub Actions workflow for automated pattern validation.

#### Configuration

```yaml
# .github/workflows/validate-patterns.yml
name: Validate Patterns

on:
  push:
    branches: [ master ]
  pull_request:
    branches: [ master ]

jobs:
  validate:
    runs-on: ubuntu-latest
    steps:
      - name: Checkout
        uses: actions/checkout@v4

      - name: Set up Python
        uses: actions/setup-python@v5
        with:
          python-version: '3.8'

      - name: Validate all patterns with security checks
        run: |
          python tools/enhanced-validate-patterns.py all

      - name: Generate security audit report
        run: |
          python tools/audit-patterns-security.py
```

### GitLab CI Configuration

The repository includes a GitLab CI configuration for teams using GitLab.

#### Configuration

```yaml
# .gitlab-ci.yml
stages:
  - validate

validate-patterns:
  stage: validate
  image: python:3.8
  script:
    - python tools/enhanced-validate-patterns.py all
    - python tools/audit-patterns-security.py
  only:
    - merge_requests
    - master
```

## Conclusion

These tools and utilities provide a comprehensive ecosystem for managing, validating, and using regex patterns in the Regex Intelligence Exchange. From security auditing to integration libraries, these tools help ensure the quality, security, and usability of the pattern database.