# Phase 6: Quality + Finish Reference

## Overview

Four-tier parallel review system, followed by a simplification pass, static analysis gate,
verification gate, and branch completion.

---

## 4-Tier Parallel Review

Dispatch all applicable agents in a single parallel batch with **`model: "sonnet"`**. Each agent
receives: the diff, the plan, and project conventions.

### Tier 1 — Core (always run)

| Agent | `subagent_type` | Focus |
|-------|-----------------|-------|
| Reviewer A | `feature-dev:code-reviewer` | Bugs, logic errors, race conditions |
| Reviewer B | `feature-dev:code-reviewer` | Conventions, patterns, plan adherence |
| Silent Failure Hunter | `pr-review-toolkit:silent-failure-hunter` | Swallowed errors, empty catches, hidden failures |
| Security Reviewer | `security-reviewer` | Auth, data exposure, injection, OWASP top 10 |
| QA Edge-Case Reviewer | `pr-review-toolkit:pr-test-analyzer` | Test coverage gaps, missing edge cases, untested error paths |

### Tier 2 — Conditional (skip if the agent already ran in Phase 5)

| Condition | Agent | `subagent_type` |
|-----------|-------|-----------------|
| New/modified database migrations | Migration Reviewer | `migration-reviewer` |
| External API integration code | API Integration Reviewer | `google-api-reviewer` (or equivalent) |
| Async code paths | Async Reviewer | `async-reviewer` |
| New types/models/schemas | Type Design Analyzer | `pr-review-toolkit:type-design-analyzer` |
| New/modified API routes | API Doc Auditor | `api-doc-auditor` |

### Tier 3 — Domain (project-specific agents)

Run project-specific agents when configured for the project. Examples:

| Agent | `subagent_type` | Focus |
|-------|-----------------|-------|
| Defensive Verifier | `defensive-pattern-verifier` | Guard clauses, error handling, UI state management |
| Project invariant checker | *(project-specific agent)* | Project-specific business rule enforcement |

Replace the project-specific agent entry with the actual `subagent_type` configured for the
project. If none is configured, run only the Defensive Verifier.

### Tier 4 — Design Review (when UI was modified)

**Skip condition:** Skip if no templates, CSS, HTML, or JS files were modified.

Dispatch a design-review agent that tests the **live rendered UI**, not just the code. Uses
Claude Preview or Playwright MCP to interact with the running application.

| Agent | `subagent_type` | Focus |
|-------|-----------------|-------|
| Design Reviewer | `general-purpose` | Visual consistency, responsiveness, accessibility, interaction quality |

**Design Reviewer prompt must include these 5 checks:**

1. **Interaction & User Flow** — Execute the primary user flow. Test hover/active/disabled states.
   Verify destructive action confirmations. Assess perceived performance.
2. **Responsiveness** — Test at desktop (1440px), tablet (768px), and mobile (375px) viewports.
   Verify no overflow, no horizontal scroll, touch targets adequate.
3. **Visual Polish** — Layout alignment, spacing consistency, typography hierarchy, color palette
   adherence, visual hierarchy guides attention correctly.
4. **Accessibility (WCAG 2.1 AA)** — Keyboard navigation (Tab order), visible focus states,
   Enter/Space activation, semantic HTML, form labels, alt text, color contrast (4.5:1 minimum).
5. **Robustness** — Form validation with invalid inputs, content overflow, loading/empty/error
   states rendered correctly.

**Design Review triage levels:**
- **[Blocker]** — Critical failures (broken flow, inaccessible, overflow at standard viewport)
- **[High-Priority]** — Fix before merge (contrast failure, missing focus state, broken responsive layout)
- **[Medium-Priority]** — Follow-up task (minor spacing inconsistency, polish items)
- **[Nitpick]** — Aesthetic preference (prefix with "Nit:")

**Prerequisites:** The dev server must be running. If using Claude Preview, ensure `preview_start`
is configured in `.claude/launch.json`. If the server cannot be started, fall back to code-only
review and note that visual testing was skipped.

---

## Merge & Fix

Collect all findings across all tiers, deduplicate, and fix HIGH+ issues (including Design Review
Blockers and High-Priority). Post a summary of findings to the user.

---

## Post-Review Simplifier

After fixing review issues, run a single simplification pass before the verification gate:

- Dispatch `code-simplifier:code-simplifier` (inherits **opus** per plugin spec)
- Scope: only files modified during this feature
- Accept changes only if tests still pass afterward
- Skip for trivial changes (single-file edits, config tweaks)

---

## Static Analysis Gate

Before verification, run comprehensive static analysis on all changed files:

```bash
# Type checking (fast, catches type errors)
pyright

# Semantic analysis (catches security + logic issues)
semgrep --config=.semgrep.yml --error app/

# Structural analysis (catches anti-patterns)
ast-grep scan app/
```

Fix any ERROR-level issues. Warnings and hints can be addressed in follow-up tasks.

---

## Verification Gate

Invoke `verification-before-completion` skill. Verify all of the following:

- All tests pass?
- No unintended file changes?
- Implementation matches the original request?
- No regressions in existing functionality?
- Static analysis passes (no ERROR-level issues)?

**Optional: Headless CI validation** — If the project has a CI pipeline (GitHub Actions, etc.),
run `claude -p "Review the diff on this branch for issues"` as a headless smoke check before
creating the PR. This catches issues that local tests miss (linting configs, CI-specific checks).
Skip if no CI is configured.

---

## Finish Branch

Invoke `finishing-a-development-branch` skill:

1. Run full test suite (`pytest tests/ -v` or project equivalent)
2. Run the project CI command (as defined in project CLAUDE.md or core skill)
3. Commit with a conventional commit message
4. Present options to user: merge, create PR, keep branch, or discard
5. Execute the user's choice

---

## Capture Learnings

Invoke `session-learnings` skill:

- What patterns were discovered during this feature?
- What defensive rules were applied or should be added to the project skill?
- Any Serena memories worth persisting for future sessions?
