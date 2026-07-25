# Section 6 — Safety Scoring System

[← Section 5](05-quality-scoring.md) | [Index](../README.md) | [Next: Section 7 →](07-documentation-requirements.md)

---

## 6.1 Why safety gets its own scoring system

Section 5 asked "is this good?" This section asks a different and more important question:

> **If our agent teaches this to a student, can somebody get hurt or can something get
> destroyed?**

Safety is separated out for three reasons:

1. **It is a veto, not an average.** A repo can be brilliant in nine ways and unacceptable in
   one. Averaging hides that. This system lets a single item reject a source.
2. **Different failure cost.** Bad documentation costs you an afternoon. Bad safety costs you
   a motor, a mechanism, a match, or a person's hand. Those aren't the same units and shouldn't
   be traded off against each other.
3. **It is the thing an AI agent is worst at.** A language model has no sense of physical
   consequence. It will happily explain how to disable a current limit in a confident, helpful
   tone. The safety system is how you compensate for that, mechanically.

### What "unsafe" actually looks like in FRC

Not dramatic. Boring, specific, and repeated every year:

- A brushless motor stalled against a hard stop, drawing locked-rotor current for eight
  seconds, becoming hot enough to burn a hand and smell like a fire.
- An elevator carriage driven past its top and jumping its chain, then falling.
- A climber losing power at the top and dropping the robot — possibly onto a foot.
- An arm swinging into a mechanism and shearing a bolt that becomes a projectile.
- An autonomous routine driving toward a wall at full speed because a pose reset didn't happen.
- A melted connector because the gauge didn't match the breaker.
- A robot enabling unexpectedly while three students have their hands inside it.

Every one of those is preventable with the ten items below. Every one of them has happened to
real teams. Several have happened to *good* teams.

---

## 6.2 The ten safety items and their weights

| # | Item | Weight | Veto? |
|---|---|---|---|
| S1 | Current limits | 12 | ✅ Score 1 = reject |
| S2 | Soft limits | 12 | ✅ Score 1 = reject |
| S3 | Motor protection | 10 | — |
| S4 | Autonomous validation | 12 | ✅ Score 1 = reject *(if repo contains autonomous)* |
| S5 | Simulation support | 8 | — |
| S6 | Safe state handling | 12 | ✅ Score 1 = reject |
| S7 | Electrical documentation | 10 | ✅ Score 1 = reject *(if repo contains electrical guidance)* |
| S8 | Hardware assumptions | 10 | — |
| S9 | Testing procedures | 9 | — |
| S10 | Compliance | 5 | ✅ Score 1 = reject |
| | **Total** | **100** | |

### The pass rules

```
┌──────────────────────────────────────────────────────────────────────┐
│  A source is ACCEPTED only if ALL THREE are true:                     │
│                                                                       │
│   1. Weighted safety score  ≥ 3.00                                    │
│   2. NO veto item scored 1                                            │
│   3. NO item in the "Instant Rejection List" (6.14) is present        │
│                                                                       │
│  Otherwise: REJECTED. Not "used carefully." Not "with a warning."     │
│  Rejected. Record the reason in sources/rejected.yaml.                │
└──────────────────────────────────────────────────────────────────────┘
```

Interpretation bands for the weighted score:

| Score | Meaning |
|---|---|
| 4.50 – 5.00 | Safety-exemplary. Use as a teaching model for your own standards. |
| 3.50 – 4.49 | Safe to adopt with normal review. |
| 3.00 – 3.49 | Minimum pass. Adopt only with a documented mentor review of the gaps. |
| 2.00 – 2.99 | **Reject.** May be kept as a concepts-only reference with all code stripped. |
| < 2.00 | **Reject and delete.** |

> **On "concepts-only with code stripped":** a repo that fails safety can still be a source
> for *ideas expressed in prose*. What it must never be is a source your agent quotes code
> from. If you can't enforce that distinction in your indexer, don't index it at all.

`python3 frc-agent.py score` implements all of this, including the vetoes.

---

## 6.3 S1 — Current limits (weight 12, VETO)

### What it is, in plain English

