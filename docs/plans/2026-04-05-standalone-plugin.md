# Code Creation Workflow — Standalone Plugin Plan (Architecture B: Clean Separation)

> **For Claude:** REQUIRED SUB-SKILL: Use superpowers:executing-plans to implement this plan task-by-task.

**Goal:** Package the code-creation-workflow skill and its supporting skills, agents, and hooks into a standalone Claude Code plugin that any project can install.

**Architecture:** Slim orchestrator SKILL.md (~150-200 lines) delegates to 13 phase-specific reference files loaded on demand. 6 bundled skills, 3 bundled agents, 5 single-responsibility Python hook scripts. Extension points via 4 example templates. Peer-depends on superpowers + feature-dev plugins.

**Tech Stack:** Claude Code plugin system, Python 3 (hook scripts), Markdown + YAML frontmatter (skills/agents)

---

## Target Structure

```
code-creation-workflow/
├── .claude-plugin/
│   ├── plugin.json
│   └── marketplace.json
├── skills/
│   ├── code-creation-workflow/
│   │   ├── SKILL.md                         # Slim orchestrator (~150-200 lines)
│   │   └── references/
│   │       ├── phase-0-context-loading.md
│   │       ├── phase-1-discovery.md
│   │       ├── phase-2-exploration.md
│   │       ├── phase-3-clarification.md
│   │       ├── phase-4-architecture.md
│   │       ├── phase-5-implementation.md
│   │       ├── phase-6-quality.md
│   │       ├── skill-triggers.md            # Generic trigger matrix
│   │       ├── model-strategy.md            # Opus vs Sonnet routing
│   │       ├── error-recovery.md
│   │       ├── common-mistakes.md
│   │       ├── red-flags.md
│   │       └── user-signals.md
│   ├── coding-best-practices/
│   │   └── SKILL.md
│   ├── defensive-ui-flows/
│   │   └── SKILL.md
│   ├── defensive-backend-flows/
│   │   └── SKILL.md
│   ├── shipping-workflow/
│   │   └── SKILL.md
│   └── session-learnings/
│       └── SKILL.md
├── agents/
│   ├── security-reviewer.md
│   ├── async-reviewer.md
│   └── defensive-pattern-verifier.md
├── hooks/
│   ├── hooks.json
│   └── scripts/
│       ├── pretooluse-tdd-guard.py
│       ├── pretooluse-plan-gate.py
│       ├── pretooluse-safe-git.py
│       ├── prompt-workflow-nudge.py
│       └── stop-verification-reminder.py
├── examples/
│   ├── README.md
│   ├── project-skill-template/
│   │   └── SKILL.md
│   ├── project-agent-template.md
│   ├── memory-injection-template.md
│   └── hook-bootstrap-template.md
├── README.md
├── CHANGELOG.md
├── LICENSE
└── .gitignore
```

---

## Task 1: Scaffold and Metadata

**Files:**
- Update: `.claude-plugin/plugin.json` (add version, keywords, peer dep notes)
- Exists: `.claude-plugin/marketplace.json`
- Exists: `.gitignore`

**Step 1:** Update plugin.json with version `1.0.0` and peer dependency documentation in description.

**Step 2:** Create full directory structure (all dirs including `hooks/scripts/`, `examples/project-skill-template/`, `skills/code-creation-workflow/references/`).

**Step 3: Commit**
```bash
git add -A && git commit -m "chore: scaffold plugin directory structure"
```

---

## Task 2: Slim Orchestrator SKILL.md

**Files:**
- Create: `skills/code-creation-workflow/SKILL.md`

The orchestrator is ~150-200 lines containing:
- Phase graph (which phases exist, what order, what gates)
- Dispatch table (which subagents/skills to invoke per phase)
- Hard gate markers (Phase 3 clarification, Phase 5 plan approval)
- `Read references/<phase>.md` directives for operational detail
- Prerequisites section (superpowers, feature-dev plugins)
- Extension points section (project skills, project agents, memory injection)

**What to extract from current SKILL.md into references:**
- Lines covering model strategy → `references/model-strategy.md`
- Phase 0 operational detail → `references/phase-0-context-loading.md`
- Phase 1 decision tree → `references/phase-1-discovery.md`
- Phase 2 explorer dispatch → `references/phase-2-exploration.md`
- Phase 3 clarification protocol + PRP → `references/phase-3-clarification.md`
- Phase 4 architect dispatch + plan writing → `references/phase-4-architecture.md`
- Phase 5 TDD loop + specialist reviews → `references/phase-5-implementation.md`
- Phase 6 4-tier review + verification + finish → `references/phase-6-quality.md`

