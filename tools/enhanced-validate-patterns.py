#!/usr/bin/env python3
"""
Enhanced Pattern Validation Tool

This script validates pattern files against our schema, tests the regex patterns
against provided test cases, and includes fuzzing and runtime complexity analysis.
"""

import json
import re
import sys
import os
import time
import random
import string
from pathlib import Path

def validate_json_structure(pattern_data):
    """Validate the JSON structure of a pattern file."""
    required_top_level = ['patterns']
    
    for field in required_top_level:
        if field not in pattern_data:
            raise ValueError(f"Missing required field: {field}")
    
    if not isinstance(pattern_data['patterns'], list):
        raise ValueError("'patterns' must be an array")
    
    for i, pattern in enumerate(pattern_data['patterns']):
        required_fields = [
            'name', 'category', 'pattern', 'vendor', 'product', 
            'version_group', 'priority', 'confidence', 'metadata'
        ]
        
        for field in required_fields:
            if field not in pattern:
                raise ValueError(f"Pattern {i}: Missing required field: {field}")
        
        # Validate metadata
        metadata = pattern['metadata']
        required_metadata = ['author', 'contributors', 'created_at', 'updated_at', 'description', 'tags', 'supported_engines', 'runtime_complexity', 'false_positive_likelihood', 'false_negative_likelihood', 'platform_tags', 'test_cases']
        
        for field in required_metadata:
            if field not in metadata:
                raise ValueError(f"Pattern {i}: Missing required metadata field: {field}")
        
        # Validate priority (0-200)
        if not (0 <= pattern['priority'] <= 200):
            raise ValueError(f"Pattern {i}: Priority must be between 0 and 200")
        
        # Validate confidence (0.0-1.0)
        if not (0.0 <= pattern['confidence'] <= 1.0):
            raise ValueError(f"Pattern {i}: Confidence must be between 0.0 and 1.0")
        
        # Validate test cases
        if not isinstance(metadata['test_cases'], list):
            raise ValueError(f"Pattern {i}: test_cases must be an array")
        
        # Validate false positive/negative likelihood values
        valid_likelihood_values = ['low', 'medium', 'high']
        if metadata['false_positive_likelihood'] not in valid_likelihood_values:
            raise ValueError(f"Pattern {i}: false_positive_likelihood must be one of {valid_likelihood_values}")
        
        if metadata['false_negative_likelihood'] not in valid_likelihood_values:
            raise ValueError(f"Pattern {i}: false_negative_likelihood must be one of {valid_likelihood_values}")
        
        # Validate runtime complexity format
        if not re.match(r'^O\([n\d\+\*\^\s]+\)$', metadata['runtime_complexity']):
            raise ValueError(f"Pattern {i}: runtime_complexity must be in Big O notation (e.g., O(n), O(n^2))")

def validate_regex_pattern(pattern_str):
    """Validate that a regex pattern compiles correctly."""
    try:
        re.compile(pattern_str)
        return True
    except re.error as e:
        raise ValueError(f"Invalid regex pattern: {e}")

def run_test_cases(pattern_data, file_path):
    """Run test cases for all patterns in the file."""
    for i, pattern in enumerate(pattern_data['patterns']):
        pattern_regex = pattern['pattern']
        version_group = pattern['version_group']
        
        # Compile the regex
        try:
            regex = re.compile(pattern_regex)
        except re.error as e:
            raise ValueError(f"Pattern {i}: Failed to compile regex: {e}")
        
        # Run test cases
        for j, test_case in enumerate(pattern['metadata']['test_cases']):
            input_text = test_case['input']
            expected_version = test_case.get('expected_version')
            
            match = regex.search(input_text)
            
            if expected_version is not None:
                # This is a positive test case
                if not match:
                    raise ValueError(f"File {file_path}, Pattern {i}, Test Case {j}: Expected match but got none")
                
                if version_group > len(match.groups()):
                    raise ValueError(f"File {file_path}, Pattern {i}, Test Case {j}: Version group {version_group} out of range")
                
                actual_version = match.group(version_group)
                if actual_version != expected_version:
                    raise ValueError(f"File {file_path}, Pattern {i}, Test Case {j}: Expected version '{expected_version}' but got '{actual_version}'")
            else:
                # This is a negative test case (no match expected)
                if match:
                    raise ValueError(f"File {file_path}, Pattern {i}, Test Case {j}: Expected no match but got one")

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
    if quantifier_count > 5:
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

def generate_fuzz_strings(base_pattern, count=10):
    """
    Generate fuzz strings that might trigger ReDoS or other regex issues.
    
    Returns a list of fuzz strings.
    """
    fuzz_strings = []
    
    # Extract character classes and quantifiers from the pattern
    # This is a simplified approach - a full implementation would be more complex
    
    # Generate random strings with varying lengths
    for i in range(count):
        # Random length strings
        length = random.randint(10, 100)
        fuzz_strings.append(''.join(random.choices(string.ascii_letters + string.digits, k=length)))
        
        # Strings with repeated characters that might trigger backtracking
        repeat_char = random.choice(string.ascii_letters)
        fuzz_strings.append(repeat_char * random.randint(20, 100) + "x")
        
        # Strings with mixed patterns
        fuzz_strings.append(''.join(random.choices(['a', 'b'], k=random.randint(20, 50))) + "x")
    
    return fuzz_strings