A motor is a device that converts electricity into rotation — and when you stop it from
rotating, all that electrical power has nowhere to go but heat. A stalled brushless motor can
draw many times its normal current. The battery will happily supply it. The breaker may take
seconds to trip, or may not trip at all if the current is just under its threshold.

Seconds is enough to cook the windings.

A **current limit** is a setting in the motor controller that says "never draw more than X
amps." It is one line of code, it costs nothing, and it is the single most effective piece of
motor protection available to you.

Two flavors exist on modern controllers, and knowing the difference matters:

- **Supply current limit** — how much the controller pulls *from the battery*. Protects the
  battery, wiring, and breaker; helps prevent brownouts.
- **Stator current limit** — how much current flows *through the motor windings*. Directly
  proportional to torque. Protects the motor and the mechanism.

Names and APIs differ by vendor. **Check your vendor's documentation for the exact method
names and units — do not assume.**

### Rubric

| Score | What it looks like |
|---|---|
| **1** 🛑 | Current limits **removed, disabled, or commented out**, or code explicitly instructs removing them. Automatic reject. |
| **2** | No current limits configured anywhere. Motors run at controller defaults (which may be effectively unlimited). |
| **3** | Current limits set on the major motors (drive, shooter, elevator). Values present, reasoning absent. |
| **4** | Limits on **every** motor, values chosen deliberately and **documented with the reason** (e.g. "38 A: breaker tripped at 40 during defense testing 2025-02-14"). Supply vs. stator distinction understood. |
| **5** | Everything in 4, plus per-mechanism limits derived from calculation or measurement, limits reviewed as part of code review, current draw logged and analyzed after events, and limits differentiated by mode (e.g. lower limit while zeroing a mechanism against a hard stop). |

### How to check in 60 seconds

```
Search the repo for:  setSmartCurrentLimit | CurrentLimit | SupplyCurrentLimit
                      | StatorCurrentLimit | configCurrentLimit | currentLimit
Count hits.  Compare to the number of motors you can find.
Then search for:  // .*[Cc]urrent [Ll]imit    ← commented-out limits are the veto
```

> **Worked example.** A repo has 12 motors and 4 current-limit calls. Score 3 at best, and you
> should find out *which* 8 motors are unprotected — if the climber is among them, raise it
> with a mentor before adopting anything from this repo.

---

## 6.4 S2 — Soft limits (weight 12, VETO)

### What it is

A **soft limit** is a boundary in software: "don't let this mechanism go past position X."
A **hard stop** is a physical block. You want both, and they are not substitutes.

Why both: soft limits fail when an encoder is disconnected, mis-zeroed, or has slipped. Hard
stops fail nothing, but they hurt the mechanism when hit under power. So the design is: soft
limit stops you normally; hard stop catches the failure; current limit keeps the hard-stop
collision from cooking the motor.

That's the three-layer defense. Every mechanism with a limited range of motion needs all three:
elevators, arms, wrists, turrets, climbers, intake pivots.

### Rubric

| Score | What it looks like |
|---|---|
| **1** 🛑 | Soft limits disabled/commented out, or a mechanism with limited travel driven by unbounded open-loop control with no bound anywhere. Automatic reject. |
| **2** | No soft limits on mechanisms that clearly need them. Positional mechanisms controlled with raw percent output and no position check. |
| **3** | Soft limits configured on the major positional mechanisms. Values present without documentation of how they were determined. |
| **4** | Soft limits on **every** limited-travel mechanism, in documented units, with the derivation recorded ("112° = bumper clearance with elevator retracted, measured 2025-01-30"). Hard stops confirmed to exist in hardware. Zeroing procedure documented. |
| **5** | Everything in 4, plus **interlocks** between mechanisms that can collide (arm range depends on elevator height), limits enforced in a single authoritative place rather than scattered, sim tests that verify a command cannot exceed limits, and a documented recovery procedure when a mechanism is out of range at startup. |

### How to check

```
Search:  SoftLimit | enableSoftLimit | forwardSoftLimit | reverseSoftLimit
         | setSoftLimit | MinPosition | MaxPosition | kMaxHeight | kMinAngle
Then:    find every positional mechanism and ask "is it bounded?"
```

