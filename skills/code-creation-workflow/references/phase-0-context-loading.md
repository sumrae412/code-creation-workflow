# Phase 0: Context Loading Reference

## Hard Gate

Load project context before any exploration or coding. This phase is always required — it ensures
all subsequent phases operate with accurate terminology, boundaries, and conventions.

---

## Step 1: Load Project Identity

Read the workspace `CLAUDE.md` (slim version — identity, terminology, boundaries, skill pointers).
This is the source of truth for what the project is and how it wants to be worked with.

---

## Step 2: Load Project Core Skill

If the workspace has a project core skill (e.g. a `project-core` skill or equivalent), load it.
It provides:
- Project-wide boundaries and conventions
- Terminology glossary
- The trigger matrix that governs which contextual skills to load

If no core skill exists, proceed with what `CLAUDE.md` provides.

---

## Step 3: Classify Task → Load Contextual Skills

Use the trigger matrix (from the project core skill or `skills/README.md`) to load **only** the
skills relevant to this specific task:

```
Task touches templates/CSS/HTML?     → load project UI skill (if exists)
Task touches routes/services?        → load project API skill (if exists)
Task touches models/migrations?      → load project data skill (if exists)
Task touches external APIs?          → load project integrations skill (if exists)
Task involves git/deploy/PR?         → load git skill
Task involves auth/security?         → load security skill
```

Load **only** what matches. Do not dump everything into context — that wastes tokens and degrades
the quality of the session.

---

## Step 4: Load Enforcement Skills (Always)

These are loaded for every task, regardless of type:

- **coding-best-practices** — Baseline code quality reference
- **Defensive skill** matching the task type:
  - UI work → `defensive-ui-flows`
  - Backend work → `defensive-backend-flows`
  - Both → load both

---

## Step 5: Conditional Tools

| Condition | Action |
|-----------|--------|
| Feature uses external API | **REQUIRED:** Invoke `/fetch-api-docs` to get current API docs before any implementation. Do NOT code against external APIs from memory — formats change. |
| Codebase >500 files or unfamiliar | Run `python scripts/generate_repo_outline.py app/` for token-efficient context, or `repomix --compress` |
| Need symbol-level precision | Activate Serena project, read relevant memories |
| MCP-heavy exploration (DB queries, Figma imports) | Set `MAX_MCP_OUTPUT_TOKENS=50000` to prevent truncated responses that degrade exploration quality |
| Small familiar codebase | Skip all |

**Token-saving tools available:**
- `generate_repo_outline.py` — Extracts function/class signatures without bodies
- `semgrep` — Semantic static analysis
- `ast-grep` — AST-based code search (more precise than grep)
- `pyright` — Fast type checking

---

## Step 6: Git Check

Verify you are on a feature branch. If on `main`, create a feature branch before proceeding.
Never implement directly on the main branch.
