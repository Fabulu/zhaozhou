# S+ ("cursor-led"): where it breaks, how to fix it, two variants

Investigative architect pass, 2026-10-04. Owner: *"S+ sounds cool, send another investigative architect after it,
see if you can come up with improvements and maybe one or two variants that could make it work."*
Inputs: `CONTROLS-ARCHITECTURE.md` (v2) §2 S / S+, `CONTROLS-INVESTIGATION.md`, and the code at
`_lanes/upheaval-controls-recon` @ 55d72858. This is design only. Code claims are cited; nothing was run.

## Summary for the owner

S+ is worth building, but not exactly as v2 wrote it. Reading the sim turned up three facts:

1. **The wizard never strafes. He runs like Mario**, turning toward the stick. v2's "WASD strafe" does not exist in any
   scheme today. That is good news: S+ keeps the SM64 moveset untouched.
2. **The free-cursor camera S+ wants already exists, and so does its worst bug.** With the cursor free and no
   button held, the sim's own follow camera swings in behind the wizard. Hold A for a while and the camera
   follows him round, so he runs in a circle. That is your W148 complaint, and plain S+ would ship it.
3. **"Body faces the cursor while the legs run elsewhere" already exists in the sim, but only while casting.** A
   *mobile* spell turns him to the target while the stick keeps moving him: Sacrifice's run-cast. Spreading that
   to every bolt spell gives back circle-strafing a rival while shooting, with no new sim code.

I propose a fixed base S+ and two variants:

- **α "Run-and-gun"**: S+ done properly. The game draws its own cursor, which stays pinned to the world point it is
  over. The camera leans toward the cursor and turns at the edges, and the circle-run is fixed. Spells cast on the
  move. The pad gets a **leash**: a pointer the right stick swings around the wizard. One mode, no stance.
- **β "Point, then aim"**: α, except that arming a bolt spell drops the cursor and gives you a centre crosshair
  with mouse-look. The shot fires and the cursor comes back. This is C with the toggle replaced by the decision you
  were already making.

**Recommendation:** build α first, because every piece of it is also a piece of β and of C's COMMAND stance. Then
bench α, β and C side by side. My bet is that β wins on the mouse and α wins on the pad. That is fine: they share
one scheme format.

---

## 1. What S+ is

One mode, no stance. The mouse cursor is always visible and is the only pointer: it selects creatures, gives
orders and aims spells. The keyboard (or left stick) runs the wizard with the full SM64 moveset, relative to the
camera. The wizard's upper body turns toward wherever the cursor points. The camera follows lazily behind his
travel, so running somewhere turns the view there without the hand steering it. **Why it is attractive:** the
two halves of the game (Mario-grade movement and Sacrifice-grade commanding) share one screen and one hand
position. There is no toggle to forget, no capture state to lose and no Esc trap. A creature can be ordered
mid-jump, because the hand that orders is not the hand that jumps.

## 2. Where it breaks (honest list)

**Precise platforming.**
- *The circle-run.* With the cursor free, `cam_dyaw` is 0 (`lab_input.cpp:170-176` only feeds mouse motion while
  RMB is held or the mouse is captured). The sim then auto-rotates its camera behind `face_yaw` whenever he moves
  (`wizard_core.cpp:1461-1466`). Since the stick is read in that camera's frame (`:588-593`), holding A swings the
  frame round and he runs a circle. CTL2's fix, `hold_dither`, only applies while RMB is held or the mouse is
  captured (`lab_input.cpp:178`), so **it does nothing in a free-cursor mode.**
- *No look.* A free cursor gives no fast camera turn and no pitch. Looking up a chimney, at a ledge or across a gap
  needs either edge travel (slow) or a held look button (a quasi-mode).
- *Gravity flips and wall kicks* re-orient the body. The sim already holds and latches the camera through these
  (`cam_hold`, `ctl_latch`, `grav_cam_hold`), and any S+ camera law must not fight that.

**Aiming while moving.**
- *The cursor swims.* The cursor is a screen position. When the camera auto-turns, the world slides under a still
  hand, and the aim point drifts off the target without the player doing anything. This is the most important
  failure, and v2 does not mention it.
- *Fast targets.* A pointer tracking a strafing wizard is weaker than mouse-look. That is true by nature and
  cannot be designed away, only offset with snap or ADS (β).
