# Task Log: RUN-20261004-0439 - Creature 03 Pass 8

**Created:** 2026-10-04 04:39 UTC+02:00
**Status:** Paused — reconciled baseline gate failed; owner requested save and stop
**Working Directory:** `C:\programmieren\zencrifice\zhaozhou\runs\CLAUDE-RUNS\RUN-20261004-0439-creature-03-pass8`
**Implementation Tree:** `C:\programmieren\zencrifice\_lanes\upheaval-coord`
**Branch:** `lab/creature-03-pass8` from accepted/pushed NET1 main `019fdf07`

---

## Objective

Complete Creature 03 Pass 8 from W164, including W175's non-dithered attack sweep, through the established art, test, render, review, encode and finished-pass publication pipeline.

---

## Progress Timeline

### 2026-10-04 04:39 UTC+02:00 - Task Started

- Generated dedicated Creature 03 run `RUN-20261004-0439` after NET1 was accepted, integrated and pushed.
- The five requested tester package pairs were generated first from clean integrated commit `019fdf07`; ten ZIPs and five package receipts remain local under `dist/net-demo-20261004-final/`. Nothing was uploaded. `PACKAGE-INDEX.txt` records paths, package IDs, sizes and SHA-256 digests without copying authentication capabilities.
- Created clean branch `lab/creature-03-pass8` at integrated main.
- Started three independent read-only recons: owner directions/acceptance, implementation/knobs/tests, and established render/evidence/publish pipeline. No code or art authoring begins before their handoff and the required Fable architecture pass.

### 2026-10-04 - Owner-direction recon completed

- The first recon established that Pass 8 is a cumulative correction pass, not a redesign. Its exact scope includes dual normal/O-leg modes with continuous prism-face transitions; removal of the still-visible eyebrow read; closed and progressive crescent-mouth correction; preserving the accepted smooth W175 sweep and adding it to Pirouette; continuous gem-color evolution; broader whole-body acting/combat clips; matched front/side sheet outlines and the two-stilt side O silhouette; deeper mosaic relief; restored black earring; a softer, deeper, continuously lit gem mane; and surface-stable named-control crayon marbling with an OFF judge option.
- Critical baseline hazard: current NET1/main exposes stale Creature 03 state. Published Pass 7 source/media/QA and Direction 8 live on `lab/gilt`; reconcile that authoritative baseline with current main before any Pass 8 authoring. Implementing directly on stale Pass 4 assets is forbidden.
- Required evidence is moving and comparative: matched sheet plates and overlays, Pass 2/3 comparisons, eyebrow and earring crops, closed plus three opening stages, both knee modes and transitions, every-frame sheets for every clip, sweep/Pirouette proof, gameplay+HD mane orbits, before/after against Pass 7, 240p marbling motion, HD material checks, day/night and whole-bank review.
- Creature name, soul cost, final normal/special assignment, selection policy and combat/balance numbers remain owner decisions. Do not canonize proposals.

### 2026-10-04 - Implementation recon pinned authoritative baseline

- Current Pass 8 branch `ded87c98` is confirmed stale for Creature 03 (196 commits on current side / 38 on `lab/gilt`, merge-base `1e584b37`). Authoritative production source is `a838414e`; QA handoff `61eee889` plus selection `3e58be51`; published Pass 7 evidence/card `081f428c`; Direction 8 history continues through `c82e9bdd`. W175's smooth smear is `603cdaa8`.
- Baseline integration must reconcile the accepted tree/specific commits, not blindly replay merge history. The architect must define this before implementation.
- Minimal production map after reconciliation: `u03_pose.h` for dual knees/stable roll, `u03_clips.h` for mode assignments/transitions/acting/mouth/Pirouette smear/events, `u03_art.h` and `u03_model.h` for mouth/earring/mane, page/GPU shader path for palette/gem response/marbling, `data/creatures/u03.creature.json` for normal/special sheet, and `creature_look.cpp` for comparison switches.
- Extend focused `test_u03_ground`, `test_u03_material`, and `test_u03_combat`, plus judges for knee blend, mouth stages, gem/mane progression, marbling and normal-vs-special behavior. Preserve W175's established premultiplied-alpha/no-depth-write blended class-6 path and its screen-door negative control; Pirouette should reuse `Frame.smear_pm`, not reopen the shared pipeline.
- Accepted Pass 7 source gates at `a838414e`: material Vulkan 178/0, D3D12 175/0; ground 12,778/0; combat 298/0; judge 1,799/0; selection 167/167; bank 44/44 `bad:none`. These are baseline facts, not substitutes for Pass 8 moving visual review.

