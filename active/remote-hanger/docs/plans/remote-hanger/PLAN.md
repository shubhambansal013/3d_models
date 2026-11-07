# Plan: Remote Hanger

> **Executing this plan:** You are in execution mode. Load the `phased-work`
> skill and follow `references/execution.md`. Each phase runs in a fresh
> subagent session via the Task tool, which applies
> `references/executor.md`.

## Overview

A two-piece, tape-mounted hanger for a hospital-recliner remote. The remote
has an open J/S hook on its back: 25 mm wide, 60 mm long, 15-25 mm mouth,
2-4 mm material. The hanger sticks to the flat wooden side rail of a single
bed with removable Command strips. The remote hook drops into an open cradle;
a snap-in bar gives it something to hang on, and the open top lets the remote
lift off without tools.

The bracket is a 44 x 70 x 3 mm plate with two 3 mm arms projecting 38 mm
outward. The arms carry U-seats for an 8 mm bar. The bar is a separate printed
part with end heads that stop it sliding through the seats. This avoids a
30 mm unsupported bridge and lets the bar snap in after printing.

## Goals

- Fit the stated J/S hook across mouth 15-25 mm and material 2-4 mm.
- Hold the remote + hook (under 300 g) without a strength test.
- Mount with removable tape only; no screws, clamps, or bed modification.
- Lightweight: target under ~20 g total, no supports, ~45-60 min print.
- Verify with a deterministic tiered pytest suite using OCC containment.

## Non-goals

- No load-to-failure or fatigue testing.
- No simulation of every hook trajectory; only the stated envelope and a
  straight vertical lift-off.
- No multi-material, no color matching, no cable management.
- No archive move in this plan; the model stays under `active/` until the
  user says otherwise.

## Key decisions

- Decision: Split the hanger into bracket + snap-in bar.
  Rationale: A one-piece U cradle with a 30 mm span would need a bridge or
  support. The separate bar prints on its side and snaps in from above.
- Decision: Assembly frame is x along the rail, y outward from the rail,
  z up. Plate back is y=0, front y=3; plate bottom z=0, top z=70.
  Rationale: One frame for all tests; no per-test offsets.
- Decision: Plate 44 x 70 x 3 mm, top corners R8, bottom corners R3, bottom
  notch 14 x 6 mm with R2 top corners. Tape pad is the flat 30 x 50 mm back
  region z=6..56; it adds no geometry.
  Rationale: 30 mm tape fits inside the 36 mm flat band between the top and
  bottom radii; the notch clears the rail edge.
- Decision: Two arms, 3 mm thick, x=15..18 and x=-18..-15, profile
  (y,z)=(2.8,22),(41,56),(41,66),(2.8,66). The 2.8 mm start buries 0.2 mm
  into the plate for a true union. Underside angle is 41.7 deg (< 45 deg).
  Rationale: No supports, open 30 mm channel, side stops at x=+/-15.
- Decision: Bar is O8 x 36.8 mm shaft centered at (y=35,z=56), with
  O9.5 x 1.5 mm heads at x=+/-18.95 (inner faces +/-18.2, outer +/-19.7).
  Rationale: Heads clear the arm outer faces by 0.2 mm and stop axial slide.
- Decision: U-seat cut is x=14.5..18.5, box y=30.8..38.4, z=52..67, plus a
  cylinder r=4.2 at (y=35,z=56). Inboard clearance 0.2 mm; outboard snap
  interference 0.6 mm.
  Rationale: The bar drops through a 7.6 mm neck and snaps into an 8.4 mm
  round seat. The asymmetry puts the flex on the outboard lip.
- Decision: Bracket volume is rebaselined to ~15.0 cm3 at phase 2 (measured
  15.035 cm3 before seats). Rationale: the mandated arm profile, with its
  41.7 deg underside from root (2.8,22), is 3.094 cm3 per arm, so plate
  (8.899) plus two arms cannot reach the old 9.6 cm3 estimate. The earlier
  "two arms 1.38 cm3" arithmetic was wrong. Oracle point (0,-1,40) OUT rules
  out a back tape pad. No strength test is planned, so the heavier result is
  acceptable. After the seat cuts and the outboard seat buttresses, phase 3
  measured the final bracket at 14.463 cm3, inside the 13.8-14.8 target.
- Decision: Add `_seat_buttress(side)` (step at z=51) as a phase-3 fix.
  Rationale: the exact seat cut plus the frozen arm profile leaves the
  outboard snap lip point-connected (3 solids). The buttress keeps the lip
  attached without changing the mandated cut dimensions.
- Decision: Prioritize low filament and a light remote over stiffness. The
  current ~16.5 cm3 / ~20.5 g total is acceptable; do not add strength ribs,
  thicker walls, or extra gussets. The only added material is the small
  phase-3 seat buttress needed to keep the snap lip attached as one solid.
  Rationale: User reaffirmed the remote is very light and the hanger does not
  need to be sturdy.
- Decision: Print bracket back-down with arms up; print bar on its side or
  vertically with a brim. PETG default, PLA+ acceptable.
  Rationale: Bracket has no supports; bar is a simple round part.

## Hook envelope

The phase-6 hook probe uses x=+/-12.5, bar centre (y,z)=(35,56), hook material
thickness 4, bar radius 4. For mouth 15 and 25:

- Long leg: y=35+mouth/2+0.5 .. 35+mouth/2+4;
  z=56-60 .. 56+(mouth/2-4).
- Short tip: y=35-mouth/2-4 .. 35-mouth/2-0.5;
  z=56+(mouth/2-4) .. 56+10.
- Top curve: y=35-mouth/2+0.5 .. 35+mouth/2-0.5;
  z=56+4+0.5 .. 56+(mouth/2-4)+4.
- Bottom curve: same y as top curve;
  z=56-4-4-0.5 .. 56-4-0.5.

All envelope points must be OUT of the bracket and bar at rest and after a
+20 mm vertical lift.

## Phase status

| Phase | Title | Est. | Status | Notes |
|---|---|---|---|---|
| 1 | Scaffold + plate | ~5 min | done | 1 solid, 8.899 cm3 |
| 2 | Arms | ~5 min | done | 1 solid, 15.035 cm3 |
| 3 | U-seats + bar + cache | ~8 min | done | 1 solid, 14.463 cm3; bar 2.042 cm3 |
| 4 | Export + Tier 1 | ~7 min | done | 18 Tier 1 tests; 4 exports |
| 5 | Classifier oracle | ~6 min | done | 29/29 oracle points pass |
| 6 | Seat fit + lift-off | ~7 min | done | 9 tests; 24 pts/mouth/pose; m15 corner 0.46 mm into bar reported |
| 7 | Printability + full suite | ~6 min | done | 15 tests; 73 total in 0.13 s |
| 8 | README + goldens | ~7 min | done | self-contained README; all goldens match |
| 9 | Final verify + prune | ~5 min | pending | |

Status values: `pending`, `in-progress`, `done`.

## Phase files

- `phase-1-scaffold-plate.md`
- `phase-2-arms.md`
- `phase-3-u-seat-bar-cache.md`
- `phase-4-export-tier1.md`
- `phase-5-oracle.md`
- `phase-6-seat-lift.md`
- `phase-7-printability-suite.md`
- `phase-8-readme-goldens.md`
- `phase-9-final-prune.md`

## Shared notes

See `NOTES.md` in this directory: the "Current state & deviations" block at
the top reflects the plan as it stands now; the log below is history.
