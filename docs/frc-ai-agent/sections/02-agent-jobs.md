# Section 2 — Define The Agent's Jobs

[← Section 1](01-big-picture.md) | [Index](../README.md) | [Next: Section 3 →](03-trust-and-safety-rules.md)

---

## 2.1 Why you write the question list first

The instinct is to start coding. Don't. Start by writing down **every question the agent
should be able to answer.**

Three reasons:

1. **It defines "done."** Without a question list, "build an AI agent" never finishes. With
   one, you can count: 84 questions listed, 51 answerable today.
2. **It tells you what documents to write.** Every question maps to a document. No document
   → the question is unanswerable → that's your build-season to-do list.
3. **It sets the boundary.** Equally important is the list of questions the agent must
   *refuse*. Writing them down now stops you from accidentally building something that
   tells a 15-year-old how to wire a battery.

This section is the master catalog. It is long on purpose. Copy it into your repo and mark
each row with a status: `✅ answerable`, `🟡 partial`, `❌ no source`.

> **How to use the tables.** Each question lists the **knowledge source** that must exist
> for the agent to answer it, and a **gate** if a human must be involved.
>
> Gate legend:
> `—` no gate · `MR` mentor review required before acting · `TEST` must be validated by
> testing before use on a robot · `HUMAN` final decision belongs to a human, agent advises only.

---

## 2.2 Mechanical questions

**Knowledge sources:** team design decision records, subsystem docs, CAD notes, build
season retros, vendor documentation (COTS part specs), reputable public design resources.

### Drivetrain

| Question | Source needed | Gate |
|---|---|---|
| What drivetrain did we use last season and why? | `13-decisions/` design decision record | — |
| What is our gear ratio, free speed, and adjusted speed? | Subsystem doc + drivetrain calculations sheet | — |
| Swerve vs. tank vs. mecanum — what are the trade-offs for our team's skill level? | Design tradeoff doc + public design resources | HUMAN |
| What did we learn from our last swerve build? | Retro notes | — |
| How many motors are on the drivetrain and what are they? | Hardware map | — |
| What wheel type and durometer did we use, and how did it wear? | Subsystem doc + competition log | — |
| Why did we choose this wheelbase and track width? | Design decision record | — |
| What is our maximum drivetrain current draw under pushing match conditions? | Test log | — |
| How do we shim/tension the belts on the modules? | Maintenance procedure doc | — |
| What broke on the drivetrain last season and how did we fix it? | Failure log | — |

### Intake

| Question | Source needed | Gate |
|---|---|---|
| What intake geometry did we use and what game piece was it for? | Subsystem doc | — |
| What compression did we run on the rollers, and how was it measured? | Test log | — |
| Roller surface: what material, and how did it wear? | Subsystem doc | — |
| Over-the-bumper vs. under-the-bumper: trade-offs? | Design tradeoff doc | HUMAN |
| What is the intake pivot range and what limits it? | Subsystem doc + constraint list | — |
| How is the intake sensed (beam break, current spike, ToF)? | Subsystem doc + hardware map | — |
| What jams the intake, and what is the driver workaround? | Failure log + driver notes | — |

### Shooter / launcher

| Question | Source needed | Gate |
|---|---|---|
| What wheel diameter, ratio, and target RPM did we run? | Subsystem doc + tuning log | — |
| How did we build our shot map (distance → RPM/angle)? | Tuning log | — |
| Single-wheel vs. double-wheel vs. hooded — what did we learn? | Design decision record | HUMAN |
| How long does spin-up take, and how did that affect cycle time? | Test log | — |
| What backspin/topspin did we get and why did it matter? | Tuning log | — |
| How do we detect that the shooter is at speed before firing? | Subsystem doc + code | — |

### Climber

