# Hook Bootstrap Template

## When to use this

Run this once when setting up a new project with the code-creation-workflow. It generates a
`.claude/hooks.json` tailored to the project's tech stack. After the file is written, hooks
fire automatically as Claude Code lifecycle events — you do not invoke them manually.

Do not re-run this against an existing `hooks.json` without reviewing the output first. It
overwrites the file.

---

## Step 1: Detect the project stack

Check for signal files in the project root and `src/` or `app/` directories:

| Signal file | Stack detected |
|-------------|----------------|
| `package.json` | Node / JavaScript |
| `pyproject.toml` or `requirements.txt` | Python |
| `Gemfile` | Ruby |
| `go.mod` | Go |
| `alembic.ini` or `migrations/env.py` | Alembic (SQL migrations) |
| `.env.example` | Environment file convention in use |
| `docker-compose.yml` | Docker-based dev environment |
| `pytest.ini` or `setup.cfg` with `[tool:pytest]` | pytest test runner |

Record which signals are present. Tier 2 hooks are conditional on these signals.

---

## Step 2: Tier 1 — Universal hooks (always include)

These apply to every project regardless of stack.

**PreToolUse — Block .env edits**
```json
{
  "matcher": "Edit(.env*)",
  "hooks": [{
    "type": "command",
    "command": "echo 'BLOCKED: .env files contain secrets and must not be edited directly. Use .env.example as a template.' && exit 1"
  }]
}
```

**PreToolUse — Block lock file edits**
```json
{
  "matcher": "Edit(*lock.json, *lock.yaml, *.lock)",
  "hooks": [{
    "type": "command",
    "command": "echo 'BLOCKED: Lock files must not be edited directly. Use the package manager instead.' && exit 1"
  }]
}
```

**Stop — Session-end nudge**
```json
{
  "hooks": [{
    "type": "command",
    "command": "echo 'Session ended. Consider running /session-learnings to capture discoveries before closing.'"
  }]
}
```

---

## Step 3: Tier 2 — Conditional hooks (include if stack detected)

**If Python detected — Auto-lint after edits**
```json
{
  "matcher": "Edit(**/*.py)",
  "hooks": [{
    "type": "command",
    "command": "if command -v ruff &>/dev/null; then ruff check --fix \"$CLAUDE_FILE_PATH\" 2>/dev/null && echo 'ruff: auto-fixed'; elif command -v flake8 &>/dev/null; then flake8 \"$CLAUDE_FILE_PATH\" 2>/dev/null; fi"
  }]
}
```

**If pytest detected — Run matching tests after edits**
```json
{
  "matcher": "Edit(**/*.py)",
  "hooks": [{
    "type": "command",
    "command": "testname=$(basename \"$CLAUDE_FILE_PATH\" .py) && pytest tests/ -k \"$testname\" --tb=short -q 2>/dev/null | tail -5 || echo 'No matching tests for '$testname"
  }]
}
```

**If Node/JS detected — Auto-lint after edits**
```json
{
  "matcher": "Edit(**/*.js, **/*.ts, **/*.tsx)",
  "hooks": [{
    "type": "command",
    "command": "if [ -f package.json ]; then npx eslint --fix \"$CLAUDE_FILE_PATH\" 2>/dev/null && echo 'ESLint: auto-fixed' || true; fi"
  }]
}
```

**If external API imports detected — Remind to fetch docs**
```json
{
  "matcher": "Edit(**/*.py, **/*.js, **/*.ts)",
  "hooks": [{
    "type": "command",
    "command": "file=\"$CLAUDE_FILE_PATH\"; if grep -qE 'import (stripe|boto3|sendgrid|twilio|anthropic|openai)|from (stripe|boto3|sendgrid|twilio)' \"$file\" 2>/dev/null; then echo 'External API detected. Consider: /fetch-api-docs <api-name> before coding against this integration.'; fi"
  }]
}
```

---

## Step 4: Write the output

Combine the applicable hooks into a single `hooks.json` and write it to `.claude/hooks.json`.

Structure:
```json
{
  "hooks": {
    "PreToolUse": [ /* array of matcher+hooks objects */ ],
    "PostToolUse": [ /* array of matcher+hooks objects */ ],
    "Stop":        [ /* array of hooks objects (no matcher needed) */ ]
  }
}
```

After writing, confirm the file was created and list the hooks that were included, grouped by
tier (universal vs. stack-conditional).
