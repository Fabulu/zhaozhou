# SPEC v1: Finish NET1 integrated acceptance

**Run ID:** RUN-20261003-1600
**Created:** 2026-10-03 16:00 UTC+02:00
**Status:** Active
**Previous Version:** N/A

---

## Objective

Complete every remaining NET1 integrated-acceptance criterion in the live coordinator tree at `C:\programmieren\zencrifice\_lanes\upheaval-coord`, preserving reproducible receipts and real gameplay-camera evidence, and produce clean owner-facing host/join ZIPs without uploading them. Push each reviewed logical branch/commit as it becomes green; push integrated `main` only after its complete acceptance gate passes.

---

## Scope

**In Scope:**

- Read owner goals/order W173, review queue, NET1 package/telemetry docs, and committed acceptance scripts.
- Run telemetry schema validator and schema self-test.
- Run D3D12/GPU reflection/device gate proving 12 terrain samplers.
- Run focused fixed-port Studio and package/direct NET1 tests after verifying ports.
- Run broad selected CPU/GPU gate with attract explicitly excluded.
- Generate real Magekirbys host/join packages and exercise `Start.bat`.
- Verify roles/identity, 900/900 hashes, no desync, one player view per process, and 1920x1080 output.
- Capture and inspect real gameplay-camera evidence at 384x240 and 1920x1080 for all requested terrain, sky/weather/eclipse, framing, and first-frame criteria.
- Generate final clean production ZIPs; record sizes and SHA-256 digests.
- Fix narrowly if a gate fails, add a positive control, rebuild/rerun, commit source fixes with `[GPT-REVIEW]` and the exact required trailer, then push the green logical branch/commit.
- Update W173 and the GPT review queue only if every criterion passes.
- Bind every diagnostics bundle to the paired package's immutable top-level `tester_identity` (`displayName`, `safeSlug`, `testerId`, `packageId`, `buildCommit`, common-`game/**` `payloadManifestHash`, `terrainText`, `terrainTextSha256`, and secret `authCapability`) and authenticated delivery session; HOST additionally carries byte-identical `expected_join_identity` and `tester_reports_root`. Never route or index from blob-supplied identity/build/session fields, and never log or persist `authCapability`. Role files and package manifests are outside the non-circular common-payload hash and are covered by a separate per-file archive closure; final ZIP SHA-256 is external receipt evidence.
- Store accepted diagnostics only under `<host package>/tester-reports/net-demo/<safeSlug>-<testerId>/<deliverySessionId>[-collision]/`, with a host-authored receipt and append-only trusted index.
- After durable storage, atomically update `<host package>/tester-reports/LATEST.txt`, log the exact absolute collision-suffixed folder, and show `Diagnostics from <displayName> saved to <absolute path>` in the host overlay. Expose the absolute reports root at host startup.

**Out of Scope:**

- Uploading packages, publishing anything, or pushing an ungated/known-broken integration.
- Running attract tests.
- Creating a worktree.
- Weakening acceptance expectations.

---

## Constraints

- Use the one live coordinator tree at current local `main`.
- PowerShell and absolute paths only.
- Work serially; never overlap CTest invocations in the build tree.
- Check fixed ports before each fixed-port test.
- Preserve evidence under a sensible build/captures receipt folder.
- Telemetry must remain off by default and contain no personal/network identity leakage; package/tester IDs are synthetic package identity, not machine identity.
- A diagnostics completion ACK is forbidden until payload files, `host-receipt.json`, append-only index, and atomic `LATEST.txt` all durably identify the actual stored folder. Rejected/failed storage must not advance notification or `LATEST.txt`.
- Never delete files; rename aside if necessary.
- Never kill by image name; inspect command line and PID first.
- Do not rerun already-green fresh build, lockstep 1288/0, or rollback 1288/0 unless a source fix requires it.

---

## Don't Retry

- Do not run attract or broad unfiltered CTest suites.
- Do not launch concurrent CTest processes.
- Do not use dirty/stale package overrides for final production ZIPs.

---

## Open Questions

- Resolve exact committed script/target names from the NET1 docs before execution.
- If any criterion lacks a committed gate, use the narrowest existing package/capture tooling and preserve its raw receipt.
