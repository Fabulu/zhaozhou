# NET1 fix wave 1 — common rules for every lane (read first)

Context: the owner playtested the NET1 tester packages (HOST + JOIN on one PC) and found many defects. A nine-agent
review is in `C:\programmieren\zencrifice\zhaozhou\runs\CLAUDE-RUNS\RUN-20261004-0743-net1-owner-playtest-review\NET1-REVIEW.md`
— read the rows for your lane. Base for every lane: origin/main = 019fdf07.

## OWNER DIRECTIVE (binding)
"Make sure to fix broken things everywhere not just for the net test." Fix the SHARED code path so single player,
Studio, fullscreen/F11, attract, the player build and net play all get the fix. Every fix gets a test that runs
OUTSIDE net mode where the bug can occur there, plus the net case where relevant.

## Repo and build
- Your worktree is given in your brief. Work, build and test only there. Do not touch other worktrees, especially
  `_lanes/upheaval-coord` (it holds a paused creature branch).
- Read `CLAUDE.md` in your worktree, plus `docs/OWNER-ORDERS-LEDGER.md` rows cited in your brief.
- Configure from **PowerShell** (never Git Bash cmake): `cmake --preset release` (binary dir `build/release` inside your
  worktree). Build only the targets you need: `cmake --build build/release --target <targets>`. Read the BUILD's exit
  code (do not pipe into tail). After the build, check the exe mtime is newer than your edit (stale-binary trap).
- Tests: run your own test exes directly, or `ctest --test-dir build/release -R "<your regex>"`. ONE ctest at a time in
  your tree. Before finishing, run `tools\test-select.ps1 -Build build\release -Extra "<your regex>"` once and report
  the result honestly (pre-existing failures: say which, and show they also fail at 019fdf07 if you claim that).
- Every ctest already sets `UPH_HIDDEN_WINDOWS=1`. Anything you launch by hand that can open a window MUST have env
  `UPH_HIDDEN_WINDOWS=1`. The owner is using this machine: never open a visible window, never go fullscreen.

## Safety (agents must never trigger permission prompts)
- Never use rm / del / rd / Remove-Item / rmdir, and never create junctions or symlinks. Put scratch output in a fresh
  uniquely named folder under your worktree's `build/` (e.g. `build/scratch-<lane>-<n>`); reuse nothing.
- Never kill processes by image name. Kill only PIDs you started.
- No push, no publish, no deploy, no package uploads. Commit locally on your branch only. The coordinator merges.

## Commits
- Small logical commits on your branch as you go. Subject prefix `NET1FIX <lane>:`. End every message with:
  `Co-Authored-By: Claude Opus 5.5 (1M context) <noreply@anthropic.com>`
- Update the owner ledger row(s) you satisfy in `docs/OWNER-ORDERS-LEDGER.md` (status + one line of what changed). Keep it
  to your rows — other lanes edit other rows.

## Quality
- Tests assert the CORRECT behaviour (e.g. "Heal releases"), not the bug. Any new detector/guard: show it fires on a
  planted fault (positive control) before trusting its silence.
- Every look/feel value is a named knob in data, not a literal.
- No receipts/provenance machinery, no hardening theatre. Small, direct fixes. Delete dead code you replace.
- Visual work is judged by LOOKING at gameplay-camera frames (hidden window render), not by metrics alone.

## Final report (under ~800 words)
What you changed (files), commits, tests added and their results, test-select result, anything you could not do and
why, and any owner decision you made by default (state it so it is cheap to reverse).