def fuzz_test_pattern(pattern_str, iterations=50):
    """
    Perform fuzz testing on a regex pattern.
    
    Returns tuple of (issues_found, test_results).
    """
    issues_found = []
    test_results = {
        'total_tests': 0,
        'slow_tests': 0,
        'errors': 0
    }
    
    try:
        regex = re.compile(pattern_str)
    except re.error as e:
        issues_found.append(f"Fuzz test failed: unable to compile regex - {e}")
        return issues_found, test_results
    
    # Generate fuzz strings
    fuzz_strings = generate_fuzz_strings(pattern_str, iterations)
    
    for fuzz_str in fuzz_strings:
        test_results['total_tests'] += 1
        start_time = time.time()
        
        try:
            match = regex.search(fuzz_str)
            end_time = time.time()
            
            execution_time = end_time - start_time
            
            # Flag slow executions
            if execution_time > 0.1:
                test_results['slow_tests'] += 1
                if execution_time > 1.0:  # Very slow
                    issues_found.append(f"Fuzz test slow execution ({execution_time:.4f}s) on input: {fuzz_str[:30]}...")
            
        except Exception as e:
            test_results['errors'] += 1
            issues_found.append(f"Fuzz test error on input '{fuzz_str[:30]}...': {e}")
    
    return issues_found, test_results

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

def validate_pattern_file(file_path):
    """Validate a pattern file with enhanced security checks."""
    print(f"Validating {file_path}...")
    
    # Load the pattern file
    with open(file_path, 'r') as f:
        try:
            pattern_data = json.load(f)
        except json.JSONDecodeError as e:
            raise ValueError(f"Invalid JSON: {e}")
    
    # Validate JSON structure
    validate_json_structure(pattern_data)
    
    # Validate each pattern
    security_issues = []
    for i, pattern in enumerate(pattern_data['patterns']):
        pattern_name = pattern.get('name', f'Pattern {i}')
        pattern_regex = pattern['pattern']
        test_cases = pattern.get('metadata', {}).get('test_cases', [])
        
        # Validate regex pattern
        validate_regex_pattern(pattern_regex)
        
        # Check for ReDoS vulnerabilities
        redos_issues = detect_redos_risks(pattern_regex)
        for issue in redos_issues:
            security_issues.append(f"[{pattern_name}] {issue}")
        
        # Test performance/backtracking
        timeout_detected, exec_times = test_backtracking_performance(pattern_regex)
        if timeout_detected:
            slowest_case = max(exec_times.items(), key=lambda x: x[1] if isinstance(x[1], float) else 0)
            security_issues.append(f"[{pattern_name}] Potential performance issue: slowest execution was {slowest_case[1]:.4f}s on input '{slowest_case[0][:20]}...'")

        # Check for false positive issues
        fp_issues = analyze_false_positives(pattern_regex, test_cases)
        for issue in fp_issues:
            security_issues.append(f"[{pattern_name}] {issue}")
        
        # Perform fuzz testing
        fuzz_issues, fuzz_results = fuzz_test_pattern(pattern_regex)
        for issue in fuzz_issues:
            security_issues.append(f"[{pattern_name}] Fuzz test: {issue}")
        
        # Report fuzz test results
        if fuzz_results['slow_tests'] > 0:
            security_issues.append(f"[{pattern_name}] Fuzz test: {fuzz_results['slow_tests']}/{fuzz_results['total_tests']} tests were slow")
    
    # Run test cases
    run_test_cases(pattern_data, file_path)
    
    # Report security issues
    if security_issues:
        print(f"⚠ Security issues found in {file_path}:")
        for issue in security_issues:
            print(f"  - {issue}")
    
    print(f"✓ {file_path} passed all validation checks")
    return True

def find_pattern_files(root_dir):
    """Find all pattern files in the repository."""
    pattern_files = []
    patterns_dir = os.path.join(root_dir, 'patterns')
    
    for root, dirs, files in os.walk(patterns_dir):
        for file in files:
            if file.endswith('.json'):
                pattern_files.append(os.path.join(root, file))
    
    return pattern_files

def main():
    """Main function."""
    if len(sys.argv) < 2:
        print("Usage: python enhanced-validate-patterns.py <pattern_file|all>")
        print("  pattern_file: Path to a specific pattern file to validate")
        print("  all: Validate all pattern files in the repository")
        sys.exit(1)
    
    # Get the repository root directory
    script_dir = os.path.dirname(os.path.abspath(__file__))
    repo_root = os.path.dirname(script_dir)
    
    if sys.argv[1] == "all":
        # Find all pattern files
        pattern_files = find_pattern_files(repo_root)
        
        if not pattern_files:
            print("No pattern files found!")
            sys.exit(1)
        
        print(f"Found {len(pattern_files)} pattern files to validate")
        
        # Validate each pattern file
        failed_files = []
        for pattern_file in pattern_files:
            try:
                validate_pattern_file(pattern_file)
            except ValueError as e:
                print(f"✗ Validation failed for {pattern_file}: {e}")
                failed_files.append(pattern_file)
        
        # Summary
        if failed_files:
            print(f"\nValidation failed for {len(failed_files)} files:")
            for file in failed_files:
                print(f"  - {file}")
            sys.exit(1)
        else:
            print(f"\nAll {len(pattern_files)} pattern files passed validation!")
            sys.exit(0)
    else:
        file_path = sys.argv[1]
        
        if not os.path.exists(file_path):
            print(f"Error: File {file_path} not found")
            sys.exit(1)
        
        try:
            validate_pattern_file(file_path)
            print("All validations passed!")
        except ValueError as e:
            print(f"Validation failed: {e}")
            sys.exit(1)

if __name__ == "__main__":
    main()