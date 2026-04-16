# Phase 4: Architecture Reference

## Purpose

Produce two competing architectural proposals for the user to choose from. Competing designs
surface trade-offs explicitly and prevent the session from anchoring prematurely on one approach.

---

## Architect Subagent Dispatch

Launch 2 **code-architect** subagents in parallel, each with a different optimization target:

```
┌──────────────────────────────────────────────────┐
│ Architect A: "Design optimizing for SIMPLICITY — │
│  reuse existing patterns, minimal new files,     │
│  least moving parts"                             │
│                                                   │
│ Architect B: "Design optimizing for CLEAN        │
│  SEPARATION — extensibility, testability,        │
│  clear boundaries between concerns"              │
└──────────────────────────────────────────────────┘
```

**Agent tool dispatch:**
- `subagent_type: "feature-dev:code-architect"`
- `model: "opus"` — required, architectural decisions need deep reasoning

Each agent receives:
- Exploration findings from Phase 2 (specific file paths + patterns observed, not just summaries)
- Clarification answers from Phase 3
- A clear optimization directive (simplicity vs. separation)

---

## Presenting Architectures to the User

Present BOTH proposals side by side:

- Files to create/modify (with estimated line counts)
- Component designs and their responsibilities
- Data flow (how data moves through the system)
- Trade-off analysis (what each approach gains and sacrifices)

Then ask the user to choose: **A, B, or a hybrid approach**.

---

## Write the Implementation Plan

After the user chooses, write a structured plan using the `writing-plans` skill:

- Numbered steps with specific files and changes
- Test requirements per step
- Dependencies between steps marked clearly

---

## Optional: PlanCraft AI Review

**Triggered when:**
- User says "review the plan" or "validate this"
- Task is high-complexity (3+ layers, schema changes, external API integration)

**If triggered:**
1. Run `plancraft_review.py` (DeepSeek + Codex validation)
2. Present critique and suggestions
3. Revise plan if needed
4. Get user re-approval

**If not triggered:** Skip. The parallel architect approach already provides design validation
through competing proposals.

---

## User Approval Gate

```
◆ USER APPROVES final plan before implementation begins ◆
```

Do not proceed to Phase 5 until the user explicitly approves the plan.
