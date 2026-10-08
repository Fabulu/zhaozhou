# Terrain under rollback: architecture proposal

Architect, 2026-10-04. Design only: no code edits, no commits. Built on `TERRAIN-ROLLBACK-INVESTIGATION.md`; the claims below that the plan depends on were re-read in code at `_lanes/upheaval-net1-review` (019fdf07). **[M]** means measured by the investigation, **[R]** means read in code by me, **[E]** means my estimate.

## The answer in one paragraph

The big wave is slow under rollback mostly because of **waste, not because of the netcode design**. Each time the ground changes, the game rebuilds a mirrored copy of the **whole** island underside for the bottom water. That copy is about 4 MB, and the game rebuilds it about nine times a frame, even though only about 30 KB of ground actually changed. A 15-tick rollback then repeats that waste 16 times. Three smaller wastes stack on top: digging forces the slow "replay the whole match" restore, the GPU re-assembles patches whose bytes did not change, and every hash recomputes a water digest that rarely changes. **All of these can be fixed with no change to what players see or feel, no loss of determinism, and no rewrite.** Each fix is local, roughly 50 to 250 lines. The first fix alone should cut the worst-case wave frame roughly in half, from about 32–41 ms to about 14–17 ms. With all of them, the worst case should land around 6–11 ms on the loaded machine, and realistic rollback depths on one PC should land at 2–4 ms. **What the zero-cost route cannot promise** is the absolute worst case: a 15-tick-deep rollback triggered by the very input that started the wave. That case stays around 12–15 ms. The only way to remove it is the confirmed-only design, and that one does have a feel cost. The table near the end lays out the trade.

## The zero-cost plan, ranked by gain per effort

### F1. Mirror only the patches that changed (the big one)

**What is wrong [R].** `WorldSim::sync_under_water_terrain` (`world_water.cpp:82-100`) calls `terrain::make_flipped_set(*terrain_)` whenever `content_generation()` moves. That function (`flip_terrain.cpp:37-80`) mirrors every dual patch into a new `TerrainSet` and throws away every composed lattice. After that, `WaterSet::step`'s "whole lake" forcing (`water.cpp:1396`, `gen_moved`) samples `ground_at` over every lake cell, so it recomposes every lattice under the bottom lakes from cold. That is a second cost the 2.8 ms figure does not include.

**The fix.** Keep the flipped set alive and update it per patch:
- `TerrainSet` already holds a per-patch `Content::version` (`terrain_set.hpp:281`). It changes on `materialise`, on `journal_restore` and on regeneration. Expose it read-only (`content_version(ix, iz)`).
- `sync_under_water_terrain` keeps a map from (ix, iz) to the source version it last mirrored. On a `content_generation` move, it walks the source ground (716 lookups, tens of µs), re-mirrors only the patches whose version moved, and installs each one with `flip->materialise(ix, mz, mirrored)`. That invalidates only that patch's lattice.
- Membership changes, such as a bore THROUGH that opens a hole, map to `add_ground` or `remove_ground` on the flipped set.
- Factor the per-patch mirror out of `make_flipped_set` so both paths share one function.
- Also delete the sync before the undo in `load_hot` (`world_sim.cpp:3281`). It mirrors the ground as it stood **before** the journal undo, and its only consumer, `water_under_.reset_state`, ignores the terrain argument (`water.cpp:1707`, `(void)t;`). The sync at line 3374 after the undo is the one that matters.

**Why it costs nothing.** A composed lattice is a pure function of patch content plus lanes. An updated patch holds the same bytes a fresh rebuild would give, so every lattice, sample and hash is identical.

**Expected gain [M→E].** Net L10 wave at depth 15:
- restore: 2.9–3.4 ms → about 0.3 ms;
- resim: 25–32 ms → about 11.5–15 ms (removes the 54% in `water_tick → sync`);
- live tick: about −0.4 ms.

This brings net_demo down to twin_skirmish's own wave numbers (12.4–14.8 ms), which is what you would expect: twin is the same island without underside water.

