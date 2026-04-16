# Skill Triggers Reference

## Purpose

This trigger matrix determines which contextual skills to load in Phase 0, Step 3. Load only
what matches the current task — do not load everything.

---

## Trigger Matrix (File-Pattern Based)

```
Task touches templates/CSS/HTML?     → load project UI skill (if exists)
Task touches routes/services?        → load project API skill (if exists)
Task touches models/migrations?      → load project data skill (if exists)
Task touches external APIs?          → load project integrations skill (if exists)
Task involves git/deploy/PR?         → load git skill
Task involves auth/security?         → load security skill
```

---

## How to Use This Matrix

1. Read the user's task description
2. Check each row — does the task touch those file types or concerns?
3. Load only the skills where the answer is yes
4. If the project has no skill for a matched category, skip that row

**Example:** A task that adds a new API route and calls an external service → load the project API
skill and project integrations skill. Do not load the UI skill or data skill.

---

## Enforcement Skills (Always Load — Not Triggered)

These are loaded unconditionally for every task:

- `coding-best-practices` — Baseline code quality
- `defensive-ui-flows` — If the task touches UI at all
- `defensive-backend-flows` — If the task touches backend at all

---

## Notes

- The project core skill (if it exists) may provide a more specific trigger matrix tailored to
  that project's skill names. Prefer the project's own matrix over this generic one.
- When in doubt about whether a trigger applies, load the skill — the cost of an extra skill in
  context is lower than the cost of missing a convention.
