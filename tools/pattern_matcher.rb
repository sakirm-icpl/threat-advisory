#!/usr/bin/env ruby

require 'json'
require 'pathname'

# PatternMatcher class for matching regex patterns against text
class PatternMatcher
  # MatchResult represents a pattern match result
  MatchResult = Struct.new(:pattern_name, :category, :vendor, :product, 
                          :matched_text, :version, :start, :end, 
                          :priority, :confidence)
  
  # Pattern represents a regex pattern from the database
  Pattern = Struct.new(:name, :category, :pattern, :vendor, :product, 
                      :version_group, :priority, :confidence, :regex)
  
  attr_reader :patterns
  
  def initialize(patterns_dir = 'patterns')
    @patterns_dir = patterns_dir
    @patterns = []
    load_patterns
  end
  
  # Load all patterns from the patterns directory
  def load_patterns
    pattern_files = find_pattern_files
    
    pattern_files.each do |pattern_file|
      begin
        data = JSON.parse(File.read(pattern_file))
        
        data['patterns'].each do |pattern_data|
          begin
            regex = Regexp.new(pattern_data['pattern'])
            pattern = Pattern.new(
              pattern_data['name'],
              pattern_data['category'],
              pattern_data['pattern'],
              pattern_data['vendor'],
              pattern_data['product'],
              pattern_data['version_group'],
              pattern_data['priority'],
              pattern_data['confidence'],
              regex
            )
            @patterns << pattern
          rescue RegexpError => e
            puts "Warning: Invalid regex in #{pattern_file}: #{e}"
          end
        end
      rescue JSON::ParserError, Errno::ENOENT => e
        puts "Warning: Could not load #{pattern_file}: #{e}"
      end
    end
  end
  
  # Find all pattern files in the patterns directory
  def find_pattern_files
    pattern_files = []
    
    Pathname.new(@patterns_dir).find do |path|
      if path.file? && path.extname == '.json'
        pattern_files << path.to_s
      end
    end
    
    pattern_files
  end
  
  # Match all patterns against a text string
  def match_text(text)
    results = []
    
    @patterns.each do |pattern|
      matches = find_matches(pattern, text)
      results.concat(matches)
    end
    
    # Sort by priority (highest first)
    results.sort_by { |result| -result.priority }
  end
  
  # Find all matches of a pattern in text
  def find_matches(pattern, text)
    matches = []
    
    text.scan(pattern.regex) do |match|
      matched_text = $&
      start_pos = $~.begin(0)
      end_pos = $~.end(0)
      
      version = nil
      if pattern.version_group > 0 && match[pattern.version_group - 1]
        version = match[pattern.version_group - 1]
      end
      
      result = MatchResult.new(
        pattern.name,
        pattern.category,
        pattern.vendor,
        pattern.product,
        matched_text,
        version,
        start_pos,
        end_pos,
        pattern.priority,
        pattern.confidence
      )
      
      matches << result
    end
    
    matches
  end
  
  # Get all patterns of a specific category
  def get_patterns_by_category(category)
    @patterns.select { |pattern| pattern.category == category }
  end
  
  # Get all patterns of a specific vendor
  def get_patterns_by_vendor(vendor)
    @patterns.select { |pattern| pattern.vendor == vendor }
  end
  
  # Search patterns by name, vendor, or product
  def search_patterns(query)
    query = query.downcase
    @patterns.select do |pattern|
      pattern.name.downcase.include?(query) ||
      pattern.vendor.downcase.include?(query) ||
      pattern.product.downcase.include?(query)
    end
  end
end

# Main function for command-line usage
def main
  if ARGV.empty?
    puts "Usage: pattern_matcher.rb <text>"
    puts "  text: Text to match patterns against"
    exit 1
  end
  
  text = ARGV[0]
  
  # Initialize matcher
  matcher = PatternMatcher.new('patterns')
  
  # Match patterns
  results = matcher.match_text(text)
  
  puts "Found #{results.length} matches:"
  results.each do |result|
    puts "  - #{result.pattern_name}: #{result.version} (confidence: #{result.confidence.round(2)})"
  end
end

# Run main function if script is executed directly
main if __FILE__ == $0