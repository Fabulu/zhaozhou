# SPEC v1: Recover Manafold work state

**Run ID:** RUN-20260917-0609
**Created:** 2026-09-17 06:09 UTC+02:00
**Status:** Active
**Previous Version:** N/A

---

## Objective

A concise, evidence-backed handoff naming the latest completed work, the interrupted operation, repository and artifact state, and the next concrete Manafold steps.

---

## Scope

**In Scope:**

- Recent run logs/specs/findings concerning Manafold.
- Durable owner-direction and report files newer than the last run.
- Git commit/push/working-tree state in affected repositories.
- Existing renders, website artifacts, and recorded background-task state.

**Out of Scope:**

- Editing Manafold source or art.
- Building, rendering, fitting, deploying, or publishing.

---

## Constraints

- Treat run logs as clues and verify current files/git state before stating a conclusion.
- Do not duplicate or overwrite possibly valuable interrupted work.
- Do not infer publication from local artifact presence; require a deployment receipt or log entry.

---

## Don't Retry

*Record failed approaches here to avoid re-learning after context compaction*

---

## Open Questions

- [Question 1]
