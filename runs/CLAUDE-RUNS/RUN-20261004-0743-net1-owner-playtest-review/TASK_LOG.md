# Task Log: RUN-20261004-0743 - [Describe objective here]

**Created:** 2026-10-04 07:43 UTC+02:00
**Status:** In Progress
**Working Directory:** runs/CLAUDE-RUNS/RUN-20261004-0743-net1-owner-playtest-review/

---

## Objective

[Clear statement of what this task aims to accomplish]

---

## Progress Timeline

### 2026-10-04 07:43 UTC+02:00 - Task Started

- Generated Run ID: RUN-20261004-0743
- Created working directory
- Initial context: [brief description]

---

## Subagent Spawns

*Log subagent spawns and their findings here*

| Timestamp | Agent ID | Purpose | Status | Findings Link |
|-----------|----------|---------|--------|---------------|
| | | | | |

---

## Files Created

*Updated as files are created*

---

## Decisions Made

*Updated as decisions are made*

---

## Next Steps

*Updated as progress is made*

## 2026-10-04 - review launched
Owner playtest report (HOST+JOIN local): tiny map, floating altar, hold-G wave lags badly, scroll wheel dead, F starts doing G's action, cannot select Zixxtrixx, capability gap between player and Studio, fireball too loud, logs empty after Alt-F4; waterfall placed at random with no source lake.
Frozen review worktree: _lanes/upheaval-net1-review @ 019fdf07 (package commit). Range b96965a6..019fdf07.
Immediate finding: logs empty because packages were built with diagnostics OFF (launch key omitted).
Seven read-only Opus agents: A world/altar/selection, B input, C wave lag, D logs+audio, E engine/net code review, F studio/tools/tests review, G waterfall.
- Agent F (studio/tools/tests) done. Top: refused package -> Retry falls open into default unauthenticated session (net_panel.cpp ~1331/1128); JOIN only public IPv4 (no LAN/loopback candidates, menu skipped in package mode); note() is stdout-only in a no-console exe so diagnostics OFF = zero logs; net_pkg_policy failed because generator refuses dirty coord tree (35 untracked webm) - env/test design, not product; ~60-70% of slice is proof/receipt scaffolding (capture harness 4.2k, telemetry 4.2k, package script ~450 deletable).
- Agent G (waterfall) done. Owner asked 2026-10-03 06:31Z "top and bottom crossing waterfalls" + "water comes from a real pool". P6e shipped a hand-placed 445 m2 crescent pond (net_demo.scenario.json:169-188) on a slope beside the hole, draining into a 7 m slot cut through the island; void-lip curtains are 220 m and mirrored, so spawns see a white pillar rising out of a crack, pond invisible. Tests only check pond >=150 m2 + lips exist. Fix: delete tarn+slot, build lake+river to the island rim with existing landform cascade tool (WA2), judge from both spawn cameras; W69 says waterfalls go to a capable model.
- Agent D (logs/audio) done. Owner asked for an opt-in TOGGLE (W173 d); shipped = OFF with no toggle reachable in package mode (net_package_config.cpp:167, net_panel.cpp:361/1372). -DiagnosticsOn exists, never offered. No log file at all (WIN32 exe, note() in memory). HOST only saves own report beside a received JOIN report; HOST Alt-F4 has no hold. No desync dump and no crash txt present => no desync detected, no crash. Audio: W181(1) -6 dB spell fix (abfc04a9) IS in package; fireball impact wav peaks 0 dBFS, still ~-10.6 after -6; no mix.json, no volume control in player; no open docket item.
- Agent B (input) done; key lines spot-checked by me. F->G: aim.cpp:905 injects B when sim_aiming && !releasing; in net the aim layer reads a world 2 ticks old (rollback_delay_ticks=2), so the one-tick aiming phase of every non-instant cast is mistaken for a stray reticle -> B cancels the cast and fires a swipe. Scroll: game_view.cpp:129 (P6a added ctx.player) forces draw_fullscreen, which never calls diag_camera_input (wheel zoom + map). Hold-G wave is correct L8 attack_rend. FPS casting (G14/W113/W205) unfinished; F is still hold-to-aim RT.
- Agent A (world/altar/selection) done. Player and Studio are the same object library; gaps are runtime gates only (no compiled-out capability). Altar: net_demo (P5 695294a6) moved altars from flat plateau (-100,+-560) to (-40,+-74) on a ~45 deg head wall (ground 3..48 m across footprint, measured with upheaval-sim --ground); mana_spawn samples centre height only, no flatten -> front hangs ~10 m. Tiny map: twin_skirmish radius 850 m vs island 5000 m (~1/35 area), everything within 150 m of centre; contradicts W173 "one big island"; perf was not the reason (13.1 vs 13.6 ms). Selection: FIX10 fps_capture default swallows first click and command_map.cpp:894 disables hover/box select while captured; player has no hint/menu to release.
- Owner: "there was no initial menu to choose things like sending diag information and settings." Matches agents D/F: package mode refuses the net menu (net_package_config.cpp:167-168) and skips it (net_panel.cpp:361, :1372); README step 3 "Press Enter in the menu" is false. Owner's W173(d) asked for that menu with the diag opt-in.
- Agent E (engine/net) done. Heap corruption 0xc0000374 VERIFIED (alone + gdb): test Side declares bridge before transport, ~NetSession calls freed Transport via revoke_all_peer_authentication; prod NetBridge member order is safe today. Wave lag likely: field lanes recompose every tick, load_hot always rebuilds derived state, any dig bumps tunnel_rev -> slow path (~23 ms) and tj_.clear() makes whole ring slow; no per-frame resim budget -> spiral. Remote crash: Ring::put resize unbounded from wire first_tick (session.cpp:555/568). Rewind kReset wiped by begin_tick before presentation (suspected stale holes). Auth capability is a cleartext bearer token (LAN-grade).
- Owner: "weren't we supposed to be gold and red wizards? ... Needs a thorough pass." Launched agent H: full requirements-conformance audit of NET1 vs every owner order (ledger + transcript quotes), wizard colours first.
- Agent C (wave lag) done. Measured with test_net_matches --rolling: 15-deep rollback costs 1.1 ms idle, 2.8 ms with L8 wave, 7.7 ms with L10 wave (demo wizards are L8). Sim resim alone does not explain "lags like crazy" at L8. Leading suspect (unverified): live lanes bump terrain generation every tick -> full near-tier GPU re-sync every frame on two fullscreen 1080p Studios sharing one GPU -> frame spikes -> late inputs -> rollbacks/catch-up/pacing. Heavy-sync throttle exists only for attract. Fixes: measure with UPH_TIER_LOG; dirty-patch resync/throttle for net; LAN delay 3-4; trim resim work; frame budget.
- Hygiene: agent C left 14 junctions into upheaval-coord in its scratch folder; I unlinked them individually (links only), targets verified intact.
- OWNER DIRECTIVE: "Make sure to fix broken things everywhere not just for the net test." Every fix goes in the shared code path (single player, Studio, fullscreen/F11, attract, player, net), with tests outside net mode too. E.g. wheel fix in draw_fullscreen for all fullscreen views; F->G guard fixed for any input delay; altar footprint seating for all scenarios; FPS-capture selection fix in Studio too; terrain resync throttle for all modes; audio levels global; logs for every build.
- Agent H (requirements audit) done: wizard colours contradicted (tint/badge/LED by slot, badge+LED inverted, both wizards same stickman in captures); Steam never built but W173 DONE; menu trimmed 6->3; telemetry reinterpreted; terrain text became paint; W216 "finish first" ignored.
- All nine agents complete. Combined report: NET1-REVIEW.md in this run. Awaiting owner go before fixing (owner said earlier: don't start new tasks).