**Risk:** low to medium. The traps are membership changes and regenerated, non-resident patches. Mitigate both with the cross-check below.

**Files:** `flip_terrain.hpp/.cpp`, `terrain_set.hpp` (one accessor), `world_water.cpp`, `world_sim.hpp/.cpp`.

**Tests.**
- *Correctness:* a test build runs, every tick, a cross-check that compares the incremental flipped set patch by patch, and lattice by lattice, against a fresh `make_flipped_set`. Run it through net_demo with the bore trigger, an L10 wave and a crater, under forced rollbacks of depth 1–15. Then apply the existing rule: the resim hash equals the live hash (the `test_net_rollback.cpp` pattern).
- *Cost:* assert **counts, not milliseconds**, because the machine is shared:
  - full `make_flipped_set` calls after warm-up = 0;
  - patches re-mirrored per sync ≤ patches the journal touched.
  - Add a loose ms ceiling too, for example the frame median below 60% of today's.
- *Positive control:* a debug flag `flip_full_rebuild_control` restores the old behaviour. The count assertion must then fail, and a cross-check deliberately fed a stale patch must fire.

### F2. Stop the GPU re-assembling patches that did not change

**What is wrong [R].** STAB2's rule, "a recompose that produced the same lattice keeps its stamp" (`terrain_set.cpp:364`), also requires `lc.content_version == c.version`. A journal undo followed by a re-stamp hands back identical bytes under a **new** version, so every rolled-back patch looks new to `GpuTerrain::sync`. On top of that, `heights_only` and `lane_only` (`terrain_gpu.cpp:1340, 1418`) key on the global `content_generation()`, so one crater anywhere sends every keyed patch down the full assembly path, including the TEX2 bake.

**The fix.**
- Give each `Content` a 64-bit content hash, computed once in `materialise`, `journal_restore` and generation. That is about 5 µs per patch write.
- STAB2's "same" test compares hash plus bytes instead of version.
- The GPU's per-patch record stores the content hash it last assembled, and `heights_only` becomes a per-patch decision.
- The studio skip key can stay as it is. A live lane genuinely moves patches every tick, so syncing every frame is correct there. The waste was in what each sync did.

**Why it costs nothing.** It is presentation only. The GPU still uploads whenever the bytes change.

**Expected gain [M→E].** `assemble` 2.5 ms → about 0.6 ms (77% of assemblies were redundant), per rendered frame **per game**, so twice that saving with two games on one PC. It is not multiplied by rollback depth.

**Risk:** low. **Files:** `terrain_set.hpp/.cpp`, `terrain_gpu.cpp`.

**Tests.**
- *Correctness:* after a wave with rollback churn, the GPU-resident patch bytes equal a cold full sync.
- *Cost:* assembled per frame ≤ uploaded + 2 during the wave.
- *Positive control:* an env switch that ignores the hash brings the assembled count back to about 11 per frame, and the cost assertion fails.

### F3. Keep the restore on the fast path while digging

**What is wrong [R].**
- `Effects::dig` bumps `tunnel_rev_` on every call, refused or not (`effects_tunnel.cpp:121`).
- `load_hot` takes the fast path only when `tunnel_rev` equals the snapshot's (`world_sim.cpp:3349`).
- The real reason for that guard: the tunnel bookkeeping (`tun_pts_`, `tun_closed_`, `tun_low_`, `tun_tint_`, `tile_of_`, `tile_u_`, `tun_low_u_`, `effects.hpp:510-522`) and the runtime roof-tile sheets are derived state that the hot snapshot does not hold.
- So any dig in the last 15 ticks forces `fx_.restore`, which replays every stamp, chunk and tunnel point since the start of the match. 345 of 345 restores went this way, and the cost grows over the match.

**The fix.**
- Move those maps into one `TunnelDerived` struct held by `shared_ptr<const>`, copy-on-write: a dig that applies clones it, which is small; a refused dig touches nothing.
- `HotSnapshot` keeps the pointer plus the runtime sheet count.
- The fast restore swaps the pointer back and truncates the runtime sheets to the saved count. `StructureSet` needs a `truncate_runtime_sheets(n)` next to `drop_runtime_sheets`, followed by `rebuild_ground_roofs()` only when the count changed.
- Sheet *contents* are already journaled: `save_hot` attaches the journal to every sheet set (`world_sim.cpp:3172`).
- `tunnel_rev_` then moves only for `drop_runtime_tunnels`.

