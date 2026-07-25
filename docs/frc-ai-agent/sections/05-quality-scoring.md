# Section 5 — Repository Quality Scoring System

[← Section 4](04-finding-repositories.md) | [Index](../README.md) | [Next: Section 6 →](06-safety-scoring.md)

---

## 5.1 Why score at all?

Because "this repo seems good" is not a decision you can review, teach, or defend six months
later — and because your agent needs a *number* to decide how confidently to present a
source.

Scoring gives you four things:

1. **Consistency.** Two students evaluating the same repo land within ~0.5 points. Without a
   rubric they land three points apart.
2. **Reviewability.** A mentor can check a score in two minutes by reading the justifications.
3. **Agent behavior.** The score drives how the agent presents the answer: a 4.5 source gets
   quoted; a 2.5 source gets "one team's approach, unverified."
4. **A gap map.** When you plot scores by domain, you see instantly that your electrical
   knowledge averages 1.8 while your Java knowledge averages 4.1. That's your winter to-do
   list, discovered by arithmetic instead of by disaster.

### The scoring philosophy: 3 is average, not good

Beginners inflate scores. Everything becomes a 4 or 5 because the student is excited or
doesn't want to insult another team. Kill this habit immediately with one rule:

> **A score of 3 means "typical FRC repository." Most repositories are a 2 or a 3. A 5 is
> rare and must be justified in writing. If your average score across 10 repos is above 3.5,
> you are inflating.**

Your own team's repo will probably score a 2 in documentation the first time you score it
honestly. That's not an insult — that's the discovery that makes this whole project worth
doing.

---

## 5.2 The eight dimensions

| # | Dimension | Weight | Always scored? | What it answers |
|---|---|---|---|---|
| 1 | Documentation Quality | 20 | Yes | Can I understand this without asking the author? |
| 2 | Code Quality | 20 | Yes | Is the code correct, readable, and structured? |
| 3 | Safety | 15 | Yes | Does it protect motors, mechanisms, and people? |
| 4 | Maintainability | 15 | Yes | Will this still be usable next season? |
| 5 | Educational Value | 15 | Yes | Can a new student *learn* from this? |
| 6 | Competition Readiness | 15 | Yes | Is this proven under event conditions? |
| 7 | CAD Value | 15 | Only if it contains CAD/design content | Does it help us design? |
| 8 | Electrical Value | 15 | Only if it contains electrical content | Does it help us wire safely? |

**How the composite works.** Score each applicable dimension 1–5. The composite is a
weighted average over only the *applicable* dimensions:

```
composite = Σ(score_i × weight_i) / Σ(weight_i)     for applicable dimensions only
```

So a pure-Java repo is scored on dimensions 1–6 (weights sum 100). A repo with a wiring guide
adds dimension 8 (weights sum 115). Nobody gets punished for not containing CAD.

`python3 frc-agent.py score` computes this for you from the metadata cards.

### Decision thresholds

| Composite | Classification | How the agent may use it |
|---|---|---|
| **4.5 – 5.0** | **Tier A — Reference** | Quote directly. Primary teaching source. Cite by name. |
| **3.5 – 4.4** | **Tier B — Trusted with caveats** | Use freely; always state season and hardware assumptions. |
| **2.5 – 3.4** | **Tier C — Concepts only** | Explain ideas from it. Never copy code or constants. Label clearly. |
| **1.5 – 2.4** | **Tier D — Quarantine** | Do not index. May be kept in a `candidates/` list for a future rewrite. |
| **< 1.5** | **Reject** | Delete the card, record the rejection reason. |

**Hard gates that override the composite** (a 4.8 average cannot save a repo that fails these):

- ❌ No LICENSE file → **Reject**, regardless of score.
- ❌ Safety score of 1 → **Reject** (and see Section 6, which can reject on individual items).
- ❌ Section 6 safety composite below the pass line → **Reject**.
- ❌ Committed secrets or unsafe install scripts → **Reject** (Section 13).
- ❌ No stated season *and* it contains code → cap composite at 2.4 (Tier D).

---

## 5.3 Dimension 1 — Documentation Quality (weight 20)

**The question:** could a student who has never met the author get this running and understand
what it does?

Documentation quality is weighted highest along with code quality because it is the strongest
predictor of everything else, and because it's the dimension your agent depends on most —
your agent literally reads documentation for a living.

