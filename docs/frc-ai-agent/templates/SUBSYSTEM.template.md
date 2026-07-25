---
id: <domain>-<subsystem>-<season>
title: <Subsystem Name> — <Season>
domain: mechanical          # or java / python, depending on where it lives
season: 2026
status: current
last_verified: YYYY-MM-DD
verified_by: <name>
mentor_gate: none           # modification, if this documents changing the robot
confidence: high
sources: [team-repo-2026]
tags: [<subsystem>, subsystem]
hardware_specific: true
---

# \<Subsystem Name\> — \<Season\>

<!--
TEMPLATE: subsystem documentation. See ../sections/07-documentation-requirements.md §7.6
THIS IS THE MOST VALUABLE DOCUMENT YOUR TEAM WILL WRITE.
It solves the "kShooterAngle = 0.7312, don't change!!" problem.
The constants table with DERIVATIONS is the whole point. Do not skip it.
-->

## Summary

<!-- 2-3 sentences. Written so this paragraph alone is a useful answer, because it is
     often the only part the agent retrieves. -->

## Purpose

What game task does this serve? Why does the robot need it?

---

## Mechanical description

| | |
|---|---|
| Mechanism type | |
| Range of motion / travel | |
| Gear reduction | |
| Key dimensions | |
| Materials | |
| Manufacturing method | |
| Approximate weight | |

**Physical description:**

<!-- Describe it as if to someone who cannot see it. Include a photo or CAD screenshot
     if you have one. -->

---

## Why this design

<!-- THE MOST VALUABLE SECTION. Alternatives considered and rejected, with reasons.
     Link to the DDR if one exists. -->

**Alternatives considered:**

| Option | Why rejected |
|---|---|
| | |
| | |

**Chosen because:**

**What we'd revisit next time:**

<!-- With a measurable trigger where possible: "if the belt stretches more than 2 mm over
     an event, reconsider chain." -->

---

## Hardware

| Device | Model | CAN ID / Port | Code constant | Notes |
|---|---|---|---|---|
| | | | | |

**Full detail:** [hardware map](../../02-electrical/hardware-map.md)

**Sensors and what they measure:**

| Sensor | Measures | Convention / polarity |
|---|---|---|
| | | |

---

## Software design

| | |
|---|---|
| Control approach | \<open loop / position PID / velocity PID / profiled / feedforward+PID\> |
| Where the control runs | \<motor controller onboard / roboRIO\> |
| Units used internally | |
| Units exposed to commands | |
| Class location | `src/main/java/frc/robot/subsystems/<X>.java` |

**States / modes:**

<!-- If this has a state machine, draw it:
```mermaid
stateDiagram-v2
    [*] --> Stowed
    Stowed --> Deployed: deploy()
    Deployed --> Stowed: stow()
    Deployed --> Jammed: stall detected
    Jammed --> Stowed: clear()
```
-->

**Commands that use this subsystem:**

| Command | What it does |
|---|---|
| | |

---

## Constants and their derivations

<!-- ================================================================
     THIS TABLE IS WHY THIS DOCUMENT EXISTS.
     Every constant: value, units, WHERE THE NUMBER CAME FROM, date, author.
     "Where it came from" is the part that dies in June if you don't write it.
     ================================================================ -->

| Constant | Value | Units | Derivation — where did this number come from? | Date | Author |
|---|---|---|---|---|---|
| `kGearRatio` | | ratio | | | |
| `kMaxHeightMeters` | | m | | | |
| `kP` | | | | | |
| `kFeedforward` | | V | | | |
| `kCurrentLimitAmps` | | A | | | |
| `kSoftLimitRotations` | | rot | | | |

**Example of a good derivation entry:**

> `kStowAngleRot = 0.7312 rot` — Measured with the mechanism against the stow hard stop, then
> backed off 0.01 rot. 1:64 reduction, so 0.7312 rot ≈ 4.1° of pivot. **Re-measure after any
> gearbox service.** (2026-02-04, J. Patel)

**Unit conversions used:**

| From | To | Factor | Derivation |
|---|---|---|---|
| motor rotations | meters | | |

---

## Limits and safety

<!-- The three-layer defense: soft limit stops you normally, hard stop catches the
     failure, current limit keeps the collision from cooking the motor. -->

| Protection | Value | Why this value | Verified |
|---|---|---|---|
| Forward soft limit | | | |
| Reverse soft limit | | | |
| Hard stop (physical) | | | ☐ present |
| Supply current limit | | | |
| Stator current limit | | | |
| Brake or coast | | | |
| Ramp rate | | | |

**Interlocks with other mechanisms:**

| Other mechanism | Constraint | Implemented where |
|---|---|---|
| | | |

<!-- e.g. "Arm may only rotate past 45° when elevator height > 0.5 m — enforced in
     SuperstructureSubsystem.java:88" -->

**What happens on power loss / disable:**

**What happens if a sensor disconnects:**

---

## Zeroing / calibration procedure

<!-- Step by step, because this is needed at an event under pressure by someone who
     didn't write it. -->

1.
2.
3.

**How to tell it worked:**

**Current stored offsets / calibration values:**

| Value | Current | Measured on | By |
|---|---|---|---|
| | | | |

---

## Tuning procedure and history

**How to retune:**

1.
2.

**Tuning history:**

| Date | What changed | Why | Result | By |
|---|---|---|---|---|
| | | | | |

---

## Known failure modes

| Symptom | Cause | Fix | Prevention | Occurrences |
|---|---|---|---|---|
| | | | | |

---

## Test / bring-up procedure

| Rung | Step | Specific to this mechanism | Done |
|---|---|---|---|
| 1 | Simulation | | ☐ |
| 2 | Bench, unloaded, reduced current | | ☐ |
| 3 | Robot on blocks, full range, low speed, mentor present | | ☐ |
| 4 | Floor at reduced speed, E-stop covered | | ☐ |
| 5 | Full performance | | ☐ |

**Mechanism-specific safety notes:**

⚠️

---

## Driver / operator notes

**How to operate it:**

**Workarounds the driver needs to know:**

**What it feels like when it's about to fail:**

---

## Related

- [Design decision record](../../13-decisions/ddr-XXX.md)
- [Hardware map](../../02-electrical/hardware-map.md)
- [Troubleshooting](../../02-electrical/troubleshooting/)

## History

| Date | Change | By |
|---|---|---|
| | | |