**What to generalize:**
- Remove all CourierFlow references (courierflow-core, courierflow-*, quick_ci.sh, just ci)
- Remove Phase 0.5 (hook bootstrap) — moved to `examples/hook-bootstrap-template.md`
- Remove PlanCraft AI review — competing architects already provide validation
- Replace project-specific agent refs with "project-specific agents from `.claude/agents/`"
- Replace project-specific CI with "project CI command from CLAUDE.md"

**Source:** `/Users/summerrae/claude_code/claude-skills/code-creation-workflow/SKILL.md`

**Step 1:** Write slim orchestrator SKILL.md
**Step 2:** Verify frontmatter: `name: code-creation-workflow`, `user-invocable: true`
**Step 3: Commit**
```bash
git add skills/code-creation-workflow/SKILL.md && git commit -m "feat: add slim orchestrator skill"
```

---

## Task 3: Phase Reference Files

**Files:**
- Create: `skills/code-creation-workflow/references/model-strategy.md`
- Create: `skills/code-creation-workflow/references/phase-0-context-loading.md`
- Create: `skills/code-creation-workflow/references/phase-1-discovery.md`
- Create: `skills/code-creation-workflow/references/phase-2-exploration.md`
- Create: `skills/code-creation-workflow/references/phase-3-clarification.md`
- Create: `skills/code-creation-workflow/references/phase-4-architecture.md`
- Create: `skills/code-creation-workflow/references/phase-5-implementation.md`
- Create: `skills/code-creation-workflow/references/phase-6-quality.md`
- Create: `skills/code-creation-workflow/references/skill-triggers.md`

Each file is ~50-80 lines extracted from the current monolithic SKILL.md, generalized to remove project-specific content.

**Key generalizations:**
- `skill-triggers.md`: File-pattern-based trigger matrix, no skill names hardcoded
- `phase-0-context-loading.md`: "If workspace has a core project skill" (not `/courierflow-core`)
- `phase-5-implementation.md`: "Run project CI" (not `quick_ci.sh`)
- `phase-6-quality.md`: Tier 3 = "project-specific agents" (not courierflow-invariant-checker)

**Step 1:** Write all 9 reference files
**Step 2: Commit**
```bash
git add skills/code-creation-workflow/references/ && git commit -m "feat: add phase reference files"
```

---

## Task 4: Operational Reference Files

**Files:**
- Create: `skills/code-creation-workflow/references/error-recovery.md`
- Create: `skills/code-creation-workflow/references/common-mistakes.md`
- Create: `skills/code-creation-workflow/references/red-flags.md`
- Create: `skills/code-creation-workflow/references/user-signals.md`

**Source:** Copy from `/Users/summerrae/claude_code/claude-skills/code-creation-workflow/references/`. These are already generic except `error-recovery.md` which has a "debate-team API" row to remove.

**Step 1:** Copy 4 reference files, remove project-specific rows
**Step 2: Commit**
```bash
git add skills/code-creation-workflow/references/ && git commit -m "feat: add operational reference files"
```

---

## Task 5: Bundle coding-best-practices

**Files:**
- Create: `skills/coding-best-practices/SKILL.md`

**Source:** `/Users/summerrae/.claude/skills/coding-best-practices/SKILL.md`

**Changes:** Replace `chub get <api-id>` reference with generic "fetch docs via project's API doc tool". Already generic otherwise.

**Step 1:** Copy and edit
**Step 2: Commit**
```bash
git add skills/coding-best-practices/ && git commit -m "feat: add coding-best-practices skill"
```

---

## Task 6: Bundle defensive-ui-flows

**Files:**
- Create: `skills/defensive-ui-flows/SKILL.md`

**Source:** `/Users/summerrae/.claude/skills/defensive-ui-flows/SKILL.md`

**Changes:** None — already fully generic.

**Step 1:** Copy verbatim
**Step 2: Commit**
```bash
git add skills/defensive-ui-flows/ && git commit -m "feat: add defensive-ui-flows skill"
```

---

## Task 7: Bundle defensive-backend-flows

**Files:**
- Create: `skills/defensive-backend-flows/SKILL.md`

**Source:** `/Users/summerrae/.claude/skills/defensive-backend-flows/SKILL.md`

**Changes:** None — already fully generic.

**Step 1:** Copy verbatim
**Step 2: Commit**
```bash
git add skills/defensive-backend-flows/ && git commit -m "feat: add defensive-backend-flows skill"
```

---

## Task 8: Bundle shipping-workflow

**Files:**
- Create: `skills/shipping-workflow/SKILL.md`

**Source:** `/Users/summerrae/.claude/skills/shipping-workflow/SKILL.md`

**Changes:**
- Remove `./scripts/quick_ci.sh` and `just ci` references
- Replace with "Run project CI command (defined in project CLAUDE.md or core skill)"
- Keep all other content (conventional commits, PR creation, review, session learnings dispatch)

