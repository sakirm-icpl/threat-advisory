#!/usr/bin/env python3
"""
Pattern Matcher Library

This library provides functions for batch and stream matching of patterns
against text data for the Regex Intelligence Exchange.
"""

import json
import re
import os
from typing import List, Dict, Tuple, Iterator, Optional
from pathlib import Path

class PatternMatcher:
    """A class for matching regex patterns against text data."""
    
    def __init__(self, patterns_dir: str = "patterns"):
        """
        Initialize the PatternMatcher with patterns from a directory.
        
        Args:
            patterns_dir: Directory containing pattern JSON files
        """
        self.patterns_dir = patterns_dir
        self.patterns = []
        self._load_patterns()
    
    def _load_patterns(self):
        """Load all patterns from the patterns directory."""
        pattern_files = self._find_pattern_files()
        
        for pattern_file in pattern_files:
            try:
                with open(pattern_file, 'r') as f:
                    data = json.load(f)
                
                for pattern in data.get('patterns', []):
                    try:
                        compiled_regex = re.compile(pattern['pattern'])
                        self.patterns.append({
                            'name': pattern['name'],
                            'category': pattern['category'],
                            'vendor': pattern['vendor'],
                            'product': pattern['product'],
                            'regex': compiled_regex,
                            'version_group': pattern['version_group'],
                            'priority': pattern['priority'],
                            'confidence': pattern['confidence'],
                            'metadata': pattern.get('metadata', {})
                        })
                    except re.error as e:
                        print(f"Warning: Invalid regex in {pattern_file}: {e}")
            except (json.JSONDecodeError, FileNotFoundError) as e:
                print(f"Warning: Could not load {pattern_file}: {e}")
    
    def _find_pattern_files(self) -> List[str]:
        """Find all pattern files in the patterns directory."""
        pattern_files = []
        
        for root, dirs, files in os.walk(self.patterns_dir):
            for file in files:
                if file.endswith('.json'):
                    pattern_files.append(os.path.join(root, file))
        
        return pattern_files
    
    def match_text(self, text: str) -> List[Dict]:
        """
        Match all patterns against a text string.
        
        Args:
            text: Text to match patterns against
            
        Returns:
            List of match results
        """
        results = []
        
        for pattern in self.patterns:
            matches = self._find_matches(pattern, text)
            results.extend(matches)
        
        # Sort by priority (highest first)
        results.sort(key=lambda x: x['priority'], reverse=True)
        
        return results
    
    def match_batch(self, texts: List[str]) -> List[List[Dict]]:
        """
        Match all patterns against a batch of text strings.
        
        Args:
            texts: List of texts to match patterns against
            
        Returns:
            List of match results for each text
        """
        return [self.match_text(text) for text in texts]
    
    def match_stream(self, text_stream: Iterator[str]) -> Iterator[List[Dict]]:
        """
        Match all patterns against a stream of text strings.
        
        Args:
            text_stream: Iterator of texts to match patterns against
            
        Yields:
            Match results for each text
        """
        for text in text_stream:
            yield self.match_text(text)
    
    def _find_matches(self, pattern: Dict, text: str) -> List[Dict]:
        """Find all matches of a pattern in text."""
        matches = []
        regex = pattern['regex']
        
        for match in regex.finditer(text):
            try:
                version = match.group(pattern['version_group']) if pattern['version_group'] > 0 else None
            except IndexError:
                version = None
            
            matches.append({
                'pattern_name': pattern['name'],
                'category': pattern['category'],
                'vendor': pattern['vendor'],
                'product': pattern['product'],
                'matched_text': match.group(0),
                'version': version,
                'start': match.start(),
                'end': match.end(),
                'priority': pattern['priority'],
                'confidence': pattern['confidence']
            })
        
        return matches
    
    def get_patterns_by_category(self, category: str) -> List[Dict]:
        """
        Get all patterns of a specific category.
        
        Args:
            category: Category to filter by
            
        Returns:
            List of patterns in the specified category
        """
        return [p for p in self.patterns if p['category'] == category]
    
    def get_patterns_by_vendor(self, vendor: str) -> List[Dict]:
        """
        Get all patterns of a specific vendor.
        
        Args:
            vendor: Vendor to filter by
            
        Returns:
            List of patterns from the specified vendor
        """
        return [p for p in self.patterns if p['vendor'] == vendor]
    
    def search_patterns(self, query: str) -> List[Dict]:
        """
        Search patterns by name, vendor, or product.
        
        Args:
            query: Search query
            
        Returns:
            List of matching patterns
        """
        query = query.lower()
        results = []
        
        for pattern in self.patterns:
            if (query in pattern['name'].lower() or 
                query in pattern['vendor'].lower() or 
                query in pattern['product'].lower()):
                results.append(pattern)
        
        return results

def main():
    """Main function for command-line usage."""
    import argparse
    
    parser = argparse.ArgumentParser(description='Pattern Matcher for Regex Intelligence Exchange')
    parser.add_argument('text', nargs='?', help='Text to match patterns against')
    parser.add_argument('-f', '--file', help='File containing text to match')
    parser.add_argument('-d', '--directory', default='patterns', help='Patterns directory (default: patterns)')
    parser.add_argument('-c', '--category', help='Filter by category')
    parser.add_argument('-v', '--vendor', help='Filter by vendor')
    parser.add_argument('-s', '--search', help='Search patterns by name/vendor/product')
    
    args = parser.parse_args()
    
    # Initialize matcher
    matcher = PatternMatcher(args.directory)
    
    # Handle different operations
    if args.search:
        # Search patterns
        results = matcher.search_patterns(args.search)
        print(f"Found {len(results)} matching patterns:")
        for pattern in results:
            print(f"  - {pattern['name']} ({pattern['vendor']} {pattern['product']})")
    elif args.category:
        # Get patterns by category
        results = matcher.get_patterns_by_category(args.category)
        print(f"Found {len(results)} patterns in category '{args.category}':")
        for pattern in results:
            print(f"  - {pattern['name']} ({pattern['vendor']} {pattern['product']})")
    elif args.vendor:
        # Get patterns by vendor
        results = matcher.get_patterns_by_vendor(args.vendor)
        print(f"Found {len(results)} patterns from vendor '{args.vendor}':")
        for pattern in results:
            print(f"  - {pattern['name']} ({pattern['product']})")
    elif args.file:
        # Match patterns against file content
        try:
            with open(args.file, 'r') as f:
                text = f.read()
            
            results = matcher.match_text(text)
            print(f"Found {len(results)} matches:")
            for result in results:
                print(f"  - {result['pattern_name']}: {result['version']} "
                      f"(confidence: {result['confidence']:.2f})")
        except FileNotFoundError:
            print(f"Error: File '{args.file}' not found")
    elif args.text:
        # Match patterns against provided text
        results = matcher.match_text(args.text)
        print(f"Found {len(results)} matches:")
        for result in results:
            print(f"  - {result['pattern_name']}: {result['version']} "
                  f"(confidence: {result['confidence']:.2f})")
    else:
        # Show pattern count
        print(f"Loaded {len(matcher.patterns)} patterns from '{args.directory}'")

if __name__ == "__main__":
    main()