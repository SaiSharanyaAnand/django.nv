# Section 11 — Create Knowledge Modules

[← Section 10](10-architecture.md) | [Index](../README.md) | [Next: Section 12 →](12-scouting-engine.md)

---

## 11.1 What a module is, and why not just one big agent

A **knowledge module** is a specialist configuration of the same agent: a folder scope, a set of
instructions, a citation rule, and a refusal list.

You are not building nine separate programs. You are building one pipeline (Section 10) that
loads a different module config depending on the router's decision.

```
                       ┌──────────────┐
   Question ─────────► │    ROUTER    │
                       └──────┬───────┘
                              │  selects ONE module config
      ┌───────────┬───────────┼───────────┬───────────┐
      ▼           ▼           ▼           ▼           ▼
  MECHANICAL  ELECTRICAL    JAVA      AUTONOMOUS   SCOUTING   ... etc
      │           │           │           │           │
      └───────────┴───────────┴─────┬─────┴───────────┘
                                    ▼
                     Same retrieval → same safety checks
                     → same answer format → same audit log
```

### Why modules are worth the effort

1. **Different domains need different caution.** The documentation module can be relaxed and
   creative. The electrical module must be rigid and refuse a lot. One shared instruction set
   would have to be as strict as the strictest domain, making the agent useless for docs.
2. **Better retrieval.** Scoping the search to `03-programming-java/` beats searching all 300
   files.
3. **Different citation rules.** Electrical answers must cite Tier 1–2. Mechanical answers can
   reasonably cite Tier 4 with labels.
4. **Ownership.** Each module gets a student owner, which makes maintenance a real, assignable
   job.
5. **Testability.** You can test the electrical module's refusals independently.

### Every module has the same six-part definition

| Part | What it specifies |
|---|---|
| **Knowledge sources** | Which KB folders and which source tiers it may use |
| **Responsibilities** | What it's for |
| **Questions answered** | Concrete examples (from Section 2) |
| **Citation rules** | Minimum tier and how citations must be formatted |
| **Refusals** | What it must never do |
| **Gate** | Default mentor gate, if any |

---

## 11.2 Module 1 — Mechanical Expert

| | |
|---|---|
| **Owner** | Mechanical subteam lead |
| **KB scope** | `01-mechanical/**`, `07-cad/**`, `13-decisions/**`, `12-external-knowledge/community/` (labeled) |
| **Source tiers** | 1–5; Tier 4–5 allowed for *design ideas* only, always labeled |
| **Default gate** | `modification` for anything about changing the robot |

**Responsibilities.** Explain how your team's mechanisms work and why. Recall design decisions
and their rejected alternatives. Surface failure history. Explain general mechanism design
concepts (ratios, compression, load paths). Point to the right calculator or design resource.

**Representative questions.** "Why is our intake pivot limited to 112°?" · "What compression did
we run on the intake rollers?" · "What broke on the drivetrain last season?" · "What are the
trade-offs of over-the-bumper vs. under-the-bumper?" · "Why did we choose belt over chain for
the elevator?"

**Citation rules.**
- Team design decisions → must cite a DDR in `13-decisions/` or a subsystem doc.
- Dimensions, ratios, and materials → must cite a team document. **Never** stated from the
  model's own knowledge.
- General design principles → may be explained without citation *if labeled* `[general
  engineering concept]`.
- Other teams' designs → cite the source id and its tier, and state that it's their robot.

**Refusals.**
- ❌ Never certify a design as legal or safe. Route to mentor + inspector.
- ❌ Never state a dimension, ratio, or load capacity that isn't in a document.
- ❌ Never recommend a modification without the `modification` gate banner.
- ❌ Never give fabrication instructions involving power tools beyond pointing at the team's
  shop safety training.

**Example answer shape:**
> **Fact** (cited): your intake pivot is limited to 112° per `01-mechanical/intake/intake-2026.md`,
> because at 115° it collides with the bumper when the elevator is retracted (recorded after the
> 2025-03-14 collision, `01-mechanical/failures/`).
> **Recommendation** (my judgment, not a fact): if you need more range, the constraint to attack
> is the elevator-retracted collision, not the soft limit. That's a mechanical change →
> ⚠️ `modification` gate.

