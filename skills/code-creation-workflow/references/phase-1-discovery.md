# Phase 1: Discovery Reference

## Purpose

Understand the request and decide which workflow path to follow. This phase is fast — it is a
triage decision, not an exploration.

---

## Decision Tree

```
User says "implement X"
        │
        ▼
   ┌─────────────────────────────────────────────┐
   │ Is this a SMALL change?                      │
   │ (single file, no schema, no new endpoints)   │
   │                                               │
   │ YES → FAST PATH                               │
   │   1. Load defensive skill                     │
   │   2. Make the change                          │
   │   3. Run tests                                │
   │   4. Commit → done                            │
   │                                               │
   │ Has EXISTING PLAN file?                       │
   │                                               │
   │ YES → PLAN PATH                               │
   │   1. Read the plan file                       │
   │   2. Skip to Phase 5 (Implementation)         │
   │   3. Execute the plan                         │
   │                                               │
   │ NO to both → FULL WORKFLOW (continue)         │
   └─────────────────────────────────────────────┘
```

---

## Fast Path Criteria

A change qualifies for the fast path when ALL of the following are true:

- Only one file needs to change
- No schema migrations required
- No new endpoints or routes introduced
- No ripple effects on other modules
- Examples: typo fix, one-line change, config tweak, single-file edit

**When in doubt, use the full workflow.** The cost of running the full workflow on a simple change
is low. The cost of skipping exploration on a complex change is high.

---

## Plan Path Criteria

Use the plan path when a `plans/PRP-<feature-slug>.md` or equivalent plan file already exists and
is marked `ready-for-implementation`. The plan already encodes the clarification and architecture
decisions — skip straight to Phase 5.
