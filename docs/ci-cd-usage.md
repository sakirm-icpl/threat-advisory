# CI/CD Usage Guide

This document explains how to use the CI/CD pipelines for the Regex Intelligence Exchange repository.

## GitHub Actions

The repository includes a GitHub Actions workflow that automatically validates all patterns when changes are pushed to the master branch or when pull requests are created.

### Workflow Details

The workflow performs the following steps:

1. **Pattern Validation**: Runs the enhanced validation script to check all patterns for correctness
2. **Security Audit**: Runs the security audit tool to detect potential ReDoS vulnerabilities
3. **Report Generation**: Generates a security audit report as an artifact

### Configuration

The workflow is configured in `.github/workflows/validate-patterns.yml`:

```yaml
name: Validate Patterns

on:
  push:
    branches: [ master ]
  pull_request:
    branches: [ master ]
  workflow_dispatch:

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

      - name: Upload security audit report
        uses: actions/upload-artifact@v4
        if: always()
        with:
          name: security-audit-report
          path: SECURITY_AUDIT_REPORT.md
```

## GitLab CI

The repository also includes a GitLab CI configuration for teams using GitLab.

### Configuration

The GitLab CI pipeline is configured in `.gitlab-ci.yml`:

```yaml
stages:
  - validate
  - test
  - deploy

variables:
  PYTHON_VERSION: "3.8"

# Validate all patterns
validate-patterns:
  stage: validate
  image: python:${PYTHON_VERSION}
  script:
    - python tools/enhanced-validate-patterns.py all
    - python tools/audit-patterns-security.py
  artifacts:
    reports:
      junit: security-audit-report.xml
    paths:
      - SECURITY_AUDIT_REPORT.md
  only:
    - merge_requests
    - master
```

## Security Best Practices

When using these CI/CD pipelines, follow these security best practices:

1. **Regular Validation**: Ensure all patterns are validated regularly to catch issues early
2. **Security Audits**: Run security audits to detect potential ReDoS vulnerabilities
3. **Performance Testing**: Monitor pattern performance to prevent slow matching
4. **Test Coverage**: Maintain comprehensive test cases for all patterns
5. **Metadata Enrichment**: Keep pattern metadata up to date with contributor information and platform tags

## Customizing the Pipeline

To customize the CI/CD pipeline for your specific needs:

1. **Modify Validation Scripts**: Update the validation scripts in the `tools/` directory
2. **Adjust Triggers**: Modify the `on` section in GitHub Actions or `only` section in GitLab CI
3. **Add Additional Steps**: Include additional validation or testing steps as needed
4. **Configure Notifications**: Set up notifications for pipeline failures or successes

## Troubleshooting

If you encounter issues with the CI/CD pipeline:

1. **Check Logs**: Review the pipeline logs for detailed error messages
2. **Validate Locally**: Run the validation scripts locally to reproduce issues
3. **Update Dependencies**: Ensure all dependencies are up to date
4. **Check Permissions**: Verify that the CI/CD service has appropriate permissions

## Contributing

To contribute improvements to the CI/CD pipeline:

1. Fork the repository
2. Create a new branch for your changes
3. Make your modifications to the CI/CD configuration files
4. Test your changes locally if possible
5. Submit a pull request with a description of your changes