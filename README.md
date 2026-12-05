# Automated Coding Task Factory

An automated pipeline that inspects a local Python Git repository, verifies its baseline health, and generates **5 distinct, realistic feature-development task packages** using the Gemini API (`gemini-3.5-flash-lite`) with structured Pydantic outputs.

## Pipeline Architecture

1. **Stage 1 — Preflight Verification (`verify_repository`)**
   - Confirms the target path is a valid Git repository with a clean working tree (no uncommitted changes).
   - Captures the exact base commit hash.
   - Runs the repository's baseline `pytest` suite to verify all existing tests pass before task generation (can be bypassed during development with `--skip-tests`).

2. **Stage 2 — Automated Codebase Inspection (`inspect_repository`)**
   - Uses Python's `ast` module to parse source files and extract module docstrings, public classes, methods, and top-level functions.
   - Combines the structural map with an excerpt of the target repository's `README.md` to ground task generation in real file paths and symbols.

3. **Stage 3 — AI Task Package Generation (`generate_task_packages`)**
   - Calls `gemini-3.5-flash-lite` via the `google-genai` SDK with a strict `TaskFactoryOutput` Pydantic schema.
   - Enforces feature-development-only tasks (no bug fixes) across 5 distinct subsystems/modules.
   - Includes automatic retry with backoff for transient `503 UNAVAILABLE` API demand spikes.

4. **Stage 4 — Structured Package Export (`save_packages`)**
   - Writes 5 numbered task directories to the output folder, each containing:
     - `metadata.json` — Task ID, target repository, base commit hash, subsystem, variation dimension, and likely affected files.
     - `problem_statement.md` — GitHub-issue-style feature specification, functional requirements, and testable acceptance criteria.
     - `test_feature.py` — Starter `pytest` suite designed to fail on the base commit and pass once the feature is implemented.

---

## Project Structure

```text
Task-factory/
├── task_factory.py            # Main pipeline script
├── requirements.txt           # Python dependencies
├── .gitignore                 # Ignores .venv/ and __pycache__/
├── README.md                  # Project documentation
└── generated_tasks_verified/  # Verified output packages (generated from pallets/click)
    ├── task_01_.../
    │   ├── metadata.json
    │   ├── problem_statement.md
    │   └── test_feature.py
    ├── task_02_.../
    ├── task_03_.../
    ├── task_04_.../
    └── task_05_.../