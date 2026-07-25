---
id: demo-java-intake-subsystem
title: Intake Subsystem — DEMO Robot (fictional)
domain: java
season: 2026
status: current
last_verified: 2026-02-04
verified_by: J. Patel
mentor_gate: none
confidence: high
sources: [official-wpilib-docs]
tags: [intake, subsystem, current-limit, soft-limit, constants]
hardware_specific: true
---

# Intake Subsystem — DEMO Robot (fictional)

> ⚠️ **DEMO CONTENT.** Invented values. Delete and write your own from
> `templates/SUBSYSTEM.template.md`.

## Summary

The intake is an over-the-bumper roller on a pivoting arm. The roller runs open-loop; the
pivot uses position control with soft limits at 0.02 and 0.7312 motor rotations. Roller
current limit is 30 A; pivot is 20 A. Both values were derived from testing, and the
derivations are recorded below.

## Purpose

Picks game pieces off the floor and hands them to the elevator.

## Mechanical description

| | |
|---|---|
| Mechanism type | Pivoting over-the-bumper roller |
| Pivot range | 4.1° (stowed) to 112° (deployed) |
| Pivot reduction | 1:64 |
| Roller reduction | 1:3 |
| Roller surface | Compliant wheels, 40 mm compression |

## Why this design

| Option | Why rejected |
|---|---|
| Under-the-bumper | Ground clearance too tight with our frame height |
| Fixed (non-pivoting) | Exceeded the frame perimeter when stowed |

**Chosen because** over-the-bumper gave the widest intake mouth within our packaging, and the
pivot lets it stow inside the perimeter.

**What we'd revisit:** if the pivot gearbox backdrives under defensive contact, add a ratchet.
Log any observed backdrive in the failure log.

## Hardware

| Device | CAN ID | Code constant |
|---|---|---|
| Intake roller motor | 30 | `kIntakeRollerId` |
| Intake pivot motor | 31 | `kIntakePivotId` |
| Game piece beam break | DIO 2 | `kIntakeBeamBreakPort` |

## Software design

| | |
|---|---|
| Roller control | Open loop, percent output |
| Pivot control | Position control on the motor controller, profiled |
| Units internally | motor rotations |
| Units exposed | degrees of pivot |
| Class | `src/main/java/frc/robot/subsystems/IntakeSubsystem.java` |

## Constants and their derivations

| Constant | Value | Units | Derivation — where did this number come from? | Date | Author |
|---|---|---|---|---|---|
| `kRollerCurrentLimitAmps` | 30 | A | Started at 40; the roller stalled on a jammed piece and the motor got hot enough to smell. 30 still picks up reliably and stalls safely. Measured stall current at 30 A limit: mechanism stops without heating over 20 s. | 2026-02-04 | J. Patel |
| `kPivotCurrentLimitAmps` | 20 | A | Pivot only needs to overcome gravity plus friction. 20 A moves it at full speed; higher just increases hard-stop impact force. | 2026-02-04 | J. Patel |
| `kPivotRatio` | 64 | ratio | Gearbox: 4:1 × 4:1 × 4:1 = 64:1. From the vendor spec sheet for our gearbox configuration. | 2026-01-20 | R. Osei |
| `kStowAngleRot` | 0.0200 | motor rot | Measured with the mechanism against the stow hard stop, then backed off 0.01 rot so it doesn't sit loaded. 0.02 rot ≈ 4.1° of pivot at 1:64. **Re-measure after any gearbox service.** | 2026-02-04 | J. Patel |
| `kDeployAngleRot` | 0.7312 | motor rot | Hard stop at 115° collides with the bumper when the elevator is retracted (found the hard way, 2026-01-28). Deploy limited to 112° = 0.7312 rot for 3° of margin. | 2026-01-30 | J. Patel |
| `kRollerIntakeSpeed` | 0.65 | duty cycle | Above 0.75 the piece bounces out. Below 0.5 pickup takes over 2 s. 0.65 tested over 30 pickups with 30/30 success. | 2026-02-04 | R. Osei |

## Limits and safety

| Protection | Value | Why this value | Verified |
|---|---|---|---|
| Forward soft limit | 0.7312 rot | Bumper collision margin (see above) | ✅ 2026-02-04 |
| Reverse soft limit | 0.0200 rot | Stow hard stop, backed off | ✅ 2026-02-04 |
| Hard stop | 115° | Physical block on the pivot plate | ✅ present |
| Roller current limit | 30 A | Stall protection, see derivation | ✅ |
| Pivot current limit | 20 A | Reduces hard-stop impact | ✅ |
| Brake/coast | brake (pivot), coast (roller) | Pivot must hold position; roller should spin down freely | ✅ |

**Interlock:** the intake may only deploy past 90° when the elevator is above 0.1 m. Enforced
in `SuperstructureSubsystem.java`.

**On disable:** pivot brake mode holds position. Roller coasts to a stop.

**If the pivot encoder disconnects:** position reads 0, which is inside the soft limits, so the
mechanism will not drive into a hard stop. Reported to the dashboard as a fault.

## Zeroing procedure

1. Robot disabled, main breaker in, **mentor present**.
2. Move the pivot by hand to the stow hard stop.
3. Enable, run the Zero Intake command from the dashboard.
4. Verify the reported angle reads 4.1° ± 0.5°.

## Known failure modes

| Symptom | Cause | Fix | Prevention |
|---|---|---|---|
| Roller stalls, current pegged | Game piece jammed sideways | Reverse the roller for 0.5 s | Stall detection added 2026-02-04 |
| Pivot won't reach deploy | Encoder drifted after service | Re-zero (above) | Re-zero after every gearbox service |

## Test / bring-up procedure

| Rung | Step | Done |
|---|---|---|
| 1 | Sim: verify pivot command respects soft limits | ✅ |
| 2 | Bench, roller off the robot, 10 A limit, confirm direction | ✅ |
| 3 | Robot on blocks, full pivot range at 25% speed, mentor present | ✅ |
| 4 | Floor, reduced speed, E-stop covered | ✅ |
| 5 | Full performance | ✅ |

## Safety notes

⚠️ The roller pinches. Hands clear before enabling.
⚠️ Never reduce the pivot's soft-limit margin without re-checking bumper clearance with the
elevator retracted — that collision has already cost us a match.

## Related

- `02-electrical/can-map.md`
- `01-mechanical/failures/`

## History

| Date | Change | By |
|---|---|---|
| 2026-02-04 | Roller limit 40 A → 30 A, stall detection added | J. Patel |
| 2026-01-30 | Deploy soft limit set after bumper collision | J. Patel |
