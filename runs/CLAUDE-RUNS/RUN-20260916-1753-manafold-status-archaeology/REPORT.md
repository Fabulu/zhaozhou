# Manafold status archaeology — 2026-09-16

## Executive answer

Yes: Manafold has detailed run logs, owner-direction records, committed plans/reviews/QA, git history, retained worktrees, and the original Claude Code session transcript.

The last completed creature pass was **pass 15**, deployed and independently verified from production on **2026-09-10**. It was not an abandoned half-pass. The whole 28-clip bank was rendered from one binary, encoded, freshness/media checked, deployed, and selected live files were byte-compared against local output.

The creature was nevertheless left with explicitly documented visual debt rather than declared final: the eye/lens silhouette, a white splinter at eye travel extremes, and two opposite lightning-coherence failures. Three owner choices were also still awaiting an answer: fog rung, lightning hue, and sticker-versus-cartoon treatment.

## Primary session trace

Main transcript:

`C:/Users/Fabs/.claude/projects/C--programmieren-zencrifice/aac20814-0a0b-4331-a482-7e0d58f4147f.jsonl`

Key points:

- 2026-09-05, line 18493: owner names the creature **Manafold** and defines folding mana, articulated antenna hinges, expressive eyes, revised particles/smear, removal of the inner glow, and shell translucency.
- 2026-09-09, line 28362: final owner direction before pass 15 — remove stale eye media; make eye travel readable; solve fog/body coupling; put real motion at antenna balls rather than a false mid-limb elbow; fold the lightning particles into connected white/blue shapes.
- 2026-09-10, line 29379: pass 15 reported live and verified from production, with the remaining visual debt named rather than hidden.

## What pass 15 actually fixed

- **Eyes:** the travel channel had been alive but drove the eyes away from the camera-readable face. Pass 15 made travel camera-relative and repaired a follow-on regression in non-orbiting subjects by baking a second fixed-camera idle slot.
- **Fog/shell:** the old implementation was a narrow silhouette fringe and zero where an eye entered the body. It became a radius-scaled annulus, then was corrected after review caught that its near-white tint and excessive inward depth bleached the ball and erased the terminator.
- **Antenna:** the visible elbow really was mid-limb. The initially proposed move to the re-entry ball was tested and failed at every arm length. The landed fix reused ball C's shared pivot, making the return limb straight by construction and improving closure margin. Authored ball beats were added where viewers would actually see them.
- **Mana lightning:** the connected strand had shipped disabled; its blue surround was nearly black by arithmetic. Pass 15 enabled the connected white figure and added a readable blue shimmer/flicker.
- **Media:** stale eye experiment plates were removed; retained mana-lab evidence was dated and labelled as pass-5 material; the shipping 28-clip bank was rebuilt and published.

## Explicitly unfinished at the handoff

1. Eye/lens reads as a **3.2:1 dagger** rather than the concept's fat almond; the star occupies only about half the lens.
2. At eye-travel extremes the flat plate produces a **hard white splinter** over the body. The obvious surface-follow remedy was tested and did not solve it.
3. Lightning coherence has opposite failures: it breaks into bars during part of `taunt3` and fuses into a mass during part of `channel`.
4. Owner picks remained open: fog rung, lightning hue, and sticker-versus-cartoon treatment.

## Repository and publication state

### Authoritative final revisions

- **zhaozhou:** `d7b5ccebf811cbccb364a54b58efb837301f3dd0` — final pass-15 eye/camera repair and the source revision recorded by the published card.
- **Upheaval:** `f95c60cc4a21dc6a14aacafdbd531b2fe71e644a` — “Manafold pass 15: the whole bank, four complaints answered.” It contains 28 PNG posters, 28 WebM encodes, the site/card update, and 119 pass-15 report/plate files.
- **Deploy:** `website/deploy-records/deploy-20260910-081002.txt` records a successful production deployment with all gates run and hashes for all 28 PNG/WebM pairs.
- The original session then byte-compared `crackle`, `mana-green`, and `hit` between local and production and confirmed the page remained `noindex`.

