# Version Detection Pattern Database

An open-source repository of regex patterns for detecting software versions across different products and applications. This database is designed to support security scanning tools, penetration testing, bug bounty hunting, VAPT, and other security-related activities.

## Purpose

This project aims to create a comprehensive database of regex patterns that can identify software versions from various sources like HTTP headers, file contents, network responses, and more. By providing a centralized repository of well-tested patterns, we can help security professionals quickly identify software versions during assessments.

## Key Features

### Enhanced Security
- **ReDoS Prevention**: All patterns audited and refactored to prevent ReDoS attacks
- **Security Validation**: Automated security checks during CI/CD
- **Performance Testing**: Regular performance testing to detect slow patterns

### Expanded Coverage
- **Cloud Services**: AWS, Google Cloud, and other cloud platform patterns
- **Container Platforms**: Docker, Kubernetes detection patterns
- **Secrets Detection**: API keys, tokens, and credentials detection
- **Sensitive Data**: PII detection for compliance and security
- **Traditional Systems**: Web servers, databases, networking devices

### Developer Tools
- **Browser-Based Testing**: Interactive pattern tester in the browser
- **Pattern Explanation**: Plain-language regex pattern explanations
- **Multiple Languages**: Integration libraries for Python, Go, and Ruby
- **Batch Processing**: Support for processing multiple texts at once

### Community Engagement
- **Contributor Recognition**: Automated leaderboard for contributor recognition
- **Issue Templates**: Comprehensive templates for different contribution types
- **Pattern Review Sprints**: Organized process for regular pattern reviews
- **Extensive Documentation**: Guides for all features and best practices

## Repository Structure

```
threat-advisory/
├── patterns/                 # Main pattern database
│   ├── web/                  # Web server patterns
│   ├── networking/           # Networking device patterns
│   ├── database/             # Database patterns
│   ├── messaging/            # Messaging system patterns
│   ├── cms/                  # Content management systems
│   ├── framework/            # Software frameworks
│   ├── os/                   # Operating systems
│   ├── secrets/              # Secrets and sensitive data detection
│   ├── TEMPLATE.md           # Pattern template
│   └── CONTRIBUTING.md       # Contribution guidelines
├── tools/                    # Validation and utility scripts
├── docs/                     # Documentation site
├── data/                     # Product and vendor databases
├── .github/                  # GitHub workflows and issue templates
├── README.md                 # This file
└── LICENSE                   # License information
```

## Getting Started

1. **Explore the patterns**: Browse the [patterns directory](https://github.com/sakirm-icpl/threat-advisory/tree/master/patterns) to see existing version detection patterns
2. **Read the documentation**: Visit our [documentation site](https://sakirm-icpl.github.io/threat-advisory/) to learn how to contribute
3. **Contribute**: Follow our [contribution guidelines](https://github.com/sakirm-icpl/threat-advisory/blob/master/patterns/CONTRIBUTING.md) to add new patterns

## Pattern Categories

- **web**: Web servers and applications (Apache, Nginx, IIS, etc.)
- **database**: Database systems (MySQL, PostgreSQL, Couchbase, etc.)
- **networking**: Networking devices and protocols (Cisco, OpenSSH, etc.)
- **cms**: Content management systems (WordPress, Drupal, etc.)
- **framework**: Software frameworks (Django, etc.)
- **messaging**: Messaging systems (RabbitMQ, Apache Pulsar, etc.)
- **os**: Operating systems (Ubuntu, etc.)
- **secrets**: Secrets and sensitive data detection (API keys, credit cards, etc.)

## Usage Examples

### Pattern Validation
```bash
# Validate all patterns with security checks
python tools/enhanced-validate-patterns.py all

# Audit for security vulnerabilities
python tools/audit-patterns-security.py
```

### Pattern Matching
```python
from tools.pattern_matcher import PatternMatcher

# Initialize matcher
matcher = PatternMatcher('patterns')

# Match patterns against text
results = matcher.match_text('Server: Apache/2.4.41 (Ubuntu)')
for result in results:
    print(f"Found {result['pattern_name']}: {result['version']}")
```

### Browser-Based Testing
Open `docs/pattern-tester.html` in a web browser to interactively test patterns.

## Tools and Utilities

The repository includes several tools to help manage and use the pattern database:

- **Enhanced Validator**: Advanced pattern validation with security checks
- **Security Auditor**: ReDoS vulnerability detection
- **Dashboard Generator**: HTML dashboard with pattern metrics
- **Pattern Explainer**: Plain-language regex explanations
- **Integration Libraries**: Python, Go, and Ruby libraries
- **Batch Processors**: Support for processing multiple texts

See [tools documentation](tools/README.md) for detailed usage information.

## Community

- [Contributor Leaderboard](CONTRIBUTOR_LEADERBOARD.md) - Recognizing community contributions
- [Pattern Review Sprints](docs/community-engagement.md) - Regular pattern review process
- [Issue Templates](.github/ISSUE_TEMPLATE/) - Templates for different contribution types
- [Security Best Practices](docs/security-best-practices.md) - Guidelines for secure pattern creation

## CI/CD Integration

The repository includes configurations for both GitHub Actions and GitLab CI:

- **GitHub Actions**: Automated validation on push and pull requests
- **GitLab CI**: Compatible configuration for GitLab users
- **Security Checks**: Automated ReDoS and performance testing

See [CI/CD documentation](docs/ci-cd-usage.md) for setup instructions.

## Security

We take security seriously and have implemented several measures:

- **Regular Security Audits**: Automated ReDoS detection
- **Performance Testing**: Prevention of slow regex patterns
- **Fuzz Testing**: Identification of edge cases
- **False Positive Reduction**: Comprehensive test cases

Report security vulnerabilities through our [security contact](security@regex-intel.org).

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.