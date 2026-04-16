# Model Strategy Reference

## Core Principle

Use **Opus** for thinking-heavy phases (exploration, architecture, planning) and **Sonnet** for
execution-heavy phases (implementation, review). This optimizes for deep reasoning where it matters
and fast throughput where speed wins.

## Phase Assignment Table

| Phase | Model | Rationale |
|-------|-------|-----------|
| 0 Context | (main session) | Lightweight file loading — no deep reasoning required |
| 1 Discovery | (main session) | Quick triage decision — fast pattern match, not deep analysis |
| 2 Exploration | **opus** | Deep codebase analysis requires extended reasoning across many files |
| 3 Clarification | (main session) | Interactive with user — conversational, not compute-bound |
| 4 Architecture | **opus** | Architectural decisions require the deepest reasoning in the workflow |
| 5 Implementation | **sonnet** | Execution speed — patterns and constraints are fully defined by now |
| 6 Review | **sonnet** | Pattern-matching against known conventions — speed wins over depth |

## How to Apply

When dispatching subagents via the Agent tool, pass `model: "opus"` or `model: "sonnet"` explicitly
on every call. Do not rely on defaults.

```
Agent tool call for explorers:   model: "opus"
Agent tool call for architects:  model: "opus"
Agent tool call for implementers: model: "sonnet"
Agent tool call for reviewers:   model: "sonnet"
```

## Exception: Code Simplifier

The `code-simplifier` plugin inherits **opus** per its own plugin spec. Do not override this.
