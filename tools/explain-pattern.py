#!/usr/bin/env python3
"""
Pattern Explainer Tool

This script provides explanations for regex patterns to help users understand
how they work and what they match.
"""

import re
import sys
import json
import os

def explain_pattern(pattern):
    """Provide a basic explanation of a regex pattern."""
    explanation = []
    explanation.append(f"Pattern: {pattern}")
    explanation.append("")
    
    # Basic pattern breakdown
    if '(' in pattern and ')' in pattern:
        explanation.append("• Contains capture groups (parentheses) to extract specific parts")
    
    if '\\d' in pattern:
        explanation.append("• \\d matches any digit (0-9)")
    
    if '\\w' in pattern:
        explanation.append("• \\w matches any word character (letters, digits, underscore)")
    
    if '\\s' in pattern:
        explanation.append("• \\s matches any whitespace character (space, tab, newline)")
    
    if '[' in pattern and ']' in pattern:
        explanation.append("• Contains character classes (brackets) to match specific characters")
    
    if '*' in pattern:
        explanation.append("• * matches zero or more of the preceding element")
    
    if '+' in pattern:
        explanation.append("• + matches one or more of the preceding element")
    
    if '?' in pattern:
        explanation.append("• ? matches zero or one of the preceding element")
    
    if '{' in pattern and '}' in pattern:
        explanation.append("• Contains quantifiers (curly braces) to specify exact counts")
    
    if '|' in pattern:
        explanation.append("• Contains alternation (pipe) to match one of several options")
    
    if '^' in pattern:
        explanation.append("• ^ matches the start of a string")
    
    if '$' in pattern:
        explanation.append("• $ matches the end of a string")
    
    if '\\.' in pattern:
        explanation.append("• \\. matches a literal dot (escaped)")
    
    # Count capture groups
    capture_groups = pattern.count('(') - pattern.count('\\(')
    if capture_groups > 0:
        explanation.append(f"• Contains {capture_groups} capture group(s) for extracting information")
    
    return '\n'.join(explanation)

def explain_json_pattern(file_path):
    """Explain patterns from a JSON pattern file."""
    try:
        with open(file_path, 'r') as f:
            data = json.load(f)
    except json.JSONDecodeError as e:
        return f"Error parsing JSON: {e}"
    except FileNotFoundError:
        return f"File not found: {file_path}"
    
    explanations = []
    
    for i, pattern in enumerate(data.get('patterns', [])):
        name = pattern.get('name', f'Pattern {i+1}')
        regex = pattern.get('pattern', '')
        description = pattern.get('metadata', {}).get('description', 'No description provided')
        
        explanations.append(f"=== {name} ===")
        explanations.append(f"Description: {description}")
        explanations.append("")
        explanations.append(explain_pattern(regex))
        explanations.append("")
    
    return '\n'.join(explanations)

def main():
    """Main function."""
    if len(sys.argv) < 2:
        print("Usage: python explain-pattern.py <pattern|string|file>")
        print("  pattern: A regex pattern to explain")
        print("  file: A JSON pattern file to explain")
        sys.exit(1)
    
    input_value = sys.argv[1]
    
    # Check if it's a file
    if os.path.exists(input_value) and input_value.endswith('.json'):
        explanation = explain_json_pattern(input_value)
    else:
        # Treat as a regex pattern
        explanation = explain_pattern(input_value)
    
    print(explanation)

if __name__ == "__main__":
    main()