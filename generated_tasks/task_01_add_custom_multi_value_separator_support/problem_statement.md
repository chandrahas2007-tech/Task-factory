# Add custom multi-value separator support to ParamType

**Target Subsystem:** `types`  
**Base Commit:** `08b803cf32ceb2ae6a772c62d5da42757a897d44`

## Problem Statement
Currently, click parameter types handle multi-value or list inputs using fixed behaviors or simple splitting. Users need the ability to specify custom separators (such as semicolons or pipes instead of commas) when converting multi-value option or argument inputs via ParamType or its subclasses.

## Requirements
- Add a separator attribute or parameter to relevant ParamType configurations.
- Ensure custom split logic is applied correctly during conversion.
- Maintain backward compatibility with default splitting behavior when no separator is specified.

## Acceptance Criteria
- [ ] ParamType supports a custom separator argument.
- [ ] Converting string inputs correctly splits values by the custom separator.
- [ ] Tests verify correct list or tuple output with non-default separators.

## Likely Affected Files
- `src/click/types.py`
