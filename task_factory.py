import argparse
import ast
import json
import re
import subprocess
import sys
from pathlib import Path
from typing import List

from google import genai
from google.genai import types
from pydantic import BaseModel, Field


# --- 1. Structured Output Schema ---

class TaskPackage(BaseModel):
    task_id: str = Field(description="Short ID like task_01")
    title: str = Field(description="Concise feature title")
    target_subsystem: str = Field(
        description="Distinct module/area of the repo (e.g., types, formatting, shell_completion, termui, core)"
    )
    variation_dimension: str = Field(
        description="How this task differs in behavior, rules, or interactions from the other 4 tasks"
    )
    problem_statement: str = Field(
        description="Realistic feature request written as a GitHub issue / engineering spec"
    )
    requirements: List[str] = Field(
        description="Concrete functional requirements and edge cases"
    )
    acceptance_criteria: List[str] = Field(
        description="Testable criteria that define task completion"
    )
    affected_files: List[str] = Field(
        description="Relative paths in the repo likely to be modified"
    )
    starter_test_code: str = Field(
        description="Valid pytest code testing the new feature (should fail on base commit, pass after implementation)"
    )


class TaskFactoryOutput(BaseModel):
    tasks: List[TaskPackage] = Field(min_length=5, max_length=5)


# --- 2. Stage 1: Preflight Verification ---

def run_cmd(cmd: List[str], cwd: Path) -> subprocess.CompletedProcess:
    return subprocess.run(cmd, cwd=cwd, capture_output=True, text=True)


def verify_repository(repo_path: Path, skip_tests: bool = False) -> str:
    """Ensures the repo is a clean Git checkout and existing tests pass."""
    if not (repo_path / ".git").exists():
        raise RuntimeError(f"{repo_path} is not a valid Git repository.")

    # Check for uncommitted modifications
    status = run_cmd(["git", "status", "--porcelain"], cwd=repo_path)
    if status.stdout.strip():
        raise RuntimeError(
            "Repository has uncommitted changes. Tasks must start from an unmodified commit."
        )

    # Get current commit hash
    commit = run_cmd(["git", "rev-parse", "HEAD"], cwd=repo_path).stdout.strip()
    print(f"[OK] Clean repository verified at commit: {commit[:10]}")

    # Verify baseline tests pass
    if not skip_tests:
        print("[..] Running baseline pytest suite (this may take a moment)...")
        test_run = run_cmd([sys.executable, "-m", "pytest", "-q"], cwd=repo_path)
        if test_run.returncode != 0:
            raise RuntimeError(
                f"Baseline tests failed on commit {commit[:10]}:\n{test_run.stdout}\n{test_run.stderr}"
            )
        print("[OK] All existing baseline tests pass.")

    return commit


# --- 3. Stage 2: Automated Codebase Inspection ---

def summarize_python_file(file_path: Path, repo_root: Path) -> str:
    """Extracts module docstring, classes, and top-level functions using AST."""
    rel_path = file_path.relative_to(repo_root).as_posix()
    try:
        source = file_path.read_text(encoding="utf-8")
        tree = ast.parse(source)
    except (SyntaxError, UnicodeDecodeError):
        return f"- {rel_path} (unparsed)"

    doc = (ast.get_docstring(tree) or "").splitlines()[0:1]
    doc_str = f" — {doc[0]}" if doc else ""

    classes = []
    functions = []
    for node in tree.body:
        if isinstance(node, ast.ClassDef) and not node.name.startswith("_"):
            methods = [
                n.name for n in node.body
                if isinstance(n, ast.FunctionDef) and not n.name.startswith("_")
            ][:6]
            classes.append(f"{node.name}({', '.join(methods)})")
        elif isinstance(node, ast.FunctionDef) and not node.name.startswith("_"):
            functions.append(node.name)

    lines = [f"### {rel_path}{doc_str}"]
    if classes:
        lines.append(f"  Classes: {', '.join(classes[:10])}")
    if functions:
        lines.append(f"  Functions: {', '.join(functions[:12])}")
    return "\n".join(lines)


def inspect_repository(repo_path: Path) -> str:
    """Builds a compact architectural map of the repository's source and tests."""
    src_dir = repo_path / "src" if (repo_path / "src").exists() else repo_path
    py_files = sorted(
        p for p in src_dir.rglob("*.py")
        if ".venv" not in p.parts and "tests" not in p.parts and "examples" not in p.parts
    )

    summaries = [summarize_python_file(p, repo_path) for p in py_files[:40]]

    readme_path = repo_path / "README.md"
    readme_excerpt = ""
    if readme_path.exists():
        readme_excerpt = readme_path.read_text(encoding="utf-8")[:1500]

    return (
        f"## README Excerpt\n{readme_excerpt}\n\n"
        f"## Source Code Architecture\n" + "\n".join(summaries)
    )


