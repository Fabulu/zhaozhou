# Task Log: RUN-20261003-1600 - Finish NET1 integrated acceptance

**Created:** 2026-10-03 16:00 UTC+02:00
**Status:** Complete
**Working Directory:** `C:\programmieren\zencrifice\zhaozhou\runs\CLAUDE-RUNS\RUN-20261003-1600-upheaval-net1-integrated-acceptance`
**Coordinator Tree:** `C:\programmieren\zencrifice\_lanes\upheaval-coord`

---

## Objective

Finish all remaining NET1 integrated acceptance at current local main, preserve exact receipts and visual evidence, and produce clean host/join owner ZIPs without pushing or uploading.

---

## Progress Timeline

### 2026-10-03 16:00 UTC+02:00 - Task Started

- Generated Run ID: RUN-20261003-1600.
- Read the root working rules and initialized this required run.
- Recorded the acceptance matrix and hard constraints in `SPEC_v1.md`.
- Next: inspect coordinator git state, then read owner goals/order W173, review queue, and NET1 docs/scripts before executing gates.

### 2026-10-03 16:06 UTC+02:00 - Telemetry schema accepted

- Coordinator tree was clean at `ae71757d`; coordinator then added docs-only W194 and the shared no-soul-looting rule at clean head `d786cb53`.
- Created receipt root `C:\programmieren\zencrifice\_lanes\upheaval-coord\build\net1-integrated\captures\net1-acceptance-ae71757d` (name records the accepted source head; final packaging will record docs-only head `d786cb53`).
- `net_telemetry_roundtrip`, `net_telemetry_schema`, and `net_telemetry_schema_control`: 3/3 passed, RC 0.
- Validator positive control: good report accepted; all six malformed reports refused (missing machine, wrong version, unknown kind, wrong integer type, fractional bytes, incomplete performance block).
- Preserved CTest output and detailed `LastTest.log` in the receipt root.
- D3D12 GPU device/reflection gate completed as the sole CTest invocation: 1/1 passed, RC 0, 1954.09 s; `test_gpu_device` reported 452 checks / 0 failures and compiled all 84 shaders to SPIR-V + DXBC. Its executed `terrain.frag` reflection assertion requires exactly 12 samplers, 0 storage buffers and 2 uniform buffers. Preserved stdout, stderr, detailed `LastTest.log`, and an assertion receipt under the acceptance receipt root.
- Final-head semantic review of the integrated first-parent range found seven acceptance blockers: unauthenticated/unbounded side-channel input, non-expiring UDP peer admission, unauthenticated diagnostics storage, pre-durability completion ACK, package provenance gaps, filename-selected player mode, and presentation-only underside water. Acceptance paused before packaging/W173 closure; repairs proceed in the coordinator-mandated order with fired controls.
- Implemented the first hardening group in the live coordinator tree: session-handshake authentication now propagates through transport wrappers; UDP admits only probe exchanges, bounds/replaces/expires unauthenticated reservations and protects accepted peers; side-channel receive allocations are authorized, aggregate-bounded and expiring; final completion ACK waits for consumer commit; telemetry repeats the authentication check and commits only after collision-safe files plus append-only index are closed successfully.
- Fired positive controls cover pending-peer replacement, pending-peer expiry, unknown-data admission refusal, aggregate transfer refusal, unauthenticated side datagrams/diagnostics, incomplete-transfer expiry, deaf receiver failure, and withholding sender completion before durable commit.
- Focused build (`test_net_udp`, `test_net_telemetry`) passed RC 0 with empty stderr. Direct controls: UDP 86 checks / 0 failures; side channel 63 / 0. Serial affected CTest gate: 8/8 passed in 293.10 s (`net_telemetry_{side,optin,roundtrip,desyncdump,hashes,crashdump,crashcycles}` + `net_udp`). Receipts are under the acceptance root with prefix `03-`.
- Current docs base at commit time was `cabc8822`; W194-W197 and all no-soul/mana/channel addenda are preserved. Committed the isolated hardening group locally as `de064a598502e0231094a7f4112926dc5ef0a9a9` (`[GPT-REVIEW] NET1: harden diagnostics transport`) with the required trailer; tree clean, no push.
- Next: consume the pending read-only review (correct/regate in a follow-up commit if needed), then wait for the coordinator's independent blocker workers rather than starting package/player/water fixes here.

### 2026-10-03 17:32 UTC+02:00 - Broader no-attract baseline and adversarial review

