# Task Log: RUN-20260917-2318 - Finish Manafold passes 16 and 17

**Created:** 2026-09-17 23:18 UTC+02:00
**Status:** In Progress
**Working Directory:** runs/CLAUDE-RUNS/RUN-20260917-2318-manafold-pass16-pass17/

---

## Objective

Finish, verify, integrate, encode, and publish Manafold Pass 16 from its exact final4 generation; then inventory all deferred Manafold work from owner directions, run reports, findings, and git history and complete a distinct Pass 17 whose required new expression feature includes authored eye-size morphing larger and smaller in motion.

---

## Progress Timeline

### 2026-09-17 23:18 UTC+02:00 - Task Started

- Generated Run ID: RUN-20260917-2318
- Created working directory
- Initial context: recovered interrupted Pass 16 after final4 rendered successfully (28 subjects, 11,592 frames, accepted binary MD5 `1255A8F8DEE778F7E76DCC7759D678B0`); prior session failed while opening nine review images in one request.
- Owner goal: finish Pass 16 and then a complete history-driven Pass 17; eye scale must morph both larger and smaller for expression.
- First action: inventory exact repository/worktree state, all durable owner directions, newer reports, prior run artifacts, deferred findings, and git history before changing Pass 17 scope.
- Owner reiterated delivery discipline: commit and push logical closures and publish each finished pass as soon as its review/QA gate clears.

### 2026-09-18 - Claude Code payload-failure diagnosis

- Paused creature work to diagnose the repeated `API Error: 400 Invalid JSON: length limit exceeded` rather than retrying the poisoned session again.
- Confirmed global settings JSON is syntactically valid and this Claude Code build recognizes `autoCompactEnabled`, `autoCompactWindow`, and `precomputeCompactionEnabled`.
- Measured the failed session without reopening its pictures: the transcript is 34,058,648 bytes and contains 27 PNG `Read` results occupying 32,924,055 bytes, with individual base64 payloads of 338–680 KiB. The last successful request was only about 183k input tokens, so the immediate failure is a raw serialized-request/JSON-length limit, not exhaustion of the 1M model context. The image strings alone reached 16,449,844 characters, while the persisted transcript reached roughly 34 MB; the server reported its JSON length limit before the token window was close to full.
- The three automatic retries necessarily rebuilt the same oversized request and could not recover. Merely reading images one-at-a-time is also insufficient because their tool results accumulate in the next request. Future review will use reduced multi-sheet composites and isolated/fresh review contexts, or compact/clear between small batches; never resume the poisoned session for image review.
- Requested a Claude Code-specific documentation/source check for exact compaction-setting semantics and reload behavior before changing the current 150k setting again.
- Found the decisive precedence bug locally: the actual session launcher is `C:\programmieren\_devenv\ai.ps1`, and its GPT branch exported `CLAUDE_CODE_AUTO_COMPACT_WINDOW=872000`. That process environment overrode the valid user setting; editing `settings.json` alone therefore never changed the failed session's effective window.
- Initially aligned the overrides to the proposed 150k workaround, then rejected that as a permanent global fix after the owner challenged the tradeoff: 150k discards 85% of a nominal 1M context yet still cannot guarantee safety against byte-heavy image payloads. The problem must be bounded by payload-aware workflow, not by globally shrinking text context.
- Backed up both launchers and `~/.claude/settings.json`, then set all future-launch sources to an 800k auto-compaction window with background precomputation. The independent GPT maximum input declaration remains 872k, leaving 72k headroom while retaining most of the model's usable context. Both PowerShell scripts and the settings JSON validate cleanly.
- This already-running session inherited 872k and cannot rewrite its parent environment, so its image review will run in fresh isolated GPT forks whose image payloads never enter the main thread. The next `ai gpt` launch will receive 800k.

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