- *Full-body facing would break the moveset.* Skids, side flips (stick reversal against the facing), long jumps and
  dives all read the facing or the forward speed along it (`fwd`, "along face_yaw", `wizard_core.hpp:234`; e.g. the M2
  dive's `fwd` gate at `moveset2.cpp:317`, the staff's axis at `attack.cpp:191`). A sim facing
  that follows the cursor in normal locomotion would wreck SM64 feel. **So facing the cursor must be presentation
  only, except during casts.**

**Camera ownership.** Up to five writers would want the yaw: auto-align, edge turn, a held look, the arrow keys
and recentre, plus the sim's ledge and flip holds. Without one arbitration rule, the camera "moves on its own".
That is W205's exact complaint.

**Pad.** The right stick can be a cursor or a camera, not both. v2's pad S+ ("right stick = cursor, L2 = look")
is P1 COMMAND made permanent, and the L2 hold *is* a stance switch. **It collapses into C** with a held toggle.

**Netplay determinism.** The camera yaw is **sim state**, hashed and recorded: `FollowCam` lives in `WizardState`,
and only `cam_dyaw` moves it. v2 §4.1 says "the camera itself is presentation only". That holds for framing (rise,
FOV, shoulder offset in `cam_rig`) but **is wrong for yaw.** Every S+ camera law therefore has to come out of the
input fold as `cam_dyaw`. That is deterministic for free (it is recorded), but it rules out a pure-render camera.
Also, writing the cursor's target every tick is **not sim-neutral**: melee turns toward a valid target
(`attack.cpp:182`), Meteor Leap uses it (`meteor_leap.cpp:271`), and so do the reticle lock (`world_ai.cpp:499`)
and the aim face (`world_grav.cpp:73`).

**Readability for a new player.**
- One mode is easy to learn, but one cursor carrying four meanings (aim, select, order, deselect) is not.
- A camera that turns by itself confuses "which way is forward" for anyone who is not an SM64 player.

## 3. Improvements to the base S+ (all of them carry into both variants)

**I1. Keep the SM64 run; drop "strafe".** WASD feeds the stick exactly as today. The movement feel is unchanged by
construction.

**I2. The cursor belongs to the game, not the OS.** In Play the mouse is always relative, and the pointer is a
game-drawn sprite at a router-held position in canonical image space.
- **World anchoring** (`ctl.cursor.anchor: world | screen`). When the camera turns by Δyaw, the cursor moves on
  screen to stay over the same world point. Your hand stays still and so does your aim. This kills the swimming
  cursor.
- Confinement to the picture, edge detection and HUD cutouts become trivial, and are identical in the Studio,
  fullscreen and the player.
- The same sprite and code drive the pad pointer (P1 or the leash), so mouse and pad share one cursor.
- In the windowed Studio, the cursor crossing the image rect hands over to the real OS pointer at that spot
  (`ctl.cursor.release_at_rect`, default on in the Studio only). Panels stay reachable without Esc.

**I3. One camera arbitration rule, in the fold.** Every source emits a yaw request, and the fold picks:
**manual** (held look, edge or lean, arrows, right stick) beats **recentre**, which beats **align**. After any
manual input, align waits `ctl.align.after_manual_ms` before acting. The fold then *owns* the yaw: it emits the
winning `cam_dyaw` every tick and tells the sim not to auto-rotate (see I5). The sim's own ledge framing, flip
holds and gravity latches stay in the sim untouched.

**I4. The anti-circle law.** Align only when travel is mostly forward. If the stick sits more than
`ctl.align.side_hold_deg` (default 50°) off camera-forward, the camera holds. This is the sideways twin of the
sim's backpedal guard, P5F `follow_auto_max` (`wizard_core.cpp:1453`). Running sideways then runs sideways, and
running forward lets the camera settle in behind.

**I5. Facing = look-at presentation plus mobile casts.**
- **Presentation:** head, torso and staff turn toward the cursor's world point, clamped to `look.torso_max_deg`
  (about 100°). Beyond that only the head turns. It reads from the slot's *recorded* target, so remote peers see
  every wizard look where its player points, and nothing is hashed.
