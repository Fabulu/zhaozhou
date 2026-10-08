# C03 PASS 11 -- SPEC v1 (architect step, written before code)

Lane `_lanes/upheaval-c03p11`, branch `lab/c03-pass11`. Owner order: `creature/Unnamed03/OWNER-DIRECTION-11.md`.
Creature 03 / Unnamed 03 (Gilt's creature). Gilt is the god.

## Findings that shape the plan

* **Stance history (git).** In passes 1 to 6 the needles stood directly under the hips: tip_in 0, so ±330 mm,
  `kHipHalfSpanMm` 330 (350 in pass 1). Since pass 7, `kStanceTipInMm = 250` puts the needles ±80 mm apart.
  That is the "comically close" stance. Pass 7 chose 250 so that the sheet O's feet would meet.
* **Attacks.**
  * Sweep (slot 4): blade 4060 + telescope 2400 = 6.46 m. The sheet ring reach is 6.4.
  * Pirouette (slot 25): 3900 + 1800 = 5.7 m, and there is NO attack entry for it.
  * The smear annulus is 6.6 m and opens at 1000 pm.
* **Antiair.** `AttackUse::kAntiair` exists, but `self_started()` excludes it and nothing starts it. Strikes
  are 3D spheres (`hurt_distance <= reach`), so a ring reach of 8 m would also cut a flier hovering 5 m up.
  The ground ring must get a height limit, or the bigger reach breaks "melee never beats fliers".

## 1. Stance width
* Add a new named constant `kStanceWidthTipInMm`: the ordinary stance's needle closure, chosen by eye from
  candidates 250 (today), 150, 0 (the beginning) and -100 (splayed). The stance-test hook renders all four from
  one build.
* `stance()` and every `tip_z()` user follow the new constant.
* The sheet O keeps its own closure, `kOTipInMm` (250), only if a render shows that the O needs its feet
  together. Otherwise the O stands at the new width, and the needles never slide (a planted needle must not skate).
* Gates: u03_ground §11/§12 pass, the O still reads `( )` with two stilts, and the gameplay-yaw separation holds.

## 2. The O in more clips, tastefully
* The praised O clips (sheet_o, o_flourish, display) stay untouched.
* Brief O moments go where a knee bowing out is the natural body language:
  * **bow**: the curtsey's dip becomes a plié with the knees out (a dancer's curtsey).
  * **sweep tell**: the gathering crouch bows the knees out as the hackles rise (a wind-up brace).
  * **pirouette**: the planted left knee bows out as it takes the weight (a brace).
  * **pierce_up** (new): the gather before the spring is an O plié.
* Each moment is declared in `o_windows()` with its reason, and each knee swings rather than pops (eased poles).
  The O never appears in a gait or the idle.

## 3. Both attacks reach further, and the gameplay reach matches
* Sweep: `kSweepTipExtMm` 2400 -> by eye, about 3800-4200 (reach about 8 m). The blade rise scales with it as today.
* Pirouette: `kPirouetteExtMm` 1800 -> by eye, about 3400.
* The smear opens to the new reach (smear_pm = reach / kSmearOuterMm, a uniform scale), so the trail stays
  on the blades.
* Sheet:
  * The ring reach is set to the measured posed tip radius.
  * The pirouette gets an attack entry (atk1, normal, a strike at its spin keys, reach = the tip radius).
  * Both ground strikes get a new optional strike field, `ceil` (metres above the strike point; 0 = the
    old sphere).
* Test (`test_u03_combat`):
  * The posed needle-tip radius from the hip at each strike key must equal the sheet reach within 5%.
  * The positive control (a reach knobbed short) must fail.
  * The ring scene's far ring moves beyond the new reach.

## 4. Upward pierce
* New clip `pierce_up` (slot 39, donor attack2):
  * gather in an O plié;
  * the right leg drives straight UP and telescopes;
  * the body rises on the planted left needle;
  * a held quiver, then it draws back and replants.
* Sheet atk2, `use: antiair`, one strike with `up` at about the visible tip height and a narrow arc. Starting
  values: reach about 2.5 m, cooldown 8 s, dps well below the ring's.
* Sim (generic and small):
  * `attack_order` includes an antiair attack only when the target is ALOFT (airborne, at or above
    danmaku.min_altitude), and puts it first.
  * A strike with `ceil > 0` is never started at, and never lands on, a body whose feet are above the strike
    point plus `ceil`.
  * No other species has an antiair attack or a `ceil`, so their behaviour is unchanged.
* Test, with a hovering hostile (`debug_danmaku_hover`):
  * the pierce hits;
  * over a fixed window, damage on the flier is <= 40% of the same u03's damage on the ground target;
  * control 1: with the antiair attack removed, zero hits (the ring's ceil keeps it off);
  * control 2: with ring ceil 0, the ring hits the flier (the detector fires).
* Judge file `data/judge/u03_pierce_up.judge.json`: off / shipped / stronger / weaker.

## 5. Laws kept
* The gold-law and gem-head goldens are untouched (test_u03_material), and the face stays flat.
* No crayon on gold.

## Gates
* Build, then `test-select -Lane -Extra "u03|creature|combat|melee|w255_snapshot|meteor_spell"`.
* Re-pin the hashes only after their non-hash checks pass.

## Eye evidence
* Stance candidates at the gameplay yaw and the front view.
* Before/after contact sheets of every changed clip.
* 2x crops of the reach frames and the O moments.
* HD bank and webms.
