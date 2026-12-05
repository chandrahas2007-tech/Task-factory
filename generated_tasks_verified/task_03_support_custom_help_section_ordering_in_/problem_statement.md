# Support custom help section ordering in HelpFormatter

**Target Subsystem:** `formatting`  
**Base Commit:** `08b803cf32ceb2ae6a772c62d5da42757a897d44`

## Problem Statement
By default, `HelpFormatter` and `Command` render help text in a fixed order: usage, description, options, commands, and epilog. Some complex CLI applications require reordering these sections (e.g., putting commands before options or placing a custom high-level banner section). We want to introduce configurable section rendering or support custom formatting hooks in `HelpFormatter` to alter section output order.

## Requirements
- Modify `HelpFormatter` in `src/click/formatting.py` to support explicit section sequencing or register custom write hooks.
- Ensure standard outputs remain completely backward-compatible when default ordering is used.

## Acceptance Criteria
- [ ] Developers can customize or reorder standard help output blocks using `HelpFormatter` methods.
- [ ] All existing help tests pass without regression.

## Likely Affected Files
- `src/click/formatting.py`
- `tests/test_formatting.py`