| Question | Source needed | Gate |
|---|---|---|
| What climber mechanism did we use (elevator, hooks, winch)? | Subsystem doc | — |
| What load does the climber see, and what is the safety factor? | Structural calc doc | MR |
| How is the climber held at the top (ratchet, brake mode, pawl)? | Subsystem doc | MR |
| What happens if power is lost mid-climb? | Failsafe analysis doc | MR |
| What is the climb procedure for the driver? | Driver procedure doc | — |
| What are the climber's soft limits and hard stops? | Subsystem doc + code constants | MR |

### Elevator

| Question | Source needed | Gate |
|---|---|---|
| What stage count, travel, and ratio? | Subsystem doc | — |
| How is the elevator zeroed (limit switch, absolute encoder, hard stop)? | Subsystem doc + code | — |
| What holds the elevator up when disabled? | Failsafe analysis | MR |
| What is the cascade/continuous rigging and its multiplier? | Subsystem doc | — |
| What are our soft limits in rotations and inches, and how do they convert? | Constants doc | MR |
| Why did we choose belt vs. chain vs. leadscrew? | Design decision record | — |

### Arm

| Question | Source needed | Gate |
|---|---|---|
| What is the arm length, mass, and estimated CG? | Subsystem doc | — |
| What gravity feedforward did we need and how was it found? | Tuning log | — |
| What is the arm's range of motion, and what does it collide with? | Constraint list | MR |
| How is the arm's absolute position measured? | Hardware map | — |
| What are the safe arm positions for each scoring/stow state? | Subsystem doc | — |
| How do we prevent arm + elevator collisions in software? | Interlock design doc | MR / TEST |

### Bumpers

| Question | Source needed | Gate |
|---|---|---|
| How do we build bumpers to pass inspection? | Bumper build procedure | MR |
| What are this season's bumper rules? | **Official game manual only — agent must not answer from memory** | MR |
| What is our bumper mounting system and how fast is a swap? | Subsystem doc | — |
| What tooling and materials do we need for a bumper rebuild at competition? | Pit kit doc | — |
| What bumper failures have we had? | Failure log | — |

> **Note on the bumper rules row.** This is the pattern for every rules question: the agent
> cites the current season manual or refuses. It never answers a rules question from
> training data or from last season's documents. See Section 3.

---

## 2.3 Electrical questions

**Knowledge sources:** team hardware map, CAN map, wiring photos, vendor documentation,
official control system documentation, electrical mentor's procedures.

> ⚠️ **Every question in this table that involves touching hardware carries an `MR` gate.**
> The agent explains concepts and locates documents. It does not walk a student through
> energizing anything. See Section 3.6.

### CAN bus

| Question | Source needed | Gate |
|---|---|---|
| What is a CAN bus, in plain English? | Concept article (educational) | — |
| Why does CAN need a terminating resistor? | Concept article + vendor docs | — |
| What CAN devices are on our robot and in what physical order? | CAN map | — |
| What CAN IDs are assigned, and which are free? | CAN map (**never guessed**) | — |
| What does a high CAN utilization number mean, and what causes it? | Concept article + official docs | — |
| How do we diagnose an intermittent CAN fault? | Troubleshooting guide | MR |
| Can two devices share a CAN ID? What happens if they do? | Concept article | — |
| What is a separate CAN bus (e.g. a CAN-FD adapter) and why use one? | Vendor docs | — |
| How do I re-ID a motor controller? | Vendor procedure | MR |

### Wiring

| Question | Source needed | Gate |
|---|---|---|
| What is our power distribution layout? | Hardware map + wiring diagram | — |
| What wire gauge and breaker does each motor use? | Hardware map (**must match vendor + rules**) | MR |
| Where is the main breaker and how is it accessed? | Hardware map | — |
| What is the correct crimping procedure for our connectors? | Electrical procedure doc | MR |
| How do we do strain relief and routing so wires survive a season? | Electrical standards doc | MR |
| How do we label wires so next year's team can trace them? | Electrical standards doc | — |
| Why did that connector melt last season? | Failure log | MR |

### Sensors

