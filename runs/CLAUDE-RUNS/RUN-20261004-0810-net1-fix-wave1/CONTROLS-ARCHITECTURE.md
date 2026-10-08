# Controls architecture: a proposal for the owner

Architect pass, 2026-10-04. Input: `CONTROLS-INVESTIGATION.md` (same run) and the recon tree `_lanes/upheaval-controls-recon` @ 55d72858.
I checked its key claims in code; the ones this design depends on are cited below. Design only: nothing here is built.

Framing (owner, 2026-10-04): *"My orders are all provisional, we don't know what good controls for this game look like."*
So the ledger rows are treated as past experiments that point at needs, not as constraints to reconcile.

## Summary

Today the game has two hidden mouse states, "captured" and "free". Nothing on screen names them, they behave
differently on every surface, and Esc is the only way out of one of them. I propose two layers of work.
**Layer 1 is the same whatever controls we end up with.** It adds one input state machine and one routing path,
shared by Studio windowed, fullscreen, F11, look_fill, the player build, net host and join, single player and
attract. It also adds an always-visible mode chip, a single meaning for Esc, and a pause menu with a controls card
in the player build. **Layer 2 makes a control scheme a data file.** The decision bench switches schemes live, so you
can play eight genuinely different control models (A-F, S and S+, §2) in real matches and pick by feel. Changing our minds later
is then a data edit, not a rewrite. The bench starts on **C (two stances)**, with the extreme signposting described
in §4. Layer 1 can start today. Layer 2 needs no further decision from you; it only needs you to play it.

**Revision 2, 2026-10-04.** This revision folds in the owner's answers. It adds three more models (D, E, F) and the
stance signposting and visuals design (§4), and it settles the open decisions (§5).

---

## 1. The needs, and why they fight

| Need | What it wants from the mouse / pad |
|---|---|
| **Direct action and aiming** (walk, jump, dive, shoot) | Relative mouse-look and a centre crosshair: fast, precise and physical. The pad does this naturally. |
| **Commanding creatures** (select, box-select, order, groups) | A **pointer** that moves freely over the 3D view or a map, plus two buttons: select and order. |
| **Camera** | One owner at a time. The mouse can turn the view or move a pointer, but not both at once. |
| **Spell casting** | Some spells want the crosshair (fireball). Others want a placement point (area spells). Fire mode must be obvious. |
| **Map** | A deliberate strategic layer for precise work with many units. It must never be needed for small orders. |
| **Pad vs mouse** | The pad has no pointer. Any pointer task on the pad becomes a stick cursor or a target snap. |

**The core conflict:** aiming wants the mouse captured, while commanding wants it free. Every control model is a
choice about who owns the mouse, and when. A second, smaller conflict is about the buttons: LMB can't mean "fire",
"select" and "capture" all at once. Today it means all three, depending on hidden state.

## 2. Control models (A-F, S, S+)

Each model is one scheme file. All three share the map (zoom out / M / pad View), the spell wheels (Z/X) and the
fire-mode crosshair.

### Model A: "Shooter". Always captured, the crosshair is the pointer
- In play the mouse is always captured. You select a creature by putting the crosshair on it and pressing LMB.
  RMB gives the context order at the crosshair: attack an enemy, move to ground, guard a friend.
- Quick orders such as Follow and Wait are on keys. Box select and other many-unit work happen in the map.
- **Costs:** commanding is slow and imprecise at range, and box select exists only in the map. You have to look
  at whatever you order.
- **Gains:** one state in play, so there is nothing to get lost in. It plays the same on the pad.

### Model B: "Cursor". A free pointer, with mouse-look while a button is held (strafe movement; S below is the tank-control version)
- In play the cursor is always visible. Pointer RTS works everywhere in the 3D view: click, box, Shift, Ctrl and
  RMB order. The camera follows behind the wizard.
- Holding RMB (or a knob-chosen key) gives mouse-look. Spells aim through the pointer, the aim law that FIX10 removed.
  It is a held quasi-mode: release the button and you are back, so there is nothing to escape out of.
- **Costs:** aiming is weaker. Fast shooting at moving targets suffers, and fire mode has to aim at the pointer.
  The pad can't follow this model, so it plays Model A's law. That makes "pad and mouse in the same mode" true only
  at the level of concepts.
- **Gains:** commanding is first-class. Nothing is ever captured, so capture bugs vanish by construction.

### Model C: "Two stances". Explicit, named and symmetric
- The game view has two named stances. **AIM** captures the mouse with a crosshair, like Model A. **COMMAND** frees
  the cursor in the same 3D view for pointer RTS, like Model B, with the camera following and turning on the keys.
- **One key toggles between them, the same key both ways.** The candidates are Tab, MMB click or Caps Lock, and the
  judge file holds all three. On the pad the toggle is R3: the right stick then drives a ground cursor while the left
  stick still walks.
- This is today's captured/free split made honest. It has a name, a chip, the same key in and out, the same camera
  law in both stances, and Esc plays no part in it.
- **Costs:** there is a mode, and the player must manage it. It adds a toggle to a hand that is already busy.
- **Gains:** both aiming and commanding are at full strength. It is the smallest step from the code that exists.

**Settled by the owner:** the bench starts on **C** ("C is best but needs to be extremely well signposted"). A and B
stay one switch away. None of the three is quite right yet, so D, E and F explore beyond the question of who owns
the mouse.

### Model D: "Read the reticle". Context verbs, no command stance at all
- **The idea.** Play is always captured, as in A, but the thing under the reticle decides what each button means, and
  the reticle shows that meaning before you press anything.
