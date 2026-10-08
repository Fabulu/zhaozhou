# Startup probe: why Tribute Upheaval takes 5-10 s to start

Probe only. No tracked file was edited. Frozen tree 019fdf07 (`_lanes\upheaval-net1-review`), D3D12, hidden windows.
Scratch: `build\scratch-startup-1` (extracted package, runners), `build\scratch-startup-2` (timing-instrumented COPY of `studio_app.cpp`, linked outside ninja).

## How and under what load

* The package `upheaval-player.exe` and `upheaval-studio.exe` are the same program (`run_studio`). The player is the Studio with a locked command line.
  So the two share almost every cost. The player pays extra for the net battle build.
* Machine load during every run was 88-97 % CPU (other agents' test suites, Defender, WSL). Absolute seconds below are therefore inflated, roughly 1.5-2x. The owner's 5-10 s on a quieter machine is consistent with this.
  Percentages are the more trustworthy number.
* Phase times come from three sources:
  1. `--frame-log` (official Studio build).
  2. The built-in sampler `--profile-samples` (`tools/perf/profile_report.py`), plus my own slicer that cuts the sample stream by time. The sampler delivers about one sample per 18 ms under this load, so a slice of N samples is only an approximation of N x 18 ms.
  3. `TP` timestamps in the scratch copy (ms since process creation). These are exact.
* Every launch was hidden and killed by PID only. Runs: Studio x3 (frame-log, profile, instrumented), packaged player x3 (CPU trace), instrumented player-mode x1.
* "Cold" (empty file cache, first Defender scan) cannot be forced without admin. The first launch of the fresh 58 MB package exe reached the "sound:" line at 4.3 s, against 2.9-3.3 s for the later three. That gap of about 1.3 s is cold cache plus Defender.
* **Safety slip, disclosed.** My first player launch used the package's real `launch.json`. In hidden mode the player joins at once (no Enter needed) and sent connect handshakes to 91.84.71.78:27015 for about 20 s before I killed it by PID. All later runs used a loopback copy of `launch.json` in the scratch folder. No public-IP lookup exists in the startup path.

## Stage 0: launcher time before the exe starts (separate from exe startup)

* JOIN `Start.bat` is a plain `start`. It costs about nothing.
* HOST `tools/net-demo/host-launcher.ps1` (`Test-Rule`) scans firewall rules first. The coordinator measured `Get-NetFirewallRule` at 8.9 s on this machine, plus about 0.6 s per rule filter query.
  I did not re-measure it. That is as large as the whole exe startup and is assigned to the shell lane.

## Stage 1: exe startup, player and Studio (timestamps in seconds since process creation, loaded machine)

| Phase | Studio | Player | What it is | Needed at start? |
|---|---|---|---|---|
| exe load to `run_studio` | 0.04 | 0.03 | static 58 MB exe, no DLL load | yes |
| `SDL_Init` (video + gamepad) | 0.34 | 0.31 | `SDL_InitJoysticks`, HID enumerate | gamepad: no, defer |
| Create window | 0.03 | 0.02 | | yes |
| GPU device create + claim | 2.1 | 2.6 | `SDL_GPUSelectBackend` / `D3D12_PrepareDriver` probes the driver, then `D3D12_CreateDevice`. Hybrid RTX 5090 + Intel adapters. | yes, but overlappable |
| Studio and GPU knob definitions (between device and audio) | about 2.1 | about 2.0 | `define_studio_knobs`, water, impact, spell, metal-gem knobs, each calling `KnobRegistry::define` | yes, cost is accidental |
| Audio open / `reload_library` | 0.12 | 0.09 | null device when hidden. WAVs decode lazily, so this is cheap. **Rejected as a suspect.** | no |
| Default movement lab (`add_instance`, line 2462) | 0.70 | 0.46 | `load_arena`, `build_terrain` (arena generator), stickman knobs. In the player, `player_tidy` (net_panel.cpp:924) later deletes it. | **no in the player** |
| ImGui init, panels | 0.00 | 0.00 | | yes |
| **Main loop starts** | **5.5** | **5.5** | | |
| Studio first frame ("views" in frame 1) | **+5.7** (frame 1 = 5.66 s) | n/a | sampler share: arena generation / `TerrainSet::lat_cache` about 47 %; `make_placeholder_tile` procedural terrain materials about 17 %; D3D12 pipeline creation about 17 %; creature mesh bake (`creature_cel`) about 6 %; `load_terrain_set` about 5 % | partly |
| Studio: first interactive frame | **about 11.2** | | frames 2+ cost 3-15 ms | |
| Player: `enter_battle` (menu to net match build) | n/a | +13.1 (loop start 5.5, "net: connecting" at 18.6) | see below | partly |

Player `enter_battle` is about 50-70 % of the player's main-loop time. Inside it:

* `make_battle_lab`: `BattleLab` and `WorldSim` constructors define world and combat knobs (`define_world_knobs` 12 %, `define_combat_knobs` 14 % of the slice).
* `WorldSim::build_terrain`: arena generator again (`FeatureArenaGenerator::generate`).
* `make_flipped_set`: underside mirror, `IslandGenerator::generate` and `twin_vertex` (11 %).
* `build_water` (11 %).
* `load_prop_library` (7 %, JSON `collision.baked.json`, about 300 KB each).
* Then the first GPU frame: `sync_tiers`, material tiles, pipelines.

Packaged-player CPU trace (3 runs): one core pinned at about 95-100 % from 0 s to 15.6 / 16.2 / 17.0 s, then it drops to 10-40 %. On this loaded machine "ready" is 16-17 s and the net connect starts at 18.6 s. Single-thread-bound throughout: 45 threads exist, but only about 1 core is busy.

Whole-run inclusive shares (instrumented player, 0-18.6 s, time-sliced samples):

| Cost | Share | About (loaded) |
|---|---|---|
| `KnobRegistry::define` -> `sort_and_reindex` | 37 % | 6.9 s |
| `TerrainSet::content` (arena + twin-island generation, run more than once) | 25 % | 4.6 s |
| GPU device creation | 13 % | 2.4 s |
| `sync_tiers` / GPU terrain build | 10 % | 1.9 s |
| the rest (pipelines, materials, creatures, props, SDL init) | 15 % | about 2.8 s |

## Top causes, ranked

1. **`KnobRegistry::define` re-sorts and rebuilds a `std::map` index on every new knob** (`engine/core/knobs.cpp:161-170`, `sort_and_reindex` at 154). That is O(n^2 log n) over several thousand knobs.
   It dominates both `define_studio_knobs` and the `WorldSim` / `BattleLab` constructors. About 37 % of all startup, about 6.9 s loaded. It is pure waste: a knob definition has no reason to cost more than a push_back.
2. **World content is generated on the main thread, single-threaded, and more than once.**
   `FeatureArenaGenerator::inside_at_world` is the hot loop (18 % exclusive). It runs for the default movement lab's arena, again for `build_terrain` in the battle lab, and again for `TerrainSet::lat_cache` on the GPU side. Twin-island mirror generation (`make_flipped_set`) adds another 11 %. About 4.6 s.
3. **The default movement lab is built and then thrown away in the player** (about 0.5-0.7 s), and the Studio builds it too (needed there, but see 2).
4. **GPU device creation, about 2.1-2.6 s.** The driver probe creates a device that is then created again. It runs strictly before the world work and could overlap with it on a thread.
5. **Procedural terrain placeholder tiles** (`make_placeholder_tile`, `cellular` / `vnoise`) generated at first frame: about 1 s. The result is deterministic and could be baked at build time.
6. **D3D12 pipeline creation on the main thread** at first use (`GraphicsPipeline::get` -> `D3D12_CreateGraphicsPipeline`): about 1 s of the first frame, with no persistent cache. The DXBC blobs are precompiled in `shaders\*.ushb`, so **runtime shader compilation (glslang / shaderc) is NOT a startup cost**. The terrain, sky and water fragment blobs are large (1 MB, 677 KB, 242 KB) and the driver compiles them to native code.
7. Smaller: creature mesh bake `creature_cel` / `bake_stickman` / `u03` (about 0.4 s); `load_terrain_set` (about 0.3 s); prop-library JSON (about 1 s in the player slice); SDL gamepad init (0.34 s).

**Rejected or negligible:**
* JSON parsing of data: only a small share, mostly the prop library.
* WAV / JPG decode: audio open is 0.1 s.
* Package SHA verification: not in the startup path.
* Public-IP lookup: none found.
* Net setup: socket setup is instant.
* Window creation, exe load: under 0.1 s.
* Defender: costs about 1.3 s on a fresh exe's first run only, not measurable otherwise.

## Fixes, ranked by saving per effort (loaded-machine seconds)

| # | Fix | Effort | Saving | Helps |
|---|---|---|---|---|
| 1 | `KnobRegistry::define`: append, then sort / index lazily once (or `unordered_map` index plus a deferred sort flag) | one function, tiny | about 6-7 s | player, Studio, every test run |
| 2 | Skip the default movement lab when `player` is set (go straight to the match) | small | 0.5-0.7 s | player, W218 lean release |
| 3 | Generate arena / twin-island content once and share it between sim, `lat_cache` and `make_flipped_set`; run it on worker threads while the GPU device is created | medium | 3-4 s | both |
| 4 | Create the GPU device on a thread, overlapping with knob / world setup; avoid the double device probe if SDL allows it | small-medium | 1.5-2 s | both |
| 5 | Bake placeholder terrain tiles and the prop collision JSON at build / package time (binary) | medium | 1-2 s | both |
| 6 | Create pipelines on worker threads or in a warm-up pass behind the menu; consider a D3D12 pipeline-library cache | medium | 0.5-1 s | both |
| 7 | Defer gamepad init (`SDL_INIT_GAMEPAD`) and creature bake | small | 0.3-0.6 s | both |
| 8 | Host launcher firewall scan (already assigned) | | up to 8.9 s before exe | host only |

## Projected startup after the fixes

Fixes 1, 2 and 4 alone are cheap and take the loaded 16-17 s to about 8-9 s. Adding 3, 5 and 6 leaves about 4-5 s on this loaded machine, with the net match build as the main remainder.
On an unloaded machine the same work is roughly half: **about 2-2.5 s to the player menu / connect, and about 2 s to the Studio's first frame**. Beyond that, a pre-built world cache is what would approach "almost instant".

Caveats: sampler time-slicing assumes a uniform sample rate, so per-phase seconds are +/-20 %. The `TP` timestamps are exact and the sampler shares are not. All figures are from a heavily loaded machine.