- Started the anchored exact-name broader NET/telemetry gate at clean head `c225943942ac707d93d85c3276a5dd45f6c9168b`: 67 of 513 tests, `-j 1`, with every `attract` and fixed-port/package-process case excluded. Stdout/stderr are redirected under the acceptance receipt root with prefix `05-`; the build tree had no CTest process or checkpoint/temp debris before launch.
- The gate remains active and serial; shared-machine load makes the early lockstep tests slow. At the latest recorded checkpoint, 5/67 had passed and `net_matches_units` was running. No source or build-tree edit is permitted until it finishes and its `LastTest.log` is preserved.
- The final adversarial review found the first terminal-ACK correction necessary but not sufficient. Acceptance blockers now include: known-PeerId endpoint takeover; target-bypass ProbeAck; pre-auth peer expiry after probing stops; receiver-state expiry stranding a transfer; same-connection rejected-outbox churn; durable storage exceeding `give_up_s`; reject value `2` aliasing the legacy boolean completion field; two blind positive controls; terminal-history expiry before sender give-up; split completed/rejected histories exceeding their stated combined bound; and duplicate reject overcount.
- Coordinator directed that the complete review set is blocking. Planned fired controls cover endpoint impersonation, non-target ProbeAck, delayed pre-auth recovery, >65-chunk receiver reset/recovery, delayed durable commit heartbeat, wire-safe reject kind, duplicate-reject accounting, terminal TTL/bound, application-layer authentication recheck, real pre-commit sender polling, and one-attempt-per-connection outbox behavior followed by retry on a fresh connection.
- Package/player, underside-water, final package generation, W173 closure, push, and upload remain deferred.
- Owner added and the coordinator approved the runtime/package identity boundary. Paired package configs/manifests bake `tester_identity` (`displayName`, `safeSlug`, unique `testerId`, pair `packageId`, `buildCommit`, non-circular `payloadManifestHash`) plus the existing pair capability; the host carries the expected join identity/capability. Runtime must parse and bind an immutable authenticated peer identity in the handshake and expose it through NetSession/NetBridge; package generation does not edit those runtime files.
- Host telemetry will route only from authenticated runtime state under the safe tester identity and host-generated `deliverySessionId`. It will write authoritative `host-receipt.json` metadata with tester/package/build/payload identity, receive time, collision suffix, and each stored filename/size/SHA-256; the append-only index mirrors those trusted fields. Blob `report.json` tester/build/match/session claims remain payload only and cannot select a path or index identity. Wrong-name, spoof, collision, and reconnect-delivery controls are required.
- Docs-only owner directions advanced the coordinator head from `c2259439` through `fd85e492`, `9003b94b`, `da83aab7`, and `2d3f2ac6` while the baseline ran; no build input changed. The baseline receipt remains attributed to `c2259439`; source repairs resume from clean head `2d3f2ac6`. W191 explicitly permits no stasis, only a public live-target mark; W198 is explicitly last/backlog; W199/W200 record owner-play Studio state bugs outside this NET1 lane.
- Package-lane field contract is now exact: top-level `tester_identity` in both `launch.json` and `package-manifest.json` carries `displayName`, `safeSlug`, `testerId`, `packageId`, `buildCommit`, `payloadManifestHash`, `terrainText`, `terrainTextSha256`, and secret `authCapability`; HOST `launch.json` additionally carries byte-identical `expected_join_identity` and `tester_reports_root`. Runtime consumes these spellings, authenticates the whole expected identity before admitting the peer, and must never log or persist `authCapability` in reports, receipts, or indexes. `payloadManifestHash` is non-circular over the byte-identical common `game/**` payload only; role launch/config/readme files and `package-manifest.json` are outside it and are instead covered by the manifest's separate per-file archive closure (excluding only the manifest/signature itself). Final ZIP SHA-256 remains external receipt evidence.
- Final fixed-port sequence is pinned from CMake and remains serial after explicit endpoint/process checks: `studio_net_rollback` UDP 27615, `studio_net_lockstep` 27625, `studio_net_diagnostics` 27635, and `studio_net_pkg` 27715.
- Final visual evidence reuses committed instrumentation: `tools/look/net1_sky_strip.py` with `--what days,transit,fronts` at scale 0 and 4; `upheaval-spray-shot --scene crossing --spawn-pitch 6` at 384x240 and 1920x1080; and `tests/studio_net_pkg_test.py --shots ...` for the real unpinned host/join first and settled frames. Inspect both gameplay views directly for horizon/sky, eclipse transit, fronts/weather, crossing water/chasm, readable terrain text, Gold/top joiner and Crimson/underside host.
- Read-only handshake mapping completed. Runtime will use explicit `PackageAuthMode::{kLocalUnpackaged,kPackageRequired}` selected by immutable player mode, not optional JSON. Wire protocol v2 adds optional secret-bearing package authentication to `Hello` and a host-generated 128-bit lowercase-hex `deliverySessionId` to `Welcome`; the public `AuthenticatedPeerIdentity` contains the eight non-secret fields only. Every initial or duplicate `Hello` must pass protocol/build/content plus exact public identity and constant-time capability checks before transport authentication; a bad duplicate neither reauthenticates nor mutates/deauthenticates the stored peer. Player launch parsing is strict/all-or-nothing with exact identity keys, safe bounded values, no secret-bearing parse errors, no fallback to Studio/legacy mode, and a package-contained relative `tester_reports_root`. NetSession/NetBridge expose trusted identity by `PeerId` and immutable delivery ID; telemetry routes only through that mapping. Fired controls include wrong/missing identity, wrong capability, accepted-peer duplicate bypass, no-secret logs/status/config API, unique host delivery IDs, immutable duplicate Welcome, strict path/schema parsing, and package-level mutation controls.

### 2026-10-03 18:29 UTC+02:00 - Broad no-attract baseline accepted

- The exact 67-test serial NET/telemetry selection completed at source head `c225943942ac707d93d85c3276a5dd45f6c9168b`: 67/67 passed, 0 failed, 0 skipped, RC 0, in 3407.88 s. It ran from 17:32 through 18:29 UTC+02:00.
- Preserved stdout, empty stderr, and the detailed 67-entry `LastTest.log` under `C:\programmieren\zencrifice\_lanes\upheaval-coord\build\net1-integrated\captures\net1-acceptance-ae71757d` with prefix `05-broad-net-telemetry`.
- Post-gate release check found no CTest/CMake/Ninja process for this build tree, no `CTestCheckpoint.txt`, and no `LastTest.log.tmp*` debris.
- The coordinator tree is clean at docs-only resume head `2d3f2ac667f74dc7847d5731789687c5433d953d`; no build input changed during the baseline. Source repair resumes from this head.
- Next: land the adversarial UDP/side-channel/outbox fired controls and repairs, then rebuild and rerun the focused serial transport gate.
- A later owner-order docs wave recorded W201 (smooth day/night transitions, very back of docket) and superseded W198's former “last” wording. Reviewed and committed docs-only as `6891ad9c`; the immediate owner clarification that every sun needs its own authored transition profile was committed docs-only as `1d3d8b2f`. NET1 source provenance remains unchanged and the live coordinator tree is clean.

### 2026-10-03 19:06 UTC+02:00 - Fail-first contract review before integration

- Identity/storage created a six-section dedicated target, but five sections were still unconditional placeholders. Required real fired controls for handshake substitution/duplicate Hello, application-layer re-authentication after lower-layer assembly, trusted routing, authoritative receipt/index/LATEST storage, late-publication idempotence, reconnect delivery IDs, max Hello size and secret absence before the lane may complete.
- Early identity API review rejected generic secret-bearing equality/JSON serialization, ordinary bearer comparison, and fake development package identities. The bearer comparison must be constant-time; unpackaged sessions keep the authenticated package map empty; public/status/report APIs expose only the eight non-secret identity fields.
- UDP review found the new endpoint pinning and paused-target expiry/recovery shapes sound, but found that a known-ID ProbeAck was still admitted whenever `connecting_` was false. Required every ProbeAck to be rejected unless actively connecting from the exact target, before any timestamp/address mutation, with a fired refusal counter control. The lane's original specific direction requires unique fixed ports 41781-41788, so they remain and are checked/run serially.
- Package proof schema pinned: `local_wizard` is `{slot,name,colour,face}` from live simulation state; HOST must report `0/Crimson/crimson/underside`, JOIN `1/Gold/gold/top`; top-level `build` equals manifest `build.buildId`; `package_identity` and host-only `authenticated_peer_identity` contain exactly the eight public camelCase identity keys and never the capability.
- Player authority review found hidden-but-installed developer systems: player still called AI, recorder and judge-bench installers, and proof args still allowed generic `--arg ai-test`. Required install-time exclusion of all three systems and removal of generic `--arg`; the e2e remains channel-free through actual Start.bat.
- Package-policy review required stale/tamper controls to use a scratch shadow build rather than mutate the live build, plus fired artifact/role receipt controls, exact 84-shader and 673-common-payload counts, and capability key/value scans across all runtime evidence.
- All four NET1 lanes remain uncommitted and within assigned file ownership; no push/upload or final package generation occurred.

