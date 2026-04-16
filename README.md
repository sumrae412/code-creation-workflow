# code-creation-workflow

Agentic multi-phase workflow for building features. Uses parallel subagents for exploration and architecture, TDD for implementation, and parallel reviewers for quality.

**7 phases:** Context Loading → Discovery → Exploration → Clarification → Architecture → Implementation → Quality + Finish

---

## Prerequisites

Requires these Claude Code plugins:

| Plugin | Used for |
|--------|----------|
| **superpowers** | writing-plans, executing-plans, test-driven-development, verification-before-completion, finishing-a-development-branch, subagent-driven-development |
| **feature-dev** | code-explorer, code-architect, code-reviewer subagents |
| **pr-review-toolkit** _(optional)_ | silent-failure-hunter, pr-test-analyzer |

---

## Installation

Add to your Claude Code `settings.json`:

```json
"extraKnownMarketplaces": {
  "code-creation-workflow": {
    "source": "github",
    "repo": "summerrae/code-creation-workflow"
  }
}
```

Then enable the plugin:

```json
"enabledPlugins": {
  "code-creation-workflow@code-creation-workflow": true
}
```

---

## Usage

Invoke explicitly: `/code-creation-workflow`

Or let Claude auto-detect feature work — the bundled `prompt-workflow-nudge` hook will suggest the workflow when it detects implementation requests.

---

## Bundled Skills

| Skill | Description |
|-------|-------------|
| `code-creation-workflow` | The 7-phase orchestrator — the main entry point for this plugin |
| `coding-best-practices` | Comprehensive coding standards for Python, JavaScript, APIs, testing, and performance |
| `defensive-ui-flows` | Defensive patterns for UI flows — guard clauses, state flags, inline feedback, multi-step reset |
| `defensive-backend-flows` | Defensive patterns for Python backend code — error handling, migrations, service-layer functions |
| `shipping-workflow` | End-to-end shipping pipeline — commit, push, PR, review, CI, merge |
| `session-learnings` | Captures session lessons after significant work; proposes skill and CLAUDE.md updates |

---

## Bundled Agents

| Agent | Model | Description |
|-------|-------|-------------|
| `security-reviewer` | sonnet | Reviews auth, data exposure, injection, OWASP top issues, and secret leakage |
| `async-reviewer` | sonnet | Detects blocking calls and async anti-patterns in async Python/FastAPI code |
| `defensive-pattern-verifier` | sonnet | Verifies guard clauses, error handling, state management, and no silent swallows |

---

## Bundled Hooks

| Event | Script | Behavior |
|-------|--------|----------|
| `PreToolUse` (Write/Edit) | `pretooluse-tdd-guard.py` | Advisory — reminds Claude to write tests before implementation |
| `PreToolUse` (Write/Edit) | `pretooluse-plan-gate.py` | Advisory — warns when code is written without an approved plan |
| `PreToolUse` (Bash) | `pretooluse-safe-git.py` | Blocking — denies destructive git commands (force-push, hard reset, branch -D) |
| `UserPromptSubmit` | `prompt-workflow-nudge.py` | Advisory — suggests `/code-creation-workflow` when feature work is detected |
| `Stop` | `stop-verification-reminder.py` | Advisory — reminds Claude to run verification before finishing |

---

## Extension Points

Projects extend this workflow without modifying plugin files. See the `examples/` directory:

- **Project skills** — `examples/project-skill-template/` — add `.claude/skills/<project>/SKILL.md` with project identity, terminology, and a custom trigger matrix. Phase 0 loads it automatically.
- **Project agents** — `examples/project-agent-template.md` — place domain-specific reviewer agents in `.claude/agents/`. Phases 5 and 6 dispatch them based on frontmatter trigger conditions.
- **Memory injection** — `examples/memory-injection-template.md` — add `references/memory-injection.md` to your project skill with domain-to-gotcha mappings loaded in Phase 0.
- **Hook bootstrap** — `examples/hook-bootstrap-template.md` — generate project-specific hooks (linters, pre-commit checks, session nudges).

---

## Architecture

The `code-creation-workflow` skill is a slim orchestrator (~170 lines). Each phase references a dedicated file in `skills/code-creation-workflow/references/` that is loaded on demand:

```
references/
  phase-0-context-loading.md    phase-4-architecture.md
  phase-1-discovery.md          phase-5-implementation.md
  phase-2-exploration.md        phase-6-quality.md
  phase-3-clarification.md      model-strategy.md
  skill-triggers.md             error-recovery.md
  user-signals.md               red-flags.md
  common-mistakes.md
```

This sharding reduces context usage — most sessions only load 2–3 reference files rather than the full workflow spec.

---

## Peer Dependencies

| Plugin | Skill / Agent | Used in phase |
|--------|---------------|---------------|
| superpowers | `writing-plans` | Phase 4 — plan authoring |
| superpowers | `executing-plans` | Phase 5 — step execution |
| superpowers | `test-driven-development` | Phase 5 — TDD loop |
| superpowers | `subagent-driven-development` | Phase 5 — parallel implementation |
| superpowers | `verification-before-completion` | Phase 6 — pre-finish verification |
| superpowers | `finishing-a-development-branch` | Phase 6 — commit, PR, merge |
| feature-dev | `code-explorer` | Phase 2 — codebase exploration (×2–3) |
| feature-dev | `code-architect` | Phase 4 — competing architecture designs (×2) |
| feature-dev | `code-reviewer` | Phase 6 Tier 1 — bugs/logic and conventions review (×2) |
| pr-review-toolkit | `silent-failure-hunter` | Phase 6 Tier 1 — swallowed errors and empty catches |
| pr-review-toolkit | `pr-test-analyzer` | Phase 6 Tier 1 — coverage gaps and missing edge cases |