### Rubric

**Score 1 — Nothing.**
No README, or a README containing only the project name and the default text the build tool
generated. No comments explaining intent. You cannot determine what robot this is, what
season, or what hardware.

> *Example:* README.md contains exactly: `# robot2024`. That's it. To find out what the robot
> did, you'd have to read 4,000 lines of code and guess.

**Score 2 — Minimal.**
A README of a few lines that names the team and season but explains nothing operational. No
build instructions. No hardware list. Occasional comments, mostly restating the code
(`// set the motor speed` above `motor.set(speed)`).

> *Example:* "Team 0000's 2024 robot code. Swerve drive, shooter, climber." True, and nearly
> useless — you can't tell which swerve modules, which motors, or how to build it.

**Score 3 — Typical. This is the average FRC repo.**
README explains the robot's subsystems and how to build/deploy. Season stated. Some hardware
mentioned. Code has comments on the non-obvious parts. Constants are named. Missing: hardware
mapping table, architecture explanation, and any troubleshooting content. You can get it
running with an hour of effort and some guessing.

> *Example:* README with sections for Overview, Subsystems, Building, and Controls; a list
> like "4× swerve modules, NEO drive, shooter with 2 motors"; `Constants.java` with named
> fields but no units in the names or comments.

**Score 4 — Good. Rare.**
Everything in 3, plus: a hardware mapping table (device → CAN ID → purpose), documented units
convention, per-subsystem explanation of *why* the design is what it is, and at least one of
{architecture overview, troubleshooting notes, changelog}. Comments explain reasoning, not
syntax. A new student could onboard in an afternoon.

> *Example:* `docs/` folder containing `architecture.md`, `hardware-map.md`, and
> `subsystems/shooter.md`. The shooter doc includes the shot map table and a note: "RPM
> values from 2024-02-11 testing at the practice field; re-validate on carpet."

**Score 5 — Exceptional. You will find very few.**
Everything in 4, plus documentation treated as a product: a documentation site or complete
`docs/` tree, diagrams, documented design decisions with rejected alternatives, a
troubleshooting guide derived from real failures, a changelog per release, an onboarding
guide written for new students, and API-level docs (JavaDoc/docstrings) on public methods.
Documentation is updated in the same commits as the code.

> *Example:* an official library repository, or a strong team's open-alliance repo where each
> subsystem has a document explaining the mechanical design, the control approach, the tuning
> procedure, the known failure modes, and links to the build-thread posts where it was
> debated.

### Fast scoring checklist

Tick each; the count maps roughly to the score.

- [ ] README exists and is more than 5 lines
- [ ] Season/year stated
- [ ] Build & deploy instructions present
- [ ] Hardware listed
- [ ] Hardware **mapping table** (device → ID) present
- [ ] Units convention stated
- [ ] Per-subsystem documentation exists
- [ ] "Why" comments present in code
- [ ] Troubleshooting content exists
- [ ] Changelog or release notes exist
- [ ] Onboarding/training material exists
- [ ] Diagrams present

0–1 ticks → 1 · 2–3 → 2 · 4–6 → 3 · 7–9 → 4 · 10–12 → 5

---

## 5.4 Dimension 2 — Code Quality (weight 20)

**The question:** is the code correct, readable, and organized in a way you'd be willing to
inherit?

### Rubric

**Score 1 — Broken or incoherent.**
Doesn't compile. Or: everything in `Robot.java`, thousand-line methods, dead code
everywhere, copy-pasted blocks with slight differences, no naming convention. Magic numbers
in control logic. Possibly multiple contradictory implementations of the same subsystem left
in the tree.

> *Example:* `Robot.java` is 1,800 lines. `teleopPeriodic()` contains the drive code, shooter
> PID, and intake logic inline, plus three commented-out versions of the shooter code.

**Score 2 — Runs, but rough.**
Compiles and presumably ran. Some structure (a `subsystems` folder) but inconsistently
applied. Magic numbers common. Long methods. Duplicated logic. Naming is inconsistent
(`m_leftMotor`, `RightMotor`, `motor3`). Dead files present.

> *Example:* Proper `SwerveSubsystem` exists, but the shooter is controlled directly from a
> button binding in `RobotContainer` with a hardcoded `0.85`.

