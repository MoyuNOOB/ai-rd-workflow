#!/usr/bin/env python3
"""Inspect a project for AI R&D workflow conventions without changing files."""

import argparse
import json
import subprocess
from pathlib import Path


CONFIG_PATH = Path(".codex/ai-rd-workflow.json")
DIRECTORY_CHOICES = {
    "openspecChangesDir": ("openspec/changes", "openspec/steps"),
    "requirementsDir": ("docs/requirements",),
    "technicalDocsDir": ("docs/technical", "docs"),
    "prototypesDir": ("docs/prototypes",),
}
TEST_DIRECTORY_CHOICES = ("tests", "test", "spec")


def current_branch(root):
    result = subprocess.run(
        ["git", "-C", str(root), "branch", "--show-current"],
        capture_output=True,
        text=True,
        check=False,
    )
    return result.stdout.strip() if result.returncode == 0 else ""


def inside_project(root, value):
    candidate = Path(value)
    if candidate.is_absolute() or ".." in candidate.parts:
        return False
    return (root / candidate).resolve().is_relative_to(root.resolve())


def testing_report(root, config, errors):
    configured_dirs = config.get("testDirs")
    if configured_dirs is None:
        test_dirs = [
            choice for choice in TEST_DIRECTORY_CHOICES
            if (root / choice).is_dir() and inside_project(root, choice)
        ]
    elif isinstance(configured_dirs, list):
        test_dirs = []
        for value in configured_dirs:
            if not isinstance(value, str) or not value or not inside_project(root, value):
                errors.append(f"testDirs contains an invalid project path: {value}")
                continue
            if (root / value).is_dir():
                test_dirs.append(value)
    else:
        errors.append("testDirs must be a list of project-relative paths")
        test_dirs = []

    configured_commands = config.get("testCommands", [])
    if not isinstance(configured_commands, list) or any(
        not isinstance(command, str) or not command.strip()
        for command in configured_commands
    ):
        errors.append("testCommands must be a list of non-empty strings")
        test_commands = []
    else:
        test_commands = configured_commands

    test_files = [
        path for directory in test_dirs
        for path in (root / directory).rglob("*")
        if path.is_file()
        and path.suffix not in {".pyc", ".pyo"}
        and not any(part.startswith(".") or part == "__pycache__" for part in path.parts)
    ]
    if not test_dirs or not test_files:
        status = "bootstrap"
        reasons = ["No discoverable test files exist in a configured test directory"]
    elif not test_commands:
        status = "legacy"
        reasons = ["Test files exist, but no stable test command is configured"]
    else:
        status = "ready"
        reasons = []

    return {
        "status": status,
        "testDirs": test_dirs,
        "testCommands": test_commands,
        "testFiles": len(test_files),
        "baselineRequired": status != "ready",
        "reasons": reasons,
    }


def inspect_project(root):
    root = Path(root)
    if not root.is_dir():
        raise ValueError(f"Project directory does not exist: {root}")

    config_file = root / CONFIG_PATH
    errors = []
    config = {}
    if config_file.is_file():
        try:
            loaded = json.loads(config_file.read_text(encoding="utf-8"))
            if isinstance(loaded, dict):
                config = loaded
            else:
                errors.append("Project config must be a JSON object")
        except (OSError, UnicodeError, json.JSONDecodeError) as error:
            errors.append(f"Cannot read project config: {error}")

    suggestions = {}
    missing = []
    ambiguities = {}
    for key, choices in DIRECTORY_CHOICES.items():
        selected = config.get(key)
        if not isinstance(selected, str) or not selected:
            existing = [choice for choice in choices if (root / choice).is_dir()]
            if len(existing) > 1:
                ambiguities[key] = existing
            selected = existing[0] if existing else choices[0]
        suggestions[key] = selected
        if not inside_project(root, selected):
            errors.append(f"{key} must be a relative path inside the project")
        elif not (root / selected).is_dir():
            missing.append(selected)

    git_repository = (root / ".git").exists()
    suggestions["baseBranch"] = config.get("baseBranch") or (current_branch(root) if git_repository else "main")
    suggestions["verificationCommands"] = config.get("verificationCommands", [])
    architecture_files = config.get("architectureFiles", [])
    if not isinstance(architecture_files, list):
        errors.append("architectureFiles must be a list of project-relative paths")
        architecture_files = []
    for value in architecture_files:
        if not isinstance(value, str) or not value or not inside_project(root, value):
            errors.append(f"architectureFiles contains an invalid project path: {value}")
        elif not (root / value).is_file():
            missing.append(value)
    suggestions["architectureFiles"] = architecture_files
    testing = testing_report(root, config, errors)

    return {
        "projectRoot": str(root),
        "gitRepository": git_repository,
        "projectInstructions": ["AGENTS.md"] if (root / "AGENTS.md").is_file() else [],
        "configPath": str(CONFIG_PATH),
        "config": config,
        "suggestions": suggestions,
        "missing": missing,
        "ambiguities": ambiguities,
        "errors": errors,
        "testing": testing,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("project", nargs="?", default=".")
    arguments = parser.parse_args()
    try:
        report = inspect_project(Path(arguments.project))
    except ValueError as error:
        parser.error(str(error))
    print(json.dumps(report, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