**Step 1:** Copy and generalize
**Step 2: Commit**
```bash
git add skills/shipping-workflow/ && git commit -m "feat: add shipping-workflow skill"
```

---

## Task 9: Bundle session-learnings

**Files:**
- Create: `skills/session-learnings/SKILL.md`

**Source:** `/Users/summerrae/.claude/skills/session-learnings/SKILL.md`

**Changes:**
- Generalize domain mapping section (use file-pattern matching, not hardcoded skill names)
- Keep example but mark it as illustrative ("Example from a property management app:")
- Keep all process steps, background agent dispatch, approval flow

**Step 1:** Copy and generalize
**Step 2: Commit**
```bash
git add skills/session-learnings/ && git commit -m "feat: add session-learnings skill"
```

---

## Task 10: Bundle Agents

**Files:**
- Create: `agents/security-reviewer.md`
- Create: `agents/async-reviewer.md`
- Create: `agents/defensive-pattern-verifier.md`

**Source:** `/Users/summerrae/.claude/agents/`

**Changes:** None — all three are already generic. Verify each has frontmatter with `name`, `description`, `model: sonnet`.

**Step 1:** Copy all 3 verbatim
**Step 2: Commit**
```bash
git add agents/ && git commit -m "feat: add reviewer agents"
```

---

## Task 11: Hook Scripts

**Files:**
- Create: `hooks/hooks.json`
- Create: `hooks/scripts/pretooluse-tdd-guard.py`
- Create: `hooks/scripts/pretooluse-plan-gate.py`
- Create: `hooks/scripts/pretooluse-safe-git.py`
- Create: `hooks/scripts/prompt-workflow-nudge.py`
- Create: `hooks/scripts/stop-verification-reminder.py`

### hooks.json

```json
{
  "hooks": {
    "PreToolUse": [
      {
        "matcher": "Write|Edit",
        "hooks": [
          {
            "type": "command",
            "command": "python3 ${CLAUDE_PLUGIN_ROOT}/hooks/scripts/pretooluse-tdd-guard.py"
          },
          {
            "type": "command",
            "command": "python3 ${CLAUDE_PLUGIN_ROOT}/hooks/scripts/pretooluse-plan-gate.py"
          }
        ]
      },
      {
        "matcher": "Bash",
        "hooks": [
          {
            "type": "command",
            "command": "python3 ${CLAUDE_PLUGIN_ROOT}/hooks/scripts/pretooluse-safe-git.py"
          }
        ]
      }
    ],
    "UserPromptSubmit": [
      {
        "hooks": [
          {
            "type": "command",
            "command": "python3 ${CLAUDE_PLUGIN_ROOT}/hooks/scripts/prompt-workflow-nudge.py"
          }
        ]
      }
    ],
    "Stop": [
      {
        "hooks": [
          {
            "type": "command",
            "command": "python3 ${CLAUDE_PLUGIN_ROOT}/hooks/scripts/stop-verification-reminder.py"
          }
        ]
      }
    ]
  }
}
```

### Script responsibilities

| Script | Event | Reads | Decision | State |
|--------|-------|-------|----------|-------|
| `pretooluse-tdd-guard.py` | PreToolUse (Write/Edit) | file_path | Advisory: warn if non-test source file written before test | None |
| `pretooluse-plan-gate.py` | PreToolUse (Write/Edit) | file_path | Advisory: warn if source edited before plan approval | Checks `${CLAUDE_PLUGIN_DATA}/plan-approved` marker |
| `pretooluse-safe-git.py` | PreToolUse (Bash) | command | **Blocking**: deny `git push --force`, `git reset --hard`, `git checkout .` | None |
| `prompt-workflow-nudge.py` | UserPromptSubmit | user_prompt | Advisory: suggest `/code-creation-workflow` for feature work | None |
| `stop-verification-reminder.py` | Stop | — | Advisory: remind to run verification-before-completion | None |

### Error handling pattern for all scripts

```python
import sys, json
try:
    event = json.load(sys.stdin)
except (json.JSONDecodeError, KeyboardInterrupt):
    sys.exit(0)  # Silent exit on malformed input — never block
```

**Step 1:** Write hooks.json
**Step 2:** Write all 5 Python scripts
**Step 3:** Make scripts executable: `chmod +x hooks/scripts/*.py`
**Step 4:** Pipe-test each script:
```bash
echo '{"tool_name":"Write","tool_input":{"file_path":"src/app.py"}}' | python3 hooks/scripts/pretooluse-tdd-guard.py
echo '{"tool_name":"Bash","tool_input":{"command":"git push --force"}}' | python3 hooks/scripts/pretooluse-safe-git.py
echo '{"user_prompt":"implement a new auth system with JWT"}' | python3 hooks/scripts/prompt-workflow-nudge.py
echo '{}' | python3 hooks/scripts/stop-verification-reminder.py
```
**Step 5:** Validate hooks.json: `python3 -c "import json; json.load(open('hooks/hooks.json'))"`
**Step 6: Commit**
```bash
git add hooks/ && git commit -m "feat: add native hook scripts"
```

