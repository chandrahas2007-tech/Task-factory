# Add elapsed time and custom rate formatters to ProgressBar

**Target Subsystem:** `_termui_impl`  
**Base Commit:** `08b803cf32ceb2ae6a772c62d5da42757a897d44`

## Problem Statement
The ProgressBar implementation in _termui_impl.py calculates standard ETA and percentage metrics. Users need customizable formatting functions for rendering elapsed time and iteration rates directly within the progress bar line.

## Requirements
- Add format_elapsed and format_rate methods/properties to ProgressBar.
- Allow custom format functions to be passed during ProgressBar initialization.
- Incorporate formatted elapsed time and rate into the default bar render string.

## Acceptance Criteria
- [ ] ProgressBar supports custom format_elapsed and format_rate callables.
- [ ] Rendered output includes the custom formatted metrics.
- [ ] Tests validate progress bar output updates correctly with custom formatters.

## Likely Affected Files
- `src/click/_termui_impl.py`