- `lab/creature-03-pass8` is clean at pushed `807f0fb9`; ancestry checks for `a838414e`, `081f428c`, and `c82e9bdd` remain false, so this line is still intentionally build/render-blocked pending baseline reconciliation.
- Updated W164's durable ledger status from stale `PASS 8 QUEUED` to `PASS 8 ACTIVE`; no completion claim was made.

- The architect's baseline recommendation is a bounded path-materialization commit from accepted source `a838414e`, not a merge/cherry-pick of the 30-commit Pass 5–7 chain or publication merges. Import only Creature 03 source/engine/shared-material diagnostics/tests/goldens/judges/tools whose current versions still equal merge base `1e584b37`; verify every imported path byte-for-byte against `a838414e`. Preserve the post-NET1 ledger/site/runs and inspect any shared-renderer conflict three-way rather than taking either tree wholesale.
- Provenance follows in separate bounded commits: final `PASS-7-REVIEW-QA.md` from `3e58be51`; Direction 8 only from `c82e9bdd`; C03 card/media/archive-p6 only from `081f428c`, followed by regenerated `website/public/index.html`. The first independent gate is a clean full rebuild and reproduction of the accepted Pass 7 focused totals plus bank 44/44 before any Pass 8 art edit.
- Awaiting the architect's exact path list and final staged implementer brief; no production changes have begun.

### 2026-10-04 - Architecture complete; accepted baseline materialized

- The Opus fallback architecture completed with an exact reconciliation map and staged single-implementer brief. Fable remained unavailable because its configured backend model ID was rejected before execution; the required architecture stage was not skipped.
- From clean pushed foundation `3e085dfd`, materialized 49 exact accepted Pass 7 paths from `a838414e` after proving each path still matched merge base `1e584b37` on current main. Every restored blob was hash-checked against the authority. Committed locally as `02e17c69`; no Pass 8 art change is in that commit.
- Restored final `PASS-7-REVIEW-QA.md` from `3e58be51`, Direction 8 from `c82e9bdd`, and 131 exact published U03 media paths plus only the U03 manifest object from `081f428c`. Regenerated `website/public/index.html`; `checkmedia` passed 1,985/1,985 and `checkarchive` passed. `checkfresh` correctly refused because the coordination lane has no scratch-reel generation yet; freshness will be established by the new clean bank, not waived for final publication.
- The published manifest referenced 35 ignored WebMs not present in Git. Copied those exact files from the accepted Pass 7 evidence lane into the coordination lane so assembly/decoding could exercise the real package; nothing was uploaded.
- Corrected durable W175 status to accepted `603cdaa8`, while preserving W164/W214/W216 current-main state. Committed locally as `2c308c71`.
- Configured fresh reconciled build `build/u03-p8-baseline`. Created detached oracle lane `upheaval-u03-p7-oracle` at exact `a838414e`; its first configure spent the command budget bootstrapping pinned SDL, then completed cleanly once the prerequisite existed. Both full builds are active in separate build trees; no CTest has started.

- Reconciled fresh build completed successfully. The first D3D12 material invocation failed only because the native test inherited the zencrifice parent as CWD and therefore looked for data/goldens in the wrong repository; rerunning from an explicit repository working directory produced the expected `175/0`.
- Reconciled direct gates now green: D3D12 material `175/0`, ground `12,778/0`, combat `298/0`, current judge superset `1,827/0` (28 additions over Pass 7, as expected from current main).
- Frozen `a838414e` oracle full build completed. Its direct gates reproduce exactly: D3D12 material `175/0`, ground `12,778/0`, combat `298/0`, historical judge `1,799/0`.
- The owner's frozen Studio is still running from `upheaval-play-7b9eee64`. It was identified only by full command line and remains untouched. Vulkan material gates are deferred while it is active because the known NVIDIA reset path can affect every GPU process; this is not a waiver.
- Current selected gate is active in the reconciled build tree. No concurrent CTest is running in that tree.