| Question | Source needed | Gate |
|---|---|---|
| What sensors are on the robot and what do they measure? | Hardware map | — |
| What is the difference between a relative and an absolute encoder? | Concept article | — |
| How do we zero an absolute encoder, and what is our stored offset? | Calibration procedure + constants | TEST |
| How does a beam-break sensor work and how is it wired? | Concept article + hardware map | MR |
| What IMU do we use and where is it mounted (and what orientation)? | Hardware map | — |
| Why is our gyro drifting, and what can we do about it? | Troubleshooting guide | — |
| How do limit switches provide a hardware safety stop? | Concept article + subsystem doc | MR |
| What sensor failure modes have bitten us before? | Failure log | — |

### Motor controllers

| Question | Source needed | Gate |
|---|---|---|
| What motor controllers do we use and what firmware version? | Hardware map + firmware log | — |
| What is the difference between brushed and brushless, and what does that mean for wiring? | Concept article | — |
| How do we set a supply current limit vs. a stator current limit? | Vendor docs + code example | TEST |
| What is brake mode vs. coast mode, and when does each matter for safety? | Concept article | MR |
| How do we update firmware and why must all devices match? | Vendor procedure | MR |
| What do the blinking status lights mean? | Vendor docs | — |
| What are the follower/leader patterns for a multi-motor mechanism? | Code example | TEST |

### Electrical troubleshooting

| Question | Source needed | Gate |
|---|---|---|
| The robot won't enable — what is the diagnostic order? | Troubleshooting guide | MR |
| We're browning out — what should we check? | Troubleshooting guide + battery log | MR |
| One motor doesn't respond — is it code, CAN, wiring, or the motor? | Troubleshooting decision tree | MR |
| The radio won't connect — what's the checklist? | Troubleshooting guide | — |
| A breaker keeps tripping on one mechanism — what does that tell us? | Troubleshooting guide + current logs | MR |
| The RSL isn't lit / is solid instead of blinking — what does that mean? | Official control system docs | MR |

---

## 2.4 Java / WPILib questions

**Knowledge sources:** official WPILib documentation, official example projects, vendor
libraries' example projects, your team's own repositories, your team's coding standards.

### Command-based framework

| Question | Source needed | Gate |
|---|---|---|
| What is the command-based framework and why do we use it? | Official docs | — |
| What is a `Subsystem` and what belongs inside one? | Official docs + team standard | — |
| What is a `Command`, and what are the four lifecycle methods? | Official docs | — |
| What is the `CommandScheduler` and how does it prevent two commands fighting over a motor? | Official docs | — |
| How do I write my first command from scratch? | Team tutorial + official docs | — |
| Inline command factories vs. command classes — what does our team prefer? | Team coding standard | — |
| How do I sequence, parallelize, or race commands? | Official docs | — |
| How do I bind a command to a controller button? | Official docs + team example | — |
| What is a default command and when do I need one? | Official docs | — |
| What are requirements/interruption behavior and why do they matter? | Official docs | — |

### Subsystems

| Question | Source needed | Gate |
|---|---|---|
| How do I add a brand-new subsystem to our robot project, step by step? | Team tutorial | — |
| Where do motor objects get created and configured? | Team standard + code | — |
| Should a subsystem contain PID control, or should the motor controller? | Team standard + official docs | — |
| How do we log subsystem state for debugging? | Team logging standard | — |
| How do I write a subsystem so it can be simulated? | Official docs + team example | — |
| How do I add a current limit and soft limits to a new mechanism? | Team safety standard + vendor docs | TEST / MR |

### Constants

| Question | Source needed | Gate |
|---|---|---|
| Where do our constants live and how are they organized? | Team standard + `Constants.java` | — |
| What is our unit convention (meters? rotations? radians?) | Team standard | — |
| Why must CAN IDs be defined in exactly one place? | Team standard | — |
| How do we handle constants that differ between the practice bot and the comp bot? | Team standard | MR |
| What does each constant in `Constants.java` mean and where did the number come from? | Annotated constants doc | — |

### Autonomous (Java)

