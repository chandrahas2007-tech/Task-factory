# Add custom style transformer callbacks to HelpFormatter headings

**Target Subsystem:** `formatting`  
**Base Commit:** `08b803cf32ceb2ae6a772c62d5da42757a897d44`

## Problem Statement
HelpFormatter writes headings and usage sections using hardcoded formatting. Developers want to inject custom style transformers or callbacks into HelpFormatter to dynamically color or decorate headings and descriptions during help generation.

## Requirements
- Allow HelpFormatter initialization to accept a heading_transform callable.
- Apply the transform function when write_heading is called.
- Preserve default plain text behavior when no transform callback is provided.

## Acceptance Criteria
- [ ] HelpFormatter accepts a heading_transform argument.
- [ ] write_heading output is modified by the provided transform callback.
- [ ] Tests verify custom styling appears in generated help strings.

## Likely Affected Files
- `src/click/formatting.py`