- While the long selected suite runs, inspected the accepted Pass 7 HD/face evidence directly against both concept sheets. The remaining false eyebrow is visually the heavy upper edge of each proud lid (the front plate reads as two hanging black bars); the forehead volume is separate. The closed dark aperture visibly extends sideways beyond the white lip. Exact side collapses both O legs into one needle. The current ear treatment reads as a horizontal black stub rather than the concept's single round dot. The mane is substantially more neon/smooth-ball than the softer crayon mosaic sheet. These are looked-at observations for the Stage A/C ablation and authoring loop, not measurement-derived values.

### 2026-10-04 - Pipeline recon completed; architecture fallback started

- Shipping pipeline is Upheaval-native. After baseline reconciliation and implementation: freeze one clean commit, configure/build from PowerShell, record executable mtime+MD5, run focused `u03|creature|judge` selection and explicit ground/combat/D3D12-material/judge controls, then one frozen `tools/creature/u03_bank.py --hd` shipping bank at fresh `build/u03/p8-bank`.
- Bank acceptance requires explicit subject registration, exact frame counts, every-frame sheets, matched sheet plates, front/side/back/three-quarter/HD, day/night, whole-creature and mane orbits, slow color turn, four mouth states, both knee modes/transitions, side O silhouette, Pirouette sweep, distinct proposed attacks, trajectory plots, 3D probes, marbling on/off and default-shadow evidence. Pass 7 comparison bank is `upheaval-gilt/build/u03/p7qa-bank2` bound to `a838414e` and renderer MD5 `fe84062090a6eafca43ee80d04c729a3`.
- Explicit subject lists feed `website/tools/tovideo.py`; `website/creatures.json` is source of truth and generated `website/public/index.html` is not hand-authored. Finished-pass deployment is only after review+QA via `website/deploy.ps1 -Project upheaval -Branch main`, with noninteractive credentials confirmed.
- The required Fable architect was launched first, but the agent backend rejected its configured `claude-fable-5-1` model before reading any task data (HTTP 400). This is an unavailable tool, not a skipped architecture stage. Started the documented Opus architecture fallback with the complete two-recon handoff; implementation remains blocked until it returns.
- Disk preflight shows approximately 512 GB free. The owner Studio remains strictly out of scope; re-identify any process by full command line, never image name, before GPU work. Avoid Vulkan while the owner Studio is active; D3D12 is the default gate.

### 2026-10-04 - Paused after reconciled selected-suite failure

- The existing reconciled-baseline shell completed all `258/258` selected tests in 5,310.09 seconds and exited 8: `254` passed and `4` failed.
- Failures were `net_present_bridge` and `net_present_lockstep`, both Windows exception `0xc0000374` (heap corruption), plus `net_pkg_policy` and `studio_judge_direct3d12` reporting ordinary test failure. Exact output remains in `build/u03-p8-baseline/Testing/Temporary/LastTest.log` and the captured shell log at `tasks/b4np7irpy.output` in the session temp directory.
- No retry, diagnosis, rebuild, render, Vulkan run, Pass 8 production edit, agent launch, upload or publication was started after the owner requested that the current shell be allowed to finish and progress then be saved.
- The baseline is therefore **not green** and Pass 8 implementation remains blocked. Coordination branch state remains local head `8d87fec8`, three commits ahead of `origin/lab/creature-03-pass8`; the five NET1 tester package pairs remain local at `dist/net-demo-20261004-final/` and were not uploaded.
- Resume point, only when requested: inspect the four recorded failures and reproduce them in isolation before deciding whether the reconciled baseline is defective or the parallel run exposed independent/flaky failures.

---

## Subagent Spawns

| Purpose | Status | Output disposition |
|---|---|---|
| W164/owner-direction/Pass 8 acceptance recon | Complete | Fed architect and log |
| Current Creature 03 implementation, controls and tests recon | Complete | Fed architect and log |
| Build/render/evidence/encode/publish pipeline recon | Complete | Exact final handoff received |
| Fable architecture pass | Fable unavailable; Opus fallback complete | Exact reconciliation and staged brief recorded |
| Reviewer + QA | Pending implementation | Must inspect real motion evidence |

---

## Files Created