### 2026-10-03 19:16 UTC+02:00 - UDP hardening integrated and accepted

- The coordinator advanced cleanly through two docs-only owner-order commits to `7ad24203`; only `docs/GAME-GOALS.md`, `docs/OWNER-ORDERS-LEDGER.md`, and `docs/GPT-REVIEW-QUEUE.md` changed, so the prior build baseline remained valid.
- Reviewed transport commits `867b84bd` (endpoint pinning, exact-target pre-auth replacement, continued probes) and `bb7c64c6` (reject every ProbeAck outside active exact-target connect). Both carry `[GPT-REVIEW]`, the required trailer, preserved fail-first receipts, and no push.
- Cherry-picked them locally into the one coordinator as `f666b419` and `6836e043`; coordinator tree is clean at `6836e043c70290dc27a4ee5bc077118898c186d4`.
- Verified no coordinator CTest/CMake/Ninja process, no checkpoint/temp debris, and UDP ports 41781-41788 free before the fixed-port unit gate.
- Fresh affected build recompiled `udp_transport.cpp` and `test_net_udp.cpp`, linked `test_net_udp.exe`, RC 0, empty stderr.
- Exact serial `^net_udp$`: 1/1 passed, 119 checks / 0 failures, 26.22 s test time, RC 0, empty stderr. Preserved build output, CTest output and detailed LastTest log under the acceptance receipt root with prefix `06-udp-`.
- Side-channel/outbox remains dirty only in the isolated transport lane; no uncommitted side-channel source was integrated.

### 2026-10-03 20:06 UTC+02:00 - Lane closeout review in progress

- Coordinator subsequently advanced through docs-only E1/owner-order commits to clean head `288b8ba5`; preserve that head when integrating NET1 commits. No NET1 source changed and no push/upload occurred.
- Transport focused side-channel gate passed 262 checks / 0 failures. Its first broader selection was rejected because `upheaval-net-peer.exe` was absent; the lane is building the required peer/Studio executables before rerunning the exact serial no-attract selection.
- Identity/storage review found and assigned fail-closed package startup gaps (`--net` absent and `bench`), LATEST rollback on an older idempotent retry, symlink/non-regular artifact trust, partial index-schema validation, and terminal authentication lifetime. The lifecycle call order confirms the normal quit guard flushes diagnostics before `leave()` invokes `NetSession::end()`; real Bye/timeout may therefore revoke pinned identity and transport authentication without pre-empting the intended flush.
- Package review found that `Magekirbys` produced an uppercase safe slug rejected by the runtime lowercase contract, and that shader verification still compiled from mutable live source paths after snapshot capture. Both fixes and fired controls are assigned; final owner ZIP generation remains forbidden until all lanes are integrated at a clean head.
- Underside-water review accepted the face transforms but required fired production-path controls for face-1 impact, underside crater/fireball melt, face-tagged bore serialization, trigger freeze and harmful-fluid routing. The lane is running focused sections read-only from this coordinator.

### 2026-10-03 20:09 UTC+02:00 - Transport closeout ready for integration

- Coordinator advanced cleanly again to docs-only head `b4fa006b9502eb9335206e4b82e730ba092fa436` for W211. The head commit changes only `docs/GAME-GOALS.md`, `docs/GPT-REVIEW-QUEUE.md`, and `docs/OWNER-ORDERS-LEDGER.md`; preserve it during NET1 integration.
- Package closure audit confirmed that the generator builds one immutable byte-backed common `game/**` entry list for both roles and derives `payloadManifestHash` dynamically from sorted path/size/SHA-256/kind rows. Role launch/config/readme files are excluded from that common closure but covered by the separate archive closure; policy independently pins the current package closure to 673 files and 84 compiler-proven shaders. This is separate from the final 900/900 ordered simulation-state hash proof, which the launched players must emit and compare at runtime.
- Transport produced clean local commits `36180678` (adversarial side-channel/outbox repair) and `d0490728` (receipts), after the two UDP commits already integrated earlier. Focused side-channel reported 263 checks / 0 failures; its 15-execution serial regression passed. `studio_net_diagnostics` stopped at 5/18 on the known package-lane `thank_you_tester` fixture mismatch, not a transport failure; rerun after package integration.
- Production patch review confirmed distinct reject framing, authoritative ACK rewind, durable-consumer heartbeats, absorbing/bounded terminal outcomes, geometry-first validation, and one outbox attempt per connection. No coordinator CTest/CMake/Ninja process was active before integration.
- Cherry-picked only the not-yet-present transport commits onto `b4fa006b`, yielding local coordinator commits `e8cbef63` and `61dc1c52`; the earlier UDP commits were not duplicated. No push.
- The first recorded build command correctly failed RC 1 because it named nonexistent `build/release`; its receipt is retained as `07-transport-build.*`. The corrected configured tree is `build/net1-integrated`.
- Fresh corrected build recompiled side-channel, telemetry, and the telemetry test and linked `test_net_telemetry.exe`: RC 0, empty stderr. Exact serial integrated `^net_telemetry_side$`: 1/1 passed in 29.08 s, 263 checks / 0 failures, with the deaf-receiver positive control firing. Build, CTest, stderr, and detailed LastTest receipts use prefix `07b`/`07c` under the acceptance root.
- Post-gate inspection found no coordinator CTest/CMake/Ninja/test process, no CTest checkpoint/temp debris, and empty CTest stderr. A concurrent owner clarification to W211 was preserved untouched; the coordinator subsequently committed it and is clean at `501c7ad9` with transport commits `e8cbef63`/`61dc1c52` beneath it.
- Coordinator ownership requested a hard hold after this safe boundary. No further coordinator merges, builds, tests, edits, pushes, or uploads will be performed until explicitly released; remaining work continues only in independent assigned lanes and read-only review.

### 2026-10-03 20:31 UTC+02:00 - Underside-water blocking review approved