# --- 4. Stage 3: AI Task Package Generation ---

def generate_task_packages(repo_name: str, commit_hash: str, repo_summary: str) -> TaskFactoryOutput:
    """Calls Gemini to generate 5 distinct feature-development tasks."""
    client = genai.Client()  # Uses GEMINI_API_KEY environment variable

    prompt = f"""
You are an automated Coding Task Factory pipeline analyzing the '{repo_name}' repository at commit {commit_hash}.

Below is the extracted architecture of the repository:
{repo_summary}

Generate EXACTLY 5 distinct, realistic feature-development task packages for this repository.

STRICT RULES:
1. FEATURE DEVELOPMENT ONLY: Every task must introduce a new feature or a meaningful change to existing behavior. Bug-fix tasks are strictly forbidden.
2. SUBSTANTIVE VARIATION: All 5 tasks must target DIFFERENT subsystems/modules and differ in behavior, rules, or user interactions. Do not reword or rename similar ideas.
3. REALISTIC & GROUNDED: Reference actual classes, functions, and file paths shown in the repository architecture above.
4. TESTABLE: Include concrete acceptance criteria and valid pytest starter code that tests the new behavior.
"""

    print("[..] Generating 5 distinct feature-development tasks via Gemini...")
    for attempt in range(1, 6):
        try:
            response = client.models.generate_content(
                model="gemini-3.5-flash-lite",
                contents=prompt,
                config=types.GenerateContentConfig(
                    response_mime_type="application/json",
                    response_schema=TaskFactoryOutput,
                    temperature=0.7,
                ),
            )
            break
        except Exception as e:
            if "503" in str(e) and attempt < 5:
                wait = attempt * 10
                print(f"[!] Server busy (503). Retrying in {wait}s (attempt {attempt}/5)...")
                time.sleep(wait)
            else:
                raise

    return TaskFactoryOutput.model_validate_json(response.text)


# --- 5. Stage 4: Export Task Packages ---

def slugify(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", "_", text.lower()).strip("_")[:40]


def save_packages(
    output_dir: Path,
    repo_name: str,
    commit_hash: str,
    factory_output: TaskFactoryOutput,
) -> None:
    output_dir.mkdir(parents=True, exist_ok=True)

    for idx, task in enumerate(factory_output.tasks, start=1):
        folder_name = f"task_{idx:02d}_{slugify(task.title)}"
        task_dir = output_dir / folder_name
        task_dir.mkdir(parents=True, exist_ok=True)

        # 1. metadata.json
        metadata = {
            "task_id": f"task_{idx:02d}",
            "repository": repo_name,
            "base_commit": commit_hash,
            "title": task.title,
            "target_subsystem": task.target_subsystem,
            "variation_dimension": task.variation_dimension,
            "affected_files": task.affected_files,
        }
        (task_dir / "metadata.json").write_text(
            json.dumps(metadata, indent=2), encoding="utf-8"
        )

        # 2. problem_statement.md
        reqs = "\n".join(f"- {r}" for r in task.requirements)
        criteria = "\n".join(f"- [ ] {c}" for c in task.acceptance_criteria)
        files = "\n".join(f"- `{f}`" for f in task.affected_files)

        md_content = (
            f"# {task.title}\n\n"
            f"**Target Subsystem:** `{task.target_subsystem}`  \n"
            f"**Base Commit:** `{commit_hash}`\n\n"
            f"## Problem Statement\n{task.problem_statement}\n\n"
            f"## Requirements\n{reqs}\n\n"
            f"## Acceptance Criteria\n{criteria}\n\n"
            f"## Likely Affected Files\n{files}\n"
        )
        (task_dir / "problem_statement.md").write_text(md_content, encoding="utf-8")

        # 3. test_feature.py
        (task_dir / "test_feature.py").write_text(
            task.starter_test_code, encoding="utf-8"
        )

        print(f"[OK] Saved {task_dir}")


# --- Main Entrypoint ---

def main():
    parser = argparse.ArgumentParser(description="Track 1: Automated Coding Task Factory")
    parser.add_argument("repo_path", type=Path, help="Path to local cloned repository")
    parser.add_argument(
        "--output", type=Path, default=Path("generated_tasks"), help="Output directory"
    )
    parser.add_argument(
        "--skip-tests", action="store_true", help="Skip baseline pytest check during dev"
    )
    args = parser.parse_args()

    repo_path = args.repo_path.resolve()
    commit_hash = verify_repository(repo_path, skip_tests=args.skip_tests)
    repo_summary = inspect_repository(repo_path)
    factory_output = generate_task_packages(repo_path.name, commit_hash, repo_summary)
    save_packages(args.output, repo_path.name, commit_hash, factory_output)
    print("\nPipeline complete: 5 feature-development task packages generated.")


if __name__ == "__main__":
    main()