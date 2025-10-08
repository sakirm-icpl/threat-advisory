package main

import (
	"encoding/json"
	"fmt"
	"io/ioutil"
	"os"
	"path/filepath"
	"regexp"
	"sort"
)

// Pattern represents a regex pattern from the database
type Pattern struct {
	Name        string  `json:"name"`
	Category    string  `json:"category"`
	Pattern     string  `json:"pattern"`
	Vendor      string  `json:"vendor"`
	Product     string  `json:"product"`
	VersionGroup int    `json:"version_group"`
	Priority    int     `json:"priority"`
	Confidence  float64 `json:"confidence"`
	Regex       *regexp.Regexp
}

// MatchResult represents a pattern match result
type MatchResult struct {
	PatternName  string  `json:"pattern_name"`
	Category     string  `json:"category"`
	Vendor       string  `json:"vendor"`
	Product      string  `json:"product"`
	MatchedText  string  `json:"matched_text"`
	Version      string  `json:"version"`
	Start        int     `json:"start"`
	End          int     `json:"end"`
	Priority     int     `json:"priority"`
	Confidence   float64 `json:"confidence"`
}

// PatternMatcher holds the loaded patterns
type PatternMatcher struct {
	Patterns []Pattern
}

// NewPatternMatcher creates a new pattern matcher
func NewPatternMatcher(patternsDir string) (*PatternMatcher, error) {
	matcher := &PatternMatcher{}
	err := matcher.loadPatterns(patternsDir)
	if err != nil {
		return nil, err
	}
	return matcher, nil
}

// loadPatterns loads all patterns from the patterns directory
func (pm *PatternMatcher) loadPatterns(patternsDir string) error {
	err := filepath.Walk(patternsDir, func(path string, info os.FileInfo, err error) error {
		if err != nil {
			return err
		}
		
		if !info.IsDir() && filepath.Ext(path) == ".json" {
			err := pm.loadPatternFile(path)
			if err != nil {
				fmt.Printf("Warning: Could not load %s: %v\n", path, err)
			}
		}
		
		return nil
	})
	
	return err
}

// loadPatternFile loads patterns from a JSON file
func (pm *PatternMatcher) loadPatternFile(filePath string) error {
	data, err := ioutil.ReadFile(filePath)
	if err != nil {
		return err
	}
	
	var fileData map[string]interface{}
	err = json.Unmarshal(data, &fileData)
	if err != nil {
		return err
	}
	
	patterns, ok := fileData["patterns"].([]interface{})
	if !ok {
		return fmt.Errorf("no patterns found in file")
	}
	
	for _, p := range patterns {
		patternMap, ok := p.(map[string]interface{})
		if !ok {
			continue
		}
		
		pattern := Pattern{
			Name:         getString(patternMap, "name"),
			Category:     getString(patternMap, "category"),
			Pattern:      getString(patternMap, "pattern"),
			Vendor:       getString(patternMap, "vendor"),
			Product:      getString(patternMap, "product"),
			VersionGroup: int(getFloat(patternMap, "version_group")),
			Priority:     int(getFloat(patternMap, "priority")),
			Confidence:   getFloat(patternMap, "confidence"),
		}
		
		// Compile the regex
		regex, err := regexp.Compile(pattern.Pattern)
		if err != nil {
			fmt.Printf("Warning: Invalid regex in pattern %s: %v\n", pattern.Name, err)
			continue
		}
		pattern.Regex = regex
		
		pm.Patterns = append(pm.Patterns, pattern)
	}
	
	return nil
}

// getString extracts a string from a map
func getString(m map[string]interface{}, key string) string {
	if val, ok := m[key].(string); ok {
		return val
	}
	return ""
}

// getFloat extracts a float from a map
func getFloat(m map[string]interface{}, key string) float64 {
	if val, ok := m[key].(float64); ok {
		return val
	}
	return 0.0
}

// MatchText matches all patterns against a text string
func (pm *PatternMatcher) MatchText(text string) []MatchResult {
	var results []MatchResult
	
	for _, pattern := range pm.Patterns {
		matches := pm.findMatches(pattern, text)
		results = append(results, matches...)
	}
	
	// Sort by priority (highest first)
	sort.Slice(results, func(i, j int) bool {
		return results[i].Priority > results[j].Priority
	})
	
	return results
}

// findMatches finds all matches of a pattern in text
func (pm *PatternMatcher) findMatches(pattern Pattern, text string) []MatchResult {
	var matches []MatchResult
	
	regexMatches := pattern.Regex.FindAllStringSubmatchIndex(text, -1)
	
	for _, match := range regexMatches {
		matchedText := text[match[0]:match[1]]
		var version string
		
		if pattern.VersionGroup > 0 && pattern.VersionGroup*2 < len(match) {
			start := match[pattern.VersionGroup*2]
			end := match[pattern.VersionGroup*2+1]
			if start >= 0 && end >= 0 {
				version = text[start:end]
			}
		}
		
		results := MatchResult{
			PatternName: pattern.Name,
			Category:    pattern.Category,
			Vendor:      pattern.Vendor,
			Product:     pattern.Product,
			MatchedText: matchedText,
			Version:     version,
			Start:       match[0],
			End:         match[1],
			Priority:    pattern.Priority,
			Confidence:  pattern.Confidence,
		}
		
		matches = append(matches, results)
	}
	
	return matches
}

// GetPatternsByCategory gets all patterns of a specific category
func (pm *PatternMatcher) GetPatternsByCategory(category string) []Pattern {
	var results []Pattern
	for _, pattern := range pm.Patterns {
		if pattern.Category == category {
			results = append(results, pattern)
		}
	}
	return results
}

// GetPatternsByVendor gets all patterns of a specific vendor
func (pm *PatternMatcher) GetPatternsByVendor(vendor string) []Pattern {
	var results []Pattern
	for _, pattern := range pm.Patterns {
		if pattern.Vendor == vendor {
			results = append(results, pattern)
		}
	}
	return results
}

func main() {
	if len(os.Args) < 2 {
		fmt.Println("Usage: pattern_matcher <text>")
		fmt.Println("  text: Text to match patterns against")
		return
	}
	
	text := os.Args[1]
	
	// Initialize matcher
	matcher, err := NewPatternMatcher("patterns")
	if err != nil {
		fmt.Printf("Error initializing matcher: %v\n", err)
		return
	}
	
	// Match patterns
	results := matcher.MatchText(text)
	
	fmt.Printf("Found %d matches:\n", len(results))
	for _, result := range results {
		fmt.Printf("  - %s: %s (confidence: %.2f)\n", 
			result.PatternName, result.Version, result.Confidence)
	}
}