- Completed the requested read-only review of the isolated underside-water lane without editing, building, or testing it. `git diff --check` was clean; the patch remained limited to the declared 12 production/test files plus its mandatory run receipts.
- Reviewed face/local-coordinate transforms, same-tick wizard event face stamps, independent bottom ice in `q_flip_`, nonzero-datum mirror levels, wake/impact/crater/fireball/harm/trigger routing, face-bearing bore drains and bit-30 backward-compatible encoding, separate hash/cold/hot water blocks, restore-time terrain resynchronization, CMake registration, and all 14 `test_net_falls` sections.
- The controls are independent and visibly exercise mirror-off, wet/dry contours and chasm, liquid-vs-ice creature support, top-ice leakage with no bottom water, independently authored bottom ice, unknown trigger IDs, opposite-face effects/spells, benign-fluid harm, cross-face body-index aliasing, cold/hot block omission, replay mutation, and delayed rollback.
- Disposition sent to the lane: no blocking finding; authorized a local `[GPT-REVIEW]` commit with the required trailer, no push. The live coordinator remains untouched and held at `501c7ad9`.

### 2026-10-03 20:34 UTC+02:00 - External first-frame gap assigned

- The read-only capture-tool search confirmed that no existing committed tool externally maps the real packaged JOIN process to its HWND and retains the actual first presented gameplay frame without `UPH_PLAYER_TEST`, `--studio-live`, or AI named-pipe commands. Existing package/Studio shot paths are hidden test-channel captures and therefore cannot satisfy final visual acceptance.
- HOST and JOIN share the same tester-based title, so title-only capture is unsound. The committed tool must select JOIN from its extraction/config path and PID, map that PID to its top-level HWND, begin recording before the gameplay transition, retain the first presented gameplay frame, and prove real decoded/rendered 1920×1080 output plus exactly one gameplay view per process.
- Coordinator assigned this residual to isolated `lab/net1-window-capture` at coordinator head `188b5145`. A briefly queued package-lane request was immediately retracted before work began. Do not duplicate. Final integrated acceptance must exercise the resulting recorder against actual HOST/JOIN `Start.bat` packages at 384×240 and 1920×1080.
- Coordinator remains held for this session; no coordinator operation was performed.

### 2026-10-03 20:46 UTC+02:00 - Integrated underside-water primary gate accepted

- Coordinator integrated reviewed underside-water commit `058552fd` as `292ae73e` atop `188b5145` and released only affected-target rebuild plus the exact water gates. Preflight found a clean coordinator, no coordinator-build CTest/CMake/Ninja/test process, no checkpoint/temp debris, fixed ports 27615/27625/27635/27715 free, and only an unrelated CTest in the isolated package lane.
- The pre-build CTest graph exposed only the five old water sections, proving it stale. The affected build therefore regenerated CMake and recompiled all struct-layout consumers plus `test_net_falls`, `test_water`, `test_net_lockstep`, `test_net_hot_snapshot`, `test_net_rollback`, `test_aim2`, `test_fluids`, and `test_bore`. Build RC 0, empty stderr; receipts use prefix `08-water-build` under the acceptance root.
- The regenerated graph exposed the exact 14 named `net_falls_{source,faces,interaction,ice,datum,triggers,effects,fireball,harm,bore_water,chasm,dry,exact,cores}` sections. Serial CTest passed 14/14 in 373.75 s, RC 0, empty stderr, with 273 assertions / 0 failures in retained `LastTest.log` and every named planted control firing.
- Post-suite check found no coordinator-build CTest or checkpoint/temp debris. The exact nine-test no-attract regression was launched alone in this build tree with explicit `-j 1`; no source edit, merge, push/upload, attract, fixed-port test, or package generation occurred.

### 2026-10-03 20:58 UTC+02:00 - Integrated underside-water regression accepted

- The exact serial no-attract selection `^(water|aim2|fluids|bore|net_hot_controls|net_hot_roundtrip_twin|net_lockstep_units|net_rb_twin|net_rb_lanes)$` passed 9/9 in 632.48 s, CTest RC 0, empty stderr. The retained `LastTest.log` reports 1,781 checks / 0 failures across all nine executions; hot-snapshot omission controls, rollback/resimulation, underside lanes, aim routing, fluids, and bore all executed.
- Receipts are `08b-water-regressions-ctest.{stdout,stderr,status}.txt` and `08b-water-regressions-LastTest.log` under the acceptance receipt root. The run was 2026-10-03 20:47:08.9336903 through 20:57:41.4492789 UTC+02:00.
- During the boundary, the coordinator advanced from water source commit `292ae73e` to direct child `943c0337` (`[GPT-REVIEW] Add creature combat arena docket`). That intervening commit changes only `docs/GAME-GOALS.md`, `docs/GPT-REVIEW-QUEUE.md`, and `docs/OWNER-ORDERS-LEDGER.md`; an explicit diff over `CMakeLists.txt`, `src`, `tests`, `data`, and `tools` is empty, so the 20:38 relinked executables remain fresh for the tested source closure. The coordinator is clean at `943c0337`.
- Final postflight found zero coordinator-build CTest processes, no `CTestCheckpoint.txt`, and no `LastTest.log.tmp*`. One unrelated CTest (PID 26712) belongs to `upheaval-easy-water-spells\build\release`; it was identified from its full command line and left untouched.
- The released water work is complete: integrated primary gate 14/14 (273 assertions) plus regression 9/9 (1,781 checks), all with zero failures. No additional coordinator operation is authorized or started; await a new explicit release.

### 2026-10-03 21:04 UTC+02:00 - NET1 agent exception and active closeout

- Owner explicitly released NET1 from the no-new-agent restriction: use additional agents if NET1 needs them. Do not duplicate an active lane; coordinator still owns serial integration and acceptance.
- Active NET1 coverage currently includes transport repair, identity/storage repair, package hardening, the Windows-native visible-player recorder, capture manifest mapping/pure-core tests, and telemetry/store review. No replacement was needed at this checkpoint.
- Relayed the exact hardened package contract to the capture implementation: host and join launch-key spellings, exact nine-field `tester_identity`, and exact `archiveEntries` row fields. The recorder must reject legacy/ambiguous packages rather than infer provenance from `version.txt`.
- Independent review found one new package-harness blocker: the persistent `git cat-file` reader redirects stderr but does not drain it until shutdown, so inherited noisy Git tracing can fill the Windows pipe and deadlock the hundreds-of-blobs batch. Relayed the required asynchronous drain/nonblocking sink plus fired noisy-trace regression to the package lane.
- Coordinator remains clean at `943c0337`. Water integration is green; package, transport, identity/storage and capture remain isolated until their focused gates and reviews are green.

