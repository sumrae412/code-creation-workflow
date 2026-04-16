---
name: code-creation-workflow
description: Use when creating new features, implementing complex changes, or executing implementation plans. Agentic multi-phase workflow with parallel subagents for exploration, architecture, implementation, and review.
user-invocable: true
---

# Code Creation Workflow

Agentic multi-phase workflow for building features. Uses parallel subagents for exploration and architecture, TDD for implementation, and parallel reviewers for quality.

**Announce:** "Running code-creation-workflow — loading context, exploring codebase, then building with you."

> **Trigger matrix:** Read `references/skill-triggers.md` for the full file-pattern routing table.

---

## Prerequisites

This skill requires the following plugins to be installed:

| Plugin | Used for |
|--------|----------|
| **superpowers** | writing-plans, executing-plans, test-driven-development, verification-before-completion, finishing-a-development-branch, subagent-driven-development |
| **feature-dev** | code-explorer, code-architect, code-reviewer subagents |
| **pr-review-toolkit** | silent-failure-hunter, pr-test-analyzer subagents |

Bundled in this plugin: `security-reviewer`, `async-reviewer`, `defensive-pattern-verifier` agents.

---

## Phase Graph

| Phase | Name | Model | Gate |
|-------|------|-------|------|
| 0 | Context Loading | (main) | None |
| 1 | Discovery | (main) | Auto (fast-path escape) |
| 2 | Exploration | **opus** | Context hydration (main reads top files) |
| 3 | Clarification | (main) | **HARD: user answers all ambiguities** |
| 4 | Architecture | **opus** | **HARD: user approves plan** |
| 5 | Implementation | **sonnet** | Tests pass per step |
| 6 | Quality + Finish | **sonnet** | Verification gate |

> **Model strategy:** Read `references/model-strategy.md` for dispatch rules and rationale.

---

## Phase 0: Context Loading

Load project context before any exploration or coding. Read `CLAUDE.md`, identify and load the project's core skill (if present), use the trigger matrix to load only contextually relevant skills, and always load `coding-best-practices` plus the defensive skill matching the task type (`defensive-ui-flows`, `defensive-backend-flows`, or both). Verify you are on a feature branch; if on main, create one.

**Skills:** coding-best-practices, defensive-ui-flows, defensive-backend-flows (task-conditional)

> **Detail:** Read `references/phase-0-context-loading.md` for operational protocol.

---

## Phase 1: Discovery

Understand the request and decide the workflow path. Small changes (single file, no schema, no new endpoints) take the **fast path**: load defensive skill, make change, run tests, commit. If an existing plan or PRP file is present, take the **plan path**: read it and skip to Phase 5. Everything else continues the full workflow.

> **Detail:** Read `references/phase-1-discovery.md` for decision tree and fast-path criteria.

---

## Phase 2: Exploration (Parallel Subagents)

Launch 2–3 code-explorer subagents in parallel to map the codebase — one traces similar feature patterns, one maps architecture and dependencies, one analyzes test and UI patterns (if relevant). After all agents return, the main session must perform **context hydration**: deduplicate file lists, rank by mention frequency, and read the top 5–10 files firsthand using the Read tool before proceeding to Phase 3.

**Subagents:** `feature-dev:code-explorer` × 2–3, model: **opus**

> **Detail:** Read `references/phase-2-exploration.md` for dispatch prompts and hydration protocol.

---

## Phase 3: Clarification

<HARD-GATE>
All ambiguities must be resolved before architecture work begins. Do not proceed to Phase 4 until the user has answered every open question.
</HARD-GATE>

Review exploration findings against the original request. Surface every underspecified aspect: edge cases, error handling, integration points, scope boundaries, performance, and backward compatibility. Present questions in organized groups and wait for answers. After clarification, optionally export a PRP context packet if the feature spans multiple sessions or has 3+ integration points.

> **Detail:** Read `references/phase-3-clarification.md` for question checklist and PRP export format.

---

## Phase 4: Architecture (Parallel Design)

Launch 2 code-architect subagents in parallel with competing optimization targets — one optimizing for **simplicity** (reuse existing patterns, minimal new files), one for **clean separation** (extensibility, testability, clear boundaries). Present both architectures to the user with trade-off analysis. After the user chooses, write a structured implementation plan using the `writing-plans` skill.

