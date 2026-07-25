---
id: elec-can-map
title: CAN Bus Map — <Season> Competition Robot
domain: electrical
season: 2026
status: current
last_verified: YYYY-MM-DD
verified_by: <name>
reviewed_by: <mentor name>
mentor_gate: electrical
confidence: high
sources: [team-repo-2026]
tags: [can, can-bus, can-id, wiring, termination]
---

# CAN Bus Map — \<Season\> Competition Robot

> **Last verified against the physical robot:** YYYY-MM-DD by \<name\>

## Summary

Authoritative CAN ID allocation and physical bus ordering. **This document is the single
source of truth for CAN IDs.** Code must match this document; if the physical robot doesn't
match, fix the document and tell the electrical lead.

⚠️ **ELECTRICAL — MENTOR REQUIRED** for any device configuration or wiring work.

---

## Why this document is separate from the hardware map

Because the **physical order** matters. A break in the CAN chain makes everything *after* it
disappear, and that is only diagnosable if you know the order. Missing termination causes
intermittent faults that appear under vibration — usually at competition.

---

## ID allocation

**Reserved ranges** (so future additions don't collide):

| Range | Reserved for |
|---|---|
| 0 | ⚠️ Do not use — reserved by system devices |
| 1 | Power distribution |
| 2 | IMU |
| 3–9 | Spare / expansion |
| 10–19 | Drivetrain drive motors |
| 20–29 | Drivetrain steer motors + encoders |
| 30–39 | Intake |
| 40–49 | Elevator |
| 50–59 | Arm / wrist |
| 60–69 | Climber |
| 70+ | Spare |

**Assigned IDs:**

| CAN ID | Device | Type | Subsystem | Code constant | Bus | Notes |
|---|---|---|---|---|---|---|
| 1 | PDH | power distribution | — | — | main | |
| 2 | IMU | gyro | drivetrain | `kImuId` | main | |
| 10 | Drive FL | motor controller | drivetrain | `kDriveFLId` | main | |
| 11 | Drive FR | motor controller | drivetrain | `kDriveFRId` | main | |
| 12 | Drive BL | motor controller | drivetrain | `kDriveBLId` | main | |
| 13 | Drive BR | motor controller | drivetrain | `kDriveBRId` | main | |
| 20 | Steer FL | motor controller | drivetrain | `kSteerFLId` | main | |
| 21 | Steer FR | motor controller | drivetrain | `kSteerFRId` | main | |
| 22 | Steer BL | motor controller | drivetrain | `kSteerBLId` | main | |
| 23 | Steer BR | motor controller | drivetrain | `kSteerBRId` | main | |
| 24 | Encoder FL | CAN encoder | drivetrain | `kEncFLId` | main | |
| 25 | Encoder FR | CAN encoder | drivetrain | `kEncFRId` | main | |
| 26 | Encoder BL | CAN encoder | drivetrain | `kEncBLId` | main | |
| 27 | Encoder BR | CAN encoder | drivetrain | `kEncBRId` | main | |
| | | | | | | |

**Free IDs:** \<list, so nobody has to work it out under pressure\>

---

## Physical bus order

**This is the document that solves intermittent CAN faults.** Draw the actual daisy chain.

```
roboRIO
  │
  ├─► PDH (ID 1)
  │
  ├─► IMU (ID 2)
  │
  ├─► Drive FL (10) ──► Steer FL (20) ──► Encoder FL (24)
  │
  ├─► Drive FR (11) ──► Steer FR (21) ──► Encoder FR (25)
  │
  ├─► Drive BL (12) ──► Steer BL (22) ──► Encoder BL (26)
  │
  ├─► Drive BR (13) ──► Steer BR (23) ──► Encoder BR (27)
  │
  └─► [ TERMINATING RESISTOR ]   ← location: <describe physically>
```

<!-- Replace with your ACTUAL physical order. This is not a wiring diagram of what
     would be tidy; it is a record of what is physically true. -->

### Termination

| | |
|---|---|
| Terminating resistor present | ☐ verified YYYY-MM-DD by \<name\> |
| Physical location | \<describe: "at the back-right encoder, inside the module cover"\> |
| Resistance measured | \<value\> Ω, measured YYYY-MM-DD |

> Missing or incorrectly placed termination causes errors that appear only sometimes,
> usually under vibration, usually at the worst time.

---

## Multiple buses (delete if you have one bus)

| Bus | Interface | Devices | Notes |
|---|---|---|---|
| main | roboRIO CAN | | |
| \<second\> | \<adapter model\> | | |

> ⚠️ A device on the wrong bus is **invisible** to code that looks on the other bus. This is
> a very confusing failure mode. Document which bus every device is on.

---

## Bus health

| Metric | Target | Last measured | Value | Notes |
|---|---|---|---|---|
| CAN utilization | \<team target\> | YYYY-MM-DD | | |
| Receive errors | 0 | | | |
| Transmit errors | 0 | | | |

---

## The code rule

> **CAN IDs are defined in exactly one place in code, and that place matches this document.**

If a CAN ID appears as a literal number anywhere outside the constants file, that is a bug.
Fix it — the whole point of this document is that there is exactly one authority.

---

## Safety notes

⚠️ Mentor required for any device re-ID or CAN wiring work.
⚠️ Two devices with the same ID on one bus produce bizarre, intermittent behavior with **no
error message telling you the cause.** Always verify uniqueness after adding a device.
⚠️ Power down before touching CAN wiring.

---

## Related

- [Hardware map](hardware-map.md)
- [CAN troubleshooting](troubleshooting/can-faults.md)

## Change history

| Date | Change | Why | By | Verified by |
|---|---|---|---|---|
| | | | | |

<!-- IDs get reassigned mid-season and the memory of it evaporates within weeks.
     Every change goes in this table. -->
