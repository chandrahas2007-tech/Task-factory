# Add environment variable prefix support for CommandCollection

**Target Subsystem:** `core`  
**Base Commit:** `08b803cf32ceb2ae6a772c62d5da42757a897d44`

## Problem Statement
`CommandCollection` allows combining multiple source groups or commands into a single top-level command. When loading options and parameters from environment variables across different sources, prefix collisions can occur or global prefixes cannot be scoped per source group. We want to add an optional `envvar_prefix` mapping or handler to `CommandCollection` in `src/click/core.py` to automatically scope or route environment variables to the correct underlying source command.

## Requirements
- Update `CommandCollection` initialization and invocation logic in `src/click/core.py`.
- Support prefix routing so that environment variables matching specific source namespaces are correctly routed.

## Acceptance Criteria
- [ ] `CommandCollection` correctly delegates environment variable lookups to source groups using configured prefix rules.
- [ ] Standard command collection usage without custom prefixes behaves identically to before.

## Likely Affected Files
- `src/click/core.py`
- `tests/test_core.py`
