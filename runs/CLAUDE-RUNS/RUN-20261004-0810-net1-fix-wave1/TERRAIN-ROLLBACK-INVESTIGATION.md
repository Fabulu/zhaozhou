# Terrain rollback investigation (NET1 wave lag)

Investigator, 2026-10-04. Measuring only: no source edits, no commits. Worktree `_lanes/upheaval-net1-review`, release build.
Evidence tags: **[M]** measured, **[C]** counted from code or data, **[R]** read from code.

**Caveat on the numbers.** Six sibling lanes were building throughout, and CPU load read 100%. All figures below are **medians** taken from per-frame CSVs. Treat absolute values as ±2x; ratios and counts are stable. Each scenario was run 2–3 times.

## Harness

The harness is untracked, in `build/scratch-terrainrb-1/`:
- `harness.cpp` and `build.ps1` build the harness.
- `med.py` summarises the per-frame CSVs.
- `sym.py` symbolises the in-process stack sampler's output against `nm -C`.

It drives `net::WorldRollbackHost(w,16)` with neutral inputs. Every frame it does one live tick (advance, save, hash), then a forced **15-tick rollback**: `restore(now-15)`, then 15 × (advance, save, hash). This is `RollbackCore::rollback_to`'s exact loop, at worst-case depth. With `WITH_GPU` it also runs a headless `gpu::Device`, `GpuTerrain::sync_all` and a flush, using the studio's skip key. It is run from the worktree root with `UPH_HIDDEN_WINDOWS=1`.

Example command: `harness.exe net wave10 15 <gpu> <prof> 260 out.csv 45`.

Scenarios:
- **twin**: `twin_skirmish`.
- **net**: `net_demo`, the actual net map. It is the same 716-patch double-sided island, with gravity flip and underside water. Its bore trigger fires at about tick 140.
- **doc**: `movement_arena`, used for Burrow.

Actions:
- **wave10**: a `kSetLevel 10` event, then B held 45 ticks and released. Held to full charge (120 ticks), L10 releases the powerbomb instead of the wave.
- **burrow**: an RT cast on the quickbar.

## Frame cost split (sim, per frame = 1 live + 15 resim ticks)

| scenario | frame | live tick | save (16×) | restore | resim advance (15×) | hash (16×) |
|---|---|---|---|---|---|---|
| twin idle | **1.30 ms** | 0.05 | 0.09 | 0.07 | 0.80 | 0.25 |
| net idle (before the bore) | **2.8** | 0.06 | 0.20 | 0.34 | 0.89 | 1.18 |
| twin L10 wave (lanes live) | **12.4–14.8** (p90 16–23) | 0.7 | 0.15 | 0.17 | 11.0–13.0 | 0.4 |
| net L10 wave (lanes live) | **31.6–40.6** (p90 48+) | 0.9–1.07 | 0.3–0.4 | **2.9–3.4** | 25–32 | 1.3–1.4 |
| doc Burrow, dig ticks 140–300 | **9.4** | 0.39 | 0.05 | 1.0 (**slow path**) | 7.2 | 0.27 |
| doc Burrow, dig ticks 300–484 | **14.2** | 0.43 | 0.05 | **5.4** (slow, max 10) | 8.2 | 0.28 |

All values in ms [M].

Rollback depth on the net map with the wave live [M]:

| depth | frame |
|---|---|
| 0 | 0.91 ms |
| 4 | 12.1 ms |
| 8 | 20.0 ms |
| 15 | 31.6–40.6 ms |

A **resim tick costs about 1.7 ms, against 0.9 ms for a live tick**. Explaining that gap is cause #2.

**Bytes changed against bytes moved, per frame, net L10 wave** [M/C]:
- **Changed:** the journal captured and undid about 4 patches × 7,558 B, roughly 30 KB.
- **Copied:**
  - Snapshot saves are about 0.3 ms, so negligible.
  - The flipped underside set is rebuilt about 9 times. Each rebuild is a full copy of every dual patch: up to 716 × 5.4 KB, about 3.9 MB, so roughly **35 MB rebuilt per frame** [C].
- **Composed:** about 36 lattice recomposes per frame, each up to 0.83 ms.
- **Uploaded:** 62 KB.

## Ranked causes

### 1. Every content change rebuilds the whole flipped underside terrain — WASTED

**[M] [R]** Affects net_demo and twin_skirmish, which are the net maps.

