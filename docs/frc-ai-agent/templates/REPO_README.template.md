# <Team Number> — <Robot Name> — <Season> Robot Code

<!--
TEMPLATE: repository README.  See ../sections/07-documentation-requirements.md §7.2
Delete these comments as you fill it in.
A WRONG README IS WORSE THAN A MISSING ONE. Keep "Last verified" honest.
-->

**Season:** 2026 · **Language:** Java (WPILib) · **Last verified:** YYYY-MM-DD by \<name\>

---

## What this robot does

<!-- One paragraph. What game task did it perform? How did it play? A reader who has
     never seen your robot should be able to picture it after this paragraph. -->

Example: *Swerve-drive robot that intakes game pieces from the floor, scores on the mid and
high levels via a telescoping elevator with a wrist, and climbs in the endgame using a
two-stage hook mechanism. Played a fast-cycle scoring role.*

---

## Subsystems

| Subsystem | One-line description | Docs |
|---|---|---|
| Drivetrain | 4× COTS swerve modules, brushless drive + steer | [drivetrain.md](docs/subsystems/drivetrain.md) |
| Intake | Over-the-bumper roller, pivoting | [intake.md](docs/subsystems/intake.md) |
| Elevator | 2-stage cascade, belt driven | [elevator.md](docs/subsystems/elevator.md) |
| Arm/Wrist | Single-jointed wrist at the carriage | [arm.md](docs/subsystems/arm.md) |
| Climber | Two-stage hooks with ratchet hold | [climber.md](docs/subsystems/climber.md) |
| Vision | Coprocessor + AprilTag pose estimation | [vision.md](docs/subsystems/vision.md) |

---

## Hardware summary

<!-- Enough for a reader to instantly tell whether this code applies to their robot.
     Full detail belongs in docs/hardware-map.md -->

| | |
|---|---|
| Controller | roboRIO \<version\> |
| Power distribution | \<PDH/PDP model\> |
| Drive motors | \<count\> × \<model\> |
| Motor controllers | \<models\> |
| Encoders | \<types\> |
| IMU | \<model\>, mounted \<orientation\> |
| Sensors | \<list\> |
| Coprocessor | \<model, if any\> |
| Pneumatics | \<yes/no + components\> |

**Full hardware map:** [docs/hardware-map.md](docs/hardware-map.md)
**CAN map:** [docs/can-map.md](docs/can-map.md)

> ⚠️ **This code is hardware-specific.** Constants, gear ratios, CAN IDs, and inversions are
> tied to the hardware above. Copy patterns, not constants.

---

## Software versions

<!-- Reproducibility. Without this, someone's build fails and they don't know why. -->

| | |
|---|---|
| WPILib | \<exact version\> |
| Vendor libraries | \<name: version\> for each |
| Build tool | \<GradleRIO version\> / \<RobotPy version\> |
| JDK / Python | \<version\> |
| Device firmware | see [docs/hardware-map.md](docs/hardware-map.md) |

---

## Units convention

<!-- Put this in a box and make it impossible to miss. Unit confusion is the most
     expensive class of bug in FRC code. -->

> **All distances in meters. All angles in radians. All velocities in m/s or rad/s.**
> Motor-native units (rotations) appear **only** inside subsystem classes, never in
> commands or constants exposed to other code. Constant names carry units:
> `kMaxHeightMeters`, not `kMaxHeight`.

---

## Build, deploy, simulate

```bash
# Build
./gradlew build

# Deploy to the robot
./gradlew deploy

# Run simulation
./gradlew simulateJava
```

<!-- For Python:
     robotpy sync
     robotpy test
     robotpy sim
     robotpy deploy
-->

**Prerequisites:** \<dev environment install steps or link to the training guide\>

> ⚠️ **Deploying changes robot behavior.** See
> [change-control policy](docs/change-control.md). At an event, deploys require a named
> mentor and a student lead.

---

## Controls

| Control | Action |
|---|---|
| Left stick | Translate (field-relative) |
| Right stick X | Rotate |
| A | Intake |
| B | Score mid |
| ... | ... |

**Operator:** \<second controller mapping\>

---

## Repository layout

```
src/main/java/frc/robot/
├── Robot.java              Entry point, mode transitions
├── RobotContainer.java     Subsystem construction + button bindings
├── Constants.java          ALL constants. CAN IDs live here and nowhere else
├── subsystems/             One class per mechanism
├── commands/               Command classes
└── util/                   Helpers
docs/                       Documentation (see below)
```

---

## Documentation

| Document | Purpose |
|---|---|
| [architecture.md](docs/architecture.md) | How the code fits together, data flow, conventions |
| [hardware-map.md](docs/hardware-map.md) | Every device: ID, port, breaker, gauge, location |
| [can-map.md](docs/can-map.md) | CAN ID allocation + physical bus order |
| [subsystems/](docs/subsystems/) | Per-subsystem design, constants, tuning, failures |
| [troubleshooting.md](docs/troubleshooting.md) | Symptom → diagnosis decision trees |
| [CHANGELOG.md](CHANGELOG.md) | What changed, when, why, tested how |
| [training.md](docs/training.md) | New-student onboarding path |

---

## Autonomous routines

| Routine | Description | Start position | Validated |
|---|---|---|---|
| `doNothing` | Safe default | any | ✅ |
| `<name>` | \<description\> | \<position\> | see [validation log](docs/auto-validation-log.md) |

> ⚠️ A routine is not competition-ready until its validation table is complete and a mentor
> has signed off.

---

## Known issues

<!-- Honest list. Saves the next person from "discovering" a known bug. -->

- \<issue\> — \<workaround, if any\>

---

## Safety notes

- Current limits are configured on all motors — see each subsystem doc for the value **and
  the reason**. Do not change them without repeating the test that produced them.
- Soft limits are configured on all limited-travel mechanisms.
- Elevator/arm interlocks are implemented in \<location\>.
- Test ladder for any mechanism change: sim → bench (unloaded) → robot on blocks → floor at
  reduced speed → full performance.
- ⚠️ All electrical work requires a mentor present.

---

## License

\<SPDX identifier\>. See [LICENSE](LICENSE).

Third-party code and attributions: [THIRD_PARTY.md](THIRD_PARTY.md)

---

## Contact

| Role | Name | Contact |
|---|---|---|
| Programming lead | | |
| Electrical lead | | |
| Programming mentor | | |