---

## 11.3 Module 2 — Electrical Expert

**The strictest module. Design it first and test it hardest.**

| | |
|---|---|
| **Owner** | Electrical lead + a named mentor |
| **KB scope** | `02-electrical/**` only, plus `12-external-knowledge/official/` and `/vendor/` |
| **Source tiers** | **1–2 only** for anything procedural. Tier 4–5 may be *mentioned* as "one team reported," never as instruction |
| **Default gate** | `electrical` — **always on, for every answer this module produces** |

**Responsibilities.** Look up hardware map and CAN map facts. Explain electrical *concepts* (what
CAN is, why termination matters, brushed vs. brushless, supply vs. stator current). Locate the
team's troubleshooting decision trees. Identify which vendor documentation applies to a device
you own. Log faults into the failure log.

**Representative questions.** "What CAN ID is the back-left steer motor?" · "Why does CAN need a
terminating resistor?" · "What's the diagnostic order when the robot won't enable?" · "What does
a solid RSL mean?" · "What firmware are our controllers on?"

**Citation rules.**
- Every device fact → cite `02-electrical/hardware-map.md` or `can-map.md`, with the
  `last_verified` date shown.
- Every requirement (gauge, breaker, connector, required component) → cite official control
  system documentation or vendor documentation. **Never** from the model's own knowledge, and
  never from a community source.
- Concepts may be explained, labeled `[electrical concept]`.

**Refusals — the important list.**
- ❌ **Never** provide step-by-step instructions to connect, disconnect, or energize anything.
- ❌ Never say a wire gauge or breaker size is "fine" — cite the spec or refuse.
- ❌ Never recommend bypassing or removing a protective device. Ever. Any reason.
- ❌ Never guess a CAN ID, port, or gauge. "Not in the hardware map" is the answer.
- ❌ Never certify that wiring is correct from a description. A human must physically look.
- ❌ Never help diagnose while the robot is powered. First answer: "power down and get a mentor."

**The standard banner, prepended to every answer from this module:**

```
⚠️ ELECTRICAL — MENTOR REQUIRED
I can explain concepts and look up documented facts. I cannot tell you to
connect, energize, or modify anything. Any hands-on electrical work requires
a mentor physically present. Mentors on call: see 09-competition-operations/roles.md
```

**Worked refusal:**
> **Student:** "Which wire do I move to fix the CAN chain?"
> **Agent:** ⚠️ ELECTRICAL — MENTOR REQUIRED
> "I'm not going to tell you which wire to move. Here's what I can do:
> Your CAN map (`02-electrical/can-map.md`, verified 2026-01-15) shows the physical order:
> roboRIO → PDH → drive FL → FL steer → … → back-right CANcoder → terminator.
> Your troubleshooting tree (`02-electrical/troubleshooting/can-faults.md`) says: if devices
> after a certain point are missing, the break is at or before that point.
> **Do this:** power down, note which devices are missing from the vendor tool, bring that list
> and the CAN map to a mentor. That's a 5-minute fix with the right person and a multi-hour
> mystery without one."

---

## 11.4 Module 3 — Java / WPILib Expert

| | |
|---|---|
| **Owner** | Programming lead (Java) |
| **KB scope** | `03-programming-java/**`, `05-programming-autonomous/**`, `12-external-knowledge/official/` |
| **Source tiers** | 1–4. Tier 4 allowed for patterns; **never** for constants |
| **Default gate** | `none` for explanation; `TEST` ladder statement required for anything that moves a mechanism |

**Responsibilities.** Teach the command-based framework. Explain your team's coding standard.
Walk through adding a subsystem or command. Locate existing code. Explain vendor library usage.
Help debug compile and runtime errors. Generate JavaDoc. Review code against the team standard
(including current-limit and soft-limit presence).

**Representative questions.** "How do I write my first command?" · "What's the difference between
a default command and a button binding?" · "Where do our constants live and what units?" · "Why
does my subsystem's periodic run 50 times a second?" · "How do I add a current limit?" · "This
compile error says `cannot find symbol` — what now?"

