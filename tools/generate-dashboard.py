#!/usr/bin/env python3
"""
Pattern Dashboard Generator

This script generates a dashboard showing pattern source, adoption metrics, 
match accuracy, and known issues.
"""

import json
import os
import sys
from pathlib import Path
from collections import defaultdict
import time

def find_pattern_files(root_dir):
    """Find all pattern files in the repository."""
    pattern_files = []
    patterns_dir = os.path.join(root_dir, 'patterns')
    
    for root, dirs, files in os.walk(patterns_dir):
        for file in files:
            if file.endswith('.json'):
                pattern_files.append(os.path.join(root, file))
    
    return pattern_files

def analyze_patterns(pattern_files):
    """Analyze all patterns and generate dashboard data."""
    # Dashboard data
    total_patterns = 0
    patterns_by_category = defaultdict(int)
    patterns_by_vendor = defaultdict(int)
    patterns_by_product = defaultdict(int)
    total_test_cases = 0
    patterns_with_test_cases = 0
    security_issues = 0
    refactored_patterns = 0
    contributors = set()
    
    # Process each pattern file
    pattern_details = []
    for pattern_file in pattern_files:
        with open(pattern_file, 'r') as f:
            try:
                pattern_data = json.load(f)
            except json.JSONDecodeError as e:
                print(f"Error parsing {pattern_file}: {e}")
                continue
        
        # Process each pattern in the file
        for pattern in pattern_data.get('patterns', []):
            total_patterns += 1
            
            # Basic info
            name = pattern.get('name', 'Unknown')
            category = pattern.get('category', 'unknown')
            vendor = pattern.get('vendor', 'unknown')
            product = pattern.get('product', 'unknown')
            priority = pattern.get('priority', 0)
            confidence = pattern.get('confidence', 0.0)
            
            # Count by category
            patterns_by_category[category] += 1
            
            # Count by vendor
            patterns_by_vendor[vendor] += 1
            
            # Count by product
            patterns_by_product[product] += 1
            
            # Test cases
            test_cases = pattern.get('metadata', {}).get('test_cases', [])
            total_test_cases += len(test_cases)
            if len(test_cases) > 0:
                patterns_with_test_cases += 1
            
            # Contributors
            author = pattern.get('metadata', {}).get('author', 'Unknown')
            contributors.add(author)
            
            contributors_list = pattern.get('metadata', {}).get('contributors', [])
            for contributor in contributors_list:
                contributors.add(contributor)
            
            # Check for refactored tag
            tags = pattern.get('metadata', {}).get('tags', [])
            if 'refactored' in tags:
                refactored_patterns += 1
            
            # Pattern details for dashboard
            pattern_details.append({
                'name': name,
                'category': category,
                'vendor': vendor,
                'product': product,
                'priority': priority,
                'confidence': confidence,
                'test_cases': len(test_cases),
                'refactored': 'refactored' in tags,
                'contributors': contributors_list,
                'tags': tags
            })
    
    return {
        'summary': {
            'total_patterns': total_patterns,
            'patterns_by_category': dict(patterns_by_category),
            'patterns_by_vendor': dict(patterns_by_vendor),
            'patterns_by_product': dict(patterns_by_product),
            'total_test_cases': total_test_cases,
            'patterns_with_test_cases': patterns_with_test_cases,
            'security_issues': security_issues,
            'refactored_patterns': refactored_patterns,
            'total_contributors': len(contributors)
        },
        'patterns': pattern_details
    }

