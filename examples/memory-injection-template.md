# Memory Injection Template

## What memory injection does

Memory injection enriches subagent prompts with project-specific warnings before a subagent
begins work. When Phase 0 detects that a task touches a known domain, it prepends the
corresponding warning text to the subagent's system prompt. This prevents recurring mistakes
without having to repeat them in every conversation.

The key insight: subagents have no session history. They start fresh each time. Memory injection
is how project-specific "you always forget this" knowledge survives the subagent boundary.

---

## Where to put this file

`.claude/skills/<project-name>/references/memory-injection.md`

Phase 0 loads this file automatically when the project core skill is present.

---

## Mapping format

Each entry is a level-3 heading (the domain keyword or file pattern) followed by the warning
text to inject. Keep warnings short — one to three sentences. They will be prepended verbatim.

---

## Example entries

### migrations

Migrations in this project are append-only. Never drop a column in the same migration that
stops using it — deprecate first, drop in a separate migration after all code referencing the
column has been deployed and verified. Always copy data before altering enum types.

### external-api / stripe

Stripe API versions are pinned in `config/stripe.py`. Never call Stripe from memory — run
`/fetch-api-docs stripe` before writing any Stripe integration code. The idempotency key
pattern is required on all charge and subscription creation calls.

### auth / permissions

Permission checks are enforced at the service layer, not the route layer. Adding a new route
without a corresponding `require_permission()` call in the underlying service is a security
gap. Check that every new service method has an explicit permission guard.

### async / background-tasks

Background tasks in this project use a job queue (not asyncio fire-and-forget). Never use
`asyncio.create_task()` for work that must survive a request cycle. Use `task_queue.enqueue()`
instead. All background functions must be idempotent — they may be retried on failure.