---

## Task 12: Extension Examples

**Files:**
- Create: `examples/README.md`
- Create: `examples/project-skill-template/SKILL.md`
- Create: `examples/project-agent-template.md`
- Create: `examples/memory-injection-template.md`
- Create: `examples/hook-bootstrap-template.md`

**Content:**

- `README.md` — Overview of all 4 extension surfaces (project skills, project agents, memory injection, hook bootstrap)
- `project-skill-template/SKILL.md` — Template based on courierflow-core, genericized: project identity, terminology, boundaries, custom trigger matrix
- `project-agent-template.md` — Template based on courierflow-invariant-checker, genericized: domain-specific reviewer with checklist format
- `memory-injection-template.md` — Template showing domain-to-gotcha mapping format (extracted from current `references/memory-injection.md`, genericized)
- `hook-bootstrap-template.md` — Template for Phase 0.5 stack detection and hook generation (extracted from current SKILL.md Phase 0.5)

**Step 1:** Write all 5 files
**Step 2: Commit**
```bash
git add examples/ && git commit -m "docs: add extension point examples and templates"
```

---

## Task 13: Documentation

**Files:**
- Create: `README.md`
- Create: `CHANGELOG.md`
- Create: `LICENSE`

**README sections:**
1. What This Is (6-phase workflow overview)
2. Prerequisites (superpowers + feature-dev plugins, with install instructions)
3. Installation (via `extraKnownMarketplaces` GitHub source or local directory)
4. Usage (`/code-creation-workflow`, fast-path vs full workflow)
5. Bundled Skills (table of 6 with descriptions)
6. Bundled Agents (table of 3)
7. Bundled Hooks (table of 5 scripts and what they enforce)
8. Extension Points (project skills, project agents, memory injection, hook bootstrap)
9. Architecture (slim orchestrator + reference sharding explanation)
10. Peer Dependencies (full table of what's used from superpowers, feature-dev, pr-review-toolkit)

**Step 1:** Write README.md, CHANGELOG.md, LICENSE (MIT)
**Step 2: Commit**
```bash
git add README.md CHANGELOG.md LICENSE && git commit -m "docs: add README, CHANGELOG, and LICENSE"
```

---

## Task 14: Verify and Ship

**Step 1:** Validate JSON files
```bash
python3 -c "import json; json.load(open('.claude-plugin/plugin.json'))"
python3 -c "import json; json.load(open('.claude-plugin/marketplace.json'))"
python3 -c "import json; json.load(open('hooks/hooks.json'))"
```

**Step 2:** Validate YAML frontmatter in all skills and agents
```bash
for f in skills/*/SKILL.md; do head -1 "$f" | grep -q "^---" && echo "OK: $f" || echo "FAIL: $f"; done
for f in agents/*.md; do head -1 "$f" | grep -q "^---" && echo "OK: $f" || echo "FAIL: $f"; done
```

**Step 3:** Verify no CourierFlow-specific content leaked into core files
```bash
grep -ri "courierflow\|CourierFlow\|quick_ci\|just ci" skills/ agents/ hooks/ --include="*.md" --include="*.py" --include="*.json"
# Should return ZERO results
```

**Step 4:** Test plugin locally — add to `~/.claude/settings.json`:
```json
"extraKnownMarketplaces": {
  "code-creation-workflow-dev": {
    "source": "directory",
    "path": "/Users/summerrae/claude_code/code-creation-workflow"
  }
}
```
Enable: `"code-creation-workflow@code-creation-workflow-dev": true`

**Step 5:** Verify in new session:
- `/skills` shows all 6 bundled skills
- Agents available as subagent types
- Hook fires on feature-work prompt

**Step 6:** Push to GitHub
```bash
gh repo create code-creation-workflow --public --source=. --push
```

---

## Dependencies Between Tasks

```
Task 1 (scaffold) ──→ everything else

Tasks 2-4 (orchestrator + references) ── sequential (2 before 3-4)

Tasks 5-10 (skills + agents) ── all parallelizable with each other and with 3-4

Task 11 (hooks) ── parallelizable with 5-10

Task 12 (examples) ── parallelizable with 5-11

Task 13 (docs) ── depends on 2-12 (needs final file inventory)

Task 14 (verify) ── depends on all
```

**Maximum parallelism:** After Task 1+2, tasks 3-12 can run in parallel (10 tasks). Task 13 then 14 are sequential at the end.
