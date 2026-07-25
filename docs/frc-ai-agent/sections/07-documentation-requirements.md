# Section 7 — Documentation Requirements

[← Section 6](06-safety-scoring.md) | [Index](../README.md) | [Next: Section 8 →](08-knowledge-base.md)

---

## 7.1 The eight documents

Every repository your team owns — and ideally every source you adopt — should have these
eight documents. They are not arbitrary. Each one plugs one of the six knowledge holes from
Section 1.

| # | Document | Plugs which hole | If missing, this happens |
|---|---|---|---|
| 1 | **README** | Entry point for all | Nobody can start. New students bounce off. |
| 2 | **Architecture diagram** | Code knowledge | Students change things without knowing what they'll break. |
| 3 | **Hardware map** | Wiring knowledge | Code references hardware nobody can identify. |
| 4 | **CAN map** | Wiring knowledge | Duplicate IDs, unfixable intermittent faults. |
| 5 | **Subsystem documentation** | Code + CAD + autonomous | The `0.7312` problem. Numbers with no meaning. |
| 6 | **Troubleshooting guide** | Team lessons | You re-debug the same fault every season. |
| 7 | **Changelog** | Code knowledge | "When did this break?" is unanswerable. |
| 8 | **Training guide** | Onboarding + mentor retention | Onboarding depends on a specific senior being present. |

Templates for all eight are in [`../templates/`](../templates/) and are ready to copy.

> **Do not try to write all eight at once.** Order of highest value per hour of effort:
> **README → hardware map → CAN map → subsystem docs → troubleshooting → training → changelog
> → architecture.** The first three take one evening and change everything.

---

## 7.2 Document 1 — README

**Template:** [`REPO_README.template.md`](../templates/REPO_README.template.md)

### Why it matters

The README is the only document a stranger is guaranteed to read. It is also, per Section 5,
the single strongest predictor of a repository's overall quality — because a team that writes
a real README is a team that thinks about the reader who isn't in the room.

For your agent specifically: the README is the document that tells the retrieval system *what
this whole repository is about*. A repo with a good README gets found correctly; a repo with
`# robot2024` gets retrieved for the wrong questions.

### What it must contain

| Section | Why |
|---|---|
| Robot / project name and **season** | Staleness is unjudgeable without this. Required. |
| What the robot did (1 paragraph) | Context for every other decision in the repo. |
| Subsystem list with one line each | Orientation. A map before the territory. |
| Hardware summary | Tells a reader instantly whether this code applies to their robot. |
| Language + library versions | Reproducibility. Without it, the build fails and nobody knows why. |
| How to build and deploy | The single most-asked question by new students. |
| How to run simulation | Lowers the barrier to safe experimentation. |
| Controls / button map | The drive team needs this, and it's always oral tradition. |
| Repository layout | Where things live. Saves 20 minutes per new student. |
| Known issues | Honest, and saves someone from "discovering" a known bug. |
| License | Legally required for anyone to reuse it. |
| Who to contact | Because documents are never complete. |

### Failure mode to avoid

The README that documents intentions instead of reality: "the shooter uses a velocity PID
tuned for 4200 RPM" when the code was switched to open-loop in week 5 and never updated. **A
wrong README is worse than a missing one**, because it's confidently wrong and your agent will
quote it. Add a `Last verified: YYYY-MM-DD` line and mean it.

---

## 7.3 Document 2 — Architecture diagram

**Template:** [`ARCHITECTURE.template.md`](../templates/ARCHITECTURE.template.md)

### Why it matters

Code is a graph, but a file tree is a list. The architecture document is where you draw the
graph: what calls what, what owns what, where data flows, and — most importantly — **where the
boundaries are**.

This is the document that prevents the most expensive class of student mistake: changing
something without knowing what depends on it.

### What it must contain

- A **subsystem ownership diagram**: which subsystem owns which motors and sensors. (Two
  subsystems both commanding one motor is a real bug that this diagram makes obvious.)
- A **data flow diagram**: sensors → state estimation → commands → motor outputs, plus where
  the dashboard, logging, and coprocessors attach.
- A **command structure overview**: default commands, button bindings, autonomous composition.
- **Loop timing**: what runs at what rate, and what runs off the main loop (threads!).
- **Coordinate conventions**: which way is +X, where the origin is, what units. Put this in a
  box and make it impossible to miss.
