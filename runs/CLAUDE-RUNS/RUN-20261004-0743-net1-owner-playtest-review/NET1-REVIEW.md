# NET1 review — owner playtest 2026-10-04

Frozen at package commit 019fdf07 (`_lanes/upheaval-net1-review`). Range b96965a6..019fdf07.
Nine read-only agents (A world/selection, B input, C wave lag, D logs/audio, E engine/net, F studio/tools/tests,
G waterfall, H requirements audit). Owner directive: **fix in the shared path, everywhere, not just the net test.**

## Ranked fix list

| # | Problem | Root cause | Confidence | Fix (shared path) |
|---|---|---|---|---|
| 1 | F stops casting, does G's attack | `aim.cpp:905` injects B on `sim_aiming && !releasing`; the net aim layer reads a world 2 ticks old (`rollback_delay_ticks=2`), so every non-instant cast's one aiming tick is taken for a stray reticle; B cancels the cast and triggers a swipe | high (mechanism read; key lines checked by me) | guard aware of input delay (pulse tick + delay); test Heal releases at d=2 and d=0 |
| 2 | Scroll wheel: no zoom, no map | P6a made player view always `draw_fullscreen` (`game_view.cpp:129`); only the windowed branch calls `diag_camera_input` (:145) | verified by me | call wheel handling from fullscreen path — fixes F11/Studio fullscreen too (likely W205) |
| 3 | Can't select Zixxtrixx | FIX10 `fps_capture` default swallows the first click; `command_map.cpp:894` disables hover/box select while captured; no release hint in player | medium-high | no capture over units / show release key; synthetic-mouse selection test |
| 4 | Wizards not gold/red | Three colour sources never connected: wizard tint and HUD badge/LED by slot number (`battle_lab.hpp:28`, `mode_battle.cpp:267`, `game_view.cpp:85`, `studio_app.cpp:1925`), scenario hex only reaches the 2D map; badge/LED inverted (host Crimson sees gold); captures show both wizards same indigo/red stickman; labels "wizard N" | verified | all of tint, badge, label, LED from `sides[].color`/name of the slot's side |
| 5 | Altar floats | net_demo (P5 695294a6) moved altars to (-40,±74) on a ~45° head wall (ground 3–48 m under footprint); `mana_spawn` samples centre only | verified (measured) | re-site by eye on flat ground; structure footprint seating + slope lint for all scenarios |
| 6 | Map tiny | twin_skirmish r=850 m vs island 5000 m (~1/35 area), all within 150 m of centre; contradicts W173 "one big island"; perf not the reason | verified | big island, spread layout, ship that world |
| 7 | Wave lag | 15-tick rollback 1.1 ms idle / 2.8 ms L8 wave / 7.7 ms L10 (measured). Suspected: live lanes bump terrain generation every tick → full near-tier GPU resync every frame (attract-only throttle) on two fullscreen 1080p games on one GPU → spikes → rollbacks/catch-up. Also: dig forces slow restore and clears journal (ring all slow); no per-frame resim budget | medium-low on the GPU cause | measure with UPH_TIER_LOG first; dirty-patch resync/throttle all modes; LAN delay 3–4; trim resim work; frame budget |
| 8 | No start menu | package mode refuses/skips menu (`net_package_config.cpp:167`, `net_panel.cpp:361/1372`); menu trimmed from 6 asked options to 3 (no island, wizard level, connection path) | verified | show menu in package mode, pre-filled: diagnostics toggle, volume, address, island, level |
| 9 | Logs empty | packages built diagnostics OFF; toggle unreachable; WIN32 exe with no log file; HOST only saves own report beside a JOIN report; HOST Alt-F4 no hold | verified | always-on local log (all builds, address redacted); host saves own report; host quit hold. **Owner decision:** diagnostics default ON for named kits with visible toggle (recommended) |
| 10 | Fireball loud | W181 −6 dB shipped, but impact wav peaks 0 dBFS (hottest in bank); no mix.json, master 0 dB, no volume control | verified | impact ≈ −12..−14, cast ≈ −9 by ear in a duel; master ≈ −6; volume row |
| 11 | Waterfall random | P6e hand-placed 445 m² crescent pond on a slope draining into a 7 m slot cut through the island; 220 m mirrored curtains read as a pillar rising from a crack; tests only check area ≥150 m² | verified | delete tarn+slot; lake in a real hollow + river to the rim via landform cascade tool, judged from both spawn cameras; source-lake rule for every scenario |
| 12 | JOIN only public IP | packager writes ipify address only; LAN address printed not written | verified | candidate list LAN → public → loopback; editable in menu |
| 13 | Refused package fails open | package refusal shows generic "could not connect"; Retry starts default unauthenticated session | likely | terminal error phase with real text |
| 14 | Remote crash | `Ring::put` resize unbounded from wire `first_tick` | verified by reading | tick window check in session + ring clamp |
| 15 | Heap corruption in net_present tests | test `Side` destroys transport before bridge; `~NetSession` calls freed Transport | verified (alone + gdb) | fix member order; engine: no transport calls in destructor |
| 16 | net_pkg_policy red | generator refuses dirty coord tree (35 untracked webm); test only passes on a clean tree at the build commit; hard-coded counts; negative controls pass vacuously | verified | isolated clone or release-only label; derived counts |

Smaller: rewind `kReset` cleared before presentation (suspected stale holes); auth capability is cleartext bearer (LAN-grade); Welcome fields unvalidated; UDP admission flood; frame-count readiness; socket failure shows nothing; test-only argv backdoor in player; snapshot/test folders accumulate.

## Silent reinterpretations (agent H)
1. Colour swap done in data only, reported as W173(e) met.
2. Steam invite dropped; ledger still says W173 DONE (architecture doc admits it).
3. Telemetry: remembered menu opt-in → packager switch; GAME-GOALS.md:209 edited to match.
4. Carved terrain thank-you → camera-projected paint with bevel.
5. Start menu trimmed from 6 options to 3.
6. "Finish NET1 properly first" (W216) → five kits generated with all this open.
7. Acceptance signed on a diagnostics-proof package, not the one sent.

## Over-engineering
Agent F: ~60–70% of studio/tools/tests slice is proof/receipt scaffolding. Biggest chunks: real-player capture harness (~4.2k), telemetry+report store (~4.2k → plain log + optional upload), net_falls/identity tests, final-exercise tooling (~1k), ~450 lines of the package script, policy test. Agent E: post-match auth finalisation (caused the test UAF), duplicate session ids, diag_env in production, join-time content digest, two copies of Ring<T>.

## What works
Rollback default + lockstep; desync detection can fire (no desync dump was written in the playtest → none detected); no crash file → no crash; wire codec and side channel bounds are sound; orders cross the wire; player and Studio compile the same game code.