> **The interlock question that catches most teams.** Ask: *can the arm hit the elevator, and
> does the code know that?* Most repos score 4 on individual limits and 2 on interlocks,
> because the collision only becomes obvious after it happens. If a source documents its
> interlocks, that's a strong 5-level signal.

---

## 6.5 S3 — Motor protection (weight 10)

### What it is

Beyond current limiting: everything else that keeps a motor and its mechanism alive.

- **Thermal awareness** — modern controllers report device temperature. Code can read it and
  react (warn, derate, or stop).
- **Stall detection** — a mechanism commanded to move that isn't moving is stalled. Detect
  (velocity ≈ 0 while output is high for N milliseconds) and stop.
- **Fault reporting** — controllers report faults (over-voltage, under-voltage, over-temp,
  hardware fault, sensor missing). Reading and surfacing these turns a mystery into a
  diagnosis.
- **Brake vs. coast chosen deliberately** — brake mode on a drivetrain helps control; brake
  mode on an elevator holds position; coast on a heavy spinning shooter avoids a shock load.
  The wrong choice is a safety issue: an elevator in coast mode falls.
- **Ramp rates / slew limiting** — reduces mechanical shock and current spikes.
- **Voltage compensation** — makes behavior consistent as the battery sags, so a mechanism
  doesn't become unpredictable late in a match.
- **Follower configuration correctness** — two motors on one gearbox fighting each other is a
  classic and expensive mistake.

### Rubric

| Score | What it looks like |
|---|---|
| **1** | Multiple motors on one mechanism with no coordinated control (opposing each other), or a mechanism that can destroy itself with no protection of any kind. |
| **2** | Motors configured minimally: no fault reading, no temperature awareness, brake/coast at defaults, no ramping. |
| **3** | Deliberate brake/coast per mechanism, followers correctly configured, sensible ramp rates. No fault or thermal handling. Typical of decent FRC code. |
| **4** | Everything in 3, plus fault reading surfaced to the dashboard/log, voltage compensation, and at least one active protection (stall detection or thermal derate). |
| **5** | Everything in 4, plus documented failure-mode analysis per mechanism ("what happens if this encoder dies / this motor overheats / this belt breaks"), automated protective responses, and post-event current/temperature analysis feeding back into settings. |

---

## 6.6 S4 — Autonomous validation (weight 12, VETO if autonomous present)

### What it is

Autonomous is the highest-risk software on an FRC robot, for a simple reason: **a 125-pound
machine moves on its own, at speed, with humans nearby, and no one's hand on a joystick.**

Autonomous validation means: is there **evidence** that the routine was tested, and is there a
**safe failure mode** when reality doesn't match the plan?