- **Sim:** at cast time the body really turns. That already happens: `cast_motion` (`spells.cpp:87-106`) turns to
  the target, and instant spells snap (`:199-205`). The S+ scheme sets `spell.<id>.mobile = 1` for the bolt
  spells, so the wizard keeps running while he casts. Fire mode with repeated clicks then *is* circle-strafing.
  This is a knob change only; it needs no new sim code.

**I6. A context cursor with a preview.** The pointer sprite shows the verb before the click: select (hand), move
(arrow), attack (sword), guard (shield), fire (spell rune when armed). The priority is fixed: armed → fire; own
creature → select; enemy with a selection → RMB attack; ground → RMB move / LMB deselect, drag box. This is v2 D's
`target_class`, applied at the cursor.

**I7. Rejected from v2's S+:** "tank turn while the cursor is busy". Changing what A/D mean in the middle of a run,
near a ledge, is a fall waiting to happen. Edge turning during a drag (`edge_during_drag`) covers the need.

## 4. Variant α, "Run-and-gun" (S+ done properly, one mode)

**Mouse + keyboard**

| Input | Action |
|---|---|
| WASD, Space, Shift, Ctrl/C, E, G, Q | SM64 run and verbs, as today (Q = Meteor Leap, G = staff, aimed at the cursor within `attack.target.range`) |
| Mouse | The game cursor (world-anchored) |
| LMB | Context: fire if armed, otherwise select / Shift-add / drag box / deselect on ground |
| RMB click / drag | Context order at the cursor / formation drag |
| **MMB held** | Free look (a quasi-mode; release gives the cursor back where it was). **MMB tap** = recentre (today's R3) |
| Arrow keys | Look, as today (CAM3) |
| Wheel / M | Zoom / rise into the map |
| 1-4, Z, X | Spells (arm fire mode) and wheels, as today; RMB click disarms |
| Esc | Back one layer (settled) |

**Camera:** the lean law. The camera yaw drifts toward the cursor once it is more than `ctl.lean.deadzone` (as a
fraction of the half-width) off centre, at a rate rising to `ctl.lean.max_deg_s`. With world anchoring this is a
*stable* loop: turning brings the cursor back toward the centre. **Edge-only turning is the same law with
deadzone ≈ 0.95**, so the bench switches between them with one knob. On top of that sit align behind travel (I4)
and the after-manual wait (I3).

**Pad: the leash** (this is what keeps α out of C's shape).
- **Left stick:** run.
- **Right stick:** a pointer *around the wizard*. The direction is relative to the camera, and the deflection sets
  the distance out to `ctl.leash.max_m`. It is twin-stick aiming, drawn on the ground, with soft snap to units in a
  cone (`leash.snap_deg`). Released, it decays back to his feet.
- **Pushed hard past the rim** for `leash.dwell_ms`, it orbits the camera that way. That is the mouse's edge law,
  in polar form. So the right stick always points and never stops being a pointer.
- **R3:** recentre (unchanged). **RT:** fire at the leash. **D-pad:** the quick orders, now aimed at the leash
  target (up = attack it, left = wait *there*).
- **Touchpad click:** select under the leash. **Touchpad hold:** paint along the leash sweep. **L3** is the
  fallback for pads without a touchpad. Fine selection stays in the map (View).

**What the player sees:** no stance chrome, because there is no stance. The cursor sprite carries the verb, and a
thin dotted line runs from the wizard's hand to the cursor's world point when it is armed. The leash is a short
glowing tether on the ground. The edge and lean chevrons from v2 §4.5 appear. The mode chip reads "PLAY".

**Engine cost:**
- The game cursor (I2) plus world anchoring: router and HUD.
- The lean/edge/align arbitration in the fold.
- The `kCamOwned` input bit (§7). It can be faked first with the existing hold dither.
- The look-at pose layer: presentation.
- The leash pointer, generalised from the map's pad cursor (`command.hpp:21`).
- Per-scheme `spell.*.mobile` knobs.
- **No new sim state, and one new sim condition** (`kCamOwned`).

**The failure I expect:**
- Fast duels. A pointer against a strafing rival loses to crosshair players.
- Looking up. Vertical platforming (chimneys, skyline walls) wants pitch, and the lean law is yaw-only by default
  (`ctl.lean.vertical: pitch` is the knob).

**How the bench reveals it:**
- `aim_range`'s existing `aim.score` probe: hit rate on the moving dummies against C.
- In `skyline_parkour`: how often you reach for MMB-look. The tape records it, and a count per minute is a fair
  comparison number.

## 5. Variant β, "Point, then aim" (intent-driven stances)

α in every respect, except for the moment a bolt spell is armed.

- **Arming a bolt spell** (1-4 or the Z wheel picking Fireball, Lightning and so on) enters **AIM**. The cursor
  sprite collapses into a centre crosshair, the mouse becomes mouse-look and the camera eases to the shoulder (the
  existing `aim_frame 3`). It is a shooter's aim-down-sights, entered by the choice you were already making.
- **Leaving:** the cast completes (one-shot spells), RMB click, Esc or a re-pick drops you back to the cursor. The
  cursor reappears **at the screen centre, on what you just shot**. `ctl.ads.return: on_disarm | stay` decides
  whether a repeating spell keeps you aiming until you disarm.
- **Area spells and Heal keep the cursor** (`ctl.ads.spells: bolts | all | none`). Placing an Earth Wave wants a
  pointer, not a crosshair.
- **Optional explicit toggle** (Tab or Caps, `ctl.ads.toggle`) for players who want to aim with nothing armed, for
  example to steer the staff by crosshair.

**Mouse + keyboard:** as α. In AIM: mouse = look, LMB = fire, RMB = disarm, WASD = run with the camera held (the
existing CTL2 dither).

**Pad:** the arm-to-aim rule carries over directly. Holding **RT** with a bolt armed turns the right stick from the
leash into look-with-curve (the existing `pad_curve` path, `aim.cpp:1266-1285`). Releasing it fires, and the stick
is a leash again. The pad never needs a toggle: the trigger already is one.

**What the player sees:** v2 §4's signposting, triggered by arming. The V2 "Spellbound" treatment fits literally:
the stance *is* the spell in his hand. The edge frame turns amber, the reticle morphs (cursor brackets fly in to
become the crosshair ticks), the "draw" sound plays and the hand glows. On return the ticks fly out into the
cursor. Each transition is the strongest possible cue, because it is caused by your own action half a second
earlier.

**Engine cost:** α, plus a stance `entry: on_arm` in the scheme format and a router `when` condition
`armed_class: bolt | area | self`. No sim change beyond α's.

**The failure I expect:**
- Players who want to aim with nothing armed (the staff, scouting) will look for the toggle.
- The cursor jumping to the centre on return may disorient. `ctl.ads.cursor_return: centre | before` is the knob.

**How the bench reveals it:**
- In `two_wizards_arena`, watch for the "I want to aim and nothing is armed" moment (a G press while moving the
  mouse wildly).
- Count disarm-to-first-click time against α, from the tape.

## 6. How the S+ variants relate to C

They are **one scheme family**. C is two stances entered by a toggle. β is the same two stances, entered by arming,
with the toggle optional. α is β with AIM never entered. In the scheme file the difference is two fields:

| | COMMAND/cursor stance | AIM entry | Toggle |
|---|---|---|---|
| **C** (v2) | camera on keys, cursor free | toggle only | Tab / MMB / Caps |
| **β** | α's camera, game cursor, look-at, mobile casts | arming a bolt (+ optional toggle) | optional |
| **α** | same | never | none |

So **α's cursor stance should become C's COMMAND stance outright.** v2's COMMAND has "the camera following and
turning on the keys". α's lean, align and anti-circle camera, plus the world-anchored game cursor, is simply a
better COMMAND. With that in place, C, β and α differ only in how AIM is entered, and the bench is three knob sets
on one scheme. If β wins, C's "extremely well signposted" requirement is met with the least chrome: the stance
change rides on an intent the player cannot miss. If the owner still prefers C, it is the same build.

## 7. Bench plan

**Judge file:** `data/judge/controls_splus.judge.json` (JUDGE1 shape, `aim_scheme.judge.json` as the reference).

| Option | Purpose |
|---|---|
| `S+0` v2 as written (sim auto-align, screen cursor, no anti-circle) | The **control**. It should show the circle-run and the swimming cursor. If it doesn't, my diagnosis is wrong; check that before building more (the instrument law). |
| `alpha_edge` α, lean deadzone 0.95 | Edges only |
| `alpha_lean` α, deadzone 0.4 | The leaning camera |
| `beta` β, `ads.spells: bolts` | Point, then aim |
| `C` v2 C with α's COMMAND | Reference |
| Pad sub-option `leash` / `P1` | On α and β |

**Arenas** (all exist; no new level is needed):
1. **Movement:**
   - `movement_arena` at level 1: ramps, chimneys, gaps, wall kicks, the plain SM64 set.
   - `skyline_parkour` at level 9: walls, overhangs, Meteor Leap.
   - `flip_lab`: a rim flip and a hole drop.
   Run each route; watch the camera on sideways runs and after flips.
2. **Aim:** `aim_range` (moving and strafing dummies, plus the `aim.score` probe, which measures while you decide)
   while running between marks.
3. **Skirmish:** `twin_skirmish`. Send three creatures to a well while kiting an enemy band and casting. Then
   `two_wizards_arena` for a rival duel (circle-strafe while shooting).

**What to watch for**, written into the bench hint:
- Does he ever run a circle you didn't ask for?
- Does your aim drift while the camera turns?
- How often do you reach for the look button?
- Can you order a creature without stopping?
- On the pad: does the leash feel like aiming or like fiddling?

**Comparison numbers, recorded from tapes for comparison only** (art law: the decision is by feel):
- look-button seconds per minute;
- unrequested camera turns, meaning the stick held sideways while the yaw drifts more than 90°;
- `aim.score` hit rate;
- order latency (time from wanting to the order being given, approximated as the time between the creature
  appearing on screen and the order).

## 8. Engine prerequisites: what Layer 1 must leave room for

1. **Separate the camera *framing* from the camera *yaw*.** v2 §6.1 makes `camera_frame` a presentation output. It
   also needs a **`camera_yaw_policy` that lives in the input fold** and emits recorded `cam_dyaw`, because the yaw
   is sim state. Edge turning (in v2 already), lean, align and the anti-circle law all go there. If Layer 1 routes
   edge turning to `cam_rig`, it will desync the stick frame from the view.
2. **The cursor policy is an enum, not a bool.** Use `os_free | game_cursor | look` instead of
   `cursor_captured: bool`. Layer 1 can ship with only `os_free` and `look`, but the router must own a pointer
   position in canonical image space and a `game_cursor` slot. Otherwise α, β, P1 and the leash each grow their
   own pointer.
3. **Reserve auxiliary input bits.** `LabInput::target_valid` uses bits 0-2 (`lab_input.hpp:91-95`), and every
   consumer tests the byte as non-zero. Reserve bits 3-7 as aux flags, with old tapes reading 0:
   - **`kCamOwned` (bit 3).** The sim skips only the plain auto-rotate branch (`wizard_core.cpp:1461`); ledge
     framing, flip holds, recentre and gravity behave as before. It is per slot, so one player on α and another on
     C coexist. (A world knob such as `follow.auto_min_speed < 0` would also disable it, but knobs are world-wide.)
     The bench can start with the existing hold dither and no sim change, then switch to the bit.
   - **`kFaceTarget` (bit 4), reserved.** It is held for an optional "aim-walk while armed" sim state, if mobile
     casts turn out not to be enough. Do not build it unless the bench asks for it.

   This needs no change to the encoding size (`kLabInputBytes` stays at 70) and fits the compact,
   deterministic-input rule.
4. **The target written every tick is a scheme decision, not a free one.** Melee, Meteor Leap, the reticle lock and
   the aim face read it (see §2). The parity suite should hold a positive control: a tape where the target is
   written every tick must change the melee direction against a tape that writes it only on a cast. Assert the
   intended behaviour (the staff goes to the cursor), not an absence.
5. **Router `when` conditions** need `armed_class` (bolt / area / self), and stance entry needs `on_arm` alongside
   `default | toggle | hold | always` (for β).
6. **A presentation look-at pose layer** that reads each slot's *recorded* target, so remote wizards look where
   their players point. It shares a home with v2 §4.1's wizard command pose.
7. **Keep the pointer-ray aim path.** CTL1's `dev.mouse_ray` path (`aim.cpp:952`) survives behind
   `aim1.c.mouse_centre`, and `aim_source: cursor` needs it. Do not delete it in the §6.3 clean-up.