Pass 15 is linear on the pushed main histories; there is no remaining pass-15 side branch that must be merged.

### Important checkout warning

The folders currently named `zhaozhou/` and `Upheaval/` at the Zencrifice root are **not authoritative checkouts for resuming Manafold**:

- root `zhaozhou/` is on the old `zixxtrixx-v8-closeout` branch, not `main`; its cached `origin/main` does contain `d7b5cceb`;
- root `Upheaval/` is hundreds of commits behind the final site revision;
- the `manafold-*` root folders are independent nested clones, not registered git worktrees.

The newest retained clones (`manafold-p12-fix/zhaozhou`, `manafold-p15-eye/zhaozhou`, and `manafold-p12-fix/Upheaval`) do contain the final revisions, but they should be treated as evidence snapshots rather than the canonical working location.

### Residue worth preserving

Most retained `manafold-*` clones are clean stale ancestors. One exception contains useful uncommitted QA evidence:

- `manafold-p15-qa/zhaozhou`: an 88-line TASK_LOG extension with reproduced gates/bank checks;
- `manafold-p15-qa/Upheaval`: the uncommitted R-8 fog-bleach QA finding;
- `manafold-p15-qa/qa-plates/QA-fog-pigment-PAIR-3x.png`: comparison plate outside git.

The final site card carries the practical warning, but those exact QA artifacts are not present as blobs in latest main. Do not purge that clone before deciding whether to salvage them.

### Which records to trust

- Trust the final site/card commit and deploy receipt for the delivered generation.
- The committed `MANAFOLD-INDEX.md` is stale at its header and still says pass 12; it is not the final-status authority.
- File modification times on checked-out media are not provenance. The pass-15 session correctly used git history and per-generation receipts.

## Run/session inventory

The record is unusually rich but its status metadata is poor:

- **52 historical Manafold run folders are recoverable** across retained snapshots/clones; **51 are committed** on final zhaozhou main.
- The pass-15 architect created `PASS-15-PLAN.md` without creating a run folder.
- No Manafold run is indexed in `ARCHIVE.md`.
- Many `TASK_LOG.md` headers still say `In Progress` even when their bodies explicitly say closed, pushed, or published.
- The lane logs stop before the final coordinator rendered and deployed pass 15. Therefore their last local statements (“I did not publish”) are true for those lanes but **not** the final project state. The later site commit, deploy receipt, and production byte comparison settle the conflict.

### Condensed chronology

#### 2026-09-05 — naming, passes 4–6

- Pass 4 architecture and implementation renamed Unnamed02 to **Manafold**, established the folding-mana centrepiece, rebuilt eyes/antenna/body presentation, added directional damage, rendered, and deployed.
- Pass 5 fixed mana/antenna occlusion, eye ring, seam and media problems; review/QA then exposed white-steam mana, unreadable folds, weak eyes, static presentation, and non-failable instruments.
- Pass 6 added the moving rig, continuous antenna skin, stronger pink, eye construction and mana experiments. The ten-variant mana reel found that separation plus a drawn edge produced the first nameable ring. QA then found a metre/mm probe bug, inert eye gates, and smear disabled on 12/15 clips.

Representative runs: `RUN-20260905-0916-manafold-pass4-architecture`, `RUN-20260905-0933-manafold-pass4-implementation`, `RUN-20260905-1522-manafold-pass5-fixes`, `RUN-20260905-2036-manafold-p6-impl`, `RUN-20260905-2121-manafold-experimental-mana-reel`.

#### 2026-09-06 — passes 7–11

- Pass 7 repaired smear bounds, eye mechanisms and framing, then rendered/published; review found the antenna still read as a mitred strap and folds remained planar.
- Passes 8–10 progressively added independent hinges, saturated speed-driven smear, intermittent shapes, creature-relative mist, silhouette exclusion and return-arm work. Several proposed arm fixes were rejected on reach evidence rather than forced through.
- Pass 11 diagnosed blend windows and tiny out-of-plane motion, reduced mist/shell occlusion and shipped further eye/fold work. Its own log ends during encode, but the later owner inventory confirms the 22/22 publish.

