---
name: my-project-core
description: Core MyProject context — product identity, terminology, boundaries, and trigger matrix. Always loaded at session start via CLAUDE.md reference.
---

# MyProject Core

## Product Identity

**MyProject** is a [one-sentence description of what the product does and for whom].

**This is NOT** a generic [adjacent category]. If a feature doesn't directly serve
"[user does X → system produces Y]," it is out of scope.

### Architecture Overview

- **Frontend:** [e.g. React, server-rendered templates, Alpine.js]
- **Backend:** [e.g. FastAPI, Django, Rails]
- **Database:** [e.g. PostgreSQL, MySQL]
- **Key integrations:** [e.g. Stripe, SendGrid, S3]

---

## Terminology Glossary

| UI Label / User-facing term | Internal code name |
|-----------------------------|--------------------|
| Widget | `WidgetRecord` |
| Job | `WorkItem` |
| Customer | `AccountHolder` |
| Plan | `SubscriptionTier` |

> Add every term where the user-facing name diverges from the code name. Mismatches between
> what users call things and what the ORM/DB uses are a common source of bugs.

---

## Boundaries — What You Must NOT Do

1. Do not modify `_archived/` or `_deprecated/` files
2. Do not add features outside the current task scope
3. Do not refactor working code unless the task requires it
4. Do not skip tests
5. Do not change the database schema without a migration
6. Do not use `db.commit()` in service functions — the route/controller owns the transaction
7. Do not remove type hints or docstrings
8. Do not commit directly to `main` — use feature branches
9. [Add project-specific constraint here]
10. [Add project-specific constraint here]

---

## Trigger Matrix — Load Skills As Needed

| Working On | Load Skill |
|------------|------------|
| `src/templates/*`, CSS, HTML | `my-project-ui` |
| `src/routes/*`, `src/services/*` | `my-project-api` |
| `src/models/*`, `migrations/*`, schema | `my-project-data` |
| External APIs, webhooks, third-party SDKs | `my-project-integrations` |
| Commit, deploy, PR, branch operations | `my-project-git` |
| Auth, JWT, permissions, PII | `my-project-security` |

Load **only** what matches the current task. Do not load all skills on every task.

---

## Key Directories

```
src/
├── routes/          # HTTP endpoints (thin — delegate to services)
├── services/        # Business logic (thick)
├── models/          # ORM models
├── templates/       # HTML templates
├── schemas/         # Request/response validation
└── utils/           # Shared helpers
migrations/          # Database migrations
tests/               # Test suite
_archived/           # DO NOT TOUCH
```

---

## Quick Commands

```bash
# Dev server
[your start command here]

# Run tests
[your test command here]

# Lint
[your lint command here]

# Type check
[your type-check command here]
```