- **Extension points**: "to add a new mechanism, do these five things."

### You can draw diagrams in text

You do not need drawing software. ASCII works, and Mermaid renders on GitHub:

````markdown
```mermaid
graph TD
    DS[Driver Station] --> RC[RobotContainer]
    RC --> Drive[DriveSubsystem]
    RC --> Elev[ElevatorSubsystem]
    RC --> Arm[ArmSubsystem]
    Vision[Vision Coprocessor] -->|NetworkTables| Pose[Pose Estimator]
    Gyro[IMU] --> Pose
    Drive --> Pose
    Pose --> Drive
    Elev -.->|interlock: height| Arm
```
````

That dotted interlock line is the kind of thing that saves a mechanism. Text diagrams also
live in git, diff cleanly, and are readable by your agent — three things a PNG can't do.

---

## 7.4 Document 3 — Hardware map

**Template:** [`HARDWARE_MAP.template.md`](../templates/HARDWARE_MAP.template.md)

### Why it matters

This is the Rosetta Stone between code and the physical robot. Without it, `new
TalonFX(14)` is an unanswerable question: what is device 14? Where is it? What does it drive?

Three specific disasters it prevents:
1. A student replacing a motor controller and not knowing which ID to set.
2. Code and hardware drifting apart until nobody knows which is authoritative.
3. Next season's team unable to reuse *anything*, because they can't tell what was where.

It is also the document your agent needs most. Almost every electrical question in Section 2.3
is answered from the hardware map — and if it doesn't exist, the correct agent behavior is "I
have no hardware map; I will not guess," which is honest and useless. Write the map.

### What it must contain (one row per device)

| Field | Why it's required |
|---|---|
| Device name | Human-readable identity. |
| Type + exact model | Vendor docs are model-specific. |
| CAN ID (or port) | The link to code. |
| Power source + port | Traceability for troubleshooting. |
| Breaker size | Safety. Must match the wire gauge and the vendor spec. |
| Wire gauge | Safety. Undersized wire is a fire. |
| Firmware version | Version mismatches cause bizarre bugs. |
| Physical location | So someone can find it in 30 seconds at an event. |
| Subsystem | Links to the subsystem document. |
| Code reference | The constant name that holds this ID. |
| Notes | The gotchas. "Mounted upside down, inverted in code." |

Also include: battery inventory with condition, sensor wiring/pinouts, the pneumatics inventory
if applicable, and a photo of the electrical board with devices labeled. **A labeled photo is
worth a thousand words at 11 pm in a pit.**

### Keep it honest

Add to the top:
```
Last verified against physical robot: YYYY-MM-DD by <name>
```
and re-verify after every rewire. An out-of-date hardware map is actively dangerous, because
people trust it while troubleshooting.

---

## 7.5 Document 4 — CAN map

**Template:** [`CAN_MAP.template.md`](../templates/CAN_MAP.template.md)

### Why it matters

The CAN bus is a single shared wire pair that every device talks on, wired in a chain from one
device to the next and terminated at the end. That topology creates failure modes that are
uniquely nasty:

- **Duplicate IDs**: two devices with the same ID on the same bus. Symptoms are bizarre and
  intermittent, and there's no error message that says "duplicate ID."
- **Break in the chain**: everything after the break disappears.
- **Missing termination**: reflections cause errors that appear only sometimes, usually under
  vibration, usually at competition.
- **Bus utilization too high**: messages get delayed and control quality degrades in a way
  that feels like a code bug.

Every one of those is diagnosed by looking at a map — and undiagnosable without one. The CAN
map deserves its own document (separate from the hardware map) because the **physical order**
matters, and because ID allocation needs a single authoritative source.

### What it must contain

1. **The ID allocation table** — every ID, what owns it, and which are free. Reserve ranges by
   subsystem (e.g. 1–9 drive, 10–19 elevator) so future additions don't collide.
2. **Physical bus order** — a diagram showing the actual daisy chain from the roboRIO to the
   terminator. This is the document that solves intermittent faults.
3. **Termination location** — where the resistor is, and confirmation it's present.
4. **Multiple buses** — if you use a CAN-FD adapter or a second bus, which devices are on which,
   because a device on the wrong bus is invisible.
5. **Reserved/forbidden IDs** — some IDs are used by system devices. Note them so nobody
   assigns them.