<HARD-GATE>
User must approve the final plan before implementation begins.
</HARD-GATE>

**Subagents:** `feature-dev:code-architect` × 2, model: **opus**
**Skills:** writing-plans

> **Detail:** Read `references/phase-4-architecture.md` for architect prompts and plan format.

---

## Phase 5: Implementation (TDD + Defensive Patterns)

<HARD-GATE>
User must have approved the plan before any implementation begins.
</HARD-GATE>

Execute the plan step-by-step using TDD: write the test first, implement to pass it, run the test, run static analysis on changed files, mark the TodoWrite item complete. Apply defensive patterns throughout (guard clauses, error handling, UI state management). When 3+ plan steps are independent, dispatch parallel implementation subagents via `subagent-driven-development`. When a step produces migration, async, or external-API code, dispatch the matching specialist reviewer immediately (in background) before the next step.

**Subagents (conditional):** `async-reviewer` (async I/O), project-specific agents from `.claude/agents/`, model: **sonnet**
**Skills:** executing-plans, test-driven-development, subagent-driven-development

> **Detail:** Read `references/phase-5-implementation.md` for TDD loop, specialist trigger table, and static analysis gates.

---

## Phase 6: Quality + Finish

Dispatch all applicable reviewers in a single parallel batch (model: **sonnet**), then verify, then finish.

**Tier 1 — Core (always run):**
- `feature-dev:code-reviewer` × 2 (bugs/logic; conventions/plan adherence)
- `pr-review-toolkit:silent-failure-hunter` (swallowed errors, empty catches)
- `security-reviewer` (auth, data exposure, injection, OWASP)
- `pr-review-toolkit:pr-test-analyzer` (coverage gaps, missing edge cases)

**Tier 2 — Conditional (skip if specialist already ran in Phase 5):**
- `async-reviewer` — async code paths
- Project-specific agents from `.claude/agents/` (domain invariants, patterns)
- `defensive-pattern-verifier` — guard clauses, error handling, UI state

**Tier 3 — Design (UI files modified only):**
- General-purpose design reviewer via live rendered UI (Claude Preview / Playwright)

After fixes: run `verification-before-completion`, then `finishing-a-development-branch` (full test suite, conventional commit, present merge/PR options). Close with `session-learnings` to capture discovered patterns.

**Skills:** verification-before-completion, finishing-a-development-branch, session-learnings

> **Detail:** Read `references/phase-6-quality.md` for tier dispatch table, design review checklist, and finish sequence.

---

## Quick Reference

| Phase | Name | Model | Gate |
|-------|------|-------|------|
| 0 | Context Loading | (main) | None |
| 1 | Discovery | (main) | Auto |
| 2 | Exploration | opus | Context hydration |
| 3 | Clarification | (main) | **User answers all questions** |
| 4 | Architecture | opus | **User approves plan** |
| 5 | Implementation | sonnet | Tests pass |
| 6 | Quality + Finish | sonnet | Verification |

---

## Extension Points

Projects extend this workflow without modifying it:

**Project skill** — Create `.claude/skills/<project-name>/SKILL.md` with project identity, terminology, boundaries, and a custom trigger matrix. Phase 0 will load it automatically if referenced in `CLAUDE.md`. See `examples/project-skill-template/`.

**Project agents** — Place domain-specific reviewer agents in `.claude/agents/`. Phase 5 and Phase 6 Tier 2 will dispatch them based on trigger conditions defined in their frontmatter. See `examples/project-agent-template.md`.

**Memory injection** — Add a `references/memory-injection.md` in your project skill with domain-to-gotcha mappings. Phase 0 loads it alongside the core skill. See `examples/memory-injection-template.md`.

**Hook bootstrap** — To generate project-specific hooks (linters, pre-commit checks, session nudges), run the bootstrap template. See `examples/hook-bootstrap-template.md`.

---

## Error Recovery

> Read `references/error-recovery.md` for the full recovery table covering: poor explorer results, rejected architectures, failing tests, critical review findings, mid-workflow stops, and wrong architecture choices.
