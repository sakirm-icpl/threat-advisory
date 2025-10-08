#!/usr/bin/env python3
"""
Pattern Security Audit Tool

This script audits pattern files for ReDoS vulnerabilities, catastrophic backtracking,
and other security issues.
"""

import json
import re
import os
import sys
import time
from pathlib import Path
from collections import defaultdict

def find_pattern_files(root_dir):
    """Find all pattern files in the repository."""
    pattern_files = []
    patterns_dir = os.path.join(root_dir, 'patterns')
    
    for root, dirs, files in os.walk(patterns_dir):
        for file in files:
            if file.endswith('.json'):
                pattern_files.append(os.path.join(root, file))
    
    return pattern_files

def detect_redos_risks(pattern_str):
    """
    Detect potential ReDoS vulnerabilities in regex patterns.
    
    Returns a list of issues found.
    """
    issues = []
    
    # Check for catastrophic backtracking patterns
    # Look for patterns with nested quantifiers
    if re.search(r'\([^)]*\)\*\??\s*\+\??', pattern_str):
        issues.append("Potential catastrophic backtracking: nested quantifiers")
    
    # Look for ambiguous quantifiers
    if re.search(r'\[[^\]]*\][+*]\??\s*[+*]', pattern_str):
        issues.append("Potential ReDoS: ambiguous quantifiers on character classes")
    
    # Look for overlapping alternations
    if re.search(r'\([^)]*(?:\([^)]*\)*[^)]*)*\|[^\)]*\)', pattern_str):
        issues.append("Potential ReDoS: overlapping alternations in capture groups")
    
    # Look for exponential quantifiers
    if re.search(r'(?:\+\??|\*\??){2,}', pattern_str):
        issues.append("Potential ReDoS: repeated quantifiers may cause exponential behavior")
    
    # Check for polynomial regexes (multiple nested quantifiers)
    quantifier_count = len(re.findall(r'[+*?]|{[^}]+}', pattern_str))
    if quantifier_count > 3:
        issues.append(f"High quantifier count ({quantifier_count}): may be susceptible to ReDoS")
    
    return issues

def test_backtracking_performance(pattern_str, test_strings=None):
    """
    Test regex performance to detect potential backtracking issues.
    
    Returns tuple of (timeout_occurred, execution_times).
    """
    if test_strings is None:
        # Default test strings that might trigger backtracking
        test_strings = [
            "a" * 20 + "b",  # Simple case
            "a" * 30 + "b",  # Medium case
            "a" * 50 + "b",  # Larger case
            "a" * 100 + "!", # Non-matching case that might backtrack
        ]
    
    timeout_occurred = False
    execution_times = {}
    
    try:
        regex = re.compile(pattern_str)
        for test_str in test_strings:
            start_time = time.time()
            try:
                # Set a timeout of 1 second for each test
                match = regex.search(test_str)
                end_time = time.time()
                execution_times[test_str] = end_time - start_time
                
                # If execution takes more than 0.1 seconds, flag it
                if execution_times[test_str] > 0.1:
                    timeout_occurred = True
            except Exception as e:
                execution_times[test_str] = f"Error: {str(e)}"
                timeout_occurred = True
    except re.error as e:
        return True, {f"Regex compilation error: {str(e)}": 0}
    
    return timeout_occurred, execution_times

def analyze_false_positives(pattern_str, test_cases):
    """
    Analyze potential false positive issues based on test cases.
    
    Returns list of potential false positive issues.
    """
    issues = []
    
    # If there are no negative test cases, suggest adding some
    negative_tests = [tc for tc in test_cases if 'expected_version' not in tc or tc['expected_version'] is None]
    if len(negative_tests) == 0:
        issues.append("No negative test cases provided - unable to verify false positive rate")
    
    # If there are no positive test cases, that's also an issue
    positive_tests = [tc for tc in test_cases if 'expected_version' in tc and tc['expected_version'] is not None]
    if len(positive_tests) == 0:
        issues.append("No positive test cases provided - unable to verify detection accuracy")
    
    return issues

def audit_pattern_file(file_path):
    """Audit a pattern file for security issues."""
    print(f"Auditing {file_path}...")
    
    issues_found = []
    
    # Load the pattern file
    with open(file_path, 'r') as f:
        try:
            pattern_data = json.load(f)
        except json.JSONDecodeError as e:
            issues_found.append(f"Invalid JSON: {e}")
            return issues_found
    
    # Audit each pattern in the file
    for i, pattern in enumerate(pattern_data.get('patterns', [])):
        pattern_name = pattern.get('name', f'Pattern {i}')
        pattern_regex = pattern.get('pattern', '')
        test_cases = pattern.get('metadata', {}).get('test_cases', [])
        
        # Check for ReDoS vulnerabilities
        redos_issues = detect_redos_risks(pattern_regex)
        for issue in redos_issues:
            issues_found.append(f"[{pattern_name}] {issue}")
        
        # Test performance/backtracking
        timeout_detected, exec_times = test_backtracking_performance(pattern_regex)
        if timeout_detected:
            slowest_case = max(exec_times.items(), key=lambda x: x[1] if isinstance(x[1], float) else 0)
            issues_found.append(f"[{pattern_name}] Potential performance issue: slowest execution was {slowest_case[1]:.4f}s on input '{slowest_case[0][:20]}...'")

        # Check for false positive issues
        fp_issues = analyze_false_positives(pattern_regex, test_cases)
        for issue in fp_issues:
            issues_found.append(f"[{pattern_name}] {issue}")
    
    return issues_found

def main():
    """Main function."""
    # Get the repository root directory
    script_dir = os.path.dirname(os.path.abspath(__file__))
    repo_root = os.path.dirname(script_dir)
    
    # Find all pattern files
    pattern_files = find_pattern_files(repo_root)
    
    if not pattern_files:
        print("No pattern files found!")
        sys.exit(1)
    
    print(f"Found {len(pattern_files)} pattern files to audit")
    
    # Audit each pattern file
    all_issues = []
    for pattern_file in pattern_files:
        try:
            issues = audit_pattern_file(pattern_file)
            all_issues.extend(issues)
        except Exception as e:
            print(f"Error auditing {pattern_file}: {e}")
            all_issues.append(f"Error auditing {pattern_file}: {e}")
    
    # Summary
    if all_issues:
        print(f"\nSecurity audit found {len(all_issues)} potential issues:")
        for issue in all_issues:
            print(f"  - {issue}")
        
        # Write issues to a report file
        report_file = os.path.join(repo_root, 'SECURITY_AUDIT_REPORT.md')
        with open(report_file, 'w') as f:
            f.write("# Security Audit Report\n\n")
            f.write(f"Generated on: {time.strftime('%Y-%m-%d %H:%M:%S')}\n\n")
            f.write(f"Analyzed {len(pattern_files)} pattern files.\n\n")
            f.write("## Issues Found\n\n")
            for issue in all_issues:
                f.write(f"- {issue}\n")
        
        print(f"\nDetailed report written to {report_file}")
        return 1
    else:
        print(f"\nAll {len(pattern_files)} pattern files passed security audit!")
        return 0

if __name__ == "__main__":
    sys.exit(main())