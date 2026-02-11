# Roadmap

The evaluator MVP is the dependency for every later phase. New scope should not
weaken its reproducibility or security posture.

## Phase 1 - Evaluator MVP

- Five Python application-oriented tasks.
- Docker-isolated visible and hidden tests.
- Deterministic structured reports.
- Focused Next.js submission dashboard.
- Automated checks, CI, and explicit security limitations.

## Phase 2 - Debugging benchmark

Add intentionally broken repositories with issue descriptions, seeded defects,
visible tests, hidden regression suites, reproducible environments, and
maintainer-only reference patches. Define patch-evaluation semantics before
adding a large repository collection.

## Phase 3 - Coding agent

Build an iterative agent that can inspect a task, propose a patch, run tests,
interpret failure output, revise, and produce a final explanation and diff.
Keep model access behind a provider interface so task orchestration is not tied
