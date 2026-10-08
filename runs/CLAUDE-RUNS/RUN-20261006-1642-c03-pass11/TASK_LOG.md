# Task Log: RUN-20261006-1642 - creature 03 pass 11 (OWNER-DIRECTION-11)

**Created:** 2026-10-06 16:42 UTC+02:00
**Status:** In Progress
**Working Directory:** runs/CLAUDE-RUNS/RUN-20261006-1642-c03-pass11/
**Lane:** C:\programmieren\zencrifice\_lanes\upheaval-c03p11 (branch lab/c03-pass11)

---

## Objective

OWNER-DIRECTION-11 for creature 03 (Gilt's creature): (1) legs apart from the stance on, chosen by eye
against the git-history widths, one named constant; (2) the O shape used more, tastefully, in existing
clips; (3) both attacks reach much further, gameplay reach = the visible leg; (4) an upward pierce at
fliers -- melee can attack a flier but never beats fliers in general (knobs + judge file);
(5) earlier rules stand (no crayon on gold, gem head untouched, face flat).

---

## Progress Timeline

### 16:42 - Run started; SPEC_v1.md written (spec before code)

### ~17:00-18:00 - Implementation, stage 1
- Stance width: `kStanceTipInMm` is the width knob (needles at +-(330 - tip_in)); p1-p6 shipped 0,
  p7 150, p8-p10 250 (+-80 mm: the "comically close" stance). `--stance-test drop,tip_in` renders
  candidates from one build.
- Reach: the sweep's ring reach is DERIVED from the posed blade (`sweep_reach_mm()`), so a longer
  telescope cannot leave the hit behind the leg; the smear annulus scales with the blade.
  `--attack-ext sweep,pirouette` renders candidates from one build. The pirouette (attack1) got
  combat data for the first time (it had a clip slot but no attack entry), reach derived from its pivot.
- Fliers: `alt_max` per strike (fx16 m; knob `<asset>.atk<i>.ev<j>.alt_max`): a ring never starts at or
  reaches a body more than 1.5 m over its floor. `use antiair` entries are tried first at a target
  >= `ai.antiair_min_alt` (2 m). New clip `pierce_up` (slot kSlotPierceUp), attack2, use antiair.
- O moments: bow (the curtsey a plie on the O), sweep recovery (rises out of the fold on the O),
  pirouette (the planted stilt braces on the O), the pierce's gather; each a bool knob + an o_window.
- Tests: test_u03_combat 3b (reach vs posed needle point, positive control = p10's fixed 6.4 m),
  7 (fliers: ground vs 5 m vs 3 m, control 1 pierce removed -> 0 hits, control 2 ring ceiling
  withdrawn -> the ring hits).

---

---

## Stage 2 (18:20)

- STANCE: rendered tip-in 250/150/0/-100/-250/-400 front + 3/4 (lane build/c03-scratch/stance_*.png);
  chose -250 by eye (needles at +-580 mm, outside the hips; -400 read as a straddle). Ground gate
  fixes for the wide stance: big-hit sag kBigHitSagMm 160 (the far needle fell short of its plant).
  test_u03_ground 17005 checks, 0 failures.
- REACH: rendered sweep ext 2400/3200/4000/4800 and pirouette ext 1800/2600/3400/4200 (three yaws),
  2x/3x crops (build/c03-scratch/reach/). Chose 4800 (blades 8.86 m) and 4200 by eye: the longest still
  read as needles. Pirouette reach was SHORT: the code assumed the thrown hip 660 mm from the pivot;
  posed it is 1230 (kPirouetteHipFromPivotMm).
- FINDING: scenario worlds read data/creatures/u03.creature.json, not combat_sheet defaults. The JSON
  was stale (reach 6.4, no alt_max, no attack1/attack2 entries), so fliers were hit by the rings and the
  pierce never ran in scenarios. Fixed; test_u03_combat now checks the JSON against the code (keys,
  reaches within 0.05 m, attack2 antiair, ceiling present).
- PIERCE balance: at dps 14 a target 5 m up lost 437 hp vs 240 on the ground (melee beating a flier).
  dps 2.5 -> 78 hp at 5 m vs 300 on the ground; 3 m up: 0 (the low-flier gap: an owner decision).
  data/judge/u03_pierce_up.judge.json (off / shipped / weaker / stronger) + data/scenarios/u03_air.
- Sweep strike count read 3 of 4 with the long blades: turns 1-2 now kill every target in reach.
  The instrument measures turns, so its targets got 100000 hp.
- Material: 6 golden failures after the pose change. CONTROL: built with only the six pose constants
  back at pass-10 values -> all five goldens 0 px (material, gem head, face untouched). Then old/new
  looked at, goldens re-written, README records it. The mane-lacquer crop lost 2 rows (the near stilt's
  top rises into y 98-99 at kS8Yaw; looked at 5x: stilt face only).
- TRAP hit: restoring a header with Copy-Item kept its OLD mtime, so ninja did not rebuild the DLL and
  a run used the control's constants. Touch after restore. The test exes load libuph_engine_shared.dll:
  the exe's own mtime says nothing about freshness.
- NET1FIX INCIDENT: at 17:27 a relative path in an [IO.File] call wrote kStanceTipInMm -250 into
  _lanes/upheaval-net1fix/creature/Unnamed03/src/u03_clips.h (.NET resolves relative paths against the
  PROCESS cwd, the net1fix lane, not PowerShell's Set-Location). The coordinator restored it (verified
  250 there). My lane always held -250; cmake/tests/renders ran in my lane. All [IO.File] calls now use
  absolute paths.
- Commits: 871fe049 (WIP), f1401edf (reach, JSON, pierce, judge, goldens).

---

## Subagent Spawns

None (the brief forbids subagents).

---

## Files Created

- SPEC_v1.md

---

## Decisions Made

- The pirouette's and pierce's aim tolerance is 180 deg: a ring about a pivot and a target overhead
  have no meaningful bearing (else the AI would turn to put the target on its left for the pirouette).
- The pierce's strike sphere centres on the raised blade's middle; core = most of the blade so the AI's
  closing distance can be met by a flier overhead.

---

## Next Steps

- Build, render candidates (stance width, reach), choose by eye, set constants, run tests, gate.


---

## Visual review (stage 3)

Pairs: pass-10 frames vs pass-11 frames, 2x, under `_lanes\upheaval-c03p11\build\c03-scratch\pairs\`.

- idle / hit / sheet-o / display: the feet sit visibly further apart, and the stance reads as planted
  rather than pinched. The O in sheet_o and display is unchanged in shape. The gem head and face match.
- sweep: the blades are much longer and the smear follows them.
- sweep2 (pirouette): the extended leg is longer relative to the body. The bank camera pulls back
  further, so the body reads smaller in frame.
- bow: the low phase now folds the legs into an O curl instead of the old crossed scissor. Tasteful,
  and reads as a curtsey.
- pierce-up (strip `u03-pierce-up-strip.png`): the windup tucks one leg, f55-f70 spears it straight
  up well above the gem head, and the recovery chambers it sideways and then drops it. Clear and unmistakable.
- Bank commit eee1f292 (scale-sweep framing).


## Gate (stage 3)

- test-select with Extra u03|creature|combat|melee|w255_snapshot|meteor_spell|judge|scenario ran 394 tests,
  and 4 failed:
  - w255_snapshot: the model-0 hash only, 114 other checks passed. Re-pinned to 0x3ad22fd3d6baf2e1.
  - meteor_spell: the two chunk-off pins only, 525 other checks passed. Re-pinned to top 0x2cb21f6a96531f62 and
    under 0x84b072c4c1d039ae (commit ea77a41c). Both pass on rerun. structure_damage passed, so kS2MeteorFxHash
    was not touched.
  - lean_payload_smoke: first a dirty tree, because the encode was writing the renders while it ran. Then a stale
    player receipt, because the build id is stamped at configure time. After the reconfigure and rebuild it
    passed.
  - studio_judge_direct3d12: times out at 900 s, and did so again when rerun alone. It hangs in the net_delay
    decision's bench ("a player joined: the match starts"). Its judge.check errors are all fl1_mounts
    (standin_10m.mount.* knobs missing). This branch touches neither; u03_pierce_up checks clean. Attributed to
    the base 9d14ab41 by the diff, not proven by a base run.
- Encode: tovideo, 49 subjects at 240p plus 4 hd at crf 20, both RC 0. Committed as 764fb078; NOT deployed.
- Pushed lab/c03-pass11 at ea77a41c.