**Why it costs nothing.** The fast path then restores exactly what the slow path rebuilds.

**Expected gain [M].** Burrow restore 1.0–5.4 ms (max 10 ms, and growing with match length, unmeasured on the big island) → about 0.1–0.3 ms. Long matches gain the most.

**Risk:** medium. "Derived state that a restore forgot" is exactly the class of bug the slow path was protecting against. **Files:** `effects.hpp`, `effects_tunnel.cpp`, `effects.cpp`, `structures.hpp/.cpp`, `hot_snapshot.hpp`, `world_sim.cpp`.

**Tests.**
- *Correctness:* Burrow on movement_arena and on net_demo with forced rollbacks at every depth from 1 to 15. Compare fast against forced slow: terrain bytes, sheet bytes, tunnel maps and hash must all be equal.
- *Cost:* slow restores during a dig = 0 (today 345/345).
- *Positive control:* a debug `hot_skip_tunnel_swap`, in the style of the existing `hot_skip_terrain_undo`, must make the equality test fail.

A follow-up of the same kind: about 42% of resim on dig ticks is `install_sheet_lanes → damaged → measure_sheet`, which composes each roof tile every tick to get its bounds. Those bounds are read by collision as real values (`sheet_collision.cpp:185, 433`), so they cannot simply be loosened. F4 makes those composes cheap in resim. **Measure after F3 and F4 before touching this.**

### F4. Reuse composes that resim has already done

**What is wrong [R].** After a rollback, `set_fields` bumps `fields_version_`, and the journal undo bumps each patch's version. Every field-dependent lattice is therefore recomposed in resim, even though resimulating tick T usually rebuilds exactly the lanes and ground that tick T had the first time. The investigation measured that recompose: precompose is 41% of twin resim, and `apply_bottom_lanes` is 13% of net resim. With 11 stacked rend lanes, one compose costs 0.83 ms.

**The fix.**
- Add a small memo inside `TerrainSet`, about 64 entries, keyed by **value**: (content hash, meeting `FieldApp`s, tick, edge law, height shift) → composed lattice plus edge field.
- A hash finds the candidate; then a **full equality check** of content bytes and apps confirms it. A hash collision can therefore never hand back a wrong lattice.
- On a hit, copy the lattice, which takes microseconds, instead of composing.

**Why it costs nothing.** It memoizes a pure function with an exact key.

**Expected gain [E].** −3 to −6 ms at depth 15 when the wave was already running and a different input was mispredicted, which is the common case. About **0** when the mispredicted input is the one that cast the wave, because those lanes never existed before. It helps every deformer equally: bore rumble, slam, Earth Wave, and Burrow's heave and sheet lanes.

**Risk:** low. **Files:** `terrain_set.hpp/.cpp`.

**Tests.**
- *Correctness:* a wave plus rollback run with the memo on and with it off gives identical per-tick hashes (the `test_sim_perf4e_exact.cpp` pattern).
- *Cost:* memo hit rate above 70% across resim of a running wave in which only movement was mispredicted.
- *Positive control:* a memo that leaves the tick out of its key must break the hash equality.

### F5. Small items: cache the water digest and the knobs

- **Water digest.** `WaterSet::geometry_digest` (`water.cpp:1540`) folds every body's flags and surface arrays on each of the 16 hashes per frame. That is 42% of a 1.2–1.4 ms hash. Cache it behind a geometry revision that every writer bumps.
  - Test build: recompute every tick and assert it matches the cached value.
  - Positive control: change geometry without bumping, and the cross-check must fire. This one matters, because a stale digest would make the desync detector blind, the "instrument goes blind" failure.
