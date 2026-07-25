---
id: prog-architecture-<season>
title: Code Architecture — <Season>
domain: java                # or python
season: 2026
status: current
last_verified: YYYY-MM-DD
verified_by: <name>
mentor_gate: none
confidence: high
sources: [team-repo-2026]
tags: [architecture, structure, conventions]
---

# Code Architecture — \<Season\>

<!-- TEMPLATE: see ../sections/07-documentation-requirements.md §7.3
     Purpose: stop students from changing something without knowing what depends on it. -->

## Summary

<!-- 2-3 sentences: what framework, what the major pieces are, what the key conventions are. -->

---

## Conventions (read this box before touching anything)

> **Coordinate system:** +X is \<direction\>, +Y is \<direction\>, +θ is \<CCW/CW\>.
> Origin is \<where\>. Field-relative means \<definition\>.
>
> **Units:** all distances in \<unit\>, angles in \<unit\>, velocities in \<unit\>.
> Motor-native units appear **only** inside subsystem classes.
>
> **Naming:** constants prefixed `k` and carry units in the name
> (`kMaxHeightMeters`, not `kMaxHeight`).
>
> **CAN IDs** are defined in `Constants.java` and **nowhere else**.

---

## Subsystem ownership

Which subsystem owns which hardware. **Two subsystems commanding one motor is a bug** — this
diagram makes that visible.

| Subsystem | Motors owned | Sensors owned | Owns nothing else touches |
|---|---|---|---|
| DriveSubsystem | | | |
| ElevatorSubsystem | | | |
| ArmSubsystem | | | |
| IntakeSubsystem | | | |
| ClimberSubsystem | | | |
| VisionSubsystem | | | (read-only publisher) |

---

## Structure diagram

```mermaid
graph TD
    DS[Driver Station] --> RC[RobotContainer]
    RC -->|button bindings| CMD[Commands]
    CMD --> Drive[DriveSubsystem]
    CMD --> Elev[ElevatorSubsystem]
    CMD --> Arm[ArmSubsystem]
    CMD --> Intake[IntakeSubsystem]
    Vision[Vision coprocessor] -->|NetworkTables| VS[VisionSubsystem]
    VS --> Pose[Pose estimator]
    IMU[IMU] --> Pose
    Drive -->|wheel positions| Pose
    Pose -->|robot pose| Drive
    Elev -.->|interlock: height gates arm range| Arm
    Auto[Auto chooser] --> CMD
```

<!-- The dotted interlock line is the kind of thing that saves a mechanism.
     Draw every interlock. -->

---

## Data flow

```
SENSORS  ──►  STATE ESTIMATION  ──►  COMMANDS  ──►  MOTOR OUTPUTS
   │                  │                  │               │
   │                  ▼                  │               ▼
   │            pose estimator           │         current limits
   │                  │                  │         soft limits
   └──────────────────┴──────────────────┴──────►  LOGGING / DASHBOARD
```

| Stage | Where in code | Rate |
|---|---|---|
| Sensor reads | subsystem `periodic()` | 50 Hz (20 ms) |
| Pose estimation | | |
| Command execution | CommandScheduler | 50 Hz |
| Motor output | | |
| Logging | | |
| Vision updates | | asynchronous, latency-compensated |

---

## Loop timing and threads

| What | Rate | Runs where | Notes |
|---|---|---|---|
| Main robot loop | 20 ms | roboRIO main thread | |
| \<any additional thread\> | | | ⚠️ threads that command motors must respect enable state |

> ⚠️ **Anything commanding a motor outside the main loop is a safety concern** (Section 6, S6).
> Document it here and have a mentor review it.

---

## Command structure

**Default commands:**

| Subsystem | Default command | What it does |
|---|---|---|
| | | |

**Button bindings:** see [README](../README.md#controls)

**Autonomous composition:**

| Routine | Built from |
|---|---|
| | |

---

## Extension points — how to add things

### To add a new subsystem
1. Create the class in `subsystems/`
2. Add constants to `Constants.java` (including CAN ID, which must also go in the CAN map)
3. Configure current limits and soft limits — **required, not optional**
4. Instantiate in `RobotContainer`
5. Add a default command if it needs one
6. Write the subsystem document from `SUBSYSTEM.template.md`
7. Test up the ladder before it moves on the real robot

### To add a new command
1.
2.

### To add a new auto routine
1.
2. Complete the validation table before it becomes a default

---

## Dependencies

| Library | Version | Why we use it | License |
|---|---|---|---|
| | | | |

---

## Related

- [Hardware map](../../02-electrical/hardware-map.md)
- [Coding standard](../standards/coding-standard.md)

## History

| Date | Change | By |
|---|---|---|
| | | |