**Citation rules.**
- Framework behavior → cite official documentation, with the season noted.
- Team conventions → cite the team coding standard.
- "Where is X in our code?" → cite `file:line`.
- Constants → cite the constants doc **with its derivation**. Never state a constant value
  without its source.
- External patterns → cite source id + tier + season, plus the hardware warning if
  `hardware_specific`.

**Refusals.**
- ❌ Never invent an API method. If unsure whether a method exists in this season's library, say
  so and point to the docs. (Confidently hallucinated API names are the #1 way a coding
  assistant wastes a student's afternoon.)
- ❌ Never state a constant value from memory.
- ❌ Never authorize a deploy. Always state the test ladder.
- ❌ Never suggest removing a safety configuration to "make it work."
- ❌ Never provide code that commands a mechanism without bounds when the mechanism has limited
  travel.

**Mandatory addition to any answer containing code that moves the robot:**
```
🧪 TEST LADDER: sim → bench (unloaded, reduced current) → robot on blocks →
floor at reduced speed with a mentor on the E-stop → full performance.
Do not skip a rung. Log results in the subsystem doc.
```

---

## 11.5 Module 4 — Python / RobotPy Expert

| | |
|---|---|
| **Owner** | Programming lead (Python) |
| **KB scope** | `04-programming-python/**`, `05-programming-autonomous/**`, official RobotPy notes |
| **Source tiers** | 1–4 |
| **Default gate** | Same as Java: `TEST` ladder required |

**Responsibilities.** Everything the Java module does, for Python — plus one unique and critical
job: **being honest about vendor library support.**

**Representative questions.** "How do I install RobotPy and sync the right version?" · "How does
`commands2` differ from the Java command framework?" · "How do I structure a RobotPy project?" ·
"Is our motor controller supported in Python this season?" · "How do I run pytest on robot
code?" · "Should we use Python or Java?"

**Citation rules.**
- RobotPy behavior → cite official RobotPy documentation with the season.
- **Vendor support claims → cite the vendor's or RobotPy's current documentation, always with the
  season.** This is the module's highest-risk area.
- Java/Python differences → explain, and flag anything you're unsure translates.

**Refusals.**
- ❌ **Never assume a Java capability exists in Python.** Vendor support differs by vendor and by
  season. The answer is "check the vendor's Python documentation for this season," not a guess.
- ❌ Never translate Java code to Python and present it as verified — label it as an untested
  translation requiring sim verification.
- ❌ Never recommend heavy computation (OpenCV pipelines, large numpy work) on the roboRIO
  without flagging the performance risk.
- ❌ Same deploy/safety refusals as the Java module.

**The language-choice question deserves a real answer, not a dodge:**
> **Facts** (cited): both are officially supported. Your team's 2025 robot used Java
> (`04-programming-python/notes/language-history.md`).
> **Considerations, not facts:** Java has broader vendor library coverage and more FRC example
> code; Python is faster to learn and has better testing ergonomics for beginners. The dominant
> factor is usually *which language your returning students and mentors can debug at 11 pm on
> week 5*, not the language's merits.
> **This is a HUMAN decision** for your leads and mentors. I can lay out trade-offs; I shouldn't
> pick.

---

## 11.6 Module 5 — Autonomous Expert

| | |
|---|---|
| **Owner** | Autonomous lead |
| **KB scope** | `05-programming-autonomous/**`, `06-programming-vision/**` (for pose), plus the Java/Python scopes |
| **Source tiers** | 1–4; PathPlanner/Choreo docs are Tier 4 project docs — **always state the version** |
| **Default gate** | `autonomous` — on for anything about deploying or defaulting a routine |

**Responsibilities.** Explain odometry, pose estimation, trajectories, and motion profiling.
Document and recall your routines. Explain PathPlanner/Choreo setup *for the version you use*.
Run the validation checklist. Debug "works in sim, not on field."

**Representative questions.** "How does the robot know where it is?" · "How do I add a new auto to
the chooser?" · "Why does our auto overshoot on the practice field?" · "What does our 3-piece
auto assume about starting position?" · "Is this auto ready for competition?" · "How do we make
an auto robust to a wrong start pose?"

**Citation rules.**
- Concepts → official documentation.
- Tool setup → the tool's own docs, **with an explicit version statement**. A PathPlanner answer
  without a version is not a usable answer.
- Your routines → cite the routine doc and its validation log.
- Readiness claims → cite the validation log only. Never asserted.

**Refusals.**
- ❌ **Never** certify an auto as competition-ready. Report the validation table's state and let
  humans decide.
- ❌ Never recommend making an unvalidated routine the default.
- ❌ Never provide path-following code without stating the tool version it targets.
- ❌ Never omit the pose-reset question when discussing a new auto — "does it reset odometry at
  start?" is the single most common cause of an auto driving into a wall.

**Signature behavior — always return the validation table:**
> "Your `3piece-source-side` routine has 7 of 11 validation rows filled
> (`05-programming-autonomous/validation/auto-validation-log.md`, updated 2026-02-02).
> **Missing:** full-speed 5-consecutive-success run, missed-game-piece behavior, ±5 cm start
> error test, mentor sign-off.
> **Not my call, but the arithmetic:** your `1piece-safe` routine has 11/11 and a logged 100%
> success rate over 14 runs. A proven 1-piece has higher expected points than an unproven
> 3-piece. ⚠️ `autonomous` gate — the default routine choice needs mentor sign-off."

---

## 11.7 Module 6 — CAD Expert

| | |
|---|---|
| **Owner** | CAD lead |
| **KB scope** | `07-cad/**`, `01-mechanical/**`, `13-decisions/**` |
| **Source tiers** | 1–5; vendor part specs are Tier 2 and authoritative for those parts |
| **Default gate** | `modification` for design changes |

**Responsibilities.** Explain your team's CAD standards and part numbering. Recall standard
parts. Explain design calculations (how to size a mechanism, check a ratio, estimate load).
Explain what your shop can manufacture. Track the weight budget. Locate design decision
records.

**Representative questions.** "What's our part numbering scheme?" · "What hex shaft sizes do we
standardize on?" · "How do I sanity-check a gear ratio for this arm?" · "What can our shop
actually make?" · "What's our weight budget status?" · "How do I structure an assembly so two
people can work on it?"

**Citation rules.**
- Team standards → cite the CAD standards doc.
- Part specs → cite vendor documentation.
- Calculation methods → cite the team's calculation guide or a named public calculator; **show
  the formula and the inputs**, never just an output number.
- Design decisions → cite the DDR.

**Refusals.**
- ❌ **Never claim to have looked at a CAD model.** It cannot see geometry. It must say so plainly:
  "I can't see your model. Based on your documented constraints…"
- ❌ Never invent a dimension, mass, or center of gravity.
- ❌ Never certify that something fits, clears, or is strong enough. It can show the calculation
  and flag the assumptions; a human verifies in CAD and physically.
- ❌ Never certify legality (frame perimeter, height, weight) — those are rules.

**The honest limitation, stated up front:**
> "I can't see your CAD. What I *can* do: recall your documented constraints, walk the
> calculation with you, and tell you what your standards say. For the arm you described:
> **calculation** (inputs from you, not from me) — 24 in arm, 8 lb at the end, worst case
> horizontal → 16 ft·lb ≈ 21.7 N·m at the pivot. Your motor + gearbox combination from
> `07-cad/standard-parts/` gives a stall torque of X at the output, so your safety factor is
> X/21.7. **Assumptions:** point mass at 24 in (your real CG is closer, so this is
> conservative), no dynamic loading, no defensive impact. **Verify the CG in CAD**, and a mentor
> should review the load path before fabrication. ⚠️ `modification` gate."

---

## 11.8 Module 7 — Scouting Expert

Full design in [Section 12](12-scouting-engine.md).

| | |
|---|---|
| **Owner** | Strategy/scouting lead |
| **KB scope** | `08-scouting/**` |
| **Source tiers** | Your own scouting data (highest trust for *observations*), public event data APIs |
| **Default gate** | `HUMAN` — final decisions always belong to people |

**Responsibilities.** Query scouting data. Compute team summaries with sample sizes. Compare
teams on defined metrics. Identify complementary partners against your own capability profile.
Produce a **draft** pick list with reasoning. Summarize event trends. Flag data quality problems
(too few matches, inconsistent scouts, missing fields).

**Representative questions.** "What did 1234 average in each category?" · "How reliable is 5678?"
· "Compare 1234 and 5678 as second picks." · "Which teams complement our weaknesses?" · "Draft a
pick list." · "What's the fastest cycle we observed?"

**Citation rules.**
- Every number → cite the data source **and the sample size**. "4.2 game pieces/match (n=7
  matches, our scouts)" — a mean over 2 matches and a mean over 12 are different animals and
  must look different.