**Score 3 — Typical, workable.**
Consistent framework usage (proper subsystems and commands). Constants extracted into a
constants file. Reasonable method lengths. Naming is consistent even if not beautiful. Little
dead code. No tests. Some magic numbers remain in edge cases. You could read a subsystem and
understand it in 15 minutes.

**Score 4 — Well engineered.**
Everything in 3, plus: clear separation of concerns (hardware access separated from control
logic), no magic numbers in logic, units encoded in names or types, defensive handling of
sensor failures, structured logging/telemetry, simulation support, and at least basic tests
or a working CI build.

> *Example:* `ElevatorSubsystem` has an IO interface so it can be simulated; all constants
> live in `ElevatorConstants` with units in the field names
> (`kMaxHeightMeters`, `kMaxVelocityMetersPerSecond`); a `periodic()` that publishes state for
> logging; and a unit test for the height-to-rotations conversion.

**Score 5 — Exemplary.**
Everything in 4, plus: meaningful test coverage of the logic that can be tested off-robot,
CI enforcing build + format + tests, a documented and consistently applied architecture,
type-safe units throughout, replayable structured logging, and code review evidence (PRs
with actual review comments rather than direct pushes to main).

### Signals to check quickly

| Look for | Good | Bad |
|---|---|---|
| Largest file size | < 400 lines | > 1,000 lines |
| Magic numbers in control paths | none | frequent |
| Units in names/types | `kHeightMeters` | `kHeight` |
| Dead code / commented-out blocks | rare | everywhere |
| `TODO`/`FIXME` count | few, tracked | dozens |
| Consistent naming | yes | three conventions |
| Tests | present | none (common; costs a point at the top end) |
| CI status | green | absent or red |
| Direct pushes to main vs. PRs | PRs reviewed | 100% direct pushes |

---

## 5.5 Dimension 3 — Safety (weight 15) — *and a hard gate*

**The question:** does this code protect the motor, the mechanism, and the humans standing
next to it?

This dimension is a **screening score**. The full weighted safety analysis is
[Section 6](06-safety-scoring.md), and Section 6 can reject a repository outright. Use this
1–5 score for triage; run Section 6 on anything you intend to actually adopt.

### Rubric

**Score 1 — Actively unsafe. AUTOMATIC REJECT.**
Safety features deliberately removed or bypassed. Current limits deleted. Soft limits
commented out. Limit switch checks disabled. Unbounded open-loop commands on a mechanism that
can destroy itself. Electrical instructions that contradict official documentation.

> *Example:* `// removed current limit, was tripping during climb` — and it is a **reject**
> even if the rest of the repository is excellent, because indexing it means your agent might
> some day repeat it to a 15-year-old.

**Score 2 — Safety absent.**
No current limits configured anywhere. No soft limits on mechanisms that clearly need them
(elevator, arm, climber). No safe behavior on disable. No handling of sensor failure — a
disconnected encoder reads 0 and the mechanism drives into a hard stop.

**Score 3 — Basic safety present.**
Current limits set on major motors. Soft limits on the obvious mechanisms. Brake/coast chosen
deliberately. Nothing documented, though — you can see the values but not the reasoning, and
there's no evidence anything was validated.

**Score 4 — Safety designed in.**
Everything in 3, plus: limits **documented with their reasoning**, hard stops present in
hardware as well as software, explicit safe state on disable and on connection loss,
sensor-validity checks, and a stated bench-test procedure before running on a robot.

