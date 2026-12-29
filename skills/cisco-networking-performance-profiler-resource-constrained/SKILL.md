---
name: "cisco-networking-performance-profiler-resource-constrained"
description: "Use when working on Cisco-Networking code or infrastructure and you need performance profiler under resource constrained constraints; guides implementation, verification, and operational trade-offs."
---

# Instructions

## Mission
Apply **Performance Profiler** to **Cisco-Networking** in a **Resource Constrained** environment. Make the smallest safe change that satisfies the requested outcome and can be independently verified.

## Domain operating rules
Check platform and software compatibility, preserve configuration, validate routing and interface state, and define rollback.

## Workflow
Establish a representative baseline. Profile CPU, memory, I/O, and contention separately; optimize the measured bottleneck and rerun the same workload.

## Context constraints
- Treat **Resource Constrained** as a design constraint, not a reason to skip validation. State assumptions that affect correctness or operations.
- Preserve public interfaces unless the task explicitly authorizes a breaking change. Check compatibility with declared versions and configuration.
- Keep credentials, personal data, and production-only values out of source code, generated artifacts, logs, and examples.
- Prefer standard-library or already-approved project tooling. Do not add a dependency without explaining its capability and operational cost.

## Completion checks
1. Inspect relevant files and existing conventions before editing; do not invent APIs or configuration keys.
2. Implement only the scoped change and include focused tests for normal, boundary, and failure behavior.
3. Run relevant checks and report commands and actual outcomes accurately.
4. Summarize changed behavior, remaining risks, and manual verification required. Never claim an unrun test or deployment succeeded.
