# SPEC v1: Authenticated tester identity and trusted diagnostics storage

**Run ID:** RUN-20261003-1827
**Created:** 2026-10-03 18:27 UTC+02:00
**Status:** Active
**Previous Version:** N/A

---

## Objective

Implement the runtime half of repeatable named NET1 tester kits: authenticate one immutable package identity during Hello, expose it through NetSession/NetBridge, and route opt-in diagnostics only by that trusted identity into collision-safe host folders with durable receipts and atomic LATEST publication.

---

## Scope

**In Scope:**

- `AuthenticatedPeerIdentity`: display name, safe slug, tester id, package id, build commit, payload-manifest hash, and negotiated per-pair capability.
- Host-side expected join identity; reject mismatches before gameplay or telemetry and pin each authenticated PeerId to one package identity.
- Host-created delivery session ids, canonical `tester-reports/net-demo/<slug>-<tester-id>/<delivery-session-id>[-collision]/` storage, SHA-256 receipt, durable storage-before-ACK, atomic `LATEST.txt`, and exact-path announcements.
- Diagnostics opt-in remains absent/off by default and excludes personal/network identity.
- Focused fail-first controls for routing, mismatches, distinct testers, sanitization/traversal, collision suffix, durability failure, exact receipt hashes, and reconnect/session distinction.
- Focused no-attract build/test evidence, logical commits, and push of `lab/net1-identity-storage` only.

**Out of Scope:**

- Editing `tools/net-demo-package.ps1` or package manifests, generating/blessing ZIPs, uploads/deploys, public-IP probes, UPnP/firewall changes, attract tests, or transport-closeout implementation.

---

## Constraints

- Work only in `C:\programmieren\zencrifice\_lanes\upheaval-net1-identity-storage` except this mandatory central run journal.
- Base is clean coordinator commit `2d3f2ac6`; preserve package-lane schema compatibility conceptually.
- One CTest process at a time in this lane's build tree; fixed unique ports; exact no-attract selections.
- Never use `rm`, `Remove-Item`, `del`, `rd`, `ri`, or `rp`; rename scratch aside under lane `build` when needed.
- Commit subjects carry `[GPT-REVIEW]` and the required Claude co-author trailer; never push main.
- Never trust `report.json` tester/build/session/name claims for routing.

---

## Don't Retry

- Do not route through the legacy telemetry `tester` field; it is payload-controlled.
- Do not acknowledge a bundle or publish an arrival before every artifact and receipt are durable.
- Do not mutate package scripts/manifests in this lane.

---

## Open Questions

- Exact transport-closeout conflict surface will be recorded after reading the current session/telemetry implementation and branch history.
