# Add environment variable precedence configuration to Context

**Target Subsystem:** `core`  
**Base Commit:** `08b803cf32ceb2ae6a772c62d5da42757a897d44`

## Problem Statement
By default, click resolves parameter values following a fixed order between command line arguments, defaults, and environment variables. Context should support a configuration option to invert or customize environment variable precedence over command line options.

## Requirements
- Add envvar_precedence flag or configuration property to Context.
- Adjust parameter value source resolution in Context and Parameter processing logic.
- Ensure standard precedence remains intact when the option is disabled.

## Acceptance Criteria
- [ ] Context accepts an envvar_precedence configuration.
- [ ] Parameter values prioritize environment variables when precedence is enabled.
- [ ] Tests verify correct value resolution under custom precedence rules.

## Likely Affected Files
- `src/click/core.py`
