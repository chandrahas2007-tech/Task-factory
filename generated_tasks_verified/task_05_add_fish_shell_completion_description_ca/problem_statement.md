# Add Fish shell completion description caching and optimization hook

**Target Subsystem:** `shell_completion`  
**Base Commit:** `08b803cf32ceb2ae6a772c62d5da42757a897d44`

## Problem Statement
Fish shell completion generation evaluates dynamic functions and options on every tab-press. For large CLI tools with numerous subcommands, this can introduce noticeable latency. We want to add a optimization hook or caching mechanism in `FishComplete` within `src/click/shell_completion.py` to allow embedding static completion descriptions or caching output metadata during script generation.

## Requirements
- Update `FishComplete` in `src/click/shell_completion.py` to support optimized script templates.
- Add an option to control whether descriptions are generated inline or fetched dynamically.

## Acceptance Criteria
- [ ] Fish shell script generation includes the optimization directives when enabled.
- [ ] Generated completion scripts remain fully valid Fish shell syntax.

## Likely Affected Files
- `src/click/shell_completion.py`
- `tests/test_shell_completion.py`
