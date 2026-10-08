# Controls investigation -- input modes, surfaces, owner intent

Investigator pass for the controls UI/UX rethink (owner: "There appear to be two control modes, one you need to esc out
of. It doesn't feel clear what each of them does ... make sure this finally behaves the same everywhere").
Tree: `_lanes/upheaval-controls-recon` @ 55d72858 (NET1FIX input lane head). Paths are under `src/` unless noted.

Tags: **[R]** read in code/docs, **[I]** inferred from reading (not run), **[O]** observed at runtime.
**Nothing here is [O]**: the worktree had no build, and a from-scratch Studio build on the owner's shared machine was not
worth it for a reading question. Every [I] marked "runtime-check" should be confirmed before it is designed around.

## 1. Mode inventory

### M1. FPS mouse capture ("captured") -- the mode you Esc out of
- **What**: relative mouse; cursor hidden; mouse turns the view; aim is the centre crosshair [R] `studio/core/fps_capture.hpp:1-17`, `engine/core/lab_input.cpp:170-173`.
- **Enter**: LMB on a gameplay view whose wizard plays scheme C with the mouse (`eligible`: scheme kShoulder, `aim1.c.fps`=1, `aim1.c.mouse_centre`=1, `device_override`!=pad) [R] `studio_app.cpp:3228-3231`, `fps_capture.hpp:93`. The capturing click is swallowed [R] `studio_app.cpp:1075`. **Exception (NET1FIX)**: if last frame's hover pick was one of his own creatures and no spell is armed, the click selects instead [R] `fps_capture.hpp:92`, `modules/command_map.cpp:948-952`. **Also F1** toggles capture on any view [R] `fps_capture.hpp:83-86`.
- **Leave**: Esc; an Alt *tap* (<500 ms, no other key); window focus loss (main window only); the command map opening; the wizard leaving C [R] `fps_capture.hpp:87-91`, `studio_app.cpp:3138-3139`.
- **Inputs while captured**: mouse = look; LMB = nothing unless a spell is armed (the fold drops LMB under `aim1.ctl`=1 [R] `lab_input.cpp:145`, and game-view RTS is blind while captured [R] `command_map.cpp:894`); RMB = look (redundant) + an RMB *click* disarms fire mode [R] `engine/aim/aim.cpp:765-770`; wheel = zoom / rise into map [R] `modules/game_view.cpp:1762-1773`; M = map (which releases capture).
- **Shown**: the cursor disappears; a top-centre line "mouse captured -- Esc / tap Alt: free the cursor" (new, `input.capture_hint`) [R] `game_view.cpp:1381-1393`; a console note on capture [R] `studio_app.cpp:1252`.
- **Default**: `input.fps_capture`=1 [R] `studio_app.cpp:3215`. **It does not start captured**: every session starts uncaptured and needs a click [R/I].

### M2. Free cursor, C scheme ("uncaptured") -- the other mode
- Cursor visible, but in C **the free mouse does not aim where it points**: it aims down the centre ray (`aim1.c.mouse_centre`=1) [R] `aim.cpp:945-946`. The view turns only with RMB held or arrow keys [R] `lab_input.cpp:170-176`.
- **Two hidden sub-states** decide the camera [R] `aim.cpp:1250-1261`, `studio_app.cpp:673`:
  - *never captured yet* (launch): the shoulder framing is held (`aim1.c.hold_unreleased`);
  - *released at least once* (Esc/Alt/focus/map): the follow camera with free look.
  So the same "uncaptured" state frames the camera differently depending on history. Nothing on screen says which.
- LMB: on own creature selects; **anywhere else it captures** -- so game-view box select, click-on-ground deselect and the W135 click-attack on an enemy are unreachable in C with the mouse [R] `fps_capture.hpp:13-16, 92-93` vs `command_map.cpp:980-1034` [I, runtime-check].
- RMB short click = RTS order to the selection (toast if none) [R] `command_map.cpp:1041-1067`; RMB held = look.
- Shown: nothing names this mode.

### M3. Game-view RTS (inside M2)
Pointer selection and orders in the 3D view: click/box/Shift select, Ctrl/double-click all of a kind, RMB order, Alt+RMB guard [R] `command_map.cpp:980-1067`. Active only while not captured, no fire mode, map closed [R] `command_map.cpp:894, 2001-2003`. Shown: selection rings, hover ring + name, portrait panel.

### M4. Command map ("command mode")
- **Enter**: wheel out past `cam.zoom_max_m` + `cmd.enter_push` [R] `command_map.cpp:1856-1870`; **M** (focused view) [R] `:1981`; pad View tap, or View held + right stick [R] `:1966-1978`.
- **Leave**: M; Backspace; pad View; wheel in past the closest span; RT at min span [R] `command_map.cpp:1981, 2031`, `engine/command/command.cpp:936-939, 1087, 1181-1183`. **Esc does nothing** in the map [R] (no handler in `command_map.cpp`/`command.cpp`).
- LMB select/box; RMB order (drag = formation facing); wheel zoom; WASD/MMB pan; Q/E radials; 1-4 groups; F flip island [R] `command.cpp:1094-1188`, `command_map.cpp:2026-2043`. Pad has a full scheme [R] `engine/command/command.hpp:19-32`.
- Shown: a transition, "COMMAND  your wizard: ..." bar, a bottom hint bar with "M back" [R] `command_map.cpp:1642, 1758-1795`.
- **Opening releases capture; closing does not restore it** [R] `fps_capture.hpp:90` (no recapture path) -- you return to M2's *released* sub-state, i.e. the follow camera [I].

### M5. Fire mode (a spell armed)
- **Enter**: pick a spell (1-4, Z wheel) [R] `aim.cpp:871-877`. Mouse only: `fire_ctl` needs `dev.mouse` [R] `aim.cpp:859` -- **the pad has no fire mode** (RT holds/fires).
- **Leave**: RMB click, Esc, re-pick, opening a wheel, a creature order; one-shot spells after a cast [R] `aim.cpp:872-880, 1375`.
- LMB casts; RTS blind [R] `command_map.cpp:889-894`. Shoulder framing held [R] `aim.cpp:1258`.
- Shown: crosshair, spell name, cooldown ring, hint "LMB: fire   RMB / Esc: off" [R] `game_view.cpp:1261-1299, 1335`.
- Fire mode is orthogonal to M1/M2: it can be armed captured or not.

### M6. Selection wheels (spells / creatures)
Z held = spell wheel, X held = creature wheel (scheme A default, `select.scheme.default`); the mouse steers, the scroll wheel turns rings; owns the wheel while open (`owns_wheel`) [R] `engine/select/select.hpp:135`, `select.cpp:420-499`, `studio/core/select_hub.cpp:68-73`. F7 cycles selection scheme [R] `studio_app.cpp:3174`.

### M7. Aim schemes (a hidden global mode)
A cursor, B lock, C shoulder, D assist, F hybrid; default C (`aim1.scheme.default`, owner pick G14) [R] `engine/aim/aim.hpp:151, 172`. **F6** cycles it live [R] `studio_app.cpp:3159-3172`. Capture eligibility depends on it, so F6 silently turns the FPS capture on or off. The aim device also follows "last device touched" (pad wins a tie) [R] `studio/core/aim_hub.cpp:92-97`. And `hold = !dev.mouse || captured || ...` means touching the pad re-frames the camera [I].

### M8. Others (Studio-only unless noted)
- **Alt**: held = walk modifier; a tap = release capture [R] `fps_capture.hpp:76-88`, `lab_input.cpp:96`.
- **Lab / diag cameras**: orbit, ortho and free-fly modes; the wheel = ortho span / fly speed [R] `game_view.cpp:1797-1823`. **Free-cam views**: their own input [R] `game_view.cpp:1762-1766`.
- **AI point mode**: Esc cancels [R] `ai_control.cpp:2881`.
- **Attract**: any input leaves it; capture is never eligible [R] `studio_app.cpp:3106, 3228`.
- **View menu**: Shift+F10 / Menu key (RMB refused in gameplay, W143) [R] `game_view.cpp:1664-1688`. Shift+F10 is **also** the judge bench's "next option" [R] `modules/judge_bench.cpp:1356-1359`: with a judge active and a view hovered, both fire [I].

**Answer to "two modes, one you Esc out of"** [I]: the owner almost certainly means **M1 (captured)** vs **M2 (free cursor)**. In C they differ in everything a hand notices -- cursor shown or not, mouse looks or not, LMB captures/selects vs does nothing, camera framing -- yet both aim at the screen centre. M2 has no indicator, and M1's only exit cues are Esc/Alt.

## 2. Surface matrix

| Behaviour | Studio windowed | Studio F11 fullscreen | look_fill | Player | Net host | Net join | Scenario | Attract | Pad |
|---|---|---|---|---|---|---|---|---|---|
| Click captures (C+mouse) | yes | yes, **but relative mode is set on the main window, not the fullscreen viewport window** [I, runtime-check] `studio_app.cpp:3251` vs `:5161-5163` | yes | yes (main window) | = surface | = surface | yes | never `:3228` | n/a (no pointer) |
| Focus loss releases | main window | **not for the fullscreen window** (only main window id) [R] `:3139` | main | yes | = | = | yes | -- | -- |
| Esc, captured | release (+aim cancel) | release only | release | release | = | = | = | leaves attract | -- |
| Esc, uncaptured | aim cancel | **leaves fullscreen** + aim cancel [R] `:3155-3158` | aim cancel | **nothing** (fullscreen is the OS window, `play.fullscreen` never set) [R] `:3102`, `modules/net_panel.cpp:769` | = surface | = surface | = | -- | B cancels |
| F11 | view to borderless OS window | back | -- | toggles the **main window** [R] `:3101-3102` | = | = | = | -- | -- |
| F1 / F6 / F7 / F9 | all live | all live | live | **F1 only; F2-F12 dropped** (F9 lens "a player may pick" is dead) [R] `:3098-3104`, `game_view.cpp:405-411` | = surface | = surface | live | -- | no scheme cycle on pad [R] |
| Wheel zoom / rise into map | yes | yes (NET1FIX) [R] `game_view.cpp:432` | yes | yes | yes | yes | yes | reaches views [I] | View + RS |
| Pointer live on letterbox bars | -- | no (`hovered` = image item) [R] `game_view.cpp:404` | -- | no | | | | | |
| RMB menu | refused in gameplay; Shift+F10 | same | -- | **no menu** [R] `game_view.cpp:435` | | | | | |
| Click sets focus instance | yes [R] `game_view.cpp:141` | **no** (fullscreen path lacks it) | no | no | | | | | |
| RTS / map orders reach the sim | yes | yes | yes | host yes / **join no** | yes | **NO: `inst.queue` -> slot-0 `pending`, which a joiner's bridge drops** [R] `studio/core/net_bridge.cpp:164-176`, `command_map.cpp:1012,1054,1941,1998,2068`, `studio_app.cpp:3323`; no test covers it [I, runtime-check, HIGH] | yes | -- | D-pad orders also dropped on join |
| Transport (P , . R) | live | live | live | locked | locked [R] `studio_app.cpp:3783, 3811-3815` | locked | live | suppressed | Start/D-pad: same |
| Input delay compensation | -- | -- | -- | net: aim layer only [R] `studio_app.cpp:689`; picks use the current world [I] | | | | | |
| Key-tap latch | yes | yes | yes | yes | yes (0-tick frames keep it) [R] `studio_app.cpp:3821-3824` | yes | yes | | |
| Pause menu / quit | Studio menus | | | **none**; window X / Alt+F4 / start-menu Quit [R] `net_panel.cpp:1119, 1168` | | | | | |

The capture **policy** has no per-surface branch (one call, `studio_app.cpp:3213-3254`) [R]. The divergences are around it: which OS window gets relative mode, which window's focus counts, what Esc falls through to, which F-keys survive, and which event queue orders use.

## 3. Owner intent (quotes from `docs/OWNER-ORDERS-LEDGER.md`, `docs/GAME-GOALS.md`) [R]

- **G14** (L62, 2026-10-01): picked C (FPS) "for mouse and pad" -- *"just do FPS"*.
- **W113** (L207, 2026-09-30): *"A click should really just cast spells"*, then withdrawn the same evening: *"RTS controls in both screens... fuck, I just saw why we don't have the mouse button for fire I guess. Uuuh... undo my previous comment ... if you select fireball, then you go into fire mode. Click fires until player cancels."* Also *"a normal player need never go there"* (the map). The row asks for *"A clear on-screen state shows fire mode is on"*.
- **W115** (L209, 2026-09-30): *"when they zoom out into command mode, view zooms out and turns into a map."*
- **W143** (L237, 2026-10-01): *"right clicking does the studio menu instead of, you know, commanding critters."*
- **W148** (L242, 2026-10-01): *"some kinds of strafing with mouse, sometimes when holding the camera buttons, leave to weird controls"*.
- **W178** (L276, 2026-10-03): *"this doesn't have the fps aiming we talked about that should be default."* The row orders the cursor captured while playing, released by Esc / Alt / clicking out, and says *"a launched scenario starts in it."*
- **W205** (L302, 2026-10-03; row prose, not a verbatim quote): cursor lock/loss on focus, the wheel stops working, *"controls switch around without an intentional player action"*, FPS *"does not start or return correctly"*. The row orders: *"one explicit input-ownership state machine"*; K/M play *"starts in and remains in FPS direct control"*; *"Only an intentional UI interaction or the explicit strategic-zoom layer (W206) suspends direct capture; closing it restores the same FPS state."* Status BACKLOG; it reopens W178 and subsumes W199.
- **W206** (L303): zoom-out = strategy layer; FOLLOW/WAIT need *"a separate low-friction route usable from FPS"*; *"Do not invent the final mouse binding ... provide live switchable candidates and a judge file."*
- **G27** (L317, 2026-09-28, CAM2): *"Controls are relative to the complete wrong thing on all cameras except default."*
- **GAME-GOALS:194**: *"RTS controls also work in the normal view, so a player never has to go there."* **GAME-GOALS:427-431**: permanent FPS; it must *"never ... switch control schemes without an intentional player action."*

## 4. Contradictions

**Code vs owner** [R/I]:
1. W178/W205 *"starts in"* FPS, but play starts **uncaptured** and needs a click (`fps_capture.hpp:93`).
2. W205 *"closing it restores the same FPS state"*, but closing the map leaves you released, with the follow camera (`fps_capture.hpp:90`, `aim.cpp:1257-1258`).
3. W205 *"no ... spontaneous aim-scheme change"*, but the camera framing changes with release history and with the last device touched (`aim.cpp:1258`, `aim_hub.cpp:92-97`); F6 changes the scheme and so whether capture exists.
4. W113 *"A clear on-screen state"*: fire mode has one; the captured/free split had none until the new hint, and M2 still has none.
5. *"Behaves the same everywhere"* vs the matrix: Esc, F11, F-keys, focus loss and fullscreen capture all diverge; joiner orders are dropped.

**Owner rows with each other** [R]:
- **GAME-GOALS:194 / W113** ("RTS controls in both screens", "a normal player need never go there") vs **W205** (permanent capture). A captured mouse has no pointer, so game-view pointer RTS cannot coexist with permanent FPS. NET1FIX's "click own creature selects" lives only in the uncaptured state that W205 wants gone. W206 (FPS-side Follow/Wait + strategy layer) is the owner's own bridge, but its binding is explicitly the owner's pick.
- **W113's first statement** (click casts) vs its withdrawal, in the same row.
- **W139** still lists "a mouse with a FREE pointer still aims through the pointer" as OPEN; FIX10 changed that.
- **L422-423** still describe F hybrid as the "candidate default", against G14's C.

## 5. Pain points for a new player [I unless tagged]

1. **The mode is invisible.** The uncaptured state has no label, and the captured state's only label is the new top-of-view line.
2. **First click is eaten.** Clicking into the game to act captures instead (swallowed [R]). An enemy click with creatures selected captures instead of attacking.
3. **Box select and deselect are gone in C** (any press on ground captures).
4. **Esc is overloaded and inconsistent.**
   - It releases capture, also cancels an aim and disarms fire mode on the same press (aim reads the key state independently [R] `studio_app.cpp:683`), and leaves fullscreen on the next press in the Studio.
   - It does nothing in the player and nothing in the map.
   - About 15 uncoordinated consumers exist [R].
   - There is no pause menu in the player at all, so a player in OS fullscreen must know F11 or Alt+F4.
5. **Alt tap = release** while Alt held = walk: an accidental short Alt releases the mouse.
6. **The camera "changes on its own"**: release history and device switching swap shoulder vs follow framing.
7. **RMB means four things**: look (held), order (click, uncaptured), disarm (click, fire mode), and in captured mode a redundant look plus disarm.
8. **The wheel means four things**: zoom, rise into the map, map zoom, ring turn (while a wheel is open), and the select layer can own it.
9. **Map exit is M/Backspace/wheel**, and its hint bar says "M back". Esc, the universal "back", does nothing there.
10. **No in-game control reference in the player**: the Input Map panel is Studio-only (`player_panel_allowed` [R] `studio/core/player_mode.hpp:92`).
11. **F9 lens** (meant for players) is unreachable in the player [R].

## 6. Reference (from memory; not verified against a manual)

- **Sacrifice (2000)**: one control state. A visible cursor is always present while WASD moves the wizard; the same pointer selects creatures, orders them and targets spells chosen from the spell bar. The camera follows behind the wizard and turns with the mouse/keys. There was no separate pointer-capture mode and no menu-layer command map; commanding happened in the world view.
- **Brütal Legend (2009)**: direct third-person control with a handful of always-available order buttons (follow, attack, defend-here) issued from the avatar -- the W206 "Follow/Wait from FPS" shape.
- **Natural Selection 2**: commanding is a deliberate, physical mode switch (enter the command chair), with an unmistakable top-down UI -- the W115 map shape, with entry as an explicit act.

## 7. Open questions the architect must settle with the owner

1. **Start state**: does K/M play start captured (W205/W178 "starts in"), with no "click to capture"?
2. **Pointer RTS in the game view**: retire it under permanent FPS (orders via crosshair/W206 route + map), or keep a deliberate "cursor" sub-mode? GAME-GOALS:194 and W205 cannot both stand as written.
3. **One meaning for Esc**: release cursor, or a pause/menu that also releases it (and gives the player a quit/fullscreen exit)? Should Esc also leave the map? Should one Esc ever do two things (release + disarm)?
4. **Leaving the map / closing UI**: auto-restore capture (W205) -- confirm.
5. **Released camera**: should a released mouse keep the shoulder framing (one camera law), not switch to the follow camera?
6. **Alt tap**: keep it as a release, given Alt+WASD is walk?
7. **Studio windowed views**: same law as the player, or a Studio-only free-cursor convenience (panels need a pointer)?
8. **Pad parity**: should fire mode exist on the pad, and should the pad get a scheme/lens cycle (F6/F7/F9 are keyboard-only and dead in the player)?
9. **NET1FIX "click own creature selects"**: keep it as the free-cursor rule, or drop it once capture is permanent?
10. **Not owner questions, but blocking "same everywhere"**: joiner order drop (net_bridge.cpp:174), relative mode on the wrong OS window in F11, focus loss watching only the main window, F9 dead in the player, and the Shift+F10 collision. These need runtime confirmation and repair, whatever the design.
