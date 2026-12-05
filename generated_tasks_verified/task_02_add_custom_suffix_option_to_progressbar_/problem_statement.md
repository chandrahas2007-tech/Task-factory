# Add custom suffix option to ProgressBar for elapsed time display

**Target Subsystem:** `termui`  
**Base Commit:** `08b803cf32ceb2ae6a772c62d5da42757a897d44`

## Problem Statement
The `click.progressbar` utility provides standard information such as iteration speed, ETA, and percentage completion. However, advanced CLI applications often need to display additional telemetry or custom suffixes (such as current memory usage or file name being processed) directly inside the progress bar bar-formatter format string. We want to support a custom `extra_format_dict` or format specifier in `ProgressBar` to allow injecting dynamic attributes into the format string.

## Requirements
- Extend `ProgressBar` in `src/click/_termui_impl.py` to accept custom format variables or callables.
- Update the formatting string expansion logic to evaluate custom keys supplied by the user.
- Expose the capability cleanly through `click.progressbar` function in `src/click/termui.py`.

## Acceptance Criteria
- [ ] Passing extra format variables to progressbar allows formatting strings like '%(info)s - file: %(filename)s' to render correctly.
- [ ] Callables provided as extra format values are evaluated dynamically on each redraw.

## Likely Affected Files
- `src/click/_termui_impl.py`
- `src/click/termui.py`
- `tests/test_termui.py`
