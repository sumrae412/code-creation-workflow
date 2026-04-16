# Phase 3: Clarification Reference

## Hard Gate

All ambiguities must be resolved before architecture work begins. Do not proceed to Phase 4 until
the user has answered every open question.

---

## Clarification Protocol

Review exploration findings against the original request. Identify **every** underspecified aspect
across these six categories:

- **Edge cases** — What happens when input is empty, duplicated, or malformed?
- **Error handling** — What should the user see when things fail?
- **Integration points** — Which existing systems does this touch?
- **Scope boundaries** — What is explicitly NOT included in this feature?
- **Performance** — Will this hit large datasets or high concurrency scenarios?
- **Backward compatibility** — Does this change existing behavior for existing users?

Present questions as an organized list grouped by category. Wait for user answers before
proceeding.

**If no ambiguities exist** (rare — usually means the request is exceptionally well-specified),
state that explicitly and proceed to Phase 4.

---

## Optional: Export Context Packet (PRP)

After clarification is complete, optionally save a **Product Requirement Prompt (PRP)** — a
reusable context packet that survives across sessions. A PRP is the minimum viable packet an AI
needs to ship production-ready code on the first pass: requirements + curated codebase intelligence
+ implementation constraints.

### Trigger Conditions (export if ANY apply)

- Feature is complex enough to span multiple sessions
- User says "save context", "export this", or "I'll continue later"
- Task involves 3+ integration points or schema changes

### PRP File Format

Write to `plans/PRP-<feature-slug>.md`:

```markdown
# PRP: <Feature Name>
**Created:** <date> | **Status:** ready-for-implementation

## Requirements
- <resolved requirements from clarification>
- <scope boundaries — what's explicitly OUT>

## Codebase Intelligence
- **Key files:** <5-10 files from exploration with their roles>
- **Patterns to follow:** <discovered conventions from Phase 2>
- **Integration points:** <systems this touches>

## Constraints & Edge Cases
- <resolved edge cases from Phase 3>
- <performance considerations>
- <backward compatibility notes>

## Implementation Notes
- <API docs fetched (if applicable)>
- <defensive patterns required>
- <test strategy hints>
```

### How a PRP is Consumed

Phase 1 Discovery detects PRP files via the PLAN PATH branch. A PRP provides richer context than
a bare plan file — it includes the codebase intelligence that would otherwise require re-running
Phase 2 exploration. This makes re-entry into a paused feature significantly faster.

If none of the trigger conditions apply, skip the PRP — most single-session features do not need
one.
