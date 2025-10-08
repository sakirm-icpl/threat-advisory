#!/usr/bin/env python3
"""
Contributor Leaderboard Generator

This script generates a contributor leaderboard based on pattern metadata.
"""

import json
import os
from collections import defaultdict
from pathlib import Path

def find_pattern_files(root_dir):
    """Find all pattern files in the repository."""
    pattern_files = []
    patterns_dir = os.path.join(root_dir, 'patterns')
    
    for root, dirs, files in os.walk(patterns_dir):
        for file in files:
            if file.endswith('.json'):
                pattern_files.append(os.path.join(root, file))
    
    return pattern_files

def generate_leaderboard(pattern_files):
    """Generate a contributor leaderboard from pattern files."""
    contributor_stats = defaultdict(lambda: {
        'patterns': 0,
        'categories': set(),
        'vendors': set(),
        'products': set()
    })
    
    # Process each pattern file
    for pattern_file in pattern_files:
        with open(pattern_file, 'r') as f:
            try:
                pattern_data = json.load(f)
            except json.JSONDecodeError as e:
                print(f"Error parsing {pattern_file}: {e}")
                continue
        
        # Process each pattern in the file
        for pattern in pattern_data.get('patterns', []):
            # Get contributors
            author = pattern.get('metadata', {}).get('author', 'Unknown')
            contributors = pattern.get('metadata', {}).get('contributors', [author])
            
            # Update stats for each contributor
            for contributor in contributors:
                contributor_stats[contributor]['patterns'] += 1
                contributor_stats[contributor]['categories'].add(pattern.get('category', 'unknown'))
                contributor_stats[contributor]['vendors'].add(pattern.get('vendor', 'unknown'))
                contributor_stats[contributor]['products'].add(pattern.get('product', 'unknown'))
    
    # Convert sets to counts
    leaderboard = []
    for contributor, stats in contributor_stats.items():
        leaderboard.append({
            'contributor': contributor,
            'patterns': stats['patterns'],
            'categories': len(stats['categories']),
            'vendors': len(stats['vendors']),
            'products': len(stats['products'])
        })
    
    # Sort by number of patterns (descending)
    leaderboard.sort(key=lambda x: x['patterns'], reverse=True)
    
    return leaderboard

def generate_markdown_leaderboard(leaderboard):
    """Generate a markdown leaderboard."""
    markdown = []
    markdown.append("# Contributor Leaderboard")
    markdown.append("")
    markdown.append("Thank you to all our contributors who help maintain and expand the Regex Intelligence Exchange!")
    markdown.append("")
    markdown.append("| Rank | Contributor | Patterns | Categories | Vendors | Products |")
    markdown.append("|------|-------------|----------|------------|---------|----------|")
    
    for i, entry in enumerate(leaderboard, 1):
        markdown.append(f"| {i} | {entry['contributor']} | {entry['patterns']} | {entry['categories']} | {entry['vendors']} | {entry['products']} |")
    
    markdown.append("")
    markdown.append("## How to Contribute")
    markdown.append("")
    markdown.append("We welcome contributions from the community! Here's how you can help:")
    markdown.append("")
    markdown.append("1. **Add New Patterns**: Create patterns for software not yet covered")
    markdown.append("2. **Improve Existing Patterns**: Enhance accuracy, performance, or security of existing patterns")
    markdown.append("3. **Report Issues**: File bug reports or security vulnerabilities")
    markdown.append("4. **Review Pull Requests**: Help review and test contributions from other community members")
    markdown.append("5. **Documentation**: Improve documentation and usage examples")
    markdown.append("")
    markdown.append("See our [contribution guidelines](../patterns/CONTRIBUTING.md) for more details.")
    
    return '\n'.join(markdown)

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
    
    # Generate leaderboard
    leaderboard = generate_leaderboard(pattern_files)
    
    # Generate markdown leaderboard
    markdown_leaderboard = generate_markdown_leaderboard(leaderboard)
    
    # Write leaderboard to file
    leaderboard_file = os.path.join(repo_root, 'CONTRIBUTOR_LEADERBOARD.md')
    with open(leaderboard_file, 'w') as f:
        f.write(markdown_leaderboard)
    
    print(f"Leaderboard written to {leaderboard_file}")
    
    # Print top 10 contributors
    print("\nTop 10 Contributors:")
    for i, entry in enumerate(leaderboard[:10], 1):
        print(f"{i:2d}. {entry['contributor']:<25} {entry['patterns']:3d} patterns")

if __name__ == "__main__":
    main()