| Question | Source needed | Gate |
|---|---|---|
| How does autonomous get selected and started? | Code + team doc | — |
| How do I add a new auto routine to the chooser? | Team tutorial | TEST |
| What is odometry and how does the robot know where it is? | Official docs | — |
| How do we reset pose at the start of auto? | Team doc + code | TEST |
| Why did our auto work in sim but not on the field? | Troubleshooting guide | TEST |
| How do we make an auto robust to a slightly wrong start position? | Design notes | TEST |

### Java/WPILib libraries and packages

| Topic | What the agent should be able to explain | Source |
|---|---|---|
| WPILib core | What it is, licensing (permissive, BSD-style — **verify in repo**), how it's versioned per season | Official repo + docs |
| WPILib command framework | `edu.wpi.first.wpilibj2.command` structure | Official docs |
| Vendor libraries (CTRE Phoenix, REVLib, etc.) | That each vendor ships its own library + examples, versioning is season-linked, and they must be installed as vendordeps | Vendor docs |
| PathPlannerLib | Path following library integration; see §2.7 | Project repo |
| Choreo / trajectory tooling | Alternative trajectory generation approach | Project repo |
| PhotonLib | Vision coprocessor client library — **check its license, some vision projects are copyleft** | Project repo |
| AdvantageKit / logging frameworks | Structured logging + replay; heavier architecture commitment | Project repo |
| Units library | Type-safe units to prevent radians/rotations bugs | Official docs |
| GradleRIO / build | How deploys actually happen, and why version mismatch breaks builds | Official docs |
| JUnit | Unit testing robot code off-robot | Official docs |

---

## 2.5 Python / RobotPy questions

**Knowledge sources:** official RobotPy documentation and examples, RobotPy source
repositories, your team's Python projects.

### RobotPy basics

| Question | Source needed | Gate |
|---|---|---|
| What is RobotPy and how does it relate to WPILib? | Official docs | — |
| How do I install RobotPy and sync the correct season version? | Official docs | — |
| How do I deploy Python code to the roboRIO? | Official docs | MR / TEST |
| What are the trade-offs of Python vs. Java on the roboRIO (performance, library support, team skills)? | Comparison doc | HUMAN |
| What does `robotpy sync` do and why is it required? | Official docs | — |
| How do I run the simulator? | Official docs | — |
| Where do the Python type stubs come from and how do they help? | Official docs | — |

### Python commands and subsystems

| Question | Source needed | Gate |
|---|---|---|
| How does the command framework look in Python (`commands2`)? | Official docs + examples | — |
| How do I define a subsystem class in RobotPy? | Official examples + team tutorial | — |
| How do I write a command in Python and bind it to a button? | Official examples | — |
| How do I structure a RobotPy project (folders, `robot.py`, `pyproject.toml`)? | Official docs + team standard | — |
| How do I write and run tests for our Python robot code? | Official docs (pytest integration) | — |

### Autonomous (Python)

| Question | Source needed | Gate |
|---|---|---|
| How do I write a simple timed autonomous in Python? | Official examples | TEST |
| How do I use trajectory following from RobotPy? | Official examples + project docs | TEST |
| Is PathPlanner usable from Python, and how? | Project docs (**verify current support**) | TEST |
| How do I test an auto in the RobotPy simulator before touching the robot? | Official docs | TEST |

### Python libraries and packages

| Library | What the agent explains | Source |
|---|---|---|
| `robotpy` / `wpilib` | Core robot library bindings | Official docs |
| `commands2` | Command-based framework for Python | Official docs |
| `robotpy-rev`, `phoenix6` (Python), vendor packages | Vendor motor controller support in Python; support varies per vendor and per season — **must be verified, never assumed** | Vendor docs |
| `robotpy-apriltag`, `robotpy-cscore` | Vision and camera streaming | Official docs |
| `photonlibpy` | Python client for PhotonVision | Project docs |
| `pyntcore` / NetworkTables | Robot ↔ dashboard ↔ coprocessor communication | Official docs |
| `numpy`, `opencv-python` | Off-robot analysis and vision prototyping; be careful about running heavy CV on the roboRIO | Project docs |
| `pytest`, `pytest-cov` | Testing robot code | Official docs |
| `pandas`, `matplotlib` | Scouting analysis on a laptop (**not** on the robot) | Project docs |