def generate_html_dashboard(data):
    """Generate an HTML dashboard from the data."""
    summary = data['summary']
    patterns = data['patterns']
    
    html = []
    html.append('<!DOCTYPE html>')
    html.append('<html>')
    html.append('<head>')
    html.append('    <title>Regex Intelligence Exchange Dashboard</title>')
    html.append('    <style>')
    html.append('        body { font-family: Arial, sans-serif; margin: 20px; }')
    html.append('        h1, h2 { color: #333; }')
    html.append('        table { border-collapse: collapse; width: 100%; margin: 20px 0; }')
    html.append('        th, td { border: 1px solid #ddd; padding: 8px; text-align: left; }')
    html.append('        th { background-color: #f2f2f2; }')
    html.append('        tr:nth-child(even) { background-color: #f9f9f9; }')
    html.append('        .high-priority { background-color: #d4edda; }')
    html.append('        .medium-priority { background-color: #fff3cd; }')
    html.append('        .low-priority { background-color: #f8d7da; }')
    html.append('        .refactored { background-color: #cce5ff; }')
    html.append('        .metric-card { border: 1px solid #ddd; border-radius: 5px; padding: 15px; margin: 10px 0; }')
    html.append('        .metric-value { font-size: 24px; font-weight: bold; color: #007bff; }')
    html.append('    </style>')
    html.append('</head>')
    html.append('<body>')
    html.append(f'<h1>Regex Intelligence Exchange Dashboard</h1>')
    html.append(f'<p>Generated on: {time.strftime("%Y-%m-%d %H:%M:%S")}</p>')
    
    # Summary metrics
    html.append('<h2>Summary Metrics</h2>')
    html.append('<div style="display: flex; flex-wrap: wrap;">')
    html.append(f'<div class="metric-card"><div class="metric-value">{summary["total_patterns"]}</div><div>Total Patterns</div></div>')
    html.append(f'<div class="metric-card"><div class="metric-value">{summary["total_test_cases"]}</div><div>Total Test Cases</div></div>')
    html.append(f'<div class="metric-card"><div class="metric-value">{summary["total_contributors"]}</div><div>Contributors</div></div>')
    html.append(f'<div class="metric-card"><div class="metric-value">{summary["refactored_patterns"]}</div><div>Refactored Patterns</div></div>')
    html.append('</div>')
    
    # Patterns by category
    html.append('<h2>Patterns by Category</h2>')
    html.append('<table>')
    html.append('<tr><th>Category</th><th>Count</th></tr>')
    for category, count in sorted(summary['patterns_by_category'].items()):
        html.append(f'<tr><td>{category}</td><td>{count}</td></tr>')
    html.append('</table>')
    
    # Patterns by vendor
    html.append('<h2>Patterns by Vendor</h2>')
    html.append('<table>')
    html.append('<tr><th>Vendor</th><th>Count</th></tr>')
    for vendor, count in sorted(summary['patterns_by_vendor'].items()):
        html.append(f'<tr><td>{vendor}</td><td>{count}</td></tr>')
    html.append('</table>')
    
    # Detailed pattern list
    html.append('<h2>Pattern Details</h2>')
    html.append('<table>')
    html.append('<tr><th>Name</th><th>Category</th><th>Vendor</th><th>Product</th><th>Priority</th><th>Confidence</th><th>Test Cases</th><th>Refactored</th></tr>')
    
    for pattern in patterns:
        priority_class = ''
        if pattern['priority'] >= 150:
            priority_class = 'high-priority'
        elif pattern['priority'] >= 100:
            priority_class = 'medium-priority'
        else:
            priority_class = 'low-priority'
        
        refactored_class = 'refactored' if pattern['refactored'] else ''
        classes = f'{priority_class} {refactored_class}'.strip()
        
        html.append(f'<tr class="{classes}">')
        html.append(f'<td>{pattern["name"]}</td>')
        html.append(f'<td>{pattern["category"]}</td>')
        html.append(f'<td>{pattern["vendor"]}</td>')
        html.append(f'<td>{pattern["product"]}</td>')
        html.append(f'<td>{pattern["priority"]}</td>')
        html.append(f'<td>{pattern["confidence"]:.2f}</td>')
        html.append(f'<td>{pattern["test_cases"]}</td>')
        html.append(f'<td>{"Yes" if pattern["refactored"] else "No"}</td>')
        html.append('</tr>')
    
    html.append('</table>')
    html.append('</body>')
    html.append('</html>')
    
    return '\n'.join(html)

def main():
    """Main function."""
    # Get the repository root directory
    script_dir = os.path.dirname(os.path.abspath(__file__))
    repo_root = os.path.dirname(script_dir)
    
    # Find all pattern files
    pattern_files = find_pattern_files(repo_root)
    
    if not pattern_files:
        print("No pattern files found!")
        return
    
    print(f"Found {len(pattern_files)} pattern files to analyze")
    
    # Analyze patterns
    data = analyze_patterns(pattern_files)
    
    # Generate HTML dashboard
    html_dashboard = generate_html_dashboard(data)
    
    # Write dashboard to file
    dashboard_file = os.path.join(repo_root, 'DASHBOARD.html')
    with open(dashboard_file, 'w') as f:
        f.write(html_dashboard)
    
    print(f"Dashboard written to {dashboard_file}")

if __name__ == "__main__":
    main()