- **Knobs.** `KnobRegistry::effective` string-map lookups take 7–10% of every tick. Resolve them into a params struct once per knob revision.
- **Gain [E]:** about −0.5 ms of hash and −0.7 to −1 ms of tick time per frame at depth 15. **Risk:** low.

### Not in the zero-cost plan, and why

- **Spreading resim over several frames (a resim budget)** would present a state that is not yet corrected. That means visible lag or pops, so it is a feel cost. Keep the current rule: the whole window runs in one frame.
- **Merging the stacked rend lanes per patch** cannot be made bit-exact in general, because the 11 heave lanes are separate field programs. Fewer stations or a shorter heave would change how the wave looks. That is the owner's knob (`attack.rend` spacing 2.5 m, `heave_s` 0.7 s), not a free fix. If F1–F5 do not meet the budget, the cleaner exact lever is **F6, a faster compose**: replace the per-vertex program interpreter with specialised integer loops for the impact and heave programs, checked bit-exact against the interpreter.

## Projected frame cost

Net L10 wave, forced 15-tick rollback every frame (the investigation's worst case), medians. Treat the absolute numbers as ±2x, because six lanes were building during the measurements.

| step | frame, wave already running | frame, misprediction starts the wave | at depth 4 |
|---|---|---|---|
| today [M] | 31.6–40.6 | 31.6–40.6 | 12.1 |
| + F1 | 14–17 | 14–17 | ~5 |
| + F4 | 9–12 | 14–17 | ~3.5 |
| + F5 | 7–10.5 | 12.5–15.5 | ~3 |
| (+ F6, if needed) | 5–8 | 9–12 | ~2.5 |

Burrow, with F3 plus F4: about 14 ms → about 5–7 ms at depth 15.

GPU, with F2: −1.9 ms per rendered frame per game.

**The budget.** My working assumption, which the owner can change: two games on one PC at 60 Hz, each with its own core. Simulation plus rollback should stay **≤ 5 ms in the worst frame and ≤ 3 ms in a typical one**, which leaves room for rendering and a GPU shared by both games.

**What that means:**
- **Typical depths are comfortably inside the budget.** On one PC, real rollbacks should be 1–4 ticks deep; that is unmeasured, but they cost only a frame or two of latency. Most frames do not roll back at all and cost only the live tick, about 1 ms.
- **The 15-tick worst case is not inside it.** That case is a bad network connection, not two games on one PC.

**Uncertainty:** the F4 hit rate and the F6 speedup are estimates. F1's gain follows directly from the profile shares. Each fix's bench should be re-run unloaded before claiming a number.

## The confirmed-only alternative (on hold)

**The idea.** Terrain advances only on ticks whose inputs are all **confirmed**, so terrain never rolls back. Predicted ticks read the terrain as of the last confirmed tick. When a tick confirms, the terrain catches up and the deformation appears.

**Why it stays deterministic.** The confirmed simulation of tick T always reads the terrain at T on every peer.

**The catch.** Any predicted tick that read stale terrain while the ground was changing has to be resimulated at confirmation. That resim is cheap, because the terrain stays frozen during it and composes once.

**How late is "late"?** The deformation waits for the slowest peer's input for that tick:
- about 1–2 ticks (17–33 ms) for two games on one PC;
- about 4–6 ticks (70–100 ms) online at 100 ms ping;
- up to 15 ticks at the edge of the rollback window.

This delay applies to **your own** wave, crater and dig too, because your tick is not confirmed until the other player's input arrives.

| | Zero-cost plan (F1–F5) | Confirmed-only |
|---|---|---|
| What players see | Unchanged: deformation on the same tick as the input | Every deformation and ripple is 1–15 ticks late; your own too |
| Feel and gameplay | Unchanged | Predicted bodies read old ground: you walk over a crater that is "not there yet" and then snap into it. Your own Burrow tunnel or a bore hole (a portal between faces) is solid until confirmed, so expect push-outs and snaps. Small on one PC, noticeable online |
| Worst frame (net wave, depth 15) | ~7–15 ms [E] | ~3–4 ms [E]: about idle resim cost plus one confirmed deformer tick |
| Typical frame on one PC | ~2–4 ms [E] | ~2–3 ms [E] |
| Determinism risk | Low; each fix carries an exactness test | Medium: every terrain writer (about 10 deformers, plus water on both faces, which follows the ground) needs a predicted-or-confirmed mode, plus a forced resim whenever the ground moved inside the window |
| Size | 5 local changes, ~50–250 lines each | Cross-cutting: tick mode threaded through every deformer, deferral queue, water coupling, GPU shows confirmed ground |
| Code it deletes | Nothing | The terrain journal and hot-terrain fast/slow restore (`terrain_journal.*`, `load_hot`'s terrain branch, `tunnel_rev`, the terrain fields of `HotSnapshot`, `clear_logs_hot` and `restore_hot`'s terrain half) |
| Still needs F1, F2, F5 | — | **Yes.** Confirmed ticks still rebuild the underside, the GPU still re-assembles, and hashes still recompute the digest |
| Single player and Studio | Faster (F1, F2, F5) | No change on its own |

**Fair summary for the friend.** Confirmed-only is the stronger *ceiling*: terrain cost becomes independent of rollback depth. It buys that with a visible delay on every deformation and a class of predicted-movement snaps around fresh holes and tunnels. Both get worse with ping. The zero-cost plan keeps the feel and lands typical frames inside budget, but leaves a 12–15 ms worst case on bad connections when the mispredicted input itself starts a big deformer. A middle road exists that nobody has designed yet: keep rollback, and run F6 plus a bench gate on deformer cost per tick.

## Order of work for one implementer

1. **F1, the incremental mirror, plus deleting the pre-undo sync.** The largest gain, on its own. *Independent of the hold.*
2. **F2, GPU content identity.** It introduces the per-patch content hash that F4 reuses. *Independent of the hold.*
3. **F5, digest and knob caches.** *Independent of the hold.*
4. **Re-bench unloaded** with the harness (`build/scratch-terrainrb-1`, using the count assertions above). If confirmed-only is chosen, stop the rollback-specific work here.
5. **F4, the lattice memo.** Rollback-specific: wasted if confirmed-only is chosen. It is small, though.
6. **F3, tunnel state in the snapshot.** Rollback-specific, so wasted under confirmed-only.
7. F6, or the `measure_sheet` follow-up, only if step 4's numbers say so.

So the hold does **not** block the start. F1, F2 and F5 pay off whichever way the owner and the friend decide. F3 and F4 pay off only if terrain keeps rolling back.

## Fixes that also help single player and Studio

- **F1:** any map with underside water (twin maps, net_demo) pays a 2.8 ms hitch per ground change in single player today: every wave station, crater, bore chunk and splash crater. After F1 that cost is about 0.02 ms. Studio attract runs the same code.
- **F2:** every crater in single player currently sends the GPU down full assembly for every keyed patch. After F2, only the patches that really changed are re-assembled.
- **F5:** the knob caching speeds every tick everywhere. The digest cache helps wherever per-tick hashes run (replays, determinism checks).
- **F3 and F4** matter only under rollback.

## Verified in code for this design

- `make_flipped_set` copies every dual patch and builds a fresh set (`flip_terrain.cpp:37-80`).
- `Content::version` exists per patch, and STAB2's same-stamp rule requires it (`terrain_set.hpp:281`, `terrain_set.cpp:364`).
- `reset_state` ignores the terrain (`water.cpp:1707`).
- `load_hot` syncs before and after the undo (`world_sim.cpp:3281, 3374`).
- `dig` bumps `tunnel_rev_` before it can refuse (`effects_tunnel.cpp:121`).
- The tunnel maps are "derived, never state" (`effects.hpp:508-524`).
- The journal is attached to the sheet sets at save (`world_sim.cpp:3172`).
- GPU `lane_only` and `heights_only` key on the global `content_generation` (`terrain_gpu.cpp:1340, 1418`).
- Sheet `hmin`/`hmax` are read by collision as values (`sheet_collision.cpp:433`).
- Resim saves and hashes after every tick (`rollback_core.cpp:162-169`).