6. **Change log** — when IDs changed and why. IDs get reassigned mid-season and the memory of it
   evaporates.

### The rule that must be in your coding standard

> **CAN IDs are defined in exactly one place in code, and that place matches this document.**

If a CAN ID appears as a literal number anywhere outside your constants file, that's a bug.
Your agent should say so when it sees one.

---

## 7.6 Document 5 — Subsystem documentation

**Template:** [`SUBSYSTEM.template.md`](../templates/SUBSYSTEM.template.md)

### Why it matters

This is the document that solves the `kShooterAngle = 0.7312` problem from Section 1. It is the
highest-value documentation your team will produce, because it captures the thing that is
otherwise 100% lost: **why the numbers are what they are.**

One document per subsystem. Written by whoever built it, ideally during build season while they
still remember.

### What it must contain

| Section | Why it matters |
|---|---|
| Purpose | What game task this serves. |
| Mechanical description | Geometry, ratios, materials, key dimensions. |
| **Why this design** | Alternatives considered and rejected, with reasons. The most valuable section. |
| Hardware | Motors, sensors, controllers — link to hardware map. |
| Software design | Control approach (open loop? position PID? profiled?), state machine if any. |
| **Constants table with derivations** | Every constant: value, units, **where the number came from**. |
| Limits and safety | Soft limits, hard stops, current limits, interlocks — with reasoning. |
| Zeroing / calibration procedure | Step by step, because it's needed at an event under pressure. |
| Tuning procedure and history | How to retune when it changes, plus what was tried. |
| Known failure modes | What breaks, what it looks like, what to do. |
| Test/bring-up procedure | The safety ladder for this mechanism. |
| Driver notes | How to operate it, including the workarounds. |

### The constants table is the whole point

Compare:

❌ Useless:
```java
public static final double kAngle = 0.7312;
```

✅ Recoverable knowledge:

| Constant | Value | Units | Derivation | Date | Author |
|---|---|---|---|---|---|
| `kStowAngleRot` | 0.7312 | motor rotations | Measured with mechanism against the stow hard stop, then backed off 0.01 rot. 1:64 reduction, so 0.7312 rot ≈ 4.1° of pivot. Re-measure after any gearbox service. | 2025-02-04 | J. Patel |
| `kShooterRpmAt3m` | 4180 | RPM | Tuning session on carpet, 3.0 m from target, 12.4 V battery. Range that scored: 4100–4260. **Concrete floors need ~+60 RPM.** | 2025-02-11 | R. Osei |

That second table is what "preserving knowledge" actually looks like. It's not glamorous. It
is the difference between a three-week rebuild and a five-minute lookup.

---

## 7.7 Document 6 — Troubleshooting guide

**Template:** [`TROUBLESHOOTING.template.md`](../templates/TROUBLESHOOTING.template.md)

### Why it matters

Every team debugs the same problems every year. Robot won't enable. One motor doesn't respond.
Gyro drifts. Vision gives garbage. Auto works in sim, not on field. Brownouts under defense.

The knowledge of how to diagnose these lives in a few people's heads and evaporates. A
troubleshooting guide converts hours of past pain into minutes of future diagnosis — and it's
the document that makes your agent genuinely useful during an event, when time pressure is
highest and thinking is hardest.

### The format that works: symptom → decision tree

Not prose. A decision tree, because that's how diagnosis actually works.

```
SYMPTOM: One motor doesn't respond, others do

  1. Does the device appear in the vendor's configuration tool?
     ├─ NO  → CAN or power problem
     │        ├─ Are devices *after* it in the chain also missing?
     │        │   ├─ YES → break in the CAN chain at/near this device
     │        │   └─ NO  → this device specifically: power, or its own CAN wiring
     │        └─ ⚠️ MENTOR REQUIRED for any wiring inspection
     └─ YES → device is alive; problem is ID, config, or code
              ├─ Does its ID match the CAN map?  → fix mismatch (code or device)
              ├─ Is another device using the same ID? → duplicate ID
              ├─ Does the controller report faults?  → read them
              └─ Is code actually commanding it? → add telemetry, check in sim
```

### What each entry needs

