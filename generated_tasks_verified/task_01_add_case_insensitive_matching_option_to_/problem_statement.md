# Add case-insensitive matching option to Choice parameter type

**Target Subsystem:** `types`  
**Base Commit:** `08b803cf32ceb2ae6a772c62d5da42757a897d44`

## Problem Statement
Users often deal with command-line inputs where casing may vary (e.g., inputting 'Yes', 'yes', or 'YES' for a choice configuration). Currently, click.Choice is strictly case-sensitive, forcing developers to handle normalization manually or define all case variants in the choice list. We want to add a `case_sensitive=True` parameter to `click.Choice` which, when set to `False`, allows case-insensitive matching while preserving the original case in help output and returned values.

## Requirements
- Add `case_sensitive: bool = True` parameter to `Choice.__init__` in `src/click/types.py`.
- When `case_sensitive=False`, matching input against choices should ignore casing differences.
- The converted return value should match the case defined in the original `choices` list, not the user's input.
- Help text and invalid choice error messages should remain clear and correct.

## Acceptance Criteria
- [ ] Instantiating `click.Choice(['Apple', 'Banana'], case_sensitive=False)` successfully matches 'apple', 'APPLE', and 'Apple', returning 'Apple'.
- [ ] Invalid input returns a clean error message detailing valid options.
- [ ] Existing case-sensitive behavior remains untouched when `case_sensitive=True` (default).

## Likely Affected Files
- `src/click/types.py`
- `tests/test_types.py`
