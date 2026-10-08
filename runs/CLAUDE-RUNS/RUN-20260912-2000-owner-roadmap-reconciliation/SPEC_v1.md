# SPEC v1: Owner-document and roadmap reconciliation

**Run ID:** RUN-20260912-2000
**Created:** 2026-09-12 20:00 UTC+02:00
**Status:** Active
**Previous Version:** N/A

---

## Objective

Replace the stale owner-document manifest with a complete, reproducible census and explicit dispositions; reconcile the two September 9 resource roadmaps against landed HEAD without mixing target, stretch, limit, capacity, estimate, or measurement; then select the next architecture packet that can legally close the DSP gap.

---

## Scope

**In Scope:**

- Owner-directed files at repository root and under `reports/`, including documents missed by the old `git log --grep='please read'` recipe.
- External September 9 roadmap files beside the repository.
- Per-document dispositions: implemented, installed, measured-current, candidate-only, superseded, open, blocked, or unpriced.
- Active 36,000/88/464 scoring authority kept separate from the 31,000/88/416 stretch portfolio and its 94/440 finishing limits.
- Current HEAD/reports as evidence; filenames and prose claims are not completion evidence.

**Out of Scope:**

- A Quartus fit before a complete subsystem poses a physical-only question.
- Production adoption of the terrain projection pipe before NORMALS, DEPTHQUANT, and the physical gate.
- Mass-closing owner documents from names or age.

---

## Constraints

- Use bounded searches and durable tables; do not rebuild state by repeatedly dumping broad git logs.
- Local Qwen remains calibration-only, at most two concurrent jobs, and is not trusted for cross-ledger reconciliation.
- Commit and push coherent packets with explicit-path staging.

---

## Don't Retry

- The old index recipe based only on commit subjects containing `please read`; it misses owner briefs under other subjects and stopped before later September documents.
- Broad recon delegated across hundreds of lines without durable intermediate output; a peer session lost that work during compaction.

---

## Open Questions

- Which unindexed documents are fully installed versus merely reflected in later briefs?
- Which legal architecture packet removes at least 23 DSP from the current approximately 111-DSP conditional frontier, with further margin below 88?