### 2026-10-03 21:09 UTC+02:00 - Identity/storage blocker design completed and relayed

- The read-only architecture review completed without modifying files or running a build/test. Its central ruling is four explicit state machines: gameplay terminates immediately; post-match diagnostics drain under a hard monotonic deadline then revoke; joiner delivery distinguishes prepared/backoff, sending, durable ACK pending local archive, and sent; host storage distinguishes staging, committed folder, indexed, and published. A terminal network transfer is not permission to discard or resend durable telemetry.
- Relayed exact minimal changes and fired controls to the identity/storage worker for all six blockers: post-Bye/timeout drain ordering followed by live-object application/transport/delivery-ID revocation; atomic retryable final report plus staged host publication; whole-bundle manifest validation on unreadable/missing attachments; non-retransmitting `AckedPendingArchive`; retained packed bundle with bounded immediate-refusal backoff; and centralized Windows-canonical alias/reserved-name rejection.
- Also relayed that destructor-only revocation and helper-only startup-policy calls are structurally blind. Acceptance must drive real valid Bye/timeout while the session stays alive, and the actual immutable-player startup boundary using real Host/Join launch files. Optional package JSON in developer mode must not select package authentication.
- New secret/privacy finding relayed: transmitted diagnostics must not copy arbitrary `NetSession::end_reason()` because it may carry `Transport::describe()` / peer-address text. Use a bounded terminal-reason enum such as `peer_left`, `timeout`, `desync`, or `local_quit`; preserve the ban on capability, raw address, private identity, and arbitrary transport descriptions in all evidence.
- The foreground edited no identity/storage source. The worker confirmed ownership of `net_telemetry.cpp`; the complete review remains preserved in the originating task artifact and was sent in two structured messages.

### 2026-10-03 21:17 UTC+02:00 - Package batch repair requires binary-safe follow-up

- Independent re-review rejected committed `b3f58fed`: in Windows PowerShell 5.1, acquiring `StandardInput.BaseStream` while the default input encoding is UTF-8 can prepend `EF BB BF` before the first object ID, so `git cat-file --batch` receives an invalid query before the asynchronous stderr-drain control can establish the intended behavior.
- The first follow-up was committed separately as `dc88232f`, preserving the failed intermediate evidence, but its fired PowerShell 5.1/noisy-trace control still failed in 50.36 s: setting ASCII after `Process.Start()` is too late because PowerShell captures input encoding at process start, so the BOM remained.
- The current narrow correction scopes ASCII across both `Start()` and `StandardInput.BaseStream` acquisition, restores the prior encoding in `finally`, and retains asynchronous stderr drainage. Required controls now independently prove BOM-free first bytes, stderr volume beyond pipe capacity, and encoding restoration on normal and forced-failure paths before the full policy rerun.
- Package hardening therefore remains blocked pending that new commit and its existing full policy gate. Per the owner’s validation-budget correction, no additional independent review is required for this narrow follow-up when those runtime gates pass.

### 2026-10-03 21:39 UTC+02:00 - Final transport repair integrated and gated

- The transport lane completed clean commit `8533cc7b` (`[GPT-REVIEW] NET1: harden transport restart and revocation`) with restart-safe challenge handling, joining-only `connection_peer()` adoption, independently bounded terminal history, process-wide transfer IDs, fixed-size ACK tracking, immediate authorization gates, and purge of impairment-held datagrams on revocation.
- Lane evidence includes `net_udp` 151/151, `net_telemetry_side` 795/795, eight additional telemetry selections, two-process lockstep/rollback, rebuilt peer consumers, and Studio rollback/lockstep. The known Studio diagnostics fixture mismatch remains package-owned.
- Pushed the green transport branch to `origin/lab/net1-transport-closeout`, then cherry-picked only the unique final commit into coordinator as `c4c74b69`; earlier transport commits were already present and were not duplicated.
- Rebuilt integrated `test_net_udp`, `test_net_telemetry`, and `upheaval-net-peer` successfully. The bounded integrated gate `^(net_udp|net_telemetry_side)$` passed 2/2 in 58.78 s. Coordinator is ready for the remaining package and identity/storage integrations; do not rerun transport’s broad lane gate absent a concrete regression.

### 2026-10-03 22:05 UTC+02:00 - Real packaged-player capture instrument integrated

- The capture lane completed clean commits `7176632d` and `bc4e77df`. It supplies a Windows-native D3D11 Desktop Duplication recorder with PID/executable/canonical-config/Job ownership, PMv2 physical client cropping, first-gameplay boundary selection, WIC PNG, CNG SHA-256, strict hardened-package/provenance validation, and capability-free receipts.
- Lane gates passed clean Release configure/build, 166 synthetic checks, focused CTest, and a provenance smoke refusal that launched nothing. It explicitly fails closed on remote/HDR/rotated/split/occluded/scaled/inaccessible capture rather than substituting an internal or weaker API.
- Pushed `lab/net1-window-capture`, then cherry-picked both commits into coordinator as `89c9e5d4` and `e59b8efa`; CMake auto-merged without conflict.
- Reconfigured and rebuilt integrated `upheaval-real-player-capture` plus `test_net_real_player_capture`; exact integrated `^net_real_player_capture$` passed 1/1 in 0.12 s. Remaining work is the intended final real-package exercise using the external package-set manifest digest and a trustworthy first-gameplay boundary for paired HOST/JOIN `Start.bat` launches.

### 2026-10-03 22:34 UTC+02:00 - Package hardening integrated and final button assigned