- **What the buttons do, by target:**
  - On an enemy, LMB casts the armed spell, or if nothing is armed it sends your selected creatures to attack it.
  - On your own creature, LMB selects it. LMB held and swept across creatures paints them into the selection (Pikmin's brush, aimed with the reticle).
  - On ground, RMB gives a move order to that point.
  - On a friend, RMB orders guard. On a structure or hole, RMB gives the matching verb.
- **The reticle changes shape** per verb (cast / attack / select / move / guard), with a verb word under it at
  384×240. Magnetism snaps to units within `ctl.ctx.snap_px`.
- **Serves:** aiming and commanding at full speed in one state. It is close to how Brütal Legend and Mass Effect
  squad orders feel.
- **Costs:**
  - **Ambiguity in a melee.** Is the click a spell or an attack order? That needs a priority rule (a knob) and
    sometimes a modifier.
  - Big multi-unit work still needs the map.
  - A wrong verb is punishing, so the reticle preview has to be excellent.
- **Pad:** the same reticle. RT casts. A selects or paints. X gives the context order (CMD1's map X, reused in the game view).
- **As data:** a scheme with one stance whose bindings are *target-conditional*: `(stance, input, target_class) →
  action`. The router needs a `target_class` input. It comes from the hover pick that already exists
  (`command_map.cpp:948-952`, generalised to every class and computed on the centre ray). That is the one small
  foundation addition D needs.

### Model E: "Mark and dispatch". Command by pinging the world, the creatures choose who goes
- **No model alters time.** The owner rejected held slow-time for multiplayer reasons, so slow-mo and tactical pause
  are dropped entirely, including the local-only variants.
- **The idea.** Play is always captured. You never select creatures by hand; you **mark the world**, like the pings
  in team shooters.
  - **Tap the mark key** (T, or pad RB) to drop a mark where the reticle points. The mark's verb comes from what is
    there: attack (enemy), take (resource, altar, hole), hold (ground) or guard (friend).
  - **Creatures self-assign** by a dispatch rule: the nearest suitable idle creatures go, `ctl.mark.count` per mark,
    with a role match (fliers to high ground, bruisers to enemies). The rule's weights are knobs.
  - **Double-tap** sends *everyone*. **Hold** the key to aim a mark with a radius, which sets how many go.
    **Tap on an existing mark** cancels it.
  - Follow and Wait become marks too: a mark on the wizard means "with me", and a hold mark means "wait here".
- **Serves:**
  - Commanding in the middle of a firefight, without taking the eyes or hands off aiming.
  - The creatures read as having their own minds, which fits the expressiveness goal.
  - The pad is first-class: one button.
  - Precise "these three, there" still lives in the map.
- **Costs:**
  - **You give up direct control of WHO goes.** A bad dispatch rule feels like the creatures disobeying, so its
    tuning is the whole model.
  - Marks need strong in-world visuals: a pillar, a creature tether, a count.
  - **The dispatch rule must run in the sim**, deterministic and replayable. If it ran in the UI, two peers could
    disagree.
- **Pad:** RB taps and holds a mark, D-pad up means "with me", and D-pad down means "wait".
- **As data:**
  - The mark verbs and the bindings are scheme data, reusing D's `target_class`.
  - A mark is an ordinary order event to a special recipient, "dispatch", through the same `queue_slot` path.
  - **The dispatch resolver is new sim code.** It turns a mark into per-creature orders deterministically. That is a
    small sim packet, not scheme data.
  - The bench can fake it first: a UI-side resolver that issues normal orders to chosen creatures, so the feel can
    be judged before the sim packet exists.
### Model F: "Lead and possess". Commanding through bodies, not a pointer
- **The idea.** There is no pointer anywhere outside the map.
- **Leading:** creatures form a retinue around the wizard and follow and fight where he goes. One command dial is on
  a held key: X, which already opens the creature wheel. Flick the mouse or stick toward a slice and release:
  - Follow;
  - Wait here;
  - Charge (attack what the reticle points at);
  - Guard me;
  - Spread / Tight;
  - **Possess**.
- **Possessing:** possess a creature and the camera flies to it. You play it directly, with its attacks on your fire
  buttons, while the wizard stands still in the world and is vulnerable. You leave by holding the dial again and
  choosing Return. Whatever you possessed, its group copies your targets.
- **Serves:**
  - Commanding by being there, which suits a game about creatures with personality (W-series creature expressiveness).
  - The pad is first-class: a dial and a stick, never a cursor.
  - Precise RTS lives only in the map.
- **Costs:**
  - **Possession is a big new engine capability.** It needs a creature input route in the sim: a slot driving a
    creature's verbs, deterministic, recorded and rolled back. That is a real sim feature, not scheme data.
  - It is weakest at "send those three to that hill" without the map.
- **Pad:** hold Y for the dial. The right stick picks a slice and release orders. Possess and Return are slices.
- **As data:** the dial is scheme data, a radial whose slices are actions, built on the select layer's existing
  wheels (`engine/select`). **Possession can't be scheme data.** It is staged: the bench can ship F *without*
  Possess first ("lead only"), and Possess waits on a sim packet if you like the rest.

### Model S: "Sacrifice shared". One mode, tank movement, the cursor always free (experiment)
The owner's experiment. Sacrifice put strategy and movement in one mode by making movement tank controls, so the
mouse never had to steer the camera.

- **Keyboard:**
  - **A/D turn the wizard, and the camera turns with him** (`ctl.tank.turn_deg_s`, `turn_accel`).
  - **W/S** move forward and back. Shift, Space, E, F and G keep their current meanings.
  - **Strafe on a modifier:** holding `ctl.tank.strafe_mod`, default Ctrl, makes A/D strafe. Ctrl is crouch/slide
    today, so this needs checking on the bench; the alternative is C.
- **Mouse:** the cursor is always visible and never captured.
  - **LMB** selects, box-selects and Shift-adds. **RMB** gives the context order at the cursor.
  - **The armed spell aims at the cursor's ray into the 3D view.** This is AIM2's `pick_ray` through the pointer
    instead of the centre, the path that CTL1 had before FIX10.
  - **Area spells** land where the cursor's ray hits.
  - **Projectile spells** fly from the hand along the cursor ray. They may arc (the existing knob).
  - **Fire mode is unchanged.** Pick a spell and LMB fires at the cursor until RMB or Esc.
- **Camera:** it sits behind the wizard's facing, so turning the wizard turns it. Edge turning (§4.5) is an extra
  that lets you look around without turning him, recentring after `ctl.tank.recentre_ms`. The wheel zooms and rises
  into the map as everywhere.
- **The movement verbs, honestly:**
  - **Jumps and the walk/run gait are fine.** Forward is always "where I face".
  - **Dashes and dives are fine forward and awkward sideways.** A sideways dodge needs the strafe modifier.
  - **Meteor Leap is fine:** it is aimed at the cursor, which is natural here.
  - **Comet Flight is awkward.** Steering a fast flier with A/D turn rates feels like a tank in the sky. It needs a
    faster turn in flight (`turn_deg_s_air`), or flight steered toward the cursor.
  - **Swimming is fine**, because it is slow.
  - **Island flips and wall or ceiling travel are the worst case.** Under gravity flips, "turn left" stays relative
    to the body while the camera rolls, which is disorienting. The camera has to auto-align to the new up vector.
  - **Circle-strafing a rival wizard while shooting is gone without the modifier.** That is the core cost.
- **Pad:** the left stick X axis turns and the Y axis moves, which is tank control. The right stick drives P1's
  cursor all the time, and the cursor reaching an edge turns the camera. R2 fires at the cursor and A selects. In
  practice this is P1 COMMAND with tank movement, playable but slow.
- **Serves:** command and spells, one mode and no stance at all. **Costs:** our movement game. It is an experiment,
  as the owner says.
- **As data:** `movement: tank`, `cursor: free`, `aim_source: cursor`, `camera.align: behind_facing`. The tank
  translation happens in the input fold: A/D become a camera-yaw delta and W/S become forward stick. Movement is
  already relative to the camera (CAM2), so **tank control needs no sim change**.

### Model S+: "Cursor-led". The hybrid that keeps S's single mode and our movement
This is the "solution presents itself" candidate. It keeps S's always-free cursor and one mode, and gives back
strafing.

- **WASD strafe relative to the camera, as in AIM.** Movement feel is untouched.
- **The wizard's upper body faces the cursor**, like a twin-stick shooter seen from behind: spells, Meteor Leap and
  the casting pose all point where you point.
- **The camera aligns lazily behind the direction of movement**, the Mario 64 / Zelda follow camera:
  - on foot, behind where you are travelling, after `ctl.align.delay_ms` of steady movement, at `align_deg_s`;
  - in Comet Flight, behind the velocity, at once (`align.air_mode: velocity`);
  - after a gravity flip, to the new up vector.
  Running in a direction turns the view there by itself, so the hand never needs to steer the camera.
- **Edge turning** (§4.5) is there for looking around while standing still. The left/right edges also count as an
  intentional camera command, and alignment waits `align.after_manual_ms` before taking over again.
- **Tank turn only while the cursor is busy** (an optional knob, `ctl.align.tank_when_busy`). While LMB or RMB is
  held for a box drag or an order drag, A/D turn the camera instead of strafing, so you can sweep the view without
  dropping the drag.
- **Pad:** the left stick strafes and the right stick drives the cursor. The camera aligns behind movement. L2 held
  turns the right stick into look. That is close to P1 COMMAND made permanent.
- **Serves:** strategy and movement in one mode, with aiming at the cursor.
- **Costs:**
  - Aiming at a fast target through a free cursor is less precise than mouse-look.
  - Strafing sideways while the camera stays put needs the alignment to wait, so the alignment delay is critical.
  - Upper-body facing is a new animation layer.
- **As data:** `movement: strafe`, `facing: cursor`, `cursor: free`, `aim_source: cursor`,
  `camera.align: behind_move`.
- **New primitives it needs:** `facing: cursor` (does the sim accept a facing separate from the movement
  direction? This must be checked; if not, it is a small recorded input field) and the `behind_move` / `velocity`
  align rules.
- If S+ plays well, it may make Model C's stance switch unnecessary. That is the hope.
### How the models differ

| Model | Who owns the mouse in play | Where commanding happens | The pad is... | Foundation additions |
|---|---|---|---|---|
| A Shooter | always captured | crosshair + map | the same | none |
| B Cursor | always free (look on hold) | pointer, everywhere | A's law | pointer aim stance |
| **C Two stances** | toggled, named | either stance + map | R3 toggle, ground cursor | none |
| D Reticle | always captured | the verb under the reticle | the same | `target_class` input |
| E Mark | always captured | pings; creatures self-assign | first-class (RB) | `target_class`; dispatch resolver = small sim packet |
| F Lead | always captured | dial + bodies + map | first-class | radial actions; Possess = sim packet |
| S Sacrifice | always free | the cursor, everywhere | P1 cursor + tank stick | none (tank is a fold transform) |
| S+ Cursor-led | always free | the cursor, everywhere | P1 cursor + strafe | `facing: cursor`, align rules |

C stays the starting default. One idea worth trying is **giving C's COMMAND stance a lifted, higher camera (no time change).**
That would make the stance switch both obvious and cool, and §4 makes it one of the visual variants.

## 3. Control sheet (keyboard and mouse / pad)

Bindings are scheme data. These are the proposed defaults.

**Shared by every model:**

| Input | Action |
|---|---|
| WASD, Space, Shift, Ctrl, E, G, F, C | Wizard movement and actions, as today. |
| Pad: left stick | Walk. |
| Pad: right stick | Look. |
| 1-4, Z wheel / pad LB + face button | Pick a spell, which arms fire mode. |
| LMB while armed / pad RT | Fire. |
| RMB click while armed / pad B | Disarm. |
| X held | Creature wheel. |
| M, wheel out past the far limit / pad View | Enter the map. |
| M, wheel in at the closest span / pad View | Leave the map. |
| **Esc / pad Start** | **Back one layer** (settled). Order: wheel → armed spell → map → open Menu. Esc never changes stance. In the Menu, Esc resumes. |
| F1 | Controls card. This is the Menu opened on its Controls page. |
| F9 | Lens cycle. Also in the Menu, and now in the player build too. |
| F11 | Fullscreen (settled). It is the only key that leaves fullscreen. |
| ~~Alt tap~~ | Deleted (settled). Alt is only the walk modifier. |

**In play (not in the map, nothing armed):**

| Input | A: Shooter | B: Cursor | C: AIM stance | C: COMMAND stance |
|---|---|---|---|---|
| Mouse move | Look | Moves the pointer | Look | Moves the pointer |
| LMB | Select under the crosshair (Ctrl / double-click: all of that kind) | Select / box / Shift-add | Select under the crosshair | Select / box / Shift-add |
| RMB click | Context order at the crosshair | Context order at the pointer | Context order at the crosshair | Context order at the pointer |
| RMB held | (nothing) | Look | (nothing) | Look |
| Wheel | Zoom / rise into the map | Same | Same | Same |
| Toggle key (Tab / MMB / Caps) | (nothing) | (nothing) | → COMMAND | → AIM |
| Follow / Wait | Judge candidates (see §6) | Same | Same | Same |
| **Pad** | A's law: face buttons act, D-pad gives the quick orders (candidate) | A's law | A's law | Touchpad toggle (R3 fallback); full scheme in §4.4 |

(D, E, F, S and S+ are specified in §2; their bindings are scheme files.)

**In the map:** unchanged from CMD1 (`engine/command/command.hpp:19-32`), plus Esc to leave. I'd remove Backspace
as a second exit key unless you object.

## 4. Stance signposting and visuals (C first, and any stance model)

The owner wants the stances **extremely well signposted** and **cool**. The rule is that the player should know the
stance from **any one** of three channels: peripheral vision (the screen edge), the centre of the screen (the
reticle), and the world (the creatures and the wizard). Sound, plus rumble on the pad, confirms each change.

Everything below is a knob under `ui.stance.<stance>.*` or `ui.stance.transition.*`, and it lives in the scheme
file next to the stance it dresses. It is tuned at 384×240 canonical by looking (art law). Hard pixel edges,
dithering and palette colours fit that resolution, while soft gradients turn to mush.

### 4.1 The parts

**The transition (about 250 ms, knob `ui.stance.transition.ms`):**
- **Camera:** in COMMAND it rises and pulls back a little (`cam_rise_m`, `cam_back_m`, `cam_pitch_deg`) and the
  FOV widens (`fov_delta_deg`); in AIM it settles back to the shoulder. It eases, never snaps. The camera itself is
  presentation only, so it is the same in net play. No time change in any variant.
- **Sweep:** a one-shot dithered ring or rune sweep from the screen centre to the edges in the stance colour
  (`sweep_style`, `sweep_px`).
- **Reticle morph:** the crosshair's four ticks fly outward and become the corner brackets of the command pointer,
  and the reverse on return. It takes about 6 frames and reads at low resolution.
- **Sound:** AIM gets a short, tight "draw" (a breath in plus a string). COMMAND gets a low horn or a creature-call
  chord. These are `snd_enter` per stance, and the volume is a knob.

**Persistent identity (it never fades while you are in the stance):**
- **Edge frame:** a 1-2 px frame in the stance colour around the picture, with a dithered inner glow
  (`edge_px`, `edge_glow_px`, `edge_alpha`). By default AIM is warm amber and COMMAND is cool teal, both palette entries.
- **Pointer:** AIM shows the centre reticle (and the fire-mode spell ring when armed). COMMAND shows a free pointer
  sprite that changes per verb under it (select hand / move arrow / attack sword / guard shield).
- **Mode chip:** bottom left. It shows the stance glyph and word plus the toggle key from the scheme data
  (`Tab ⇄ COMMAND`), and it reads the pad glyph when the pad is the active device.
- **Colour grade:** COMMAND gets a slight cool grade (`grade_tint`, `grade_amount`). Where the lens/post stage
  isn't available it falls back to a HUD-layer dithered overlay.

**In-world feedback:**
- **COMMAND:** all of your creatures get a 1 px palette outline (`creature_outline`) and a small floating sigil
  above each one (its group number or role). Selected creatures pulse, and enemies get a thin red outline when the
  pointer is near them.
- **AIM:** the outlines fade out and the world is clean.
- **The wizard:** in COMMAND he raises his off hand with a glowing rune (`wizard_cmd_pose`, `hand_glow`); in AIM the
  spell hand glows when a spell is armed. Both are presentation-only layers on the existing animation; no sim change.

**Pad:**
- **Rumble:** one firm pulse for AIM and two light ticks for COMMAND (`rumble_*`).
- **DualSense light bar:** the stance colour.
- **Adaptive trigger:** resistance on RT in AIM, slack in COMMAND. This needs SDL3's PS5 effect report; if that
  doesn't work it is skipped, and the knob says so.

**Teaching (first time only, then never):**
- **The first time a stance is entered,** a one-line card under the chip says what it is for and how to leave:
  "COMMAND -- point and click your creatures. Tab: back to AIM".
- **Wrong-stance nudges.** Examples: pressing LMB three times on your own creature in AIM without hitting it
  (`nudge_misses`), or trying to box-drag. These show "Tab: COMMAND to pick creatures by pointer", at most
  `nudge_max` times.
- **Storage:** a profile file, not browser-style ephemera, so the cards stop showing once learned. The Menu's
  Controls page can reset them.

### 4.2 Three visual treatments for the bench (`data/judge/stance_visuals.judge.json`)

| Variant | Feel | What it switches on |
|---|---|---|
| **V1 "Sigil"** (restrained) | Clean and HUD-forward | Edge frame, chip, reticle morph, sound and rumble. No camera move, no grade, no outlines. The floor: always clear, never showy. |
| **V2 "Spellbound"** (recommended start) | Magical and diegetic | All of V1, plus the rune sweep, the wizard's hand rune, creature outlines and sigils, a light cool grade and a small camera rise (about 1.5 m). The stance is a spell the wizard is holding. |
| **V3 "God's eye"** (loud) | A dramatic shift of perspective | All of V2, with a bigger rise and pull-back (about 5 m up, FOV +15°). The world desaturates except your own creatures, which stay in full colour, and there is a vignette in your god's colour. COMMAND feels like looking down as a god. |

You play all three in the same scenario and switch live. The knobs inside each variant stay adjustable
afterwards, so the winning variant can be mixed with pieces of the others.

### 4.3 The rest of the screen
- **Mode flash:** every layer change (AIM, COMMAND, MAP, MENU) flashes the name at the top centre (`ui.mode_flash_ms`).
  It replaces the "mouse captured" hint (`game_view.cpp:1381-1393`).
- **The Menu is a centred card** with Resume, Controls (generated from the active scheme file), Lens, Fullscreen, Quit
  and, in the Studio and bench only, Control scheme / Stance visuals.
- **Pausing:** in single player the Menu pauses the game; in net play it doesn't, and the card says "match continues".
  This is a pause, not slow time.


### 4.4 COMMAND on the pad (DualSense)

Facts from the code that this design builds on:
- The D-pad already issues quick orders in play: up attacks, down follows, left holds (Wait), right retreats
  (`engine/command/command.cpp:775-778`).
- R3 is the camera recenter today (`lab_input.cpp:163`).
- The map already has a full cursor-and-paint pad scheme (`command.hpp:19-32`).

**Entering and leaving.**
- **The touchpad click toggles AIM ⇄ COMMAND.** It is big, easy to find, and unused. On pads without a touchpad the
  toggle falls back to R3, and recenter moves to a double-tap of R3. The knobs are `ctl.pad.toggle` and
  `ctl.pad.toggle_fallback`.
- Esc's pad twin, B, backs out one layer as usual, but it never changes stance.
- Leaving restores AIM, with the camera exactly as it was before.

**In COMMAND, the left stick still walks the wizard.** You are never frozen.

**Variant P1 "Cursor and paint"** (the map's scheme brought into the 3D view; recommended start):
- **Cursor:** the right stick drives a ground cursor that starts at the screen centre.
  - Acceleration is set by `ctl.pad.cur_speed`, `cur_accel` and `cur_expo`.
  - Magnetism snaps the cursor to units within `cmd.snap_px` and slows it over them (`cur_sticky`).
- **Selecting:**
  - **A tap** selects what is under the cursor.
  - **Holding A and sweeping** paints creatures into the selection with a brush whose radius is `paint_r`.
  - **A double tap** selects all of that kind on screen.
  - **R1** selects everything of yours on screen, and **R1 held** selects the whole army.
- **Ordering:**
  - **X gives the context order at the cursor:** attack an enemy, guard a friend, move to ground. Hold X to show
    the formation ghost; the right stick turns it while X is held.
  - **The D-pad gives the quick orders, as in AIM:** up attacks the cursor's target, down follows, left waits,
    right retreats. They work the same in both stances, which makes them the pad's low-friction Follow/Wait.
  - **Y held** opens the orders radial.
- **Camera:** the cursor reaching a screen edge turns the camera, using the same edge logic as the mouse (§4.5).
  **L2 held** turns the right stick back into camera look while held. **L1 + D-pad** assigns control groups 1-4.

**Variant P2 "Target cycle"** (no cursor, closer to lock-on):
- **The right stick flicks between targets.** A flick moves the selection ring to the nearest creature or enemy in
  that screen direction, sorted by angle and then distance (`cyc_cone_deg`, `cyc_flick`).
- **The right stick held still** lets the camera turn slowly, so you can always reach off-screen targets.
- **A** toggles the ringed creature in or out of the selection. **A held** adds every creature you flick across.
- **X** orders against the ringed target. On empty ground X moves to the point under the screen centre.
- **Costs and gains:** it is faster for a handful of units and has no fiddly cursor, but it can't point at bare
  ground precisely; the map handles that.

**Pad feedback in COMMAND:**
- The light bar is the stance colour, teal by default.
- Two light rumble ticks on entering COMMAND, one firm pulse back in AIM.
- A soft tick as the cursor snaps to a unit, and a short buzz when an order is accepted.
- The adaptive trigger goes slack on RT.
- Visuals: the cursor is a palette sprite with a bracket that snaps around a unit. Selected creatures pulse.
- Every strength and duration is a knob under `ctl.pad.fb.*`.

**How this carries to the other models:**
- **B** uses P1's cursor all the time.
- **D** and **F** never need a cursor; they use the reticle or the dial plus the D-pad.
- **E's** RB mark button works the same on the pad.
- **The map** keeps its own CMD1 scheme, which P1 deliberately mirrors, so one learned scheme serves both.
- **Bench:** `data/judge/pad_command.judge.json` (P1 / P2).

### 4.5 Edge-of-screen camera turning (mouse, in COMMAND)

Holding RMB and dragging to turn the camera becomes **optional** (`ctl.cmd.rmb_drag_look`, default 1). The edges
do the work instead:

**Per edge (`ctl.edge.vertical: pitch | pan | none`):**
- **Left and right edges** orbit the camera around the wizard, so he stays in frame. This is yaw.
- **Top and bottom edges** pitch the view by default: top lifts it toward the horizon, bottom tips it down toward
  him. They stay within the stance's limits (`pitch_min_deg`, `pitch_max_deg`).
- **Corners** combine the two.
- **In the map** the same band pans instead of turning, as in an RTS. That is a separate knob, `ctl.edge.map: pan`.

**Feel (all knobs, sized at canonical 384×240 and scaled to the display):**
- **The band:** `band_px` = 10 canonical px, about 2.6% of the width.
- **The speed:** it ramps from 0 at the inner edge of the band to `max_yaw_deg_s` = 120 at the outer edge, with
  `ramp_expo` = 2 so the slow end gives fine control. Pitch uses `max_pitch_deg_s` = 60.
- **The delay:** `dwell_ms` = 180 before it engages.
- **Leaving the band stops it** at once, easing out over `stop_ms` = 80.

**Not firing by accident:**
- **The dwell delay** means a pointer that only passes through the band, on its way to a HUD element, never turns
  the camera.
- **The band is cut out wherever HUD sits on that edge:** the portrait panel, the chip and the spell bar.
  `GameView` passes those rects to the router, so the HUD stays fully clickable.
- **While a mouse button is held,** for a box drag or an RMB formation drag, edges do nothing unless
  `edge_during_drag` = 1.
- **Edges only work in the COMMAND stance with the Layer at Play,** never with the Menu or a wheel open.

**Windowed Studio, and wherever the pointer can leave the picture:**
- **Edges are active only while** our window has OS focus **and** the pointer is inside the game view's image rect
  (`ViewSlot::img_rect`). The band is measured from that rect, not from the monitor.
- **The pointer leaving the image rect stops the turn.** Nothing turns from outside the picture, and a pointer
  over a Studio panel never turns the camera.
- **`ctl.edge.confine`** keeps the pointer inside the picture while in COMMAND, via SDL's mouse-rect, so the edge
  stays reachable. It defaults to on in fullscreen and the player, and to off in the windowed Studio, where you
  need to reach the panels.
- This is the one per-surface knob default, and it is stated as allowed difference 6.

**The cue on screen:**
- **Before the delay ends,** a dithered chevron strip (`»`, 3-4 px) fades in on the active edge, at
  `cue_idle_alpha`.
- **While turning,** it brightens in proportion to the speed and slides in the direction of the turn.
- **In the HUD cutouts** it never draws.
- Its colours come from the stance palette, so it reads as part of COMMAND's identity.
- **Bench:** `data/judge/edge_turn.judge.json`: (a) edges plus RMB drag (the default), (b) edges only, (c) RMB
  drag only (today's behaviour), (d) edges that pan the camera instead of orbiting it.
## 5. Decisions

**Settled by the owner on 2026-10-04:**
1. **The bench starts on Model C.** It must be extremely well signposted (§4).
2. **Esc means back one layer:** wheel → armed spell → map → Menu, and in the Menu it resumes.
   One press does one thing, and Esc never changes stance.
3. **The Alt tap that releases the mouse is deleted.** Alt is only the walk modifier.
4. **F11 toggles fullscreen**, and Esc no longer leaves Studio fullscreen.
5. **No control model may alter time** (rejected for multiplayer). Slow-mo and tactical pause are out.

6. **The Sacrifice experiment (S) gets a slot**, along with its hybrid S+. Any experiment is one scheme file plus a
   bench entry.

**Still open, all decided by playing on the bench, not in prose:**
- the winning model (A-F, S, S+);
- the visual treatment (V1-V3);
- the pad COMMAND variant (P1 / P2);
- the edge-turn variant;
- C's toggle key (Tab / MMB / Caps);
- the Follow/Wait binding;
- D's priority rule in a melee and E's dispatch weights.

**The one prose question:** does F's Possess earn a sim packet? Ask it only if "lead only" F plays well.

---

## 6. Technical plan

### 6.1 The state machine (one, shared by every surface)

```
Layer:   Attract | Menu | Play | Map          (exactly one)
Stance:  scheme-defined list, e.g. [aim] (A), [cursor] (B), [aim, command] (C)
Overlay: wheel_open, spell_armed              (orthogonal flags; already exist in select/aim)
```

| Transition | Trigger | Effect |
|---|---|---|
| any → Menu | Esc at the bottom layer; focus loss of ANY of our windows; capture failure; a scenario stopped | — |
| Menu → Play | Resume, Esc, or a click on the game picture outside the card (the click is swallowed) | Returns to the **same stance as before**. |
| Play ↔ Map | Scheme bindings, which default to M / wheel / pad View; Esc leaves the Map | Leaving restores the same stance. |
| Play stance ↔ stance | The scheme's toggle binding | — |
| Attract → Menu | Any input | — |
| Scenario or match start (launch, player, net start) | — | Play, with the scheme's first stance. |

There are two derived outputs, and both are pure functions of the state. Nothing else may set them.

- **`cursor_captured`** = Layer==Play ∧ stance.cursor==captured ∧ our window has focus ∧ no text input.
- **`camera_frame`** = stance.camera. One law per stance.
  - This deletes the history-dependent framing (`aim.cpp:1257-1258`: `hold_unreleased` / `dev.released`).
  - It also deletes the reframe when a different device is touched. `aim_hub.cpp:92-97` keeps picking the look
    curve and no longer decides the framing.

### 6.2 The single routing path

```
SDL events (all windows) ─► InputFrame { keys, mouse Δ/buttons/wheel, pads, focus/window events }
   ─► ControlRouter::step(state, scheme, frame)  →  { transitions[], actions[] }
   ─► consumers:  aim layer (fire/disarm/look) · command layer (select/order) · camera · UI (menu/chip)
   ─► orders:     inst.queue_slot(slot, ev)   (ONE queue call for every order source)
```

**The scheme format: every model is a JSON file, and there is no per-model code path.** The router and its consumers
interpret the format; a model is only data. **Adding an experiment means one `data/controls/<id>.controls.json`
plus one option in `controls_model.judge.json`.** (Owner: *"experiments have a space."*)

```jsonc
{ "id": "stances_c", "title": "C: two stances",
  "stances": [
    { "id": "aim", "entry": "default",                       // default | toggle | hold | always
      "cursor":   { "policy": "captured", "aim_source": "centre" },   // captured | free | free_confined; centre | cursor | target_under
      "movement": { "mode": "strafe", "facing": "camera" },  // strafe | tank ; camera | move | cursor
      "camera":   { "frame": "shoulder", "align": "none" },  // shoulder | follow | tactical ; none | behind_facing | behind_move | velocity | up_vector
      "edge":     { "on": 0 },
      "visuals": "spellbound.aim", "teach": "aim.first" },
    { "id": "command", "entry": "toggle",
      "cursor":   { "policy": "free", "aim_source": "cursor" },
      "movement": { "mode": "strafe", "facing": "camera" },
      "camera":   { "frame": "tactical", "align": "none" },
      "edge":     { "on": 1, "vertical": "pitch" },
      "visuals": "spellbound.command", "teach": "command.first" } ],
  "toggle": { "kbm": "Tab", "pad": "Touchpad", "pad_fallback": "R3" },
  "bindings": [                                              // (stance, input, when) -> action; first match wins
    { "stance": "aim",     "in": "LMB", "when": { "armed": true },                  "do": "Fire" },
    { "stance": "aim",     "in": "LMB", "when": { "target": "mine" },               "do": "Select" },
    { "stance": "command", "in": "LMB_drag",                                        "do": "BoxSelect" },
    { "stance": "*",       "in": "RMB_click", "when": { "armed": false },           "do": "Order" },
    { "stance": "*",       "in": "Pad_DDown",                                       "do": "QuickFollow" } ],
  "knobs": { "ctl.tank.turn_deg_s": 160, "ctl.edge.band_px": 10, "ctl.align.delay_ms": 400 }  // per-scheme knob defaults
}
```

- **Abstract actions:** `Look, Fire, Disarm, Select, BoxSelect, Paint, SelectAllKind, SelectArmy, Order, OrderGuard,
  QuickFollow, QuickWait, QuickAttack, QuickRetreat, Mark, Radial(slice), ToggleStance, Map, Back, Menu, Help, Lens,
  Fullscreen, Zoom, CursorMove, CameraTurn`.
- **The `when` conditions are:** `armed`, `wheel_open`, `target` (none / mine / enemy / friend / ground / structure),
  `device` and `held_ms`. That is enough for D's context verbs and E's marks.
- **How the models express themselves:**
  - **A:** one stance, captured / centre / strafe.
  - **B:** one free stance, with `Look` bound to RMB held.
  - **C:** two stances with a toggle.
  - **D:** one stance whose bindings are all `when.target`.
  - **E:** `Mark` bindings.
  - **F:** `Radial` slices.
  - **S:** one free stance with `movement.mode: tank` and `camera.align: behind_facing`.
  - **S+:** one free stance with `facing: cursor` and `camera.align: behind_move`.
  - The pad schemes P1 and P2 are binding blocks for `device: pad`.
- **Every feel number is a knob:** the scheme's `knobs` block only sets the defaults, and the bench overrides them.
- Scheme files hot-reload like knobs. The Menu's Controls page and the mode chip are generated from the file.
- **A loader check:** an unknown enum value, an action with no consumer, or an input bound twice in one stance with
  overlapping `when` is a load error, never a silent ignore.

**The Layer-2 engine primitives the format needs.** Each one is general and used by more than one model. Nothing is
model-specific code.

| Primitive | Used by | Where it lives | Sim change? |
|---|---|---|---|
| `aim_source: cursor` (spells along the pointer ray) | B, S, S+, C-command | aim layer; CTL1's pre-FIX10 path behind `aim1.c.mouse_centre` | no |
| `target_class` under the centre ray or cursor | D, E, A/C select | the hover pick (`command_map.cpp:948-952`), generalised | no |
| `movement.mode: tank` (A/D → camera yaw, W/S → forward) | S | the input fold; movement is already relative to the camera (CAM2) | no |
| `facing: cursor` (upper body faces the pointer) | S+ | needs checking: a recorded facing field if the sim lacks one | **maybe** |
| `camera.frame: tactical` (the lifted command view) | C (V2/V3), D/E optional | camera (CAM1 frames) | no |
| `camera.align` rules: behind_move / velocity / up_vector | S, S+ | camera | no |
| Edge turning and pointer confinement (§4.5) | B, C, S, S+, the map | router plus camera | no |
| The 3D-view pad cursor (P1) and target cycling (P2) | B, C, S, S+ | generalised from the map's pad cursor (`command.cpp`) | no |
| `Radial(slice)` actions | F, E optional | the select layer's wheels | no |
| The stance visuals runtime (§4) | all | HUD / post / presentation pose layers | no |
| Mark dispatch resolver | E | **sim** (deterministic); a UI fake first | **yes, small** |
| Possession | F | **sim** creature input route | **yes, large; deferred** |
- `fps_capture.hpp`'s pure-policy style is kept. The router is its replacement, a pure function with no SDL and no
  ImGui. That makes it testable headless.
- **Allowed per-surface difference 1, the window:** relative mode is applied to **the OS window that holds the
  active game view** (`ViewSlot::img_viewport` → SDL window). In the Studio that is the main window or the F11
  viewport window; in the player it is the main window.
- **Allowed per-surface difference 2, F11:** the Studio pops the focused view into its own borderless window, while
  the player toggles its main window. Docking forces this.
- **Allowed per-surface difference 3, pausing:** the Menu pauses single-player instances only.
- **Allowed per-surface difference 4, attract:** it never enters Play.
- **Allowed per-surface difference 5, Studio-only actions:** F6/F7 scheme cycles, transport and the view menu are
  extra actions, gated by `studio_services_allowed` and routed through the same router. Lab, ortho and free-fly
  cameras are Studio tools outside the game machine, and they say so on their own chip.
- **Allowed per-surface difference 6, edge confinement:** the default for `ctl.edge.confine` is on in fullscreen and
  the player, and off in the windowed Studio (§4.5). Edge turning itself is identical everywhere.

### 6.3 Branches to delete or merge

| Where | What happens to it |
|---|---|
| `studio_app.cpp:3099-3104` | Player F-key filter. Replace it with action gating; F1, F9 and F11 work in the player. |
| `studio_app.cpp:3135-3158` | Ad-hoc LMB/focus/Alt/F1/Esc capture edges and the "Esc leaves fullscreen" branch. Move all of it into InputFrame. |
| `studio_app.cpp:3139` | Focus loss from the main window only. Watch every window we own. |
| `studio_app.cpp:3159-3189` | F6/F7 handlers. These become Studio-gated actions. |
| `studio_app.cpp:3213-3254`, `fps_capture.hpp` (whole) | The capture policy. ControlRouter replaces it, including the `by_click` and `kLeftC` scheme-coupled release and the swallow logic. |
| `studio_app.cpp:3251` | `SetWindowRelativeMouseMode(win, …)` on the main window. Apply it to the active view's window. |
| `studio_app.cpp:673, 683` | `released`-history and the raw Esc read by the aim layer. The aim layer gets Back/Disarm actions instead. |
| `engine/aim/aim.cpp:765-770, 872-880, 1257-1258` | RMB-click and Esc disarm reading raw keys, and the framing hold. These become actions plus `camera_frame`. |
| `studio/core/aim_hub.cpp:92-97` | Device choice keeps the look curve; it no longer affects the framing. |
| `modules/command_map.cpp:894` | The RTS-blind-when-captured test. Use the stance's Select/Order actions. |
| `modules/command_map.cpp:948-952` + `fps_capture.hpp:92` | The NET1FIX "hover_mine selects instead of capturing" special case. It becomes the scheme binding "Select under the crosshair". |
| `modules/command_map.cpp:1966-1981` + `command.cpp:936-939, 1087, 1181-1183` | Map enter/exit read directly (M, View, Backspace, wheel). Route these through Map/Back actions. |
| `modules/command_map.cpp:1012, 1054, 1941, 1998, 2068` | `inst.queue(ev)` → `inst.queue_slot(slot, ev)`. **This is the joiner order-drop bug:** `queue` pushes to slot 0's `pending` (`sim_instance.hpp:155`), and `net_bridge.cpp:174` drops it for any joiner. Confirmed by reading; repairing it falls out of the single path. |
| `modules/game_view.cpp:405-411` | F9 read in the view. Make it a Lens action, which reaches the player too. |
| `modules/game_view.cpp:437-438, 1381-1393` | "F11 / Esc" and "mouse captured" hints. The mode chip and flash replace them. |
| `modules/judge_bench.cpp:1356-1359` vs `game_view.cpp:1664-1688` | Shift+F10 fires both. Give the bench a distinct action/key (e.g. Ctrl+F10). |
| `studio/ai_control.cpp:2881` | Esc for AI point mode. It becomes a Back consumer at the top of the stack. |

The Studio panel Esc handlers (world_*_panel) only act when an ImGui panel has focus. Their focus means the game
isn't in Play-captured anyway, so they are out of scope.

**The two runtime bugs flagged elsewhere:**
- **Joiner orders:** fixed by the `queue_slot` row above.
- **Capture in the F11 window:** fixed by the window-targeting and every-window focus rows above.

### 6.4 Files touched

- **New:** `studio/core/control_router.hpp/.cpp` (state machine, router and scheme loader), `studio/core/stance_fx.hpp/.cpp`
  (signposting runtime), `data/controls/{a_shooter,b_cursor,c_stances,d_reticle,e_mark,f_lead,s_sacrifice,s_plus}.controls.json`,
  `data/judge/{controls_model,controls_quick_orders,stance_visuals,pad_command,edge_turn}.judge.json`, `modules/pause_menu.cpp`
  (allowed in the player via `player_mode.hpp:92`).
- **Edited:** `studio_app.cpp`, `fps_capture.hpp` (deleted), `aim.cpp`, `aim.hpp`, `aim_hub.cpp`, `command_map.cpp`,
  `command.cpp`, `game_view.cpp`, `judge_bench.cpp`, `player_mode.hpp`, `net_panel.cpp` (its quit item routes to
  the Menu), `input_map` panel (it reads the scheme file).

### 6.5 Order of work, sized for one implementer

**Layer 1: model-agnostic, start now. All its decisions are settled (§5).**
1. ControlRouter plus InputFrame, headless. Ship a single scheme file, `stances.controls.json`, that encodes **today's
   behaviour honestly** as Model C: AIM is today's captured state and COMMAND is today's free state, with an explicit
   toggle. Write the parity test harness (§7) at the same time.
2. Route the aim layer, the command layer and the map through actions. Make the `queue_slot` change, which fixes joins.
3. One `cursor_captured` and one `camera_frame`, applied to the right window. Focus on every window.
4. The mode chip, the flash and the pause Menu with its generated Controls page, in Studio and player alike.
   Turn on F1, F9 and F11 in the player. Add the stance visuals runtime with V1 "Sigil", plus the teaching cards.
5. Delete the branches in §6.3, then run the parity suite and do a human QA pass.

**Layer 2: exploration. It follows Layer 1 and needs no owner answer; it only needs play.**
6. **The format primitives with no sim change**, in order of payoff:
   - the C visuals (V2/V3, the `tactical` frame);
   - edge turning;
   - the P1 pad cursor in the 3D view, then P2;
   - `aim_source: cursor`;
   - `target_class`;
   - tank movement;
   - the align rules;
   - radial actions.
   Each primitive ships with the scheme file that first uses it: C (the full visuals), then B, D, S, S+ and F
   (lead only).
7. **The judge files:**
   - `controls_model` with every scheme;
   - `stance_visuals` (V1-V3);
   - `pad_command` (P1/P2);
   - `edge_turn`;
   - `controls_quick_orders`.
8. **The owner plays.** The winners become defaults by editing knobs; the losers stay as bench options.
9. **Sim packets only on demand:** E's dispatch resolver after its UI fake plays well, and `facing: cursor` if S+
   is a contender and the sim lacks a separate facing. F's Possess comes last, and only if you ask for it.
## 7. Test plan

- **The parity suite, `test_controls_parity`:** one synthetic input script, `tests/data/controls_script.json`.
  - It contains key, mouse and pad events plus focus loss, Alt+Tab, the F11 toggle, window creation and closing,
    a map round trip, arming and disarming, Esc at every layer and a capture failure.
  - It is driven through the real event pump with one **surface adapter** per surface: Studio windowed, Studio F11,
    look_fill, player, net host, net join (two-peer loopback), single player and attract.
  - **It asserts byte-identical transition logs and action logs across all surfaces** (attract's documented
    difference excepted).
  - It asserts that `cursor_captured` and the window it lands on match the expected table on every frame.
  - It asserts that every order reaches the sim on the issuing peer's slot, **on the join too**.
  - It runs once per scheme file.
- **Positive controls, as the instrument law requires:**
  - A committed mutant adapter that watches focus on the main window only. It must fail the F11 step.
  - A mutant that routes orders through `inst.queue`. It must fail the join step.
  - Assert the correct behaviour (orders land, focus releases), never the bug.
- **Wheel durability:** zoom and rise into the map respond after every release/reacquire cycle in the script.
- **Human QA checklist:** for each surface and each device (KB+M and DualSense):
  - Launch, and you are in Play with the chip showing.
  - Switch stance and see the chip and flash.
  - Alt+Tab out and back, and you land in the Menu; one Resume brings you back.
  - Esc walks back exactly one layer each time and never does two things.
  - The map round trip returns the same stance and framing.
  - The player's Menu: Controls page, Lens and Quit all work.
  - F11 in and out with capture still working.
  - A net join gives orders that the creatures obey.
  - Touching the pad and then the mouse never reframes the camera.
- **Scheme coverage:** the parity suite runs every scheme file. A loader test feeds in a malformed scheme, which must
  be refused; this is the loader check's positive control.
- **Extra human QA:**
  - In COMMAND, the edges turn the camera only after the dwell.
  - Passing over the portrait panel never turns the camera.
  - In the windowed Studio, moving the pointer onto a panel stops the turn.
  - The pad touchpad toggles the stance, the light bar and rumble change with it, and the D-pad quick orders work
    in both stances.
  - In S, try Comet Flight and an island flip, and note what is awkward.
- **Bench:** `controls_model`, `stance_visuals`, `pad_command`, `edge_turn` and `controls_quick_orders` `.judge.json`,
  in the JUDGE1 shape
  (`data/judge/aim_scheme.judge.json` is the format reference). Each sets `ctl.scheme` / the binding knobs in a
  scenario with creatures and enemies, for example twin_island.
