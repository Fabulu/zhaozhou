# Task Log: RUN-20261003-1827 - Authenticated tester identity and trusted diagnostics storage

**Created:** 2026-10-03 18:27 UTC+02:00
**Status:** Completed — focused gate green, committed locally
**Working Directory:** runs/CLAUDE-RUNS/RUN-20261003-1827-upheaval-net1-identity-storage/

---

## Objective

Implement immutable authenticated NET1 tester/package identity from Hello through NetBridge and make host telemetry storage collision-safe, durable-before-ACK, receipt-hashed, atomically discoverable, and immune to self-claimed report routing fields.

---

## Progress Timeline

### 2026-10-03 18:27 UTC+02:00 - Task Started

- Generated Run ID: RUN-20261003-1827.
- Created the mandatory central run journal.
- Read root/lane working rules, `docs/GAME-GOALS.md`, all of `docs/NET1-ARCHITECTURE.md`, and the complete W173 ledger record including both 2026-10-03 identity/storage addenda.
- Fixed scope: runtime identity/session/storage only; package script/manifests, ZIPs, networking setup, public IP, deployment, and attract are excluded.
- Assumption: schema will accept package-lane values as opaque bounded strings, while runtime independently validates safe slug/IDs/hash forms and never derives routing from `report.json`.
- Started one read-only repository mapping agent; implementation remains in this lane.
- Verified the branch is clean at coordinator base `2d3f2ac667f74dc7847d5731789687c5433d953d`.
- Configured the lane-local `build/release` tree through the Windows preset. The first invocation stopped during the one-time pinned SDL bootstrap; an immediate continuation completed configure/generate successfully.
- Coordinator boundary received: own Hello/authenticated identity and host receiver storage plus a dedicated test; do not touch package generation, `side_channel.*`, UDP/transport-closeout tests/docs, or telemetry sender retry. `authCapability` must not appear in logs/status/receipt/index.
- Durability decision: `LATEST.txt` is the final commit step; no announcement, `last_stored_dir`, or terminal ACK before it succeeds. Retry after a late failure must be idempotent by trusted package/session identity rather than create a collision duplicate.
- Added dedicated fail-first `tests/test_net_identity_storage.cpp` and six CTest sections (`wire`, `handshake`, `routing`, `storage`, `durability`, `reconnect`) without touching transport-owned tests. First target build failed as intended at the absent `engine/net/peer_identity.hpp`; the gate demonstrably fires before implementation.

### 2026-10-03 - Authenticated identity and durable storage implemented

- Added strict protocol-v2 package identity parsing/encoding with the exact nine-field private schema, bounded canonical validation, exact terrain UTF-8 hash validation, no silent truncation, and public projection that excludes `authCapability`.
- Added immutable local/package authentication mode, exact host pinning, duplicate-Hello revalidation, authenticated identity lookup through `NetSession`/`NetBridge`, and host-generated nonzero delivery session IDs. `NetSession::end()` deliberately retains trust; explicit finalization revokes transport admission and clears delivery authority.
- Added strict host/join package configuration. Developer launch JSON cannot select package authentication or fabricate an identity.
- Replaced report-claimed routing with the authenticated identity route `tester-reports/net-demo/<safe-slug>-<tester-id>/<delivery-session-id>[-collision]/` and separated sender artifacts from host-generated `host-report.json`.
- Added exact hash/size receipts, append-only trusted indexes, final atomic `LATEST.txt`, collision-safe idempotent retry, and named `commit_rename` / `latest_replace` fault controls. Only fully published storage may ACK or update arrival state.
- Added exact lowercase/case-insensitive Windows artifact controls, manifest completeness checks at sender and receiver, reserved host-owned names, traversal/ADS/DOS-device/8.3/reparse defenses, and whole-bundle rejection before trusted storage.
- Converted telemetry checkpoints/final reports to atomic replacement. A fired `final_report_write` control proves the prior checkpoint remains, build/send/store state stays uncommitted, and one bounded retry later publishes exactly one report.
- Found a real Windows path defect during that control: the staging name duplicated the 32-byte delivery ID and pushed `host-report.json.tmp` to 271 characters. Replaced it with deterministic `.txn-<collision-number>--<digest>` naming; baseline roundtrip and injected final-write retry then both passed.
- Focused identity/storage gate passed 6/6 before the final-write work; `net_telemetry_finalwrite` and `net_telemetry_roundtrip` pass after it.
- A transport-closeout agent completed local commit `8533cc7b` with pre-auth connection-peer adoption and immediate side-channel/impaired-queue purge on explicit revocation. Integration follows this first logical commit.