- Package hardening completed and pushed `origin/lab/net1-package-hardening`. Its final policy gate passed 153/153, including real Windows PowerShell 5.1 controls for BOM-free Git batch input, more than 64 KiB of asynchronously drained stderr, encoding restoration on success/failure, and a source-race negative control.
- Cherry-picked the nine unique package commits as coordinator commits `4ec71546`, `b6b86ee8`, `12bd003e`, `40b40f8a`, `97f1e398`, `3261342f`, `b199e5fc`, `49342090`, and `c4a01d2a`. The sole predicted `CMakeLists.txt` conflict was resolved as a union of package build receipts/player topology and the already-integrated capture target.
- Rebuilt the affected integrated targets successfully: `uph-shaderc`, `upheaval-studio`, `upheaval-player`, `test_net_pkg`, `upheaval-real-player-capture`, and `test_net_real_player_capture`. Coordinator source head was clean at `c4a01d2a` before the final exercise work began.
- Direct inspection found two remaining orchestration wires rather than another review problem: `package-set.json` uses `packages.host` / `packages.join` but lacks each exact manifest byte digest, and package generation hardcodes render scale 4/fullscreen. Assigned one non-overlapping implementation agent to add external `packageManifestSha256`, immutable 384x240 windowed and 1920x1080 fullscreen variants, optional event-free external capture boundary, and a committed paired `Start.bat` exercise command. No independent re-review is planned; use focused runtime and subsystem gates.
- The obsolete package-lane broad CTest was still running an over-broad selection that included exact `attract`, so it is invalid for the NET1 no-attract receipt and unnecessary after the focused package policy/integrated build. Identified the exact package lane from full command lines and stopped only its owned PIDs; verified no package-lane process remained. The six-hour E2 gate in `upheaval-easy-water-spells` was left untouched.
- Identity/storage remains the sole source critical path. It was instructed to finish its focused no-attract gate, commit/push the closeout, and report only the unique final commit for integration; duplicate transport commits remain excluded.
- Direct runtime sizing inspection found that `render_scale` changes the GPU view target but the player window otherwise stays at the app's 1680x1000 default; this machine's active panel is 2560x1600. The exact 384x240/1920x1080 external captures therefore need generated production `--window` arguments and windowed packages. Since that makes the menu target-sized too, final captures will use the package-derived gameplay-ready event (`Local\UpheavalCaptureGameplayReady-<packageId>-<role>`), signaled once by the runtime at the real first gameplay submission; event-free size transition remains an optional tool mode, not this receipt.
- Diagnostics proof uses a separate explicitly signed `diagnostics: true` launch variant. The default package omits the key and remains OFF. On the diagnostics capture, the verified JOIN receives a graceful WM_CLOSE and a bounded real quit/drain interval while HOST stays alive; Job termination is fallback only after the durable host receipt/index/LATEST result.
- Non-blocking E2/W88 completed independently and was pushed cleanly to `origin/lab/easy-water-spells` at `798f6031` after its 164/164 no-attract gate (4,153.41 s) and 274/274 focused spell-water checks. It did not touch coordinator/main and remains parked until NET1 is closed.

### 2026-10-03 22:54 UTC+02:00 - Identity/storage closeout green

- Identity/storage completed its unique closeout commit `e4f1367077fc2c600178a5253c4e32227e475b71` after a 16/16 focused no-attract gate in 327.79 s; locked-player `studio_net_diagnostics` reported 23/23 assertions.
- Verified the commit trailer and clean lane, then pushed the authorized logical branch to `origin/lab/net1-identity-storage`. No PR was created.
- Integration remains the preplanned two-commit operation: foundation `9cc78c98`, then unique closeout `e4f13670`; exclude the lane's duplicate transport commits. Preserve coordinator package/capture CMake and compiled player-role work while resolving overlaps.
- The package-exercise agent was asked to pause at a safe boundary before coordinator cherry-picks; its assigned files are expected not to overlap identity/CMake/player-mode sources.

### 2026-10-03 23:18 UTC+02:00 - Identity integrated and final runtime boundary wired

- Cherry-picked identity foundation `9cc78c98` as coordinator commit `7e68613b`; the only conflicts were the predicted telemetry pair and were resolved with the identity lane's combined identity-plus-current-transport versions.
- Cherry-picked lifecycle closeout `e4f13670` as coordinator commit `b03c3e90`; resolved `player_mode.hpp` by preserving the hardened removal of generic `--arg`/`--studio-live`, retaining test-only `--net-diagnostics`, and admitting production `--window` for immutable package launchers.
- Added signed package diagnostics consumption plus the package-derived gameplay-ready event. `net_panel` requests the event only once after the authenticated bridge is running and the local gameplay view has been selected; Studio signals it only after that frame's GPU submission. Default package omission still starts from the remembered default (OFF in a fresh extraction), while an explicit signed boolean is authoritative.
- Updated the locked-player policy control to prove exact `--window 1920x1080` survives production argument filtering. Rebuilt `test_net_pkg`, `upheaval-studio`, and `upheaval-player`; exact `net_pkg_player` passed 1/1 in 0.29 s. Committed as `a8ab8f41` and pushed only the logical branch `origin/lab/net1-final-runtime-wire`; integrated `main` remains unpushed.
- The final package-exercise worker completed standalone PowerShell 5.1 checks and its first focused capture build/test, but coordinator inspection found a concrete live-run deadlock before commit: the runner waited for HOST `host.png` before starting JOIN, while HOST cannot enter authenticated gameplay or signal its event without JOIN. Two target-size windows also overlap on the 2560x1600 desktop and the recorder correctly refuses an occluded frame. The same worker resumed narrowly to launch both roles first and coordinate sequential unobscured external captures while keeping both peers alive; no broad re-review or duplicate gate was started.

### 2026-10-03 23:52 UTC+02:00 - Final package exercise committed and clean build complete

- The worker repaired the real sequence: HOST recorder-arm after exact HWND/menu/Enter, launch JOIN before any PNG wait, capture/minimize/hold JOIN, capture the first eligible unobscured HOST frame, then release and gracefully close JOIN before HOST. It also added effective existing firewall-rule matching, diagnostics-OFF durable-absence proof, strict final identity-index proof, and Windows reserved-device extraction refusal.
- Focused worker gates were green: PowerShell 5.1 parse, 9/9 standalone controls, capture target build, and `net_real_player_capture` 1/1. Coordinator inspection found no critical mismatch and did not commission another review wave.
- The first coordinator package-policy invocation exposed a real Windows PowerShell 5.1 CLI defect: native `-File` invocation cannot bind an explicit string argument to `[bool]$Fullscreen`. Replaced it with the native-safe `-Windowed` switch while keeping fullscreen as the default and scale independent; the 9/9 runner/launcher controls remained green.
- Committed all final exercise files on logical branch `lab/net1-final-package-exercise` as `54024b94` (`[GPT-REVIEW] NET1: exercise immutable tester packages`) with the required trailer.
- Reconfigured `build/net1-integrated` from the clean committed head and rebuilt all ten final receipt-bearing targets successfully: shader compiler, Studio, player, net peer, four NET tests, capture tool, and capture test. The clean package-policy gate is now running; no CTest is concurrent.

### 2026-10-04 01:35 UTC+02:00 - Final live capture exposed concrete DXGI contract fault

