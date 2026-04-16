# Phase 2: Exploration Reference

## Purpose

Understand the codebase deeply enough to ask good clarification questions (Phase 3) and evaluate
architecture proposals (Phase 4). Uses parallel subagents to explore different dimensions
simultaneously.

---

## Pre-Exploration: Generate Repo Outline (Token Saver)

Before launching explorer subagents, generate a token-efficient codebase map:

```bash
python scripts/generate_repo_outline.py app/services/ --max-depth 2
```

This extracts function/class signatures WITHOUT implementation bodies — dramatically reduces tokens
while preserving structural awareness. Share this outline with all explorer agents as their
starting context.

---

## Explorer Subagent Dispatch

Launch 2-3 **code-explorer** subagents in parallel. Each gets a focused prompt and the repo
outline.

```
┌─────────────────────────────────────────────────────┐
│ Explorer A: "Trace how similar features are         │
│              implemented — find patterns, data flow" │
│                                                      │
│ Explorer B: "Map architecture for [feature area] —  │
│              key files, layers, dependencies"        │
│                                                      │
│ Explorer C: "Analyze test patterns and UI patterns   │
│              used in this area" (if relevant)        │
└─────────────────────────────────────────────────────┘
```

**Agent tool dispatch:**
- `subagent_type: "feature-dev:code-explorer"` (or `"Explore"`)
- `model: "opus"` — required, deep analysis needs extended reasoning

**Minimum output per explorer:**
- 5-10 key files (with their roles)
- The patterns those files follow
- Any concerns, constraints, or surprises discovered

**Serena integration:** When agents identify symbols to trace, use `find_symbol` and
`find_referencing_symbols` rather than grep chains. Use `write_memory` to persist discoveries
for cross-session continuity.

---

## Post-Exploration: Context Hydration

### Hard Gate

The main session must read key files firsthand before Phases 3-4. Explorer summaries alone are
not sufficient — the orchestrator needs actual code in context to ask good clarification questions
and evaluate architecture proposals.

### Steps

1. **Deduplicate** — Merge file lists from all explorers, remove duplicates
2. **Prioritize** — Rank by mention frequency (files flagged by 2+ explorers = highest priority)
3. **Read top 5-10 files** directly using the Read tool — these anchor Phases 3, 4, and 5
4. **Skim the next 5-10** — Read just the first 50-100 lines (signatures, imports, class structure)

### Why This Matters

Subagent findings compress away details the orchestrator needs: naming conventions, error patterns,
data shapes, integration seams. Reading the actual files gives the main session firsthand knowledge
that summaries miss.

### Token Budget

Aim for 5,000-10,000 lines of firsthand file context. If the feature area is large, prefer reading
complete files for the top 5 over skimming 20 files superficially.

### What to Pass Forward

Hydrated file contents stay in the main session's context and naturally inform Phases 3 and 4.
When dispatching architect subagents in Phase 4, reference specific file paths and patterns you
observed — do not just forward explorer summaries.
