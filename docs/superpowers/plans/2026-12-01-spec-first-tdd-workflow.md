# Spec-First TDD Workflow Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Add a test-readiness gate and an evidence-based Spec-first TDD cycle to the reusable AI R&D workflow.

**Architecture:** Keep project-specific OpenSpec conventions configurable, extend the read-only project probe with generic testing signals, and document the workflow through focused templates. Legacy projects bootstrap a minimal test foundation before feature work; ready projects use Red/Green/Refactor for every behavior change.

**Tech Stack:** Markdown workflow skills, Python standard library probe, `unittest`.

---

### Task 1: Detect test readiness

**Files:**
- Modify: `tests/test_probe_project.py`
- Modify: `scripts/probe_project.py`
- Modify: `skills/rd-workflow/references/project-config.md`

- [x] **Step 1: Write failing tests** for bootstrap, ready, legacy, and invalid test directory configuration.
- [x] **Step 2: Run the focused tests** and confirm the new assertions fail because the probe has no testing report.
- [x] **Step 3: Add minimal probe support** for `testDirs` and `testCommands`, including project-relative path validation and readiness classification.
- [x] **Step 4: Run the focused tests** and then the full test suite.

### Task 2: Add workflow templates

**Files:**
- Create: `skills/rd-workflow/assets/test-readiness.md`
- Create: `skills/rd-workflow/assets/tdd-cycle.md`
- Create: `skills/rd-workflow/assets/spec-test-matrix.md`

- [x] **Step 1: Define the readiness assessment** with bootstrap, legacy, and ready states.
- [x] **Step 2: Define the Red/Green/Refactor evidence record** and explicit exceptions.
- [x] **Step 3: Define the OpenSpec scenario-to-test traceability matrix**.

### Task 3: Integrate Spec-first TDD into the skill

**Files:**
- Modify: `skills/rd-workflow/SKILL.md`
- Modify: `skills/rd-workflow/assets/requirement-impact.md`
- Modify: `skills/rd-workflow/assets/technical-design.md`
- Modify: `README.md`

- [x] **Step 1: Add test-readiness assessment** to impact analysis.
- [x] **Step 2: Add the test-foundation path** for projects without a reliable harness.
- [x] **Step 3: Add OpenSpec-to-test mapping and TDD gates** to implementation.
- [x] **Step 4: Add baseline, legacy-test, and completion consistency rules**.

### Task 4: Verify the workflow package

**Files:**
- Verify: all modified workflow and test files.

- [x] **Step 1: Run `python -m unittest discover -s tests -v`**.
- [x] **Step 2: Run the probe against this repository** and inspect the JSON readiness report.
- [x] **Step 3: Review the documentation for contradictory gates or unbounded migration scope**.