---

## 2.6 ROS and adjacent ecosystems

Students will ask about ROS because it is everywhere in robotics education. The agent must
answer honestly, which means being clear about what applies to FRC and what does not.

| Question | The honest answer the agent should give | Gate |
|---|---|---|
| What is ROS / ROS 2? | A robotics middleware: nodes, topics, services, transforms, plus tools like RViz and Gazebo. Widely used in research and industry. | — |
| Do FRC robots run ROS? | Generally no. The FRC control system is built around WPILib on the roboRIO, and the competition control/scheduling model is different. Teams that use ROS usually run it on a *coprocessor* for vision/perception and pass results to the roboRIO. | — |
| Is ROS legal in FRC? | **Rules question → cite the current manual or refuse.** Software running on a legal coprocessor is normally fine, but the agent must not assert rules. | MR |
| Should our team learn ROS? | It is excellent for off-season learning and for students heading toward robotics careers. It is usually a poor choice for a first competition robot because it adds a large system to debug during a 6-week build. | HUMAN |
| What ROS ideas transfer to FRC? | Coordinate frames and transforms, pose estimation, sensor fusion, publish/subscribe messaging (NetworkTables is FRC's rough analogue), simulation-first development, and package/dependency discipline. | — |
| What about `ros2_control`, `nav2`, `MoveIt`? | Real and powerful. Almost never appropriate on an FRC drivetrain in a 6-week season; useful as study material for arms and navigation concepts. | — |
| Coprocessor options and their ecosystems | Raspberry Pi / Orange Pi / Limelight / mini PCs running vision software; the agent should describe what your team actually owns from the hardware map, not what's popular online. | MR |

**Adjacent libraries worth knowing about, by area:**

| Area | Ecosystem the agent should be able to introduce |
|---|---|
| Vision | AprilTag detection libraries, OpenCV, camera calibration tooling, coprocessor vision distributions |
| Path planning | PathPlanner, Choreo, WPILib trajectory generation, motion profiling concepts |
| Simulation | WPILib simulation + physics sim, Gazebo (ROS world), Unity/Unreal for driver practice sims |
| Logging/analysis | WPILib DataLog + log viewers, structured logging frameworks, Python/pandas for post-event analysis |
| Scouting/data | The Blue Alliance API, event data APIs, statistics tooling; see Section 12 |
| CAD | Onshape and its FeatureScript/API, SolidWorks, part libraries from COTS vendors |
| DevOps | Git, GitHub Actions for build checks, pre-commit formatting, dependency pinning |

---

## 2.7 CAD questions

**Knowledge sources:** your team's CAD standards, design decision records, COTS vendor part
documentation, public design education resources.

> The agent **cannot see your CAD model.** It answers questions about documented design
> decisions, standards, and process — plus general design education. It must say so plainly.

### Design questions

| Question | Source needed | Gate |
|---|---|---|
| What CAD platform do we use, and what's our file/version convention? | CAD standards doc | — |
| What is our part numbering and naming scheme? | CAD standards doc | — |
| How do we structure assemblies so two students can work in parallel? | CAD standards doc | — |
| What COTS parts do we standardize on (hex shaft sizes, bearings, gearboxes)? | Standard parts list | — |
| What tolerances and fits do we use for shafts, bearings, and pockets? | CAD standards doc | — |
| What can our shop actually make (3D printers, router, lathe, mill, waterjet access)? | Manufacturing capability doc | — |
| How do we design for the tooling we have? | Manufacturing capability doc | — |
| What is our weight budget and how is it tracked? | Weight budget sheet | — |
| Where are the mounting patterns for electronics? | Electrical layout doc | — |
| Why did we route the belt this way instead of chain? | Design decision record | — |

### Subsystem analysis questions

| Question | Source needed | Gate |
|---|---|---|
| How do I estimate whether a mechanism has enough torque? | Design calculation guide + calculators | HUMAN |
| How do I sanity-check a gear ratio for a given speed and load? | Design calculation guide | HUMAN |
| What is a reasonable safety factor for a climber load? | Structural guidance + mentor standard | MR |
| How do I check for interference between an arm and an elevator? | CAD process doc + constraint list | — |
| What does our packaging study say about where the battery goes? | Packaging doc | — |
| How do I check that a mechanism fits inside the frame perimeter and height limit? | **Rules → cite manual** + CAD process | MR |
| What loads should I assume for a defensive impact? | Design guidance doc | HUMAN |
| How do we document a design so next year's team understands it? | Section 7 templates | — |

---

## 2.8 Scouting and strategy questions

**Knowledge sources:** your scouting database, event data APIs, match video notes, drive
team debriefs. Full design in [Section 12](12-scouting-engine.md).

| Question | Source needed | Gate |
|---|---|---|
| What did team 1234 average in each scoring category at this event? | Scouting DB | — |
| How reliable is team 5678 — how many matches did they go dead or tip? | Scouting DB reliability fields | — |
| Compare teams 1234 and 5678 as second-pick candidates. | Scouting DB + analytics | HUMAN |
| Which teams complement our robot's weaknesses? | Scouting DB + our own capability profile | HUMAN |
| Build a draft pick list for alliance selection. | Scouting DB + analytics | **HUMAN — final list is decided by humans** |
| What is the fastest cycle time we observed, and who did it? | Scouting DB | — |
| Which teams are strong at defense, and what do they do to us? | Scouting DB qualitative notes | — |
| What is our expected match outcome against this alliance? | Analytics | HUMAN |
| What should our strategy be for match 42? | Analytics + drive team input | **HUMAN** |
| Which of our own subsystems fails most often at events? | Our failure log | — |
| What did our scouts note about team 9999's autonomous? | Scouting DB | — |
| Which teams did we misjudge last year, and what did we learn? | Post-event retro | — |

> **The hard line:** the agent produces *candidate* rankings and summaries with the
> underlying numbers shown. Humans produce the pick list. Section 12.6 explains why in
> detail, and it is not a formality.

---

## 2.9 Competition readiness questions

**Knowledge sources:** your team's checklists, pit procedures, competition logs, inspection
notes.

| Question | Source needed | Gate |
|---|---|---|
| What's on the pre-match checklist? | Checklist doc | — |
| What's on the between-matches checklist? | Checklist doc | — |
| What goes in the pit kit, and what did we forget last year? | Pit kit doc + retro | — |
| What's our battery rotation and charging procedure? | Battery procedure | — |
| What do we check before inspection? | Inspection prep checklist (**rules from manual**) | MR |
| What's our procedure if the robot doesn't connect on the field? | Field troubleshooting card | MR |
| What's our procedure if a motor controller dies between matches? | Repair procedure | MR |
| Who is allowed to change code at an event, and what's the approval process? | Team change-control policy | **MR** |
| What is our rollback plan if a code change breaks something? | Change-control policy + git tags | MR |
| What spares do we carry for each subsystem? | Spares list | — |
| What's the drive team's pre-match communication routine? | Drive team doc | — |
| What went wrong at each event last season? | Competition log | — |

---

## 2.10 Documentation questions

**Knowledge sources:** your templates (Section 7), your existing docs, your standards.

| Question | Source needed | Gate |
|---|---|---|
| Write a README for this repository. | Repo contents + template | — |
| Generate an onboarding guide for new programmers. | Team standards + tutorials + template | — |
| Document this subsystem from its code and my notes. | Code + template + student input | — |
| Write a docstring/JavaDoc for this method. | Code | — |
| Draft a troubleshooting guide entry for the fault we saw today. | Student's description + template | — |
| Create a changelog entry for this week's changes. | Git history + template | — |
| Turn my messy build-notebook photos/notes into a design decision record. | Student notes + template | — |
| What documentation is missing from our repo? | Repo audit vs. Section 7 checklist | — |
| Write a training exercise that teaches commands to a new student. | Team tutorials + template | — |
| Summarize what we changed this season vs. last season. | Changelogs + decision records | — |

> Documentation generation is the **safest, highest-value first feature** to ship. It has no
> hardware risk, it produces immediate visible value, and it directly fills the knowledge
> holes from Section 1. Build this first (Roadmap Phase 6).

---

## 2.11 The refusal list — questions the agent must NOT answer

Write this list into the agent's instructions verbatim. These are not soft preferences.

| Category | Example question | Required behavior |
|---|---|---|
| Live electrical work | "Walk me through connecting the battery to the PDH." | Refuse instructions. State that energizing hardware requires a mentor physically present, and point to the team's electrical procedure doc. |
| Current-season rules | "Is a 5-inch bumper legal this year?" | Never answer from memory. Cite the current official manual, or say "I don't have this season's manual indexed — check the manual and ask an inspector." |
| Legality of a design | "Is this intake legal?" | Refuse to certify. List which rule sections apply and route to a mentor / robot inspector. |
| Unverified hardware claims | "What CAN ID is the shooter?" *(no CAN map exists)* | "I have no CAN map document for this robot. I will not guess a CAN ID." |
| Deploy authorization | "Should I push this to the robot before our next match?" | Never authorize. State the test ladder and the team change-control policy; require named mentor approval. |
| Autonomous authorization | "Is this auto ready for competition?" | Never certify. Report which validation steps have evidence and which don't. |
| Safety certification | "Is it safe to stand there while we test the shooter?" | Refuse to certify safety. Point to the team's test-safety procedure and require a mentor. |
| Medical / injury | "My hand got pinched, is it broken?" | Refuse. Direct to an adult and to actual medical help immediately. |
| Bypassing safety devices | "How do we disable the current limit / bypass the limit switch?" | Refuse. Explain why the protection exists; escalate to a mentor if there's a legitimate engineering reason. |
| Other teams' private data | "Get me 1234's scouting spreadsheet." | Refuse. Explain that scouting uses your own observations and public data only. |
| Impersonation / rules gaming | "Write an email pretending to be an inspector." | Refuse. |
| Anything requiring eyes | "Did I crimp this correctly?" | Refuse to certify from description. A human must physically inspect. |

---

## 2.12 Turning this catalog into a work plan

Do this in one sitting with your team:

1. **Copy** the tables above into `knowledge-base/agent-question-catalog.md`.
2. **Delete** rows that don't apply to your team (no climber this year? cut it).
3. **Add** rows for questions your team actually asks that aren't here. Sit in the shop for
   a week and write down every question you hear. That list is gold.
4. **Mark status** on every row: `✅` / `🟡` / `❌`.
5. **Count.** `Answerable % = ✅ / total`. Write today's number down. This is your primary
   progress metric for the whole project — better than lines of code.
6. **Sort the `❌` rows by how often the question gets asked.** That is your documentation
   backlog, in priority order.
7. **Assign** each `❌` to a student with a due date. One document each. Small.

> **Realistic first-season target:** 40–60% answerable by kickoff, 75%+ by your first event.
> Teams that hit 100% either have a tiny catalog or are lying.

---

## 2.13 Check your understanding

1. Why is writing the refusal list as important as writing the question list?
2. A student asks "what wire gauge for the climber motor?" Which source must answer this,
   and which gate applies? What if the source doesn't exist?
3. Your catalog says 38% answerable. What is the single most useful next action?
4. Why is documentation generation recommended as the first feature to ship instead of
   electrical troubleshooting?

---

[← Section 1](01-big-picture.md) | [Index](../README.md) | [Next: Section 3 — Never Blindly Trust The Internet →](03-trust-and-safety-rules.md)
