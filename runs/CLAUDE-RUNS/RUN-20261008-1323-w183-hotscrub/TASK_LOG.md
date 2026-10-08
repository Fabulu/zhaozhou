# Task Log: RUN-20261008-1323 - W183 Studio scrub / rewind on the hot snapshot

**Created:** 2026-10-08 13:23 UTC+02:00
**Status:** In Progress
**Lane:** `_lanes/upheaval-w183`, branch `lab/w183-hotscrub` (from main 65377660)

---

## Objective

Docket W183: the Studio's rewind keyframes become NET1 R1 hot snapshots (many more for the same
memory), restored through `load_hot`'s fast path with the presentation reset as R3 does it; the cold
path stays as the fallback (tunnels, after load_state, anything the hot snapshot refuses).
Acceptance: scrub latency before/after on a long attract-style session and twin_island (old path as
control), replay-exact, a test fired once against a deliberately wrong restore, the memory budget
stated, W331 timestreams still work.

---

## Progress Timeline

### 13:23 - Started; recon of hot_snapshot / terrain journal / Timeline / SimInstance::seek / W331

### ce0d49b5 - core implementation
- `WorldSim::hot_fast_ok` (fast-path predicate, used by load_hot), `TerrainJournal::bytes()`.
- LabTruth hot-key virtuals; BattleLab overrides; `restored_presentation()` shared by load_state and
  hot_key_load (R3 corr_ clear, REC1 figure reset, CAM1 re-seat).
- SimInstance::HotScrub: keys every 6 ticks, 32 MB budget (keys + live journal entries), verify on.
  Key usable only if: tape still holds its tick, its hash == the tape's hash there (W331 tape swap
  guard), knob revision unchanged, hot_key_fast. Verify hashes after the load; any failure -> cold.
- Knobs transport.hot_scrub / hot_every_ticks / hot_budget_mb / hot_verify.

### f5bb5898 - test + two fixes the test found
- `tests/test_studio_hotscrub.cpp` (ctest `studio_hotscrub`).
- FOUND: hot-restored state bytes != cold-restored bytes on two_warbands (hash equal). The J4 decision
  log (and J6 fire log) are unhashed and not in the NET1 hot snapshot by design, so after a hot scrub
  the Inspector kept the abandoned future. Fix: `HotSnapshot::diag` + `WorldSim::save_hot_diag /
  load_hot_diag`, using save_state's own J4 bytes (factored into dlog_save / dlog_load). Knob
  `transport.hot_logs` (default 1) since it is ~half a battle key's bytes.
- FOUND: seek_fresh (REC1, W331 switch_to) saved no keys, so the first scrub after a switch was cold.
  Now it never LOADS a key but saves them while it re-simulates.

---

## Decisions Made

- FAST PATH ONLY: a key that load_hot would restore through the slow terrain path is refused (cold
  snapshot instead) -- the slow path is load_state's speed and gains nothing.
- Keys newer than a restored key are dropped (undo_to truncates the journal; their marks get reused).
- Short forward seeks (<= one cold spacing) simulate on from the shown tick with hot keys on.
- seek_fresh stays cold for loading (REC1 exports must not depend on a hot key).

## Findings

Measured with `test_studio_hotscrub --measure` over a 3-minute session per map, in three modes
(cold_control = old path, hot, hot_nologs). The evidence is `w183-measure.json` and `w183-measure.log`
in this folder.

| p50 / p95 ms     | island_war old | island_war hot | twin_island old | twin_island hot |
|------------------|----------------|----------------|-----------------|-----------------|
| hold back 4 s    | 77.4 / 100.5   | 2.14 / 4.02    | 60.0 / 73.1     | 0.73 / 1.43     |
| tap back 1 tick  | 76.2           | 2.39           | 59.7            | 0.83            |
| drag back        | 73.6           | 2.21           | 55.8            | 0.76            |
| random jump 60 s | 80.0 / 106     | 80.0 / 108     | 58.0 / 72.6     | 60.9 / 73.9     |

