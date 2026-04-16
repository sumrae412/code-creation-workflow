# Extension Examples

The code-creation-workflow has four surfaces where projects inject project-specific context
without modifying the workflow itself.

---

## 1. Project Skill

**What it is:** A skill file that provides project identity, terminology, boundaries, and a
custom trigger matrix. It is the authoritative source of truth for what the project is, what is
in scope, and which contextual skills to load for which task types.

**Where to put it:** `.claude/skills/<project-name>/SKILL.md`

**How the workflow uses it:** Phase 0 reads `CLAUDE.md` to find the skill name, then loads it.
The skill's trigger matrix governs which contextual skills are loaded for the task. Phase 6 Tier
2 dispatches any domain agents listed in the skill.

**Template:** `examples/project-skill-template/SKILL.md`

---

## 2. Project Agent

**What it is:** A reviewer agent that checks domain-specific invariants — business rules, schema
constraints, or architectural patterns that the generic reviewers don't know about.

**Where to put it:** `.claude/agents/<project-name>-invariant-checker.md` (or any descriptive name)

**How the workflow uses it:** Phase 5 dispatches matching agents after steps that touch their
trigger domains. Phase 6 Tier 2 dispatches any project agents that did not already run in Phase 5.

**Template:** `examples/project-agent-template.md`

---

## 3. Memory Injection

**What it is:** A domain-to-gotcha mapping file. Each entry maps a keyword or file-pattern domain
to a short warning that is injected into subagent prompts when that domain is detected.

**Where to put it:** `.claude/skills/<project-name>/references/memory-injection.md`

**How the workflow uses it:** Phase 0 loads it alongside the core skill. When a subagent is
dispatched and its task touches a mapped domain, the warning text is prepended to the prompt.

**Template:** `examples/memory-injection-template.md`

---

## 4. Hook Bootstrap

**What it is:** A one-time bootstrap template for generating project-specific hooks — pre-edit
guards, post-edit linters, commit nudges — based on the detected tech stack.

**Where to put it:** Run once; output goes to `.claude/hooks.json`

**How the workflow uses it:** It does not run automatically. Invoke it once when setting up a
new project. After that, the generated hooks fire as Claude Code lifecycle events.

**Template:** `examples/hook-bootstrap-template.md`
