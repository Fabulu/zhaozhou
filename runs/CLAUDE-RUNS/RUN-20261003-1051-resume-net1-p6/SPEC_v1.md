# SPEC v1: Resume and finish NET1 P6

**Run ID:** RUN-20261003-1051
**Created:** 2026-10-03 10:51 UTC+02:00
**Status:** Active
**Previous Version:** N/A

---

## Objective

Resume the five paused NET1 P6 lanes from their committed `docs/RESUME-NET1-P6*.md` briefs; finish and push each lane; merge P0–P6 into main; build, gate and visually inspect the integrated demo; produce and locally prove the host/join packages for Magekirbys. Then proceed to `docs/EASY-DOCKET.md` as the owner ordered.

---

## Scope

**In Scope:**

- P6a stripped player, package script, slot swap, camera rollback diagnosis, package proof.
- P6b opt-in append-only telemetry and desync/crash attachments.
- P6c seeded living-sky schedule and sun-of-the-day (built phenomena only).
- P6d tester-specific thank-you terrain lettering.
- P6e top/bottom crossing waterfalls fed by real pools.
- Coordinator merge, conflict resolution, one integrated gate, gameplay-camera inspection, package loopback proof.
- Easy docket after NET1 closes.

**Out of Scope:**

- Parked W184 meteor shower and W185 massive storm.
- Steam relay fallback P3 unless needed to satisfy the first direct-UDP demo.
- Creature 03 pass 8.

---

## Constraints

- Five agents use existing branches/worktrees only; no duplicate work.
- Builds `-j 4`, ctest `-j 3`; no attract tests in lanes; shared UDP 27615 tests must not overlap.
- Absolute paths; no writes to coord from lanes; no unsafe deletes or image-name process kills.
- Build before gating, verify executable freshness, read the actual command exit code.
- Coordinator merges and gates the integrated tree. No package is sent or uploaded; the owner sends it.
- Look at the first gameplay frames: guest Gold/top sees lettering and falls; host Crimson/underside sees falls; neither view stares at ground.

---

## Don't Retry

- Do not reintroduce W184/W185 into NET1; they are parked on named branches.
- Do not trust old first-frame shots made before P6a's camera fix.
- Do not run multiple `studio_net_rollback`/UDP-27615 tests concurrently.
- Do not pop shared git stashes or write .NET relative paths.

---

## Open Questions

- Is the P6a 3.67 m joiner-camera movement a rollback pop or legitimate movement?
- After the P6a camera fix, are the thank-you lettering and both waterfalls visible in the real first frames?
- Do weather gameplay effects remain enabled in the test demo after the owner sees them?