**Score 5 — Safety engineered and verified.**
Everything in 4, plus: simulation coverage of the mechanism, interlocks between mechanisms
that can collide, watchdog/timeout handling, documented failure-mode analysis ("what happens
if the encoder dies mid-climb"), documented and logged validation testing, and safety
constants that are reviewed as part of the code review process.

> ⚠️ **Any repository scoring 1 on this dimension is rejected regardless of composite.** Write
> the rejection reason in `sources/rejected.yaml` so nobody re-adds it next year.

---

## 5.6 Dimension 4 — Maintainability (weight 15)

**The question:** in twelve months, with a completely different set of students, will this
still be usable?

This dimension is specifically about *surviving graduation* — the Section 1 problem.

### Rubric

**Score 1 — Dead on arrival.**
No commits in 3+ seasons. Pinned to a library version that no longer exists. Dependencies
from URLs that 404. Undocumented build steps that no longer work. Nobody to ask.

**Score 2 — Fragile.**
Single-season project, abandoned after. Dependencies unpinned or referencing old versions.
Build requires undocumented local setup ("works on my machine"). One author, no others ever
contributed.

**Score 3 — Typical.**
One season of active work, dependencies specified, builds if you use the matching season's
tooling. Structure is understandable. Would take real effort to port forward but it's
possible.

**Score 4 — Portable.**
Multiple seasons of commits. Dependencies explicitly pinned in version control. Clean
separation between season-specific game logic and reusable infrastructure. Contributions from
several people (evidence that others could actually understand it). Migration notes between
seasons.

> *Example:* the repo has `robot-2024/` and `robot-2025/` sharing a `lib/` folder, with a
> `MIGRATION.md` explaining what changed in the library upgrade.

**Score 5 — Built to last.**
Everything in 4, plus: CI verifying the build continues to work, documented upgrade procedure
per season, an issue tracker with a maintainer responding, versioned releases, and a
contributor guide. Rotating student contributors across several years — proof the project
solved knowledge transfer.

### The maintainability test that matters most

> Look at the contributors list and the commit dates together. **Do you see different names
> committing in different years?** If yes, that team beat the graduation cliff, and their
> repo is worth studying for that reason alone. If all commits are from one person in one
> four-month window, you're looking at a snapshot of a person, not a maintained project.

---

## 5.7 Dimension 5 — Educational Value (weight 15)

**The question:** can a student with basic programming experience learn a transferable concept
from this?

Note this is genuinely independent of code quality. A gorgeous, highly-abstracted codebase can
be *terrible* for learning (six layers of indirection to find where the motor gets set),
while a plain, well-commented single-subsystem example can be superb.

### Rubric

**Score 1 — Anti-educational.**
Confusing, contradictory, or teaches bad habits. A student who copies this pattern will write
worse code afterward.

> *Example:* a "tutorial" repo that puts all robot logic in `teleopPeriodic` with hardcoded
> values and no framework usage — a beginner will believe this is how it's done.

**Score 2 — Low.**
Working code with no explanatory content. You can see *what* it does and never *why*. No
progression from simple to complex. Requires already knowing the answer to understand.

**Score 3 — Useful reference.**
Clear, idiomatic code that demonstrates a pattern well enough to imitate. Comments on the
tricky parts. A motivated student can extract the concept with some effort.

**Score 4 — Genuinely instructive.**
Written with a learner in mind: focused examples that isolate one concept, explanatory
comments or accompanying prose, stated prerequisites, and explanations of the trade-offs and
alternatives. Progresses from simple to complex.

> *Example:* the official examples — each project demonstrates exactly one concept, is
> buildable standalone, and is referenced from documentation that explains the theory.

**Score 5 — A curriculum.**
Everything in 4, plus exercises, a stated learning path, common mistakes called out
explicitly, and content that a mentor could teach directly from. Explains not just how but
when *not* to use the approach.

### Extra credit signals

- Documents what they **tried and rejected** ("we tried a single-wheel shooter and here's why
  it didn't work"). Failure documentation is the rarest and most valuable educational content
  in FRC.
- Explains the physics/math, not just the API calls.
- Names the common mistakes.

---

## 5.8 Dimension 6 — Competition Readiness (weight 15)

**The question:** has this been proven under event conditions — noise, time pressure, dead
batteries, defense, and a field that isn't your practice field?

Lots of code works in the shop. Competition readiness is a different property.

### Rubric

**Score 1 — Never competed.**
Offseason experiment, prototype, or abandoned attempt. No evidence it ran on a real robot at
an event.

**Score 2 — Ran, barely.**
Competed but with known instability. Evidence of crashes, watchdog violations, or "we had to
reboot between matches." No fallback behaviors.

**Score 3 — Competed successfully.**
Ran at events. Basic robustness: doesn't crash, handles disable/enable, has at least one
autonomous that works. Typical of most competitive teams' code.

**Score 4 — Event-hardened.**
Everything in 3, plus visible operational engineering: multiple autos with a chooser,
graceful degradation when a sensor fails, driver-facing diagnostics on the dashboard,
logging for post-match analysis, documented pre-match checklists, and a known-good fallback
build tagged in git.

> *Example:* the repo has tagged releases like `2025-district-1-final` and a `docs/checklists/`
> folder, plus a `Robot.java` that publishes subsystem health to the dashboard.

**Score 5 — Battle-tested and documented.**
Everything in 4, plus recorded match logs and post-event analysis, documented failure
incidents with root causes and fixes, a change-control policy visible in the repo, redundancy
or fallback paths for critical functions, and evidence of multi-event performance stability.

### What to look for

| Signal | Where |
|---|---|
| Tagged builds per event | Releases/tags |
| Multiple autos in a chooser | `RobotContainer` / auto folder |
| Sensor-failure fallbacks | Subsystem code — search for `isConnected`, `getFaults` |
| Dashboard diagnostics | `SmartDashboard`/telemetry calls with meaningful names |
| Logging | DataLog / logging framework usage |
| Checklists | `docs/` |
| Failure writeups | `docs/`, issues, or build thread |

---

## 5.9 Dimension 7 — CAD Value (weight 15, only if applicable)

**The question:** does this help our team design better mechanisms?

Mark `not_applicable` if the source has no design content — don't score a Java library on CAD.

### Rubric

**Score 1 — Nothing usable.**
Screenshots of a CAD model with no dimensions, no part list, no reasoning. Or a proprietary
file format nobody on your team can open, with no exports.

**Score 2 — Pictures only.**
Renders or STEP files with no context. You can see the shape. You cannot learn the design.

**Score 3 — Model plus basics.**
Accessible CAD (public Onshape doc, or STEP export) with a parts list. You can measure things
and identify COTS components. No stated reasoning.

**Score 4 — Documented design.**
Everything in 3, plus a written explanation of the design: key dimensions and why, gear
ratios with the calculation, material choices, manufacturing method, and the constraints that
drove the layout. Assembly instructions or exploded views.

> *Example:* a public Onshape document with a linked design doc stating "1:64 reduction chosen
> to give 90°/s pivot speed at 40 A limit; hard stop at 112° to clear the bumper when the
> elevator is retracted."

**Score 5 — Design education.**
Everything in 4, plus documented alternatives considered and rejected with reasons, iteration
history ("v1 failed because…"), stress/load analysis or hand calculations, tolerance and fit
callouts, a documented manufacturing plan matched to shop capability, and design-review notes.

### Special note for the CAD module

Your agent cannot read CAD geometry. What makes a CAD source valuable **to the agent** is the
accompanying *text*: the dimensions, ratios, constraints, and reasoning. When you index a CAD
source, you are indexing its documentation. A repo with beautiful CAD and no writeup scores a
2 for your purposes even if the mechanism is world-class.

---

## 5.10 Dimension 8 — Electrical Value (weight 15, only if applicable)

**The question:** does this help us wire the robot safely and correctly?

Mark `not_applicable` if there's no electrical content. **Be strict here** — this dimension
protects people.

### Rubric

**Score 1 — Dangerous. AUTOMATIC REJECT.**
Instructions that contradict official documentation or vendor specifications: undersized wire
for the stated breaker, bypassing protective devices, unsafe battery handling, working on
live wiring, missing required components. Reject and record.

**Score 2 — Undocumented electrical.**
Code references hardware with no wiring documentation at all. CAN IDs in code with no map. No
device inventory. You cannot tell what's connected to what.

**Score 3 — Basic mapping present.**
A device inventory or CAN ID table exists. Motor controller types identified. Enough to
understand the code's hardware references. No wiring detail, no breaker/gauge info, no
procedures.

**Score 4 — Properly documented.**
Everything in 3, plus: a full hardware map (device, type, CAN ID, PDH/PDP port, breaker size,
wire gauge), physical CAN bus ordering with termination noted, sensor wiring and pinouts,
firmware versions recorded, and a photo or diagram of the electrical board.

> *Example:* `docs/hardware-map.md` with a table of all 22 CAN devices in physical bus order,
> plus `docs/electrical-board.jpg` and a note "terminating resistor at back-right CANcoder."

**Score 5 — Reference-grade electrical documentation.**
Everything in 4, plus: a wiring diagram, a troubleshooting decision tree derived from real
faults, documented electrical standards (crimping, strain relief, labeling), a
maintenance/inspection procedure, recorded fault history with root causes, and explicit
alignment with official control system requirements and vendor specs.

> **Reminder:** electrical content from community sources is Tier 5. Even a 5-scoring team
> electrical doc describes *their* robot. Use it as a model for how to document *yours* — not
> as instructions for touching hardware. All electrical adoption carries the `MR` gate.

---

## 5.11 Worked example: scoring a real-ish repository

**Candidate:** `team0000/Robot2024` — a district-competing team's Java swerve robot.

| Dimension | Score | Justification (this is the part that matters) |
|---|---|---|
| Documentation | **3** | README has overview, subsystems, build instructions, and states 2024. Has a partial hardware list but **no CAN ID table** and no units convention. Comments explain the swerve optimization math (good) but nothing else. 5/12 checklist ticks. |
| Code Quality | **3** | Proper command-based structure, `Constants.java` used consistently. Largest file 380 lines. But: `0.85` hardcoded in the shooter button binding, three `TODO`s, no tests, no CI. Naming consistent. |
| Safety | **3** | `setSmartCurrentLimit(40)` on all drive and shooter motors, soft limits on the climber. No reasoning documented, no sensor-validity checks, no stated bench procedure. Passes Section 6 screening — needs the full Section 6 run before adoption. |
| Maintainability | **2** | Commits from 2024-01-06 to 2024-04-12, then nothing. All from two students. Vendordeps pinned to 2024 versions. Would need porting. |
| Educational Value | **4** | Unexpectedly high: the swerve module class has excellent comments explaining angle optimization and why the drive motor is scaled by the cosine of the steer error. That single file is worth reading. Rest of repo is average. |
| Competition Readiness | **3** | Two autos in a chooser, dashboard telemetry present, competed at two districts per the README. No tagged builds, no fallback documentation, no logging. |
| CAD Value | **n/a** | No design content. |
| Electrical Value | **2** | Motor controllers identifiable from code, but no hardware map, no CAN table, no breaker/gauge info. |

**Composite:**
```
(3×20 + 3×20 + 3×15 + 2×15 + 4×15 + 3×15 + 2×15) / (20+20+15+15+15+15+15)
= (60 + 60 + 45 + 30 + 60 + 45 + 30) / 115
= 330 / 115
= 2.87  →  Tier C (concepts only)
```

**Decision:** index as `concepts-only`, with a note that the swerve module file specifically is
a Tier-B-quality teaching resource. LICENSE present (MIT) ✅. Season stated ✅.

**How the agent must present it:**
> "Team 0000's 2024 repo (score 2.9, **concepts-only**, season 2024) has a clear explanation
> of swerve angle optimization in `SwerveModule.java`. I'll explain the concept and cite it.
> ⚠️ Do not copy their constants — no hardware map exists in that repo, and their gear ratios
> and CAN IDs won't match yours."

Notice how the score directly determined the wording. That's the point.

---

## 5.12 Scoring discipline: how to not fool yourself

| Rule | Why |
|---|---|
| **Two scorers, independently, then compare** | Catches bias. If you differ by >1 point on any dimension, you disagree about the rubric — resolve it and write the resolution down. |
| **Write a justification for every score** | A number with no justification is unreviewable and will be silently inflated. One sentence minimum. |
| **Score your own repos first, honestly** | Calibrates you. Also the most useful audit your team will do all year. |
| **Re-score every source once a season** | Scores decay. A 4 becomes a 2 when the API it targets is two years dead. See [MAINTENANCE.md](../MAINTENANCE.md). |
| **A mentor spot-checks 20% of scores** | Especially anything scored 4–5, and anything electrical. |
| **Never let the student who found the repo be its only scorer** | Discovery creates attachment. |
| **Record rejections with reasons** | Prevents re-litigating the same dead repo every year. |

---

## 5.13 Check your understanding

1. A repo scores 4.6 composite but has no LICENSE file. What happens?
2. Why is Educational Value scored separately from Code Quality? Give an example of a repo
   that would score high on one and low on the other.
3. Your team's 10 sources average 4.2. What is the most likely explanation, and how do you
   check?
4. A repo has an outstanding shooter mechanism in CAD but no writeup. What CAD Value score,
   and why does that seem harsh but isn't?
5. Score your own team's main repository on documentation quality using the 12-item
   checklist. What's the number, and what are the three cheapest ticks to earn?

---

[← Section 4](04-finding-repositories.md) | [Index](../README.md) | [Next: Section 6 — Safety Scoring →](06-safety-scoring.md)
