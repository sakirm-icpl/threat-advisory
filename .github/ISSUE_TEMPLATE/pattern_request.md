---
name: Pattern Request
about: Request a new pattern or improvement to an existing pattern
title: '[PATTERN] '
labels: pattern-request
assignees: ''

---

## Pattern Request Type
- [ ] New pattern for software/service
- [ ] Improvement to existing pattern
- [ ] Security enhancement
- [ ] Performance optimization

## Software/Service Information
- **Name**: 
- **Vendor**: 
- **Category**: (web, database, networking, cms, framework, messaging, os, secrets, other)
- **Version Range**: 

## Pattern Requirements
### Detection Sources
Where should this pattern detect versions? (Check all that apply)
- [ ] HTTP headers
- [ ] File contents
- [ ] Network responses
- [ ] Log files
- [ ] Configuration files
- [ ] API responses
- [ ] Other: 

### Priority Level
How critical is this pattern?
- [ ] Very High (Official version strings, almost no false positives)
- [ ] High (Reliable patterns with minimal false positives)
- [ ] Medium (Generally reliable but may have occasional false positives)
- [ ] Low (Patterns with known limitations or higher false positive rates)
- [ ] Very Low (Experimental patterns or those with significant limitations)

### Confidence Level
How accurate should the pattern be?
- [ ] Very High (0.9-1.0)
- [ ] High (0.7-0.89)
- [ ] Medium (0.5-0.69)
- [ ] Low (0.3-0.49)
- [ ] Very Low (0.0-0.29)

## Sample Data
Provide examples of version strings that should be detected:
```
# Example 1
[Insert sample version string here]

# Example 2
[Insert sample version string here]
```

## False Positive Prevention
What measures should be taken to prevent false positives?
[Describe any specific requirements to avoid false detections]

## Security Considerations
Are there any security considerations for this pattern?
[Describe any ReDoS, performance, or other security concerns]

## Additional Context
Add any other context about the pattern request here:
- Related issues or pull requests
- Links to documentation or version information
- Special implementation requirements