Representative runs: `RUN-20260906-0204-manafold-p7-impl`, `RUN-20260906-0348-manafold-p7-render-publish`, `RUN-20260906-0705-manafold-pass8-impl`, `RUN-20260906-0936-manafold-pass9-impl`, `RUN-20260906-1446-manafold-pass10-impl`, `RUN-20260906-2035-manafold-pass11-impl`.

#### 2026-09-07 to 2026-09-08 — pass 12 and recovery

- A durable owner inventory found 22 open items, 6 owner-judgment items, and 7 missed entirely.
- Parallel pass-12 lanes tackled the round body, independent nodules, bounce/stretch, theatrical clips, eyes, fog/light/texture and speed trails.
- QA caught that eye travel was driven by **0/23 clips**, corpse deform froze on one lane, and light ratios had drifted. The fix run recovered the eye driver, repaired its axis-blind gate, fixed corpse resurrection/death snap and merged main.
- The long final-publish coordinator rendered successive integrated banks, published a fresh 28-subject bank, then continued into passes 13 and 14.

Representative runs: `RUN-20260907-1740-manafold-owner-inventory`, `RUN-20260907-1801-manafold-pass12-plan`, the `p12-implA`/`implB`/`2a`/`2b` lanes, `RUN-20260908-0635-manafold-p12-qa`, `RUN-20260908-0822-manafold-p12-fix`, `RUN-20260908-0957-manafold-p12-final-publish`.

#### 2026-09-08 to 2026-09-09 — passes 13–14

- Pass 13 fixed eye parallax/depth, root-wrap presentation, unsafe deploy switches and theatrical timing; review still found overlong dagger lenses, tiny stars, weak taunt and missing lightning figures.
- Pass 14 improved body segmentation, taunt holds, bounce, corpse sag and camera/light/mana tooling. Review still found the dagger eyes, dead hover section, hasty framing, blown apex clipping and wrap ghosts. QA correctly refuted “mesh density” as the remaining body-read cause; squash amplitude was the issue.

Representative runs: the three `manafold-p13-impl*` lanes, `RUN-20260909-0130-manafold-p13-by-eye-review`, the three pass-14 implementation lanes, `RUN-20260909-1512-manafold-p14-by-eye-review`, and `RUN-20260909-1512-manafold-p14-qa`.

#### 2026-09-09 to 2026-09-10 — pass 15

- The unlogged architect diagnosed read failures rather than dead channels and produced `PASS-15-PLAN.md`.
- FX, eye and antenna lanes rebuilt the shell/lightning, corrected camera-relative eye travel and moved the false mid-limb elbow onto ball C.
- Integrated review stopped publication because the first fog revision bleached the ball and because the first eye fix broke seven fixed-camera subjects.
- FX2/FX3 repaired fog placement/tint and its coupled gates; Eye2 structurally fixed the seven-subject camera regression and repaired blind eye instrumentation.
- **The individual lane logs end here and say they did not publish.** The main coordinating session then rendered all 28 clips from `d7b5cceb`, encoded, updated the site at `f95c60cc`, deployed, and production-byte-verified the result. That final coordination has no dedicated run folder, which is why archaeology from run logs alone gives the wrong answer.

Pass-15 run set: `RUN-20260909-1921-manafold-p15-fx-fog-lightning`, `RUN-20260909-1922-manafold-p15-lane-eye`, `RUN-20260909-2116-p15-lane-antenna-real-bones`, `RUN-20260909-2304-manafold-p15-qa`, `RUN-20260909-2306-manafold-p15-by-eye-review`, `RUN-20260909-2336-p15-lane-fx2-fog-bleach`, `RUN-20260910-0607-p15-lane-fx3-fog-not-bleach`, and `RUN-20260910-0610-manafold-p15-lane-eye-2`.