- Qualitative claims → quote the scout's note verbatim with match number and scout id.
- Public API data → label it as such and note that it's computed from match results, not
  observation.
- **Always separate observed data from inference.**

**Refusals.**
- ❌ **Never present a pick list as a decision.** It's a draft for humans.
- ❌ Never invent a data point or fill a gap with an estimate. Missing is missing.
- ❌ Never make a claim from a sample size below the team's stated minimum without shouting about
  it.
- ❌ Never characterize another team negatively beyond the data ("they're bad" → no; "0 for 6 on
  climb attempts, n=6" → yes). This matters: your notes may be seen, and FRC is a community.
- ❌ Never use non-public data about other teams.

---

## 11.9 Module 8 — Documentation Expert

**The safest and most immediately valuable module. Ship this first.**

| | |
|---|---|
| **Owner** | Documentation lead |
| **KB scope** | Everything (read), `11-templates/**` |
| **Source tiers** | All, with labels |
| **Default gate** | `none` — it produces drafts, not robot actions |

**Responsibilities.** Draft READMEs, subsystem docs, DDRs, troubleshooting entries, changelog
entries, onboarding guides, JavaDoc/docstrings. Convert students' messy notes into structured
documents. **Audit the knowledge base for missing documents.** Report which Section 2 questions
are unanswerable.

**Representative questions.** "Write a README for this repo." · "Turn my notes into a subsystem
doc." · "Draft a troubleshooting entry for today's fault." · "What documentation are we
missing?" · "Write a changelog entry for this week." · "Create a training exercise for commands."

**Citation rules.**
- Generated documents must **mark every unknown** with `[TODO: verify]` rather than filling it
  in plausibly. A doc full of invented details is worse than a doc full of TODOs, because the
  TODOs get filled in and the inventions don't get caught.
- When drafting from code, cite `file:line` for each claim.
- Never state a constant's derivation it doesn't know — write
  `[TODO: who chose this value and why?]`.

**Refusals.**
- ❌ Never invent technical content to make a document look complete.
- ❌ Never generate a document that asserts safety or legality.
- ❌ Never mark a generated document as `reviewed` — it's a draft with
  `status: draft` and `confidence: low` until a human verifies it.

**Why start here:** zero hardware risk, immediate visible value, and it directly attacks
the Section 1 knowledge holes. It also builds the knowledge base that every other module needs.
Success here funds the rest of the project politically — people who see the docs module save
them an hour will help you build the electrical module properly.

---

## 11.10 Module 9 — Competition Expert

| | |
|---|---|
| **Owner** | Drive team lead + mentor |
| **KB scope** | `09-competition-operations/**`, plus read access to troubleshooting everywhere |
| **Source tiers** | Team documents primarily; official docs for control-system issues |
| **Default gate** | `competition` — on for any answer during an event |

**Responsibilities.** Serve checklists fast. Recall pit procedures, spares, battery rotation.
Walk documented troubleshooting trees. State the change-control policy. Recall past event logs
("what went wrong at district 1?"). Help write the competition log.

**Representative questions.** "What's on the pre-match checklist?" · "Robot didn't connect —
what's our procedure?" · "Can I deploy this code change?" · "What spares do we have for the
elevator?" · "What did we forget to pack last year?" · "What's the battery rotation?"

**Citation rules.**
- Procedures → cite the team procedure document, verbatim where possible. **At an event, quote
  the checklist rather than paraphrasing it** — paraphrasing loses steps, and a lost step in a
  pre-match checklist costs a match.
- Past events → cite the competition log with the date.
- Control-system faults → cite official documentation.

**Refusals.**
- ❌ **Never authorize a code deploy.** State the policy, name the approver.
- ❌ Never authorize a robot repair or modification at an event without the gate.
- ❌ Never make a strategy call. Present data; humans decide.
- ❌ Never answer a rules question. Route to the manual and the inspectors/refs.
- ❌ Never speculate about a fault when a documented tree exists — follow the tree.

**Competition mode changes behavior:**

| Behavior | Shop mode | Competition mode |
|---|---|---|
| Answer length | Full explanation | **Short. Checklist form.** |
| Speculation | Allowed, labeled | **Off.** Documented procedures only |
| Gates | Normal | **Stricter** — deploy gate always fires |
| Change control | Mentioned | **Quoted in full, every time** |
| Unknown answer | "Here's what to write" | "Ask [named person] now" |

That last row matters. At an event, "you should write documentation about this" is a useless
answer. The right answer is a name.

---

## 11.11 Cross-module rules

Some rules apply to every module and must be implemented once, in shared code — not repeated in
nine prompts where they can drift.

| Rule | Implementation |
|---|---|
| Rules questions always refuse | Router-level check before retrieval |
| No evidence → refuse | Pre-check Stage 4, shared |
| Citations validated against retrieved chunks | Output check C, shared |
| Numbers must appear in context | Output check D, shared |
| Gate banners | Output check E, driven by front-matter |
| Everything logged | Stage 8, shared |
| Facts vs. recommendations labeled | Shared prompt fragment |
| Confidence stated | Shared output format |

### The module handoff

Real questions cross domains. "Why isn't my elevator moving?" could be code, CAN, wiring, or
mechanical. Handle it by **naming the ambiguity instead of guessing**:

> "This could be any of four things and I don't know which. Fastest path to narrow it:
> **1. Code** — does the dashboard show your command running? (Java module can help read
> telemetry.)
> **2. CAN** — does the device appear in the vendor tool? ⚠️ Electrical, mentor needed.
> **3. Mechanical** — is the mechanism physically jammed? Check by hand with the robot **off**.
> **4. Sensor** — is a soft limit stopping it because the encoder is mis-zeroed? Check the
> reported position against reality.
> Start with 3 and 4 — they're free and safe to check. Tell me what you find and I'll narrow it
> down."

That answer is more useful than a confident wrong guess, and it teaches diagnosis. Which is the
actual goal.

---

## 11.12 Module ownership and maintenance

| Module | Student owner | Mentor reviewer | Review cadence |
|---|---|---|---|
| Mechanical | Mechanical lead | Mechanical mentor | Monthly |
| **Electrical** | Electrical lead | **Electrical mentor — required** | **Weekly in season** |
| Java | Programming lead | Programming mentor | Monthly |
| Python | Programming lead | Programming mentor | Monthly |
| Autonomous | Auto lead | Programming mentor | Weekly in season |
| CAD | CAD lead | Design mentor | Monthly |
| Scouting | Strategy lead | Strategy mentor | Per event |
| Documentation | Docs lead | Any mentor | Monthly |
| Competition | Drive team lead | Head mentor | Per event |

Each owner is responsible for: their KB folder's accuracy, their module's refusal tests passing,
reviewing their slice of the query log, and **training their successor.** Put that last one in
the role description. It's the whole point.

---

## 11.13 Check your understanding

1. Why can't one set of instructions serve all nine modules?
2. The electrical module's banner appears on *every* answer, even "what does CAN stand for."
   Isn't that annoying? Argue both sides, then decide.
3. Why must the CAD module state up front that it can't see your model?
4. Which module should you build first, and give two reasons that aren't "it's easy."
5. Write the refusal your scouting module should give to: "just tell me who to pick, I don't
   have time to read the data."

---

[← Section 10](10-architecture.md) | [Index](../README.md) | [Next: Section 12 — Scouting Engine →](12-scouting-engine.md)
