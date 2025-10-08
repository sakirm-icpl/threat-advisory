#!/usr/bin/env python3
"""
Update Patterns Metadata Tool

This script updates existing pattern files to include the new metadata fields
required by the enhanced validation script.
"""

import json
import os
import sys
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

def update_pattern_metadata(file_path):
    """Update a pattern file to include new metadata fields."""
    print(f"Updating {file_path}...")
    
    # Load the pattern file
    with open(file_path, 'r') as f:
        try:
            pattern_data = json.load(f)
        except json.JSONDecodeError as e:
            print(f"Error parsing {file_path}: {e}")
            return False
    
    # Update each pattern
    updated = False
    for pattern in pattern_data.get('patterns', []):
        metadata = pattern.get('metadata', {})
        
        # Add missing fields
        if 'contributors' not in metadata:
            metadata['contributors'] = [metadata.get('author', 'Unknown')]
            updated = True
        
        if 'supported_engines' not in metadata:
            metadata['supported_engines'] = ['python', 'javascript', 'go']
            updated = True
        
        if 'runtime_complexity' not in metadata:
            metadata['runtime_complexity'] = 'O(n)'
            updated = True
        
        if 'false_positive_likelihood' not in metadata:
            metadata['false_positive_likelihood'] = 'medium'
            updated = True
        
        if 'false_negative_likelihood' not in metadata:
            metadata['false_negative_likelihood'] = 'medium'
            updated = True
        
        if 'platform_tags' not in metadata:
            # Try to infer platform tags from category
            category = pattern.get('category', '')
            if category == 'web':
                metadata['platform_tags'] = ['web', 'internet']
            elif category == 'database':
                metadata['platform_tags'] = ['database', 'backend']
            elif category == 'networking':
                metadata['platform_tags'] = ['networking', 'infrastructure']
            elif category == 'cms':
                metadata['platform_tags'] = ['web', 'cms']
            elif category == 'framework':
                metadata['platform_tags'] = ['development', 'framework']
            elif category == 'messaging':
                metadata['platform_tags'] = ['messaging', 'communication']
            elif category == 'os':
                metadata['platform_tags'] = ['operating-system']
            else:
                metadata['platform_tags'] = ['general']
            updated = True
        
        # Update date format if needed
        for date_field in ['created_at', 'updated_at']:
            if date_field in metadata:
                # Ensure date is in YYYY-MM-DD format
                date_value = metadata[date_field]
                if 'T' in date_value:
                    metadata[date_field] = date_value.split('T')[0]
                    updated = True
    
    # Save the updated file if changes were made
    if updated:
        with open(file_path, 'w') as f:
            json.dump(pattern_data, f, indent=2)
        print(f"✓ Updated {file_path}")
        return True
    else:
        print(f"- No changes needed for {file_path}")
        return False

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
    
    print(f"Found {len(pattern_files)} pattern files to update")
    
    # Update each pattern file
    updated_count = 0
    for pattern_file in pattern_files:
        try:
            if update_pattern_metadata(pattern_file):
                updated_count += 1
        except Exception as e:
            print(f"Error updating {pattern_file}: {e}")
    
    print(f"\nUpdated {updated_count} pattern files")

if __name__ == "__main__":
    main()