### 2026-10-03 - Package-authoritative startup and lifecycle closeout

- Removed mutable launch JSON as the source of Host-versus-Join package authority. Production startup now derives package role independently from the existing host-only `game/host-launcher.ps1` package-layout marker, requires JSON role agreement, and rejects developer attempts to provide package identity fields.
- Added controls for the actual `load_net_package_launch()` production path: valid Join layout, valid Host layout, Host-marker/Join-JSON disagreement, malformed/missing configuration, developer package-key refusal, and no capability leakage.
- Locked-player Studio diagnostics now uses `--player` with test-only filtering, creates the Host marker only in the Host package layout, supplies exact distinct Host/Join authenticated identities, keeps common terrain/content inputs, and exercises the real startup path without mutable `--net host|join` authority.
- Separated the required successful-storage announcement from generic prefixed net logging. The host emits exactly one stdout line: `Diagnostics from <displayName> saved to <absolute path>`; rejection/failure paths still emit none.
- Added a durable sender-side `ack-marker.json`: after terminal host ACK, the Join persists the exact wire-bundle SHA-256 and one fixed archive destination before rename. Marker-write/rename failures retry locally only; restart validates the marker and byte-exact bundle, finishes archival, and never creates a second transfer or host report folder.
- Hardened sender retry: transient attachment-read failure discards partial memory state and rereads the retained oldest complete folder after bounded backoff; immediate `send_blob()` refusal retains the already packed bytes; terminal rejection stays connection-scoped and cannot let a younger report pass.
- Made explicit side-channel revocation purge queued, sending, incomplete, and completed-unconsumed peer state as well as terminal/sequence/game-datagram authority. Added grant/revocation counters and positive controls proving the purge fires.
- Preserved authenticated identity through `NetSession::end()` only for an explicit monotonic bounded diagnostics drain. Intentional queued diagnostics complete during that drain, unrelated/new side traffic is rejected, and explicit completion/deadline teardown clears identity, delivery-session authority, and transport admission. The production-style local-quit path proves `begin_quit_send()` -> held frames -> terminal ACK -> `on_match_stopping()` -> revocation, with public end state `local_quit`.
- `studio_net_diagnostics` passed 23/23 assertions, including trusted canonical routing, public-only receipt identity, exact report size/SHA-256, host report, package-relative `LATEST.txt`, exact one-line announcement, and real performance/backend content.
- Final bounded no-attract acceptance gate passed 16/16 in 327.79 s: `net_lockstep_units`, `net_lockstep_controls`, `net_pkg_player`, `net_telemetry_side`, `net_telemetry_finalwrite`, `net_telemetry_senderretry`, `net_telemetry_drain`, `net_telemetry_roundtrip`, all six `net_identity_storage_*` sections, `net_udp`, and `studio_net_diagnostics`.
- Sanity checks: Studio and focused targets rebuilt successfully; `git diff --check` had no whitespace errors (only expected Windows line-ending warnings); no attract, ZIP, package-script/manifest edit, upload, deployment, public-IP probe, firewall, or UPnP action occurred.
- Committed the clean closeout locally as `e4f1367077fc2c600178a5253c4e32227e475b71` (`[GPT-REVIEW] Close authenticated NET1 diagnostics lifecycle`). The lane worktree is clean after the commit.
- Outward-action boundary: no push was performed because the owner-level instruction for this lane explicitly forbids push/upload; a later coordinator-agent push request does not override owner consent.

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

- Integrate commit `e4f1367077fc2c600178a5253c4e32227e475b71` without overwriting newer package-hardening provenance/player-role work: that lane also changes `CMakeLists.txt`, player-mode files, and package scripts. `tools/net-demo-package.ps1` wiring remains the separate package/capture integration lane's responsibility.
- Do not push unless the owner explicitly changes the lane's no-push instruction.