`WorldSim::sync_under_water_terrain` (`world_water.cpp:82-100`) calls `terrain::make_flipped_set(*terrain_)` whenever `content_generation` differs from the cached value. That call **copies and mirrors every dual patch of the island into a fresh TerrainSet** and discards all of its lattice caches. It is called from two places:
- `water_tick` (`world_water.cpp:576`), on every tick in which the ground changed;
- `load_hot` (`world_sim.cpp:3281/3374`), on every restore. A journal undo bumps `content_generation`, so every restore that touched terrain triggers a rebuild.

Measured costs:
- One call takes **2.8 ms** on the net island; the harness's `flip` mode times it 3×.
- Profile of restore, net wave: **92%** in `sync_under_water_terrain`, of which 81% is `make_flipped_set`.
- Profile of resim advance: **54%** in `water_tick → sync_under_water_terrain`, plus 13% in `apply_bottom_lanes`.
- Content-generation bumps per frame (median): wave 8; Burrow 9–29. Each bump is one full rebuild.

This alone explains why the net map costs 2.5x twin's numbers for the same wave. (Twin's run had no underside water, so it never paid for this.)

**Shared by every deformer that writes ground**, because each one bumps `content_generation`:
- rend wave furrows, slam and powerbomb craters;
- Fireball and Meteor impacts (`world_spells.cpp:834`, `meteor_leap.cpp:97`);
- Earth Wave (`world_spells.cpp:1106`);
- Bore chunks (`world_bore.cpp:423`);
- Burrow and diggers;
- the Mine;
- water splash craters (`world_water.cpp:625`);
- **every journal undo**, on any restore.

### 2. No resim budget: the whole deformer cost is paid (depth+1)× in one frame — INHERENT multiplier

**[R] [M]** `RollbackCore::resolve` (`rollback_core.cpp:145-190`) runs from `NetSession::ready_ticks` (`session.cpp:754-786`). It resimulates the whole window in one frame, with a `save_hot` and a `hash` after each tick.
- Pacing withholds only 1 tick.
- `NetBridge` adds up to 4 catch-up ticks (`kMaxTicksPerFrame`).
- Measured cost is linear in depth (the table above).

Deformers are not the problem on their own: a live L10-wave tick is about 1 ms. Rollback multiplies whatever a tick costs by up to 16, and causes #1, #3 and #4 are what make a deformer tick expensive.

### 3. Stacked live lanes: compose cost scales with the number of overlapping lanes — partly INHERENT, repeated 16×

**[M] [C]** `UPH_PRECOMPOSE_TRACE=1`, twin L10 wave:
- Each tick recomposes only **1–2 patches**.
- Each compose costs **0.09 ms with 2 lanes, rising to 0.83 ms with 11 lanes**. Every lane's zfield program is interpreted per vertex.

The arithmetic [C]:
- `attack.rend` at L10: speed 40 m/s, spacing 2.5 m, so **16 stations per second**.
- Each station emits a `kTerrainField` lane lasting `heave_s` 0.7 s, so about 11 lanes are live on the same 1–2 patches at once.
- Each station also emits a permanent furrow `kTerrainStamp`: 24 per full wave, 22 measured.

`TerrainSet::set_fields` bumps `generation` every tick while lanes are live (`terrain_set.cpp:234-252`). The resim profile shows `Effects::begin_tick → precompose_lanes` at **41%** on twin.

Bore rumble lanes behave the same way. On net_demo with no player input, the bore trigger's lanes (3–7 live, ticks 140–220) alone produced 15–86 ms frames [M].

### 4. Tunnels force the slow restore every frame during a dig, and the slow path replays the whole match — WASTED

**[M] [R]** Burrow run:
- **345 of 345 restores during the dig took the slow path.**
- `journal undone = 0`: the copy-on-write journal is effectively off.
- The restore grew from 0.1 ms (3 tunnel points) to **6.9 ms (33 points)**.
- Restore profile: **100%** `Effects::replay_logs → apply_tunnel_point`, 56% in `tunnel::evaluate`.

Mechanism [R]:
- `Effects::dig` does `++tunnel_rev_` on every call (`effects_tunnel.cpp:121`), even refused ones.
- `tunnel_rev_` is not state and is not restored, so **resim re-digs bump it as well**. It reached 1,252 for 35 points.
- `load_hot`'s fast path requires `tunnel_rev` to equal the snapshot's. Any dig inside the last 15 ticks therefore forces the slow path.
- The slow path does `fx_.restore`: originals, then `replay_logs()` of **every** stamp, chunk and tunnel point since match start, then `hot_cold()` (`tj_.clear()`).

The dig ticks also pay a second cost: about 42% of resim advance is `install_sheet_lanes → StructureSet::damaged → measure_sheet`, which re-measures the roof-tile sheets every tick while their coupled lanes are live.