- Package policy passed 169/169 and the bounded focused NET1 selection passed 19/19. Fixed-port rollback and lockstep passed; diagnostics passed after replacing the forbidden Studio-channel harness with the channel-free package path. `studio_net_pkg` initially exposed seven stale/missing runtime-report expectations, then passed after exact public package identity, live wizard state and authenticated JOIN identity were emitted (`44d9ebb5`).
- Generated separate real 384x240 diagnostics-OFF and 1920x1080 diagnostics-ON package pairs from clean commit `9759c579`. The first live Start.bat exercise correctly rejected multiline authored terrain text as `capture.identity_syntax_invalid`; repaired the field-specific validator and fixture in `9759c579`, with focused capture-core CTest 1/1 green.
- The rerun reached real Desktop Duplication but refused `capture_metadata_unavailable`, so no PNG or final acceptance was claimed. Diagnosis identified a deterministic API-contract error: `GetFrameDirtyRects(0, nullptr, ...)` and `GetFrameMoveRects(0, nullptr, ...)` return `E_INVALIDARG`; those APIs are not null-buffer size queries. `DXGI_OUTDUPL_FRAME_INFO::TotalMetadataBufferSize` was already available but ignored.
- Next: pass `TotalMetadataBufferSize`, retrieve both metadata lists into a non-null buffer with strict size/HRESULT checks, rebuild the capture target, and immediately rerun the real package exercise. Packages from `9759c579` are now stale against current branch head and will be regenerated only after the capture fix reaches a final clean commit.

### 2026-10-04 02:53 UTC+02:00 - External capture green; real quit-time diagnostics is the remaining blocker

- Corrected DXGI metadata retrieval and committed/pushed it as `b191f35e`; pre-boundary accumulated frames were made nonfatal in `3b4025ef`. A later integrated repair for gameplay-event races, post-boundary accumulated samples, DWM transition stability, stage-specific hash errors, unconditional graceful closure, and signed campaign defaults was committed/pushed as `501aba15`.
- Reconfigured `build/net1-integrated` from clean `501aba15` and rebuilt the receipt-bearing shader compiler, Studio, player, and external capture tool successfully. Fresh package generation produced a 677-file signed payload for both variants.
- The real diagnostics-OFF 384x240 exercise completed for both roles. HOST PNG is 172,393 bytes, SHA-256 `14e82cf832d7b042a42dcfad5c5f802f5edfe9dca46e9eb37043fb69403f4dc6`; JOIN is 135,514 bytes, SHA-256 `7b4cc537eb7aebedafa3c4c4b895cce0df890c42e02bfa00e9f180611e71fd39`. Both capture receipts report exact dimensions and graceful closure. Direct final visual acceptance remains pending because the two-set exercise has not completed.
- The first diagnostics-ON 1920x1080 exercise exposed the expected mutable-runtime mismatch: JOIN produced `game/bin/diagnostics/outbox/.../report.json`, which final archive revalidation rejected as `capture.archive_entry_extra`. Added a narrow policy under test: only signed-diagnostics packages may exclude exact, non-reparse `game/bin/diagnostics`, plus exact HOST-only `tester-reports`, from final closure. Focused capture CTest and package-runner tests remain green.
- With that policy active, the real exercise reached the authoritative storage check but failed because HOST had no `tester-reports/LATEST.txt`; JOIN retained its durable outbox report. An eight-second additional pre-close dwell still produced no delivery while the match reached 607 ticks / 10.2 seconds and had a populated host-issued match ID, disproving insufficient warmup. The experimental dwell has been removed rather than retained as a timing workaround.
- Current blocker is now isolated to the WM_CLOSE quit drain: determine whether send admission, transfer state, receiver authentication/delivery authority, or trusted-store commit rejects the report. Three NET1-only read-only traces are running over transport, passing-vs-real lifecycle, and capture shutdown order. No ZIP has been uploaded and integrated `main` remains unpushed.

### 2026-10-04 03:30 UTC+02:00 - Quit-drain defects reproduced and repaired under focused control

- Two real defects jointly explained the durable JOIN outbox with no HOST publication. The initial quit-time send path still addressed `NetBridgeConfig::host_peer`, an immutable startup snapshot, rather than `NetSession::host_peer()`, which follows direct-IP discovery. The following retry path used the current peer, masking the bad first admission in long-running unit harnesses.
- A single Win32 `WM_CLOSE` becomes SDL `WINDOW_CLOSE_REQUESTED` followed by `QUIT`. The first event started diagnostics and set `quit_hold`; the second immediately bypassed it because the guard admitted every event once `quit_hold` was true. The intended multi-frame transfer therefore received at most the current frame before teardown abandoned it.
- Corrected both send sites to use the session's authenticated current host. Quit initiation now holds on any durable retryable final-report work even when the first `send_blob()` returns zero; `frame()` retries a failed final write/admission; settlement requires terminal ACK plus local archive (empty outbox), not merely absence of an in-flight ID. The SDL guard suppresses every duplicate close/quit event until the frame loop explicitly releases the hold.
- Added fired controls for direct-IP host migration, a quit-time `send_blob_refusal` with no transfer ID followed by delayed retry and trusted HOST storage, and the close-request/quit/release state sequence. Rebuilt telemetry/player/capture targets; `net_telemetry_optin` passed 1/1 in 23.35 s.
- The package harness now keeps HOST alive until `LATEST.txt` exists; prior r5/r6 failures separately disproved premature HOST closure and minimized-JOIN throttling. Restore-before-close remains as narrow capture shutdown hardening, not as the root fix.
- Next: run remaining focused capture/package checks, commit/push the repair, reconfigure and rebuild from clean head, regenerate both package variants, then execute the real four-PNG acceptance and inspect every image directly.

### 2026-10-04 - NET1 final package acceptance completed

