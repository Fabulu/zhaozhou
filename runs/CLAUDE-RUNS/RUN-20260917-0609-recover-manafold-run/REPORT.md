# Manafold Recovery Report

**Recovered:** 2026-09-17

## Authoritative state

- Pass 15 is the latest published production pass (`zhaozhou` `d7b5cceb`, `Upheaval` `f95c60cc`, deployed 2026-09-10).
- Pass 16 is newer, substantially implemented, corrected, rendered, and pushed on dedicated `manafold-pass16` branches, but it is not merged, encoded, or published.
- The active continuation workspace is `C:\programmieren\zencrifice\manafold-p16`, not either root checkout.
- `manafold-p16\zhaozhou` is clean at pushed commit `da059290`.
- `manafold-p16\Upheaval` is at pushed commit `830c46c` with two intentional uncommitted files: `creature/Manafold/PASS-16-FINDINGS.md` and `website/creatures.json`.

## Interrupted operation

The prior agent completed the corrected 28-subject `final3` render and generated all 28 every-frame sheets. It visually opened only Taunt 2, Lasso, and Hover before the API JSON-length failure. No final exact-generation visual verdict was recorded.

Artifacts to preserve:

- `C:\programmieren\zencrifice\manafold-p16\final3-reel`
- `C:\programmieren\zencrifice\manafold-p16\final3-sheets`

No Pass 16 process remains active. `final2` and `final3` have identical frame-count/CRC rows, so technical QA already performed against `final2` applies to the exact `final3` generation.

## Production explanation

The owner correctly observes that the live website still shows lightning passing in front of the creature. Production is still Pass 15. Pass 16's depth-tested lightning exists only on the unmerged feature branch and in local `final3` artifacts.

## Continuation

Resume the existing Pass 16 run at `manafold-p16\zhaozhou\runs\CLAUDE-RUNS\RUN-20260916-1838-manafold-pass16`:

1. Complete by-eye review of all 28 `final3-sheets` images.
2. If any exact-generation fault remains, make only a bounded correction for that observed fault and rerender affected evidence.
3. Otherwise encode all 28 `final3-reel` sequences, replace live media, run all website/provenance/noindex gates, close the run packet, commit and push.
4. Merge both Pass 16 branches to main, deploy with explicit `-Project upheaval -Branch main`, save the receipt, and verify production bytes.
