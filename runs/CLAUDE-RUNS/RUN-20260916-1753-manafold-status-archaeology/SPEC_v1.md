# SPEC v1: Recover Manafold work state

**Run ID:** RUN-20260916-1753
**Created:** 2026-09-16 17:53 UTC+02:00
**Status:** Complete
**Previous Version:** N/A

---

## Objective

Produce an evidence-backed answer to: what Manafold work was done, which prior runs and sessions record it, what shipped, what remained open, and whether any work is stranded outside canonical main.

---

## Scope

**In Scope:**

- Prior Manafold run folders, owner directions, plans, review and QA findings
- Original Claude Code session transcript
- Canonical zhaozhou and Upheaval git state and history
- Retained Manafold worktrees and media/publication evidence
- Exact handoff state and next visual decisions

**Out of Scope:**

- Changing the creature
- Re-rendering, rebuilding, or redeploying
- Deleting stale worktrees or intermediates

---

## Constraints

- Read-only archaeology except for this run's own report/log files
- Separate logged fact from inference
- Do not mistake stale worktree artifacts for canonical repository state
- Do not treat a prior gate result as likeness evidence without the corresponding review outcome

---

## Don't Retry

- File modification times on checked-out media do not establish generation age; use git provenance and logged generation receipts.
- Do not infer completion from an agent's lane report alone; pass 15 required merged-bank review, QA, re-render, deploy, and production comparison.

---

## Open Questions

- None for the archaeology. The unresolved items belong to the next art pass and are listed in `REPORT.md`.