Shared by Burrow and burrowing creatures, and by anything that calls `drop_runtime_tunnels`. On a long match every slow replay also re-stamps every earlier wave furrow and bore chunk; this was not measured on the big island (see unknowns).

### 5. The GPU resyncs every frame while lanes are live, and most re-assembly yields identical bytes — WASTED, secondary

**[M]**, headless device, net L10 wave, frames with lanes live:
- `sync_all` ran on **123 of 123 frames**. When idle it was skipped on every frame.
- CPU cost **4.6 ms**: compose 0.85, assemble 2.5.
- It examined all **716** patches, assembled **11.4** and **uploaded 2.6**. So **77% of assemblies produced bytes identical to what the GPU already had**.
- 62 KB uploaded; submit+wait 2.4 ms.
- Burrow: 3.1–3.9 ms, assembled 11.5, uploaded 2.4.

The cause [R]: the studio key (`studio_app.cpp:4390-4406`) includes `generation`, so a live lane forces `sync_tiers` every frame. Rollbacks also churn `content_generation` (undo plus re-stamp), which pushes `GpuTerrain::sync` off its lane-only path and into full per-patch reassembly, including the TEX2 bake (`terrain_gpu.cpp:1288-1599`). The `heavy_sync` throttle applies only in attract mode. The GPU work is once per rendered frame, not per resim tick, so it is not multiplied by depth.

### 6. Minor items [M]

- **Hash on net:** 1.2–1.4 ms per frame. 42% is `WaterSet::geometry_digest`, recomputed for each of the 16 hashes.
- **`KnobRegistry::effective`:** string-map lookups take 7–10% of every tick.
- **Snapshot save and journal copy:** 0.1–0.4 ms and about 30 KB per frame. **The snapshot design is not the problem.**

## The six leads

| # | lead | verdict |
|---|---|---|
| 1 | Resim cost 1.1 / 2.8 / 7.7 ms | **Reproduced and exceeded** [M]. Idle 1.3 ms. Twin wave 12–15 ms. Net-map wave 32–41 ms. |
| 2 | `load_hot` always rebuilds derived state | **True, and one rebuild dominates** [M]. 92% of restore is the flipped-set rebuild (2.8 ms). `HoleSet::rebuild` is about 2%, param rebind about 2%, the rest is noise. |
| 3 | Tunnels break the fast path | **Confirmed** [M]. Slow path on every frame for the whole dig. Replay cost grows with the match. |
| 4 | GPU resync every frame | **Confirmed** [M]. 77% of the re-assembly is redundant. A secondary cost (3–5 ms). |
| 5 | Resim budget in `session.cpp` | **None** [R]. The whole window runs in one frame. Cost is linear in depth [M]. |
| 6 | kReset loss | **No measurable cost** [M]. `events_.reset` does not appear as a hotspot in restore profiles. The correctness side was not assessed. |

## Deformer × problem

| deformer | #1 flip rebuild | #3 lanes | #4 slow path | #5 GPU |
|---|---|---|---|---|
| Rend wave L8–L10 | yes, every station [M] | yes, about 11 stacked [M] | no | yes [M] |
| Slam / powerbomb L9–L10 | yes [R] | yes. 16 lanes seen, 25–40 ms frames [M], not profiled | no | yes |
| Fireball / Meteor | yes [R] | yes, one lane per impact [R] | no | yes |
| Earth Wave | yes [R] | yes, marching lanes [R] | no | yes |
| Bore / Mine | yes, chunks [R] | rumble lanes [M] | no, unless a tunnel exists | yes |
| Burrow / diggers | yes [M] | heave lanes + sheet lanes [M] | **yes** [M] | yes [M] |
| Holes / grav flip | the map feature that makes #1 exist | — | — | — |

## Open unknowns

- **Burrow on the net island** (716 patches, with bore chunks and earlier craters in the replay log) was not measured. The quickbar there has no Burrow. The slow path there should be much worse than the 6.9 ms seen on a 3-patch arena.
- **Real rollback depth** in live play: 15 is the worst case. The input-change rate sets how often each depth occurs.
- **The 16-lane powerbomb slam** was seen but not profiled.
- **GPU wall time** was contaminated by the shared machine. The CPU-side `sync_ms`, counts and bytes are trustworthy.
- **Precompose worker threads:** the main-thread sampler sees their time only as waiting.

## Leftovers to clean

These are untracked and I did not delete them, per the brief:
- `build-configure.log` at the worktree root, written by mistake;
- `build/_shaderc_work/`, left by the shader-toolchain script hitting a long path;
- `build/scratch-terrainrb-1/`.
