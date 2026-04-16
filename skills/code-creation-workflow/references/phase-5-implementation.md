# Phase 5: Implementation Reference

## Hard Gate

User must approve the plan before any implementation begins.

---

## Pre-Implementation: External API Doc Gate

### Hard Gate

If ANY plan step involves calling an external API, invoke `/fetch-api-docs` BEFORE writing code.
Do NOT code against external APIs from memory — endpoints, request formats, and auth patterns
change between versions.

```
Plan step touches external API?
  YES → Invoke /fetch-api-docs skill
      → Fetch current docs from Context Hub (or web if unavailable)
      → Verify: endpoints, auth method, request/response shapes, rate limits
      → Pass verified API contract to implementation subagents
  NO  → Skip, proceed to implementation
```

This gate applies even if you already loaded the integrations skill in Phase 0.

---

## Create TodoWrite Items

Break the plan into individual TodoWrite items before starting. Mark each complete as you finish
it. This tracks progress and makes it easy to resume if interrupted.

---

## TDD Loop (Per Step)

For each plan step:

```
1. Write test FIRST (test-driven-development skill)
   - Test expected behavior, not implementation details
   - Include edge cases identified in Phase 3

2. Implement to make the test pass
   - Follow patterns discovered in Phase 2
   - Apply defensive patterns throughout:
     UI      → guard clauses, feedback states, loading/error/success
     Backend → input validation, error handling, no silent swallows

3. Run test → verify green

4. Run static analysis on changed files (catch issues early):
   semgrep --config=.semgrep.yml <changed-files>
   ast-grep scan <changed-directory>

   Fix any ERROR-level issues before proceeding to the next step.

5. Mark TodoWrite item complete
```

---

## Parallel Subagent Dispatch (For Independent Steps)

When the plan has 3+ steps with no dependencies between them:

```
Use subagent-driven-development skill:
  → Dispatch parallel implementation agents with model: "sonnet"
  → Each follows the same TDD + defensive pattern
  → Merge results when all complete
```

Only parallelize truly independent work. Steps with shared state or sequential dependencies must
stay sequential.

---

## Conditional Specialist Reviews (During Implementation)

When a plan step produces code matching a specialist's domain, dispatch the specialist immediately
(**sonnet**, background) before proceeding to the next step:

| Trigger | Agent | Action on CRITICAL finding |
|---------|-------|----------------------------|
| Alembic migration file created/modified | `migration-reviewer` | Fix before next step |
| External API integration code written | `google-api-reviewer` (or equivalent) | Fix before next step |
| `async def` with I/O operations | `async-reviewer` | Fix before next step |

MEDIUM/LOW findings defer to Phase 6 review. Agents that ran in Phase 5 are **skipped** in
Phase 6 to avoid double review.

---

## Best Practices Applied Throughout

| When | Apply |
|------|-------|
| Writing code | Type hints, async patterns, service layer |
| Changing schema | Migration checklist, foreign keys |
| Adding endpoints | Route naming, HTTP methods, rate limiting |
| Modifying JS | Null checks, event handlers, cache bust |
| UI flows | defensive-ui-flows: guard feedback, state flags, overlay inline |
| Backend error handling | defensive-backend-flows: no silent swallows, log or re-raise |
| Data migrations | defensive-backend-flows: copy before delete, reversible ops |
| Cross-module calls | defensive-backend-flows: respect encapsulation, use public wrappers |
