---
id: elec-hardware-map
title: Hardware Map — <Season> Competition Robot
domain: electrical
season: 2026
status: current
last_verified: YYYY-MM-DD
verified_by: <name>
reviewed_by: <mentor name>
mentor_gate: electrical
confidence: high
sources: [team-repo-2026]
tags: [hardware-map, electrical, can, wiring, breakers]
---

# Hardware Map — \<Season\> Competition Robot

> **Last verified against the PHYSICAL robot:** YYYY-MM-DD by \<name\>, mentor \<name\>
> **Re-verify after every rewire.** An out-of-date hardware map is actively dangerous,
> because people trust it while troubleshooting.

## Summary

Complete device inventory for the \<season\> competition robot: every motor, controller,
sensor, and power connection with its CAN ID, power port, breaker size, wire gauge, and
physical location.

⚠️ **ELECTRICAL — MENTOR REQUIRED** for any hands-on work. This document is for looking
things up, not for authorizing work.

> **If the physical robot disagrees with this document, the DOCUMENT is wrong.**
> Fix the document and tell the electrical lead. Do not work around it.

---

## Control system core

| Device | Model | Firmware/Image | Power | Location | Notes |
|---|---|---|---|---|---|
| Robot controller | roboRIO \<ver\> | \<image ver\> | VRM/PDH \<port\> | | |
| Power distribution | \<PDH/PDP model\> | \<fw\> | battery | | |
| Voltage regulator | \<model\> | — | PDH \<port\> | | |
| Radio | \<model\> | \<fw\> | \<source\> | | |
| Radio power | \<method\> | — | | | |
| RSL | — | — | roboRIO | | |
| Main breaker | \<rating\> | — | — | | |
| Battery connector | \<type\> | — | — | | |

---

## Motors and motor controllers

| # | Device name | Controller model | Motor model | CAN ID | Power port | Breaker | Wire gauge | Firmware | Location | Subsystem | Code constant | Notes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Drive FL | | | | | | | | front-left | drivetrain | `kDriveFLId` | |
| 2 | Steer FL | | | | | | | | front-left | drivetrain | `kSteerFLId` | |
| 3 | Drive FR | | | | | | | | front-right | drivetrain | `kDriveFRId` | |
| 4 | Steer FR | | | | | | | | front-right | drivetrain | `kSteerFRId` | |
| 5 | Drive BL | | | | | | | | back-left | drivetrain | `kDriveBLId` | |
| 6 | Steer BL | | | | | | | | back-left | drivetrain | `kSteerBLId` | |
| 7 | Drive BR | | | | | | | | back-right | drivetrain | `kDriveBRId` | |
| 8 | Steer BR | | | | | | | | back-right | drivetrain | `kSteerBRId` | |
| 9 | Intake roller | | | | | | | | | intake | | |
| 10 | Intake pivot | | | | | | | | | intake | | |
| 11 | Elevator L | | | | | | | | | elevator | | leader |
| 12 | Elevator R | | | | | | | | | elevator | | follower, inverted |
| 13 | Wrist | | | | | | | | | arm | | |
| 14 | Climber | | | | | | | | | climber | | |

> ⚠️ **Breaker size and wire gauge must match the vendor specification and this season's
> rules.** Verify against official documentation — never from a forum post, and never from
> memory. This is the row that prevents a fire.

### Current limits configured in software

| Device | Supply limit | Stator limit | Why this value | Set on | By |
|---|---|---|---|---|---|
| Drive (each) | | | | | |
| Steer (each) | | | | | |
| Intake roller | | | | | |
| Elevator (each) | | | | | |
| Climber | | | | | |

> The "why this value" column is the one that survives graduation. Fill it in.

---

## Sensors

| Device | Type/Model | Interface | ID / Port / Pinout | Power | Location | Subsystem | Code constant | Notes |
|---|---|---|---|---|---|---|---|---|
| Steer encoder FL | | CAN | | | | drivetrain | | offset in constants |
| Steer encoder FR | | CAN | | | | drivetrain | | |
| Steer encoder BL | | CAN | | | | drivetrain | | |
| Steer encoder BR | | CAN | | | | drivetrain | | |
| IMU | | CAN | | | | drivetrain | | **mounting orientation:** |
| Elevator bottom limit | switch | DIO | | | | elevator | | NO / NC: |
| Intake beam break | | DIO | | | | intake | | |
| \<other\> | | | | | | | | |

### Sensor conventions that must be documented

| Convention | Value | Why it matters |
|---|---|---|
| IMU mounting orientation | \<+Z up? 0° facing which way?\> | Field-relative drive is 180° wrong if this is misunderstood |
| Steer encoder measurement convention | \<bevels facing which way when offsets measured?\> | Modules fight each other if wrong |
| Limit switch logic | \<normally open / normally closed\> | Inverted logic means no protection |
| Encoder direction | \<positive = which direction?\> | |

---

## Power distribution detail

| Port | Device | Breaker | Wire gauge | Notes |
|---|---|---|---|---|
| 0 | | | | |
| 1 | | | | |
| ... | | | | |

---

## Pneumatics (delete if not used)

| Component | Model | Location | Notes |
|---|---|---|---|
| Compressor | | | |
| Pressure sensor | | | |
| Relief valve | | | ⚠️ required — verify present |
| Solenoid module | | | |
| Cylinders | | | |
| Working pressure | | | 📅 verify limits against this season's rules |

---

## Batteries

| ID / Label | Purchase date | Condition | Last load test | Notes |
|---|---|---|---|---|
| Blue tape 1 | | | | |
| Blue tape 2 | | | | weak — practice only |

**Charging/rotation procedure:** \<link to procedure doc\>

---

## Electrical board photo

![Electrical board](../images/electrical-board-<season>.jpg)

<!-- A labeled photo is worth a thousand words at 11 pm in a pit.
     Label every device with its name and CAN ID. -->

---

## Safety notes

⚠️ Mentor required for all electrical work — no exceptions, no time pressure exemptions.
⚠️ Main breaker out before working on wiring.
⚠️ Never bypass a breaker, fuse, or protective device.
⚠️ Verify gauge/breaker pairing against vendor specs and the current rules.
⚠️ Report any hot connector, melted insulation, or burning smell immediately and stop.

---

## Related

- [CAN map](can-map.md) — physical bus order and ID allocation
- [Troubleshooting](troubleshooting.md)
- Failure log: `01-mechanical/failures/`, `02-electrical/failures/`

## History

| Date | Change | By | Verified by |
|---|---|---|---|
| | | | |