- **Random jumps are unchanged, by design.** A jump forward cannot use a hot key: undo truncates the
  journal, and a cold load clears it.
- **Recording cost:** island_war went from 0.71 to 0.82 ms/tick. On twin_island no change was measurable.
- **Memory:** the budget is 32 MB per instance. The cold tape is unchanged on top of that (island_war
  28 MB, twin_island 6.8 MB).
  - island_war keys are ~224 KB each (~161 KB without logs). The window is 142 keys, about 14 s (about
    19.7 s without logs).
  - twin_island keys are ~4 KB each, so the whole 180 s is hot (7.0 MB).
- **Replay-exact:** no scrub landed off-hash in any mode. The head hash matches the old-path run.
  Restoring hot and restoring cold give byte-identical save_state output.
- **Wrong-restore control:** I fed the scrub a deliberately wrong key (`debug_wrong_key`).
  - With verify off, it lands off-hash, so the test can see a bad restore.
  - With verify on, the test counts 1 verify failure, and the seek goes cold and lands exact.
- **W331:** forks, holds and switch_to all work. The fork hold made 43 hot loads.
- **Gate:** test-select passed 424/424 at f5bb5898. No re-pins were needed.

**Open:**
- Forward and random jumps still take the cold path.
- At the defaults, the hot window on island_war is 14 s.
- After a hot restore, the effects presentation is not rebuilt (burn map and bore meshes). I have not
  checked it visually.
- After a knob edit, seeks go cold until new keys are saved.

## Open item 3 closed: the effects display after a scrub back (coordinator follow-up)

Tool: `upheaval-hotscrub-shot` (src/tools/hotscrub_shot.cpp). It records past an impact (fireball crater+scorch,
L9 Meteor Leap crater, Bore cast), scrubs hot and cold to the key before it, compares against a fresh run stopped at
that tick, and renders the game and witness cameras with and without effects at 960x540, with 2x crops.

- **Hot vs cold render identically: 0 px in every scene and camera, before and after.** The terrain undo bumps
  content, so the GPU terrain re-syncs. The sim's presentation is fine.
- **The stale layer was the Studio's own FxDirector + particle ring (`ctx.gpu_fx`), for hot and cold alike.**
  The REW1 seek moved only the sky/water clocks, so the future's scorch, layer-G marks, lights and sparks stayed.
  Before: the fireball scorch stays (fx scorches 1); meteor witness 119004 px off fresh; bore 23 stale lights.
- **Fix:** `FxDirector::rewind(seconds, particles)` is called from the seek block when the shown tick goes back.
  It drops everything born after the cut, ages the rest back, and kills only the particle-ring slots emitted
  after the cut (`GpuParticles::kill_since`, using per-tick emit checkpoints).
  After: meteor witness 250 px off fresh (full) / 15 (ground); fx scorches/marks/lights 0.
- **Cost:** rewind 0.002-0.026 ms CPU; the next particle step 0.9-2.3 ms including submit+wait (a full ring
  clear was 11-24 ms, replaced). Hot restore 0.6-1.2 ms vs cold 49-64 ms.
- **Check:** ctest `studio_hotscrub_fx` (asserts the display holds no future: terrain digest == fresh, no more
  scorches/marks/lights/live particles than fresh) and `studio_hotscrub_fx_plant` (passes when the detector
  FIRES: the seek without rewind -> scorches 1, particles 2755 vs 332; hot restore skipping its terrain undo ->
  terrain digest differs while the sim hash is identical).
- Images: `_lanes/upheaval-w183/build/w183-scratch/look/{before,after,stale_control}/`.

**Still open (shared by hot and cold, not regressions):** the CAM1 rig snaps on any restore (meteor follow y
37.04 vs 32.79 fresh); effects that had faded before the head do not come back (fireball charge light);
TREE1 `burnt_` is restored by neither path.