- Completed and pushed the quit-delivery repairs as `70a2da1d`, then corrected the authenticated terrain substitution to pass `displayName` rather than the already-resolved sentence in `a10588e2`. Focused clean-head capture/telemetry gates remained green.
- A first post-`70a2da1d` exercise attempt failed closed with `process_command_line_inaccessible`; full command-line inspection found no lane-owned process left behind, and a fresh output path succeeded. After `a10588e2`, package generation correctly refused a stale developer-Studio receipt; reconfiguring and rebuilding every receipt-bearing executable at the committed head resolved it.
- Direct inspection of the first `a10588e2` four-image matrix found one remaining acceptance failure: at 384x240 the full-width net overlay hid the lower signed terrain lines. W173 explicitly requires the whole sentence in the joiner's first frame, so the issue was not waived. Commit `85a1f8c4` keeps the compact-height overlay below the terrain message and preserves the established high-resolution placement.
- Reconfigured `build/net1-integrated` from clean head `85a1f8c4a822c2b506a29e3f4ec06a384171713b`, rebuilt Studio/player/shader-verifier/capture receipts, regenerated both package sets, and ran both actual `Start.bat` launchers. Final receipt `build/net1-final-exercise-85a1f8c4/exercise-receipt.json` reports `status: ok`.
- 384x240 diagnostics-OFF: package `4c8f5d00-838e-4051-af7b-2679210a89f3`, payload `sha256:e67551092ed1069fc1d15d15e57e97e6cc8d0f4a0c6170d7230756f351a79284`, package-set `sha256:5a4497ffc481e8eae8b24f9566f32d4de6fcba31ee022c6c9fb5a02bb26c91ea`. HOST ZIP 51,233,477 bytes / `sha256:ba4f18147a1208e706acb3f4d59d858d5545e78fb856ce0a7ea06926aca2a79c`; JOIN ZIP 51,228,915 bytes / `sha256:df091d3f18c6330d337f03a9159a2510a781b52d60fc6d698202c68af736d0d5`. HOST/JOIN PNGs: `sha256:af6b30aaa7ca5593b8d045e1cc1091d8c0c4590cbbe023e1a6b39ccbc95ef293` / `sha256:4ca3fb2b8db8d559c14d5023d0d456e6ffbf0511a76c95d2b99af996c3de9feb`. Storage proof is `verified-absent` and no reports root exists.
- 1920x1080 diagnostics-ON: package `9e795a29-8d91-49ae-bf5a-e7542a284ab6`, payload `sha256:dd8b9ab8dd3c04418fd8310540154e8f649504d8cdf77dfa8145e56fcf2f14bf`, package-set `sha256:44887fc020701b303c4a3ed6b5c5e2cbe734e70a0b9707a2d639607e36e9534c`. HOST ZIP 51,249,962 bytes / `sha256:cc7873fe72f2e5cba51ada81dfafc29746854c258a34200ec26cac4e25e2d3b5`; JOIN ZIP 51,245,304 bytes / `sha256:08c4535cc2668fa7d5b97e92e1d11f912c42b53f69f35ac41d4418323c5d2817`. HOST/JOIN PNGs: `sha256:029182261dbb5b572002211796b1fe72c6e2b7c0816fe0dffd97fd1ace269dc7` / `sha256:2ca51f154b0f42a957e10dfac28a57c9299bd5e4cb582696a8951fe7c4f27a42`.
- Authenticated delivery `c71ef145439846d0d096fc99e8aa65f5` durably published the trusted tester folder and `LATEST.txt`; receipt `sha256:4918ce5bf7d1ba5083aa6e994c9603e1992872efb1c2268d66c074f554771997`, index `sha256:45ea3442c772b8f6c29729be31242667f6c47cc3add672a4325e13e83adbdde6`. JOIN outbox is empty and the report plus ACK marker are archived under `sent/`.
- Inspected all four final PNGs directly. They are distinct genuine gameplay frames: HOST wizard 1, JOIN wizard 2, exact requested dimensions, no Studio/menu capture and no JOIN composition over HOST. The compact JOIN now visibly reads the complete `THANK YOU FOR HELPING / TEST THIS GAME, / MAGEKIRBYS`; the 1080p JOIN visibly reads the full `NET1 DIAGNOSTICS PROOF` identity.
- Final bounded gate after the accepted exercise: package-runner controls 9/9; serial `net_real_player_capture|net_telemetry_optin` CTest 2/2 in 23.10 s. W173 is closed. Fast-forwarded local `main` through closeout commit `019fdf07` and pushed `origin/main` only after these gates were green. No ZIP was uploaded; the owner remains the sender.

---


- Read-only adversarial review/mapping agents identified transport, package-identity, and storage seams; their concrete controls are recorded above.
- `lab/net1-transport-closeout` owns UDP admission/pinning, side-channel terminal reliability, and one-attempt-per-connection sender retry. It does not touch package identity or receiver storage.
- `lab/net1-identity-storage` owns wire/session package authentication, secret-free runtime identity, delivery-session IDs, strict package parsing, and trusted durable receiver storage. It does not touch UDP/side-channel/package generation.
- `lab/net1-package-hardening` owns immutable player role, build/shader receipts, package generator/config/manifests, and package-level controls.
- `lab/net1-underside-water` owns deterministic underside-water simulation/snapshot state and its net-falls controls.
- Each worker uses its own isolated lane/build tree. All integration, fixed-port tests, final package generation, visual inspection, and acceptance receipts remain serial in the one live coordinator tree. Push each green logical branch/commit as work progresses; final ZIP upload/publication remains forbidden.

---

## Files Created

- `SPEC_v1.md`
- `TASK_LOG.md`

---

## Decisions Made

- Treat the already-green full fresh build and 1288/0 lockstep/rollback results as prerequisites supplied by the owner; do not spend time rerunning them unless a source fix invalidates them.
- Use only committed scripts and exact documented gates after reading their contracts.

---

## Next Steps

Button sequence, changed only if a command actually fails:

1. Identity worker commits/pushes its green closeout; integrate only `9cc78c98` plus the unique final closeout, never its duplicate transport history.
2. Land the final package-exercise wiring and the tiny signed `diagnostics: true` launch-config consumer; default packages omit the key and remain OFF.
3. Rebuild only affected identity/telemetry/Studio/player/package/capture targets.
4. Run one serial focused acceptance selection: identity/storage units, telemetry, real capture, package policy/player, then fixed-port rollback, lockstep, diagnostics and package e2e. No attract.
5. Generate a uniquely named 384x240 windowed diagnostics-OFF pair and a second uniquely named 1920x1080 windowed diagnostics-ON pair from the clean committed tree. Render scale and fullscreen remain independent signed package knobs; this machine's active panel is 2560x1600, so fullscreen cannot provide an exact externally capturable 1920x1080 physical client.
6. Execute their real `Start.bat` files through the committed runner; capture HOST and JOIN at each size; gracefully close the diagnostics JOIN while HOST remains alive; require durable receipt/index/LATEST before completion.
7. Inspect all four PNGs directly, preserve external ZIP SHA-256/size receipts, confirm default-off produced no reports and no private capability leaked, then mark W173 DONE.
8. Commit and push green integrated `main`. Never upload either ZIP.
