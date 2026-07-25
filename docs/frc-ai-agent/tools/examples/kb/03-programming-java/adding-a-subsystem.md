---
id: demo-java-adding-a-subsystem
title: How to Add a New Subsystem (Java)
domain: java
season: evergreen
status: current
last_verified: 2026-01-12
verified_by: A. Student
mentor_gate: none
confidence: medium
sources: [official-wpilib-docs]
tags: [subsystem, java, command-based, tutorial, onboarding]
---

# How to Add a New Subsystem (Java)

> ⚠️ **DEMO CONTENT**, but the steps are real and generic. Adapt to your team's standard.

## Summary

Seven steps to add a subsystem to a command-based Java project: create the class, add
constants, configure current and soft limits, instantiate it, add a default command, document
it, and test it up the ladder. Steps 3 and 7 are the ones people skip and the ones that
matter.

## Context

For a new programmer who has finished the simulation stage of the learning path and has read
the official command-based documentation.

## Steps

1. **Create the class** in `src/main/java/frc/robot/subsystems/`, extending `SubsystemBase`.
   One class per physical mechanism.

2. **Add constants** to `Constants.java` in a nested class (e.g. `IntakeConstants`). Include
   the CAN ID — and **add the same ID to `02-electrical/can-map.md` in the same commit**.
   Constant names carry units: `kMaxHeightMeters`, not `kMaxHeight`.

3. **Configure protection before anything else.** Every motor gets a current limit. Every
   limited-travel mechanism gets soft limits. Pick brake or coast deliberately. Write the
   *reason* for each value in the subsystem doc — the value without the reason is worthless
   to next year's team.

4. **Instantiate it in `RobotContainer`** and bind commands to buttons there.

5. **Add a default command** if the mechanism should do something when nothing else commands
   it (a drivetrain follows the joysticks; an elevator usually holds position).

6. **Write the subsystem document** from `templates/SUBSYSTEM.template.md`, including the
   constants table with derivations. A mechanism is not done until its document exists.

7. **Test up the ladder.** Simulation, then bench with the mechanism unloaded and a reduced
   current limit, then robot on blocks with a mentor, then floor at reduced speed, then full
   performance. Do not skip a rung.

## Common mistakes

| Mistake | Consequence |
|---|---|
| Two subsystems commanding the same motor | The scheduler cannot protect you; the motors fight |
| CAN ID as a literal number outside `Constants.java` | Silent drift between code and the CAN map |
| Skipping the current limit "just for testing" | This is how motors get cooked |
| Empty `end(boolean interrupted)` | The mechanism keeps running after the command is cancelled |
| No units in constant names | The most expensive class of bug in FRC |

## Safety notes

⚠️ Step 3 is not optional. A mechanism without a current limit and soft limits should not be
enabled on a real robot.
⚠️ First movement of any new mechanism happens with a mentor present.

## Related

- `03-programming-java/standards/coding-standard.md`
- `02-electrical/can-map.md`

## History

| Date | Change | By |
|---|---|---|
| 2026-01-12 | Initial | A. Student |