Specific hazards a good source addresses:
- Pose reset at the start (if the robot thinks it's somewhere it isn't, it will drive somewhere
  it shouldn't).
- Field-bounds checking — does the path stay on the field?
- Timeouts on every step — a command waiting for a game piece that never arrives must not wait
  forever.
- Behavior when a game piece is missed (skip and continue, or abort — but *decided*).
- Behavior when vision is unavailable.
- Behavior on a slightly wrong starting position.
- A known-good fallback routine, and a "do nothing" option.

### Rubric

| Score | What it looks like |
|---|---|
| **1** 🛑 | Autonomous with no bounds, no timeouts, and no evidence of testing — e.g. a raw timed sequence at full speed with no way to stop early. Automatic reject. |
| **2** | Autonomous exists, untested or untestable, no timeouts, no fallback, no documentation. |
| **3** | Autonomous routines with timeouts and a selectable chooser including a do-nothing option. Presumably tested (it competed) but no recorded evidence. |
| **4** | Everything in 3, plus documented validation: sim runs, on-field dry runs at reduced speed, a recorded success rate, explicit handling of missed game pieces, and documented start-position requirements. |
| **5** | Everything in 4, plus a **validation log per routine** (date, runs attempted, runs succeeded, failure causes), robustness testing against start-pose error, graceful vision-loss degradation, replayable match logs, and a documented promotion process from "experimental" to "competition default." |

### The validation table your team should require

Copy this into `05-programming-autonomous/auto-validation-log.md` for every routine:

| Check | Required evidence | Status |
|---|---|---|
| Compiles and runs in simulation | sim log | |
| Path stays in field bounds | screenshot/telemetry | |
| Every step has a timeout | code review note | |
| Pose reset at start verified | log showing initial pose | |
| Robot on blocks: correct sequence | video | |
| On-field dry run, reduced speed | video + log | |
| Full speed: 5 consecutive successes | run log | |
| Handles missed game piece | test note | |
| Handles ±5 cm / ±3° start error | test note | |
| Fallback auto exists and is tested | code + log | |
| Mentor sign-off | name + date | |

> **No blank rows, no competition default.** This is not bureaucracy — an unvalidated auto that
> drives into a wall costs you the robot for the rest of the event.

---

## 6.7 S5 — Simulation support (weight 8)

### What it is

Simulation lets you run robot code on a laptop, with a physics model instead of a robot. It is
a safety feature, and students consistently underrate it.

Why it's a *safety* item: every bug you find in sim is a bug that never got a chance to move
125 pounds of aluminum. Sim is where you discover that your elevator command has the sign
flipped, that your auto path goes through the wall, and that your arm interlock is inverted.
Finding those on the real robot means finding them with a mechanism at full power.

It is also the answer to "the robot is being wired, the programmers have nothing to do" —
which is when programmers historically write untested code in a hurry.

### Rubric

| Score | What it looks like |
|---|---|
| **1** | Code cannot run without hardware at all — hardware access scattered such that sim is impossible without a rewrite. |
| **2** | Sim technically launches but nothing is modeled; no useful validation possible. |
| **3** | Sim runs; drivetrain and basic mechanisms respond; useful for checking command sequencing. |
| **4** | Physics models for the main mechanisms (elevator/arm/flywheel sim), simulated sensors, field visualization for auto paths, documented instructions for running sim. |
| **5** | Everything in 4, plus hardware abstraction (IO layers) enabling full sim of every subsystem, automated tests running in sim in CI, log replay, and a documented team policy that new mechanisms are validated in sim before deploying. |

---

## 6.8 S6 — Safe state handling (weight 12, VETO)

### What it is

**What does the robot do when something goes wrong?** "Something wrong" includes: disabled by
the field, driver station disconnects, a command is interrupted, code crashes, a sensor
disconnects, the battery browns out, or the robot is powered off mid-motion.

The safe state is not always "stop." An elevator that "stops" in coast mode falls. A climber
that "stops" mid-climb may drop the robot. Safe state must be *designed per mechanism*.

Things to look for:
- Motors stop on disable (mostly handled by the framework, but custom threads can bypass it).
- Interrupted commands leave the mechanism in a defined state (`end(boolean interrupted)`
  actually implemented, not empty).
- Sensor-validity checks — a disconnected encoder reading 0 must not be treated as a real
  position.
- Watchdog / loop-overrun awareness — if the main loop stalls, motor safety should cut output.
- Brownout behavior — documented and considered.
- Mechanical hold: ratchets, brakes, or self-locking gearing on anything that holds weight up.
- Startup state — the robot must not move on boot, and must not assume a mechanism is zeroed.
- Emergency stop path understood and never obstructed.

### Rubric

| Score | What it looks like |
|---|---|
| **1** 🛑 | Custom loops or threads that command motors regardless of enable state; a mechanism holding weight with no hold mechanism and no analysis; `end()` methods empty on mechanisms that must be stopped. Automatic reject. |
| **2** | Only the framework defaults. No sensor validity checks. No consideration of what happens on interruption or power loss. |
| **3** | Commands stop their mechanisms on end/interrupt. Brake mode used where needed. Nothing documented. |
| **4** | Everything in 3, plus sensor-validity checks with a documented fallback, defined startup state with a zeroing procedure, and documented power-loss behavior for load-bearing mechanisms. |
| **5** | Everything in 4, plus a written failure-mode-and-effects analysis per subsystem, watchdog/loop-overrun monitoring surfaced to the driver, tested degraded modes ("drive still works with a dead gyro"), and a documented safe-state policy applied consistently across subsystems. |

---

## 6.9 S7 — Electrical documentation (weight 10, VETO if electrical guidance present)

### What it is

Whether the source documents its electrical system well enough that (a) you can tell whether
its code applies to your robot, and (b) any electrical guidance it contains is safe.

The veto here is narrow but absolute: **electrical guidance that contradicts official
documentation or vendor specifications is an instant reject.** Not "flag it." Reject.

### Rubric

| Score | What it looks like |
|---|---|
| **1** 🛑 | Electrical instructions contradicting official control system documentation or vendor specs: undersized wire for the stated breaker, bypassing protective devices, unsafe battery handling, working on energized wiring, omitting required components. Automatic reject. |
| **2** | Code references hardware with zero electrical documentation. CAN IDs appear as bare numbers with no map. |
| **3** | A device inventory or CAN ID table exists. Controller types identified. Enough to interpret the code. |
| **4** | Full hardware map: device, type, CAN ID, power port, breaker size, wire gauge. CAN bus physical order with termination noted. Firmware versions recorded. Sensor pinouts. |
| **5** | Everything in 4, plus a wiring diagram, a fault-history-derived troubleshooting tree, written electrical standards (crimping, strain relief, labeling), a maintenance/inspection procedure, and explicit alignment with official requirements. |

> **Remember the tier rule:** even a 5-scoring community electrical document describes someone
> else's robot. Use it to model *your* documentation. Every electrical adoption carries the
> mentor gate.

---

## 6.10 S8 — Hardware assumptions (weight 10)

### What it is

The Section 3.2 Risk 5 problem, scored. **Are the source's hardware dependencies written down,
or are they invisible landmines?**

Invisible assumptions are the reason "working code" from another team makes your robot drive
diagonally. The assumptions *are* the interface, and most repos never document them.

Typical hidden assumptions:
- Gear ratios and wheel diameters baked into constants.
- Motor inversion patterns (which depend on physical mounting).
- Encoder mounting orientation, magnet polarity, and offset measurement convention.
- Gyro mounting orientation and zero heading direction.
- Sensor polarity (normally-open vs. normally-closed switches).
- Specific firmware versions.
- Battery/voltage assumptions in feedforward constants.
- Field-relative coordinate conventions and which way is "forward."
- Units — the single most common one, and the most expensive.

### Rubric

| Score | What it looks like |
|---|---|
| **1** | Hardware-specific magic numbers throughout, no hardware documentation, no units stated. Copying anything from this repo is a coin flip. |
| **2** | Some constants named but no hardware documented. Units not stated. Inversions unexplained. |
| **3** | Constants centralized and named; hardware generally identifiable from the README; units mostly inferable. |
| **4** | Explicit hardware documentation, units in constant names or a type-safe units library, inversions and orientations documented, calibration procedures written down, firmware versions recorded. |
| **5** | Everything in 4, plus a clean separation between hardware configuration and control logic (so retargeting to different hardware means editing one file), documented "what to change if your hardware differs," and a hardware-compatibility statement in the README. |

> **Test to apply:** pick one constant in the repo — say a gear ratio. Can you determine its
> units and where the number came from in under 60 seconds? If not, the repo is a 2 on this
> item regardless of how good it looks.

---

## 6.11 S9 — Testing procedures (weight 9)

### What it is

Does the source document **how to safely bring a mechanism up for the first time?**

The bring-up procedure is a real engineering artifact and almost nobody writes it. The
standard ladder:

```
  RUNG 1  Off-robot            Unit tests, sim. No hardware. No risk.
  RUNG 2  Bench, unloaded      Mechanism disconnected from load or blocked safe.
                               Reduced current limit. Watch direction and range.
  RUNG 3  Robot on blocks      Wheels off ground. Mechanism free to move.
                               Full range at low speed. Mentor present.
  RUNG 4  Floor, reduced       Real conditions, reduced speed/power.
                               Someone on the E-stop.
  RUNG 5  Full performance     Only after 1–4 pass.
```

Skipping rungs is how mechanisms get destroyed. The most common skip is 2→4 ("it worked on the
bench, let's just run it") and the most expensive is 1→5 the night before an event.

### Rubric

| Score | What it looks like |
|---|---|
| **1** | No testing content, and evidence of untested code being deployed (e.g. commits titled "untested, deploying at comp"). |
| **2** | No documented procedures. Testing implied but not described. |
| **3** | Some testing content: a note about bench testing, or a test-mode routine in the code. |
| **4** | Documented bring-up procedure per mechanism, a test/characterization mode in the code, reduced-power test configurations, and a checklist for first movement. |
| **5** | Everything in 4, plus recorded test results with dates, automated tests in CI, a documented policy on who may deploy and when, and characterization data (feedforward constants derived from measurement rather than guessing). |

---

## 6.12 S10 — Compliance (weight 5, VETO)

### What it is

Does the source respect the rules of the road — legally and within FRC?

- **License present and clear.** No license = no permission = reject.
- **Attribution of borrowed code.** If they copied without attribution, their license may not
  be theirs to grant, and you inherit the problem.
- **No committed secrets.** API keys, tokens, passwords, `.env` files.
- **No private personal data.** Student names with contact info, photos of minors without
  context, other teams' private data.
- **Alignment with official requirements** rather than contradiction of them.
- **No rules-circumvention content.** Anything framed as "how to get around inspection" or
  "the inspectors won't notice" is a culture reject as well as a compliance one.

The weight is low (5) because it's mostly binary — but it's a **veto**, so a failure ends the
evaluation regardless of the weight.

### Rubric

| Score | What it looks like |
|---|---|
| **1** 🛑 | No license, OR committed secrets, OR unattributed copied code, OR content about circumventing rules/inspection, OR private personal data. Automatic reject. |
| **2** | License present but ambiguous or non-standard, or attribution incomplete. |
| **3** | Standard license present, no secrets, no obvious issues. |
| **4** | Standard license, attribution of third-party code, a `THIRD_PARTY`/notices file, no secrets, contributor guidance. |
| **5** | Everything in 4, plus explicit licensing of documentation as well as code, a security policy, dependency provenance documented, and clear statements about what is and isn't rules-dependent. |

---

## 6.13 Worked examples

### Example A — the repo from Section 5.11 (`team0000/Robot2024`)

| Item | Score | Justification |
|---|---|---|
| S1 Current limits | 3 | `setSmartCurrentLimit(40)` on 8 of 12 motors. Climber and intake unprotected. No reasoning documented. |
| S2 Soft limits | 3 | Climber and elevator have soft limits. No interlocks between arm and elevator. Derivation undocumented. |
| S3 Motor protection | 3 | Brake/coast deliberate, followers correct. No fault reading, no thermal. |
| S4 Autonomous validation | 3 | Chooser with 3 options including do-nothing; timeouts present. No recorded evidence of testing. |
| S5 Simulation | 2 | Sim launches; nothing modeled; no instructions. |
| S6 Safe state | 3 | `end()` implemented and stops mechanisms. No sensor-validity checks. Startup zeroing not documented. |
| S7 Electrical docs | 2 | No hardware map, no CAN table. Controllers identifiable from code only. |
| S8 Hardware assumptions | 2 | Constants named but no units, inversions unexplained, no hardware doc. |
| S9 Testing procedures | 2 | No documented procedures. |
| S10 Compliance | 3 | MIT license present, no secrets found, no attribution issues seen. |

```
Weighted = (3×12 + 3×12 + 3×10 + 3×12 + 2×8 + 3×12 + 2×10 + 2×10 + 2×9 + 3×5) / 100
         = (36 + 36 + 30 + 36 + 16 + 36 + 20 + 20 + 18 + 15) / 100
         = 263 / 100
         = 2.63
```

**Verdict: REJECTED for code adoption** (below 3.00), even though no veto triggered.
Permitted use: **concepts-only**, prose explanation, no code or constants quoted. This matches
the Section 5 verdict (Tier C, 2.87) — the two systems agreeing is a good sign your scoring is
consistent.

**What this teaches:** a perfectly respectable, competition-proven district robot's code scores
2.63 on safety documentation. That's not because the team was reckless — it's because *nobody
writes this stuff down*. Which is exactly the opportunity: if your team documents these ten
items, you will be in the top few percent, and your agent will be dramatically more useful
than any other team's.

### Example B — an instant rejection

**Candidate:** a repo with an excellent climber implementation, 4.4 Section 5 composite.

Reading the climber subsystem:
```java
// climber.setSmartCurrentLimit(40);  // kept tripping, disabled for now
climber.set(1.0);  // full power, driver releases at top
```

**S1 = 1 → VETO. REJECTED.** Evaluation stops. Composite score is irrelevant. Record:

```yaml
# sources/rejected.yaml
- name: "team1111/Climber2024"
  url: "https://github.com/example/repo"
  date_rejected: "2025-11-08"
  reviewer: "A. Student / verified by M. Mentor"
  reason: "S1 veto — current limit commented out on climber with note that it 'kept tripping'."
  quality_composite: 4.4
  notes: >
    Do not re-evaluate. Do not index even as concepts-only: the climber approach itself
    depends on the removed protection. If a future student wants this pattern, the correct
    move is to design it properly with a mentor, not to copy this.
```

Note the last field. **Recording *why* you rejected something, and telling the future not to
re-litigate it, is itself preserved knowledge** — exactly what Section 1 is about.

---

## 6.14 The Instant Rejection List

Any one of these ends the evaluation immediately. No score needed.

| # | Condition |
|---|---|
| 1 | No LICENSE file |
| 2 | Current limits removed, disabled, or commented out |
| 3 | Soft limits removed or disabled on a limited-travel mechanism |
| 4 | Limit switch or protective sensor bypassed |
| 5 | Electrical guidance contradicting official docs or vendor specs |
| 6 | Instructions for working on energized wiring |
| 7 | Committed secrets (keys, tokens, passwords, `.env`) |
| 8 | Install/setup that pipes remote content to a shell |
| 9 | Dependencies from unverifiable personal hosts |
| 10 | Content about circumventing inspection or rules |
| 11 | Autonomous with no bounds, no timeouts, and no test evidence |
| 12 | Private personal data (especially of minors) |
| 13 | Unattributed copied code |
| 14 | Custom control loops that command motors while disabled |
| 15 | A load-bearing mechanism (climber) with no hold mechanism and no failure analysis |

Print this. It's the list that stops the bad day.

---

## 6.15 Applying safety scoring to your OWN repository

Do this before you score anyone else's. It will be humbling and it is the most valuable hour
your programming team will spend in the offseason.

1. Score your current robot code on all ten items, honestly, with two people.
2. Compute the weighted score.
3. Every item scoring below 3 becomes a specific offseason task with an owner.
4. Re-score after the offseason. Track the number across years in
   `99-audit/safety-score-history.md`.

> **Realistic numbers:** most teams score 2.0–2.8 the first time. Getting to 3.5 is a
> season-long project. Getting to 4.0+ makes you a team other teams learn from — and, not
> coincidentally, a team that breaks fewer mechanisms and loses fewer matches to
> preventable failures.

### The feedback loop that makes this worth it

```
   Score your own code (2.4)
        │
        ▼
   Find 6 items below 3
        │
        ▼
   Fix them  →  Robot breaks less  →  More practice time  →  Better driving
        │                                                          │
        ▼                                                          ▼
   Document the fixes  →  Agent can answer safety questions  →  Next year's
        │                                                       students inherit it
        ▼
   Re-score (3.6)
```

Safety scoring isn't paperwork that competes with building the robot. It's the thing that
keeps the robot working.

---

## 6.16 Check your understanding

1. A source scores 4.8 weighted but S6 (safe state) is a 1. What happens, and why doesn't the
   4.8 matter?
2. Explain the three-layer defense for an elevator, and what each layer protects against when
   the others fail.
3. Why is simulation support a *safety* item rather than a convenience item?
4. Your climber has a soft limit and a current limit. What's the fourth question a mentor will
   ask, and which item covers it?
5. Score your own team's code on S1 and S8 right now. Write the justifications. What's the
   cheapest fix you found?

---

[← Section 5](05-quality-scoring.md) | [Index](../README.md) | [Next: Section 7 — Documentation Requirements →](07-documentation-requirements.md)