- **Symptom** as a student would describe it (that's the search key).
- **Likely causes**, ordered by probability × ease of checking.
- **Diagnostic steps** in order, with what each result rules out.
- **⚠️ Gates** marked where a mentor is required.
- **Resolution** and — critically — **prevention**.
- **History**: dates this occurred, so you can spot patterns.

### Feed it from real incidents

Make it a rule: **every fault that costs more than 15 minutes gets an entry before the day
ends.** Assign it to whoever solved it. Ten entries and this becomes the most-used document
your team owns.

---

## 7.8 Document 7 — Changelog

**Template:** [`CHANGELOG.template.md`](../templates/CHANGELOG.template.md)

### Why it matters

Git history is a changelog only in theory. In practice it's 4,000 commits, half named "fix",
and unusable for answering the two questions that actually get asked:

- "When did this stop working?"
- "What changed since our last event?"

A changelog is a *curated*, human-readable summary of meaningful changes with dates. During an
event it becomes a rollback tool: "we were fine at event 1, and between then and now we changed
these six things."

### What it must contain

Grouped by version/event, newest first. Each entry: date, what changed, why, who, and — for
robot-behavior changes — **whether it was tested and how**.

```markdown
## [2025-district-2] — 2025-03-14
### Changed
- Drive current limit 40 A → 38 A. Breakers tripped during defense at district 1.
  Tested: 20 min of push testing on practice field, no trips. (M. Chen)
### Fixed
- Elevator soft limit off by 0.5 rot after gearbox service; re-zeroed and re-measured.
  Tested: bench, full range ×10. (A. Rivera)
### Safety
- Added stall detection to intake (stops after 500 ms of stall). Tested in sim + bench.
```

That `Safety` heading is worth adding as a permanent category. It makes safety work visible,
which makes it happen.

### Tag your builds

```bash
git tag -a comp-2025-d2-quals-good -m "Known good build, district 2 quals"
git push origin --tags
```

A tagged known-good build is the difference between a five-minute rollback and a panic. Record
the tag in the changelog.

---

## 7.9 Document 8 — Training guide

**Template:** [`TRAINING_GUIDE.template.md`](../templates/TRAINING_GUIDE.template.md)

### Why it matters

This is the direct answer to Section 1: it converts a senior's teaching ability into a durable
asset. It also serves **mentor knowledge retention** — mentors turn over too, and a mentor who
has to reinvent the curriculum every year burns out.

And it is the document your agent uses to actually onboard people. "How do I get started?" is
the most common question a new student has, and a training guide makes it answerable.

### What it must contain

- **Prerequisites** — what a student needs to know before starting, honestly stated.
- **A learning path** in stages, each with: goal, reading, a hands-on exercise, and a
  "you're done when…" check.
- **Environment setup** — step by step, tested by an actual beginner following it.
- **Exercises that build something real**, ideally on last year's robot rather than the
  competition robot.
- **Common mistakes** — the ones you see every year. Enormously valuable and never written down.
- **Glossary** of the team's own jargon.
- **Who to ask** for what.
- **Safety training** — required before touching the robot, non-negotiable, with a sign-off.

### A learning path that works for programmers

| Stage | Goal | Exercise | Done when |
|---|---|---|---|
| 0 | Safety | Shop safety + robot safety rules | Signed off by a mentor |
| 1 | Tools | Install the dev environment; clone; build | Code builds on your laptop |
| 2 | Simulation | Run last year's code in sim; drive it | You drove a robot that doesn't exist |
| 3 | Read | Trace one button press from binding → command → subsystem → motor | You can explain the path out loud |
| 4 | Modify | Change a constant in sim; observe the effect | You predicted the effect before testing |
| 5 | Build | Write a new command for an existing subsystem | It works in sim, reviewed by a student lead |
| 6 | Subsystem | Add a new subsystem for a simple mechanism | Passes review including current + soft limits |
| 7 | Hardware | With a mentor: bench-test your mechanism | Followed the test ladder, logged results |
| 8 | Autonomous | Write and validate a simple auto | Validation table complete |
| 9 | Contribute | Fix a real issue via PR, get review | Merged |
| 10 | Teach | Onboard the next new student | They reach Stage 5 |

Stage 10 is the important one. **A student who has taught the material has actually preserved
it.** That, plus the agent, is how you beat graduation.

---

## 7.10 Documents for the knowledge base beyond code repos

Four more document types that don't belong to a repository but are essential to the knowledge
base:

| Document | Purpose | Lives in |
|---|---|---|
| **Design decision record (DDR)** | One decision, the alternatives, why you chose, what you'd revisit. Preserves CAD/mechanical reasoning. | `13-decisions/` |
| **Failure log** | Every failure: what, when, root cause, fix, prevention. Preserves the expensive lessons. | `01-mechanical/`, `02-electrical/` |
| **Competition log** | Per event: what happened, what broke, what we'd change. Written *at* the event. | `09-competition-operations/` |
| **Retro notes** | End of season: what worked, what didn't, what to change. The single richest source of team lessons. | `10-training/` or `13-decisions/` |

A DDR is short — half a page. Format:

```markdown
# DDR-014: Belt vs. chain for the elevator
**Date:** 2025-01-22 · **Decision by:** mechanical subteam + Mentor K. · **Status:** Accepted

## Context
Elevator needs 42 in of travel, must be light, must not backdrive under load.

## Options
1. **GT2 belt** — light, quiet, no lubrication. Stretch under shock load.
2. **#25 chain** — proven, cheap, tolerant of misalignment. Heavier, needs tensioning.
3. **Lead screw** — self-locking, precise. Slow, heavy, expensive.

## Decision
GT2 belt, 9 mm, with a tensioner.

## Why
Weight budget was 4 lb over. Belt saved 1.3 lb vs chain. Shock load acceptable because
the elevator is profiled (no instant reversals). Lead screw too slow for cycle time.

## What we'd revisit
If the belt stretches more than 2 mm over an event, reconsider chain. **Log stretch
measurements after each event** in the failure log.
```

That last section — "what we'd revisit," with a specific measurable trigger — is what turns a
decision into transferable engineering judgment.

---

## 7.11 The documentation audit

Score your own repository against this section. One point per document that exists and is
current:

| Document | Exists? | Current? (verified < 3 months) | Points |
|---|---|---|---|
| README | | | /2 |
| Architecture | | | /2 |
| Hardware map | | | /2 |
| CAN map | | | /2 |
| Subsystem docs (all subsystems) | | | /2 |
| Troubleshooting guide | | | /2 |
| Changelog | | | /2 |
| Training guide | | | /2 |
| **Total** | | | **/16** |

| Total | Meaning |
|---|---|
| 0–4 | Typical. Your knowledge is in people's heads and will be lost in June. |
| 5–8 | Better than most. Focus on hardware map and subsystem docs next. |
| 9–12 | Strong. Your agent will be genuinely useful. |
| 13–16 | Exceptional. You are a team others should learn from. |

Run this audit at kickoff and at the end of the season. Track it in
`99-audit/documentation-score-history.md`.

---

## 7.12 Making documentation actually happen

Documentation fails for predictable reasons. Counter each one deliberately:

| Why it fails | Counter |
|---|---|
| "No time during build season" | Timebox it: 20 minutes at the end of each build day, whole team, no exceptions. 20 min × 30 days = 10 hours of documentation. |
| "I'll do it later" | Later never comes. Definition of done for any mechanism includes its subsystem doc. |
| Blank page paralysis | Templates. That's why they're in `../templates/`. |
| No feedback loop | Have a new student try to follow the doc. Their confusion is the bug report. |
| Nobody's job | Assign a documentation lead per subteam. Real role, on the roster. |
| Feels pointless | Use the agent. When a student gets a good answer with a citation, the doc's value becomes visible. This is the flywheel — the agent makes documentation *pay off immediately* instead of next year. |

> **The agent is the incentive.** Before an agent, documentation is a gift to strangers.
> After an agent, documentation is how you get answers *today*. That change in incentive is
> the real reason this project works where wikis failed.

---

## 7.13 Check your understanding

1. Why do the hardware map and CAN map get separate documents instead of one?
2. What makes a wrong README worse than a missing one?
3. Write a constants-table row (value, units, derivation, date, author) for one constant in
   your team's code. If you can't fill in the derivation, who do you need to ask, and what
   happens when they graduate?
4. What are the three cheapest points to earn on the 7.11 audit for your team?
5. Why is Stage 10 ("teach the next student") in the training path, and what does it prove?

---

[← Section 6](06-safety-scoring.md) | [Index](../README.md) | [Next: Section 8 — Build the Knowledge Base →](08-knowledge-base.md)
