# Task Log: RUN-20261008-1428 - Upheaval framing follow-ups W329/W323/W330

**Created:** 2026-10-08 14:28 UTC+02:00
**Status:** In Progress
**Working Directory:** runs/CLAUDE-RUNS/RUN-20261008-1428-upheaval-framing-followups/

---

## Objective

Lane _lanes/upheaval-framing, branch lab/fix-framing (from main 65377660). (1) W329 map header vs COMMAND banner overlap; (2) W323 follow-rig framing at twin_shear 2250-2280 (cliff fills frame); (3) W330 temper attract tree trunk -- only if origin/main contains a44b42e7.

---

## Progress Timeline

### 2026-10-08 14:28 UTC+02:00 - Task Started

- Generated Run ID: RUN-20261008-1428
- Created working directory
- Initial context: fetched origin: a44b42e7 NOT on origin/main at 14:28 -> W330 deferred, re-check at end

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

## W329 done (c0a231c3, pushed)
STACK chosen over hide: banner is the map's only wizard readout; chip names the exit. Banner under chip when chip covers its span; tabs/badges below banner only when their row reaches it. UNDER ATTACK line gets own backing. AI channel banner_rect/chip_rect + 3 new checks. 240p 331/0, 1080p 329/0.
Before/after: build/framing/w329/{before,after}_240p_9_tabs_top_2x.png, {before,after}_1080p_9_tabs_top_2x.png (+ follow, cycle).
Next: W323 fall framing in cam_rig.

## W323 done (080e561f, pushed)
CAM1 fall framing; cam1.fall_* knobs; fall_frame default 2 = SWING, chosen by eye on hands-off renders (lift reads as a crane shot, both is close to swing). Judge data/judge/fall_framing.judge.json. Not while sliding (ri.slide, W307), down a shaft or aiming; player orbit wins. Before/after: build/framing/w323/{before,opt0_hands,after}_2230_2320_2x.png. Open: t2240-2260 is still wall (face 3-4 m behind). studio_cam3_direct3d12 fails identically with fall_frame=0, so it is not caused by this.
Merged origin/main (d9008481) for W330.

## W330 done (59e2e076, pushed)
The trunk was the altar's wooden cage post; the pad and air eyes stood inside the cage. Ten candidates, judged in their real view slots (22 pad, 23 air; the lens differs per slot). Pad (14,4,-4)->(-2,3,14), air (-36,5,-6)->(-4,12,30). Whole show (9000 frames, seed 5): build/framing/w330/final_sheetA.png + final_sheetB.png, all clean. Pairs: build/framing/w330/w330_pad_before_after_2x.png, w330_air_before_after_2x.png.
Ledger 9b513b7b. Next: final gate.
