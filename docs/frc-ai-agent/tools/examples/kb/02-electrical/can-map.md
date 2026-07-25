---
id: demo-elec-can-map
title: CAN Bus Map — DEMO Robot (fictional)
domain: electrical
season: 2026
status: current
last_verified: 2026-01-15
verified_by: A. Student
reviewed_by: M. Mentor
mentor_gate: electrical
confidence: high
sources: [team0000-robot2024, official-wpilib-docs]
tags: [can, can-id, wiring, termination, hardware-map]
hardware_specific: true
---

# CAN Bus Map — DEMO Robot (fictional)

> ⚠️ **THIS IS DEMO CONTENT.** Every value below is invented. It describes no real robot.
> Delete this file and write your own from `templates/CAN_MAP.template.md`.

## Summary

Authoritative CAN ID allocation and physical bus order for the demo robot. This document is
the single source of truth for CAN IDs; code must match it. If the physical robot disagrees
with this document, the document is wrong — fix it and tell the electrical lead.

## CAN ID allocation

| CAN ID | Device | Type | Subsystem | Code constant | Notes |
|---|---|---|---|---|---|
| 1 | Power distribution hub | PDH | — | — | |
| 2 | IMU | gyro | drivetrain | `kImuId` | 0° faces the shooter |
| 10 | Drive front-left | motor controller | drivetrain | `kDriveFLId` | |
| 11 | Drive front-right | motor controller | drivetrain | `kDriveFRId` | inverted |
| 12 | Drive back-left | motor controller | drivetrain | `kDriveBLId` | |
| 13 | Drive back-right | motor controller | drivetrain | `kDriveBRId` | inverted |
| 20 | Steer front-left | motor controller | drivetrain | `kSteerFLId` | |
| 21 | Steer front-right | motor controller | drivetrain | `kSteerFRId` | |
| 22 | Steer back-left | motor controller | drivetrain | `kSteerBLId` | |
| 23 | Steer back-right | motor controller | drivetrain | `kSteerBRId` | |
| 24 | Steer encoder front-left | CAN encoder | drivetrain | `kEncFLId` | offset in constants |
| 25 | Steer encoder front-right | CAN encoder | drivetrain | `kEncFRId` | |
| 26 | Steer encoder back-left | CAN encoder | drivetrain | `kEncBLId` | |
| 27 | Steer encoder back-right | CAN encoder | drivetrain | `kEncBRId` | last before terminator |
| 30 | Intake roller | motor controller | intake | `kIntakeRollerId` | |
| 31 | Intake pivot | motor controller | intake | `kIntakePivotId` | |
| 40 | Elevator leader | motor controller | elevator | `kElevatorLeaderId` | |
| 41 | Elevator follower | motor controller | elevator | `kElevatorFollowerId` | follows 40, inverted |
| 60 | Climber | motor controller | climber | `kClimberId` | ratchet hold |

**Free IDs:** 3–9, 14–19, 28–29, 32–39, 42–59, 61+

## Reserved ranges

| Range | Reserved for |
|---|---|
| 0 | Do not use — reserved by system devices |
| 1 | Power distribution |
| 2 | IMU |
| 10–19 | Drive motors |
| 20–29 | Steer motors and encoders |
| 30–39 | Intake |
| 40–49 | Elevator |
| 60–69 | Climber |

## Physical bus order

```
roboRIO
  ├─► PDH (1) ─► IMU (2)
  ├─► Drive FL (10) ─► Steer FL (20) ─► Encoder FL (24)
  ├─► Drive FR (11) ─► Steer FR (21) ─► Encoder FR (25)
  ├─► Drive BL (12) ─► Steer BL (22) ─► Encoder BL (26)
  ├─► Intake roller (30) ─► Intake pivot (31)
  ├─► Elevator leader (40) ─► Elevator follower (41) ─► Climber (60)
  └─► Drive BR (13) ─► Steer BR (23) ─► Encoder BR (27) ─► [TERMINATOR]
```

**Termination:** resistor present at the back-right steer encoder, inside the module cover.
Verified 2026-01-15, measured 121 Ω.

## Safety notes

⚠️ **ELECTRICAL — MENTOR REQUIRED.** Reading IDs from this document is fine. Any device
re-ID, wiring inspection, or connection work requires a mentor physically present.

⚠️ Two devices sharing an ID on one bus produce bizarre intermittent behaviour with **no
error message naming the cause.** Always verify uniqueness after adding a device.

⚠️ Power down before touching CAN wiring.

## Related

- `02-electrical/hardware-map.md`
- `02-electrical/troubleshooting/can-faults.md`

## History

| Date | Change | Why | By |
|---|---|---|---|
| 2026-01-15 | Shooter motors removed; IDs 21/22 reassigned to steer | Shooter cut from the design | A. Student |
| 2026-01-08 | Initial allocation | New robot | A. Student |