- `SPEC_v1.md`
- `TASK_LOG.md`
- Local non-git package index: `C:\programmieren\zencrifice\_lanes\upheaval-coord\dist\net-demo-20261004-final\PACKAGE-INDEX.txt`

---

## Decisions Made

- W173/NET1 is complete; Creature 03 is now the sole ordered implementation priority before Easy Docket work.
- Use the existing creature pipeline and named controls. No measurement-derived art values and no acceptance from sparse stills.
- Publish only when the whole pass is finished and worth owner review, under the standing bestiary authorization.

---

## Next Steps

1. Receive and reconcile the three read-only recons.
2. Run the required Fable architecture pass against their exact handoff.
3. Implement the bounded pass in an isolated lane or this clean branch, then run focused controls.
4. Render, inspect, adjust by eye, encode, independently review/QA, and publish the finished pass.
5. Only after completion move to the Easy Docket in its documented order.

---

## Implementation lane log (Creature 03 agent, 2026-10-04 evening)

- 18:5x Lane `_lanes\upheaval-c03-pass8`, branch `lab/c03-pass8-impl`. Merged origin/main as f703791a: ledger conflict resolved by taking main and re-applying this branch's W164/W175/W216 rows (net 3-line diff vs main). u03 source/test/tool blobs equal a838414e. Shared GPU/look files carry only main's NET1FIX team-colour change.
- 18:54 Fresh `cmake --preset release` + `cmake --build build\release -j 10` started (logs in lane `build\p8logs\`). Baseline gate (arch §2) follows before any production edit.

### Stage A (face) -- evidence under lane build\p8work\
- Brow ablation (build\p8work\brow\brow_ablation_plate.png): arm 2 lid hidden REMOVES the brow; arm 3 undercut removed does not; arm 4 gold.facet_dark=0 only softens. Source = the pass-7 lid plate (176 mm, parked above the eye). Fix: ROLLING lid (u03_art.h kLidRoll + kLidTopOverMm/kLidRollHalfHMm/kLidRollProudMm; u03.h roll_lids: top edge on kBSkull, centre half/half, bottom on the lid bone). p7_vs_p8_face.png: brow gone.
- kLidRollProudMm by eye: 32/40 let the SHUT eye poke through (face flares below the bind; mouth\lid_proud_cmp.png with new --face-test lid=PM); 50 covers both. Partial lid (stance ~330) reads as a heavy lid, its inner side wall a small dark tick (lid50_partial.png) -- accepted as the lid's edge.
- Joker slit root cause: loft_head's radius-window match caught the mouth lens tip ring (y~167-170, row 170) and flung it to the face corners (dark verts z +-643). Pass 7 had the same collision. Fix: kLoftExactCorners (match within 3 mm of the row's six exact corners). Dark lens now z +-272.
- Crescent mouth (kMouthCrescent; u03.h shape_mouth): half-lens lips meeting on one line, lower lip/interior blended jaw->head by |z| (full to 120, smoothstep to 0 at 262). Plates: mouth\plate_hi.png (p7 control, closed, 600/1200/2000, rigid control), plate_240p_x2.png, talk_sheet.png (every half-key, 172) + talk_bad_x3.png (suspects = jaw silhouette edge, not a slit).
- death_shatter regression found by contact sheet (mouth\shatter_sheet.png: long rods from the flying cap = rolled lid stretched skull<->lid bone; a spike off the mouth = blended jaw). Fix (u03_art.h kShatterLidsRideSkull, kShatterJawStays; u03_pose.h place_debris riders): lids ride the cap, jaw stays agape on the remnant. shatter2_sheet.png / shatter2_hi.png clean. u03.cpp vertex_loose now uses shatter_frees (the staying jaw is judged with the body).
- Committed probe creatures::u03_mouth_probe + test_u03_ground section 14: p7 control overhang 643 vs 261 (fires), rigid control corners 138 mm (fires), shipped overhang 272/261, corners 0 mm at 600/1200/2000/2600 cd, centre drop 36/69/111/142 mm, shoulder 5/10/17/22.
- p8dev gates: u03_ground 12794/0, u03_combat 298/0, u03_material D3D12 175/0.

### Baseline gate (arch §2) -- the merged tree, build\release (19:20)
- test-select (build\p8logs\base_select.log): 281/285, 5745 s. FAILED: aim2, net_pkg_policy (release-only, expected), lean_payload_smoke, studio_judge_direct3d12 (721 s). None is a u03 test; all four are BASELINE facts of the merged main, recorded before any Stage B edit.

### Stage B (the knees) -- uncommitted until the plates are looked at
- Two templates, no mode bit (u03_pose.h kKneeOrd*/kKneeO*; set_pole_concept_o). The default pole is resolved BEFORE the lerp (lerp_leg), so a zero-pole key blends toward the O continuously: endpoint probe 9 mm in the first 1/64 (post-lerp sentinel 915 mm).
- The leg frame (solve_leg): a REFERENCE LEG (same hip->tip line bent toward kFrameRefPole, outward + 0.3 up) gives pass 7's hinge-law frame; the real thigh = its shortest-rotation transport; the shin = the thigh's frame transported by the knee bend. Refused on the way, by the flip gate: per-segment transport from the bind -Y (singular pointing UP: the fall's windmill, 16-36 flips) and a frame square to the root's side axis (singular pointing SIDEWAYS: sweep/arrive, 30 fallbacks, tip error 798 mm).
- The fall's kick pole now LEADS the kick (the circle's tangent) instead of running along the leg.
- sheet_o clip (slot 33, 120 keys) and o_windows (sheet_o 14..108; knockdown 15..39, getup 0..38, death heap, shattered stumps -- the heap rule).
- Witness fixes (u03.cpp u03_knee_flips), each with its reason in the source: (1) the roll is compared AFTER carrying last half-key's side axis along the leg's swing -- an ordinary knee's side axis lies in the bend plane, so hit_floor's fast fold read as 2 flips; (2) the witness stands down once Frame::debris_ms > 0 -- death_shatter's shins are flying pieces (kDebrisBones) and their tumble read as 1 flip. Pole experiments on the drop key changed NOTHING after key 20 (identical dots), which is what exposed (2).
- O-like (gate 12) now also requires out > 0.5 x the whole 3D offset: the fall's knees kicked UP with a little out were flail, not the O. getup declared not-stance-started (it starts from the heap).
- Gates p8dev: u03_ground 13529/0 (pass-3 death control on pass-7 rig still fires 2; flips baseline ratcheted sweep2 1 -> 0), u03_combat 298/0. Roll at stance 1.80 deg, through the sheet_o swing 1.80 deg (hinge control 82.9). Transport 0 fallbacks, margin 0.055 (a crouch knee folded ~160 deg; threshold 0.03).
- Next: before/after bank subsets (build\p8bank_before vs build\p8bank_b1) and stance/sheet_o plates against Front.jpg/Side.jpg, LOOKED at before the commit.

### Stage B committed dfcbc58e; O tuned by eye
- sheet_o f62 plates (build\p8work\plates\sheeto_f62 -> sheeto_f62_d1000b): at diag 520 the side stilts merged into one needle and the front bow was wide. kKneeODiagMm 520 -> 1000, kSheetOSinkMm 90 -> 260: the side now shows far knee back / near knee forward meeting low, as Side.jpg; front still "( )". Gates 13529/0, 298/0.
- Before/after zooms build\p8work\pairs\u03-strut-zoom.png, u03-getup-zoom.png: strut on forward knees (owner 8 section 1), getup heap -> ordinary knees.
- Lesson: the p8dev exe was locked by a running bank render -> link "Permission denied" (BUILD_RC=1) and the first plates ran the OLD exe. Checked RC before looking; re-rendered after the bank finished.

### Stage C -- matched-view likeness (arch §5; owner direction 8 §9/§10) -- commits 1d923c9b, fb350511
- Earring (§9): one distinct head-bound part per cheek (earring_r/_l, a flattened 4-ring dome in the dark tile), replacing
  the ear stubs. Knobs kEarring* in u03_art.h; kEarring=false restores the stubs. Matched crops: build\p8work\stagec\ear0..3.png.
- Palette (§10): soft(pass8, pass7) per colour behind kSoftPalette. Values chosen by eye in the plates. The scan-sample bias is in
  the comment (sample_hues.py). At 240p (build\p8work\pairs\u03-orbit240-zoom.png) the mane stays pink on grass, not grey-white,
  with dark/light facets separated; the leg blues are still two values.
- Relief (§10 hills and valleys): kFacetValleyPm, FacetLobe rows, kFacetLobePm, kFacetLobeInsetMm. v1 was a flame crest; v3 was a
  doubled midline crest plus an onion back (the clock-600 lobe and its mirror nearly coincide -- LESSON: a lobe meant for the midline
  goes on clock 0 exactly). v4 (shipped) has three scalloped skyline crowns wide in clock, a back-low bulge and a low front crown.
  Plates: build\p8work\mane_p7 (before), mane_p8 (v3), mane_p8d (v4), front head pair pairs\u03-front-head-c1-c2.png.
- Orbit: build\p8work\orbit_c\orbit.png (12 yaws, pass 7 release vs pass 8, HD + 240p bank cam, D3D12; script orbit.py).
- Controls: one build with every Stage C lever at its control value -> build\p8work\mane_ctl\mane.png returns pass 7's mane; front
  plates in plates\stance_ctl. The levers are live. Knobs restored (stagec_ctl.py on); gates were rerun on the shipped build.
- Known, inherited: from the FRONT the mane still shows beside the mask's upper half (pass 7 did too: the mask is narrower than the
  front rings). Not chased in Stage C; a coordinator/owner look.
- Instrument re-aims in test_u03_material (not loosened): section 10 now uses a box slanted along the forward-knee leg from y 110
  (the chin's dark rim had sat in band 0: the flat control's spread was 0.576, all of it chin); 10b starts at y 120. Shipped/flat
  spread is 0.216/0.043, against pass 7's 0.22/0.05. The D3D12 pass-5 golden was refreshed twice (deliberate, mesh changed); old pair
  build\p8work\pairs\u03-pass5-golden-refresh.png.
- STALE, needs Vulkan (not run here: the hard rule): the Vulkan pass-5 golden (tools/creature/u03_pass5_golden.py) and the pass-3
  reversal golden (u03_reversal_golden.py) must be re-run on Vulkan for the new mesh. u03_material_vulkan will fail section 5/9
  until then.
- Gates on the shipped build: ground 13529/0, combat 298/0, material D3D12 175/0.
- Tool trap: u03_maneplate.py has no --help; `--help` rendered into a folder named --help (moved aside to build\p8work\stray-help-render).

### Stage D -- crayon marbling and the gem fire's continuity (arch section 6; owner direction 8 section 11) -- commit 130c8063
- Crayon (creature_cel.frag crayon_marble): a pressure swell plus a stroke grain with paper gaps, in BIND space. The stroke follows
  the form per facet (leg axis on stilts, around the snout on the head), then is turned crayon.direction off that line. The grain
  fades by its own screen rate. There is a hue drift, and gold takes a 0.6 share. Knobs creature.crayon.* (11) in MetalGemLook;
  uniforms u_crayon/2/3 at the END.
- Gem fire: gem.fire_cont 1 = a smooth sweep with the view instead of a re-deal in view bins.
- Evidence (creature/Unnamed03/pass8/stage-d + full-colour originals in the lane's build/p8work):
  - OFF exact 12/12 at 0 px vs the pre-D build, re-run on a wholly fresh build/p8f; positive control 223152 px.
  - Every control moves its crop (controls.png).
  - Attachment ratio 2.73 (bind 0.644 vs camera-planted 1.761, attach.png).
  - Fire step pixels per turn: continuous 7/73 vs binned 1452/1758 (orbit_continuity.png).
  - 240p orbits: +1.75/+1.57 levels per tick, worst +3.6; webms in build/p8work/sd_orbit240 (too big for git).
- LESSON (instrument): the first orbit metric (per-tick mean change, neighbourhood spikes) could not separate the fire from shared
  motion. Noon and night gave identical spike lists, driven by geometry events. The STEP-PIXEL count is the instrument that works:
  a still pixel, quiet, then a jump over 40, then quiet.
- LESSON (gates): three old CONTROLS in test_u03_material broke because the crayon legitimately adds what they measure (flat-leg
  spread, 10b band, hue gate). The hue gate counted facet BORDERS only, since each facet has its own stroke frame
  (huegate_borders.png). Those controls now run with the crayon off; shipped frames keep it on. The pass-5 golden is UNREFRESHED.
- Gates D3D12: u03_material 199/0, u03_ground, u03_combat, gpu_creature_lab, gpu_creature_lod, creature_lab, creature_lod,
  creature_source and judge all pass. Vulkan not run (driver reset rule): its OFF exactness and goldens are unverified.
- Judge: u03_crayon_marbling (off/authored/hatched/bold/soft/gold_full), u03_fire_continuity (binned/continuous).
- Next: Stage E (Pirouette smear keys in clip_sweep2 only, plus a smear golden).

### Stage E -- Pirouette swoosh (arch section 7) -- STOPPED at a section 13 condition
- Authored the smear_pm envelope in clip_sweep2 only (pirouette_smear_pm, knobs kPirouetteSmear*). It is hidden to key 21,
  opens over the snap, stays full through the spin, collapses at stop-2/stop+2 like the accepted sweep, and is hidden in the
  recovery.
- LOOKED (side, top pitch 60, 240p reel; every half-key): the right sector trails the thrown leg correctly, but the annulus is
  ONE bone with TWO sectors (one per sweep blade). The left one sweeps a pale wedge with no leg in it, and it is obvious at 240p
  (stage-e/phantom_240p_h52_2x.png).
  smear_pm cannot hide one sector. A fix needs model work (a second smear bone, a one-sided winding or a per-sector scale),
  which section 7 closes, so this is a stop condition.
- Shipped OFF (kPirouetteSmearOn = false):
  - sweep2 is 0 px vs the stage-D build (180 HD + 180 240p frames);
  - the accepted sweep is 0 px (194 frames), with the envelope on and off.
  No smear golden was added (nothing ships).
- MISTAKE: ctest -R "u03_(material|combat)" matched u03_material_vulkan, and it RAN (17 s). There was no display-driver event in
  the System log. It failed two goldens: the section 5 pass3 reversal golden (124279 px) and the section 9 pass-5 golden.
  Both Vulkan PNGs were last written at 02e17c69 (the pass 7 baseline). Stage C changed the mesh and refreshed only the
  direct3d12 pass-5 golden, so the Vulkan goldens are STALE since stage C, not a stage D OFF defect. They need a Vulkan-capable
  refresh by the coordinator. Use exact test names from now on.
- Not advancing to stage F (section 13: stop the current stage before advancing). Waiting on the coordinator.

## 2026-10-05 -- Stage E finished (second smear bone), Stage F authored

**Correction to my own earlier "32/32 blocker":** it was wrong. The left brow bone (id 11) has had no mesh since pass 7
(kBrowOn = false), so its id was free. It is now kBSmear2 (u03_rig.h): a child of Root at the origin, taken out of
kDebrisBones, added to is_loose_bone. A static_assert in u03_model.h refuses kBrowOn=true until the brow gets its id back.
The annulus is split by U (u03.h split_smear, the cut at U 38 / 166 sits inside the tile's zero-alpha gaps): the right
blade's trail stays on kBSmear and the left's moves to kBSmear2. The knob is u03_art.h kSmearRightOnBone2 = false,
confirmed on the top view: the open sector trails the extended right needle.

* **Constraint 1, proven before any Pirouette authoring:** the sweep drives both bones identically
  (smear2_pm = smear_pm). Fresh build/p8e against build/p8f (the Stage D build): **0 changed px across all 194 frames**
  at HD 960x720 side and at 240p 384x240 reel. The swoosh is in those frames (looked at:
  build/p8work/se/e2_sw_hd.png), so the 0 means something. death_shatter (debris list edited) is also 0 px in all
  180 frames at 240p.
* **Constraint 2:** on the Pirouette only the right bone opens; the left stays at kSmearHiddenPm. kPirouetteSmearOn = true,
  switched on only after I looked at the top and 240p sheets of every spin frame. The empty wedge is gone
  (pass8/stage-e/phantom_before_after_top_h56.png, twobone_pirouette_{top,240p}_sheet.png). Knobs unchanged:
  OpenKey 21, FullPm 1000, StopKeys 2.
* **Constraint 3:** test_u03_material section 12 adds two smear goldens, the sweep at key 40 and the Pirouette at key 27
  (filmed from 16 m): tests/golden/creature_cel/u03-smear-{sweep,pirouette}-480x300-direct3d12.png. Both 0 px. The
  CONTROL is smear.alpha=0, which must differ by more than 1000 px (25690 and 3749). The README entry is added.
* **Constraint 4:** tests are run by exact name only, as
  `ctest -R "^u03_material_direct3d12$|^u03_combat$|^u03_ground$"`. The real names carry the driver suffix, so
  `^u03_material$` matches nothing. All three pass. No Vulkan test was run.
* **OPEN ITEM, for a Vulkan-capable machine:** these Vulkan goldens are stale and were NOT refreshed here.
  * tests/golden/creature_cel/u03-pass3-480x300-vulkan.png (the pass-4 reversal, section 5) and
    u03-pass5-480x300-vulkan.png (section 9) have both been stale since Stage C's mesh change.
  * The new smear goldens have no Vulkan pair yet.
  * So u03_material_vulkan will fail until someone re-runs tools/creature/u03_reversal_golden.py and
    u03_pass5_golden.py, then `--write-smear-goldens`, on a machine where Vulkan does not reset the NVIDIA driver.

**Stage F (arch section 8), first author pass.** Five new slots after kSlotSheetO, each authored by eye and rendered
every frame on the side camera (build/p8work/se/f_*_hd.png). The O flourish also got a top view.
* **idle2** (120-key loop): the needle inspection. The weight goes onto the left stilt and the right knee lifts forward
  (flamingo, ordinary knee). The head turns down to the needle; the blade telescopes out twice to check its edge; a
  jaw tsk-tsk with the crown knit; a flick; a stab replant; then a glance at the viewer.
* **o_flourish** (100 keys): the knee wheel. wheel_pole() swings each pole about its leg: the right knee goes to
  135 degrees and back, then the left. Both then swing into the concept O for two plies, chin and crown up, with the
  fan and the gold. Then home, and a smug nod. The O window is declared (keys 10..88).
* **display** (140 keys): the peacock. It rises 1100 mm on telescoped needles, fans fully, flares the rim and glows.
  It turns its profile each way, rattles (two ripples plus a shiver), and descends with a gracious dip.
* **scurry** (26-key cycle x3, 4.62 m/s): a quick, low-kneed, forward-pitched hurry. The jaw pants, the mane streams
  back, and the hip switches.
* **thrust** (64 keys): the rapier lunge, a VISUAL attack candidate (no events, no combat data). Chamber (red twist,
  angry, hackles), then a 3-key punch with a 2200 mm telescope and a body lunge, a quivering hold, the retract,
  the stab replant and a chin toss. A violent span is declared over the punch.

**Gate fixes, each declared:**
* display's rise was too fast for the mean-step ceiling (5 pops). I eased it over 28 keys with kSmooth instead of kOut.
* idle2's stab now spreads over 9 keys.
* scurry is added to test_u03_ground's kGaitPhase list: its half-key 0 is mid-stride, as with stalk and strut.

Bank rows are added in tools/creature/u03_bank.py.

### 2026-10-05 -- final gate, bank, encodes, handoff
* **Fresh `cmake --preset release` and build at 43204f31** (clean tree): cfg rc 0, build rc 0.
* **The exact u03 trio:** 3/3 pass.
* **test-select** (build/p8work/rel_select.log): 281/284 in 4572 s. FAILED: aim2, lean_payload_smoke and
  studio_judge_direct3d12. All three are baseline facts of merged main, so there is no new failure.
* **The bank:** build/u03/p8-bank. The exe md5 is 5317CC72AA06EBCE1DBB4D7FB0C084C5. 50 subjects, all rc 0 with full
  frame counts. I looked at the scurry follow-cam sheet: the creature stays framed.
* **The encodes:** the u03 scratch-reel frames were moved to build/p8work/p8site so the tracked pass-7 renders stay
  untouched. tovideo sd rc 0 and hd (crf 20) rc 0: 50 webms in build/p8work/p8site/public/renders. Not in git, not
  published.
* **The .rgb purge:** the dry run on the lane found 0 candidates.
* **The handoff:** creature/Unnamed03/PASS-8-FINDINGS.md. It carries the open Vulkan-goldens item. Stage F sheets are
  in pass8/stage-f.
* **The lane** may be deleted only after the coordinator's review and merge.
