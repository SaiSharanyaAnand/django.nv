# Section 4 — GitHub Repository Collection

[← Section 3](03-trust-and-safety-rules.md) | [Index](../README.md) | [Next: Section 5 →](05-quality-scoring.md)

---

## 4.1 What this section is for

You now know why you can't trust random repositories. But you still need sources — you can't
build a knowledge base out of nothing, and reinventing WPILib patterns from scratch is a
waste of a build season.

So: this section teaches you to **find** candidate sources and **triage** them fast.
Section 5 scores quality, Section 6 scores safety, Section 9 records them. This section is
the funnel that feeds those.

```
   SECTION 4          SECTION 5           SECTION 6         SECTION 9
   ─────────          ─────────           ─────────         ─────────
   Find 40      →     Score quality  →    Score safety  →   Record the
   candidates         Keep ~15            Keep ~8           survivors
                      (≥3.0 avg)          (no veto fails)   as metadata
```

Expect to reject most of what you find. That is the system working, not failing.

---

## 4.2 Where to look — the seven source types

Search in this order. It is roughly the trust ladder from Section 3.5, and it saves you time
because Tier 1 and 2 answer most questions outright.

### Type 1: Official documentation (start here, always)

The official FRC control system documentation and the official example projects are the
foundation. They are versioned per season, reviewed, and maintained by the people who write
the library.

**How to find them:** search for the official WPILib documentation site and the
`wpilibsuite` GitHub organization. The example projects live inside the main library
repository and are also installable directly from the FRC development environment's "new
project from example" flow — which means you can read *and run* them without downloading
anything sketchy.

**What you get:** the command-based framework, subsystem/command patterns, PID and
feedforward, kinematics and odometry, trajectory following, simulation, unit testing,
NetworkTables, AprilTag basics. Honestly, 70% of the Java/Python questions in Section 2 are
answerable from official docs plus your own code.

> **Beginner mistake:** skipping official docs because they feel like homework and jumping to
> a team repo because it looks like "real code." Team repos are real code written under
> deadline pressure. Docs are real code written to be understood. Start with the one written
> to be understood.

### Type 2: Official examples — Java

Inside the official library repository there is an examples directory containing dozens of
complete, buildable projects, each demonstrating one concept. These are the single best
Java/WPILib source that exists.

**Search strategy:** on GitHub, go to the `wpilibsuite` org → the main allwpilib repository →
look for the examples path under the Java source tree. Also look for the "templates" and
"commands" example projects specifically.

**How to verify you have the right season:** the repository is branched/tagged per year.
Match the tag to your season. This matters — a 2024 example may not compile against a 2026
library.

### Type 3: Official examples — Python / RobotPy

RobotPy is the official Python implementation. It has its own GitHub organization and its own
examples repository, plus documentation that mirrors the main library's structure.

**Search strategy:** find the `robotpy` GitHub organization and look for a repository whose
name contains `examples`. Also find the RobotPy documentation site.

**What to check carefully:** vendor library support in Python is **not** guaranteed to match
Java. Some vendor libraries have official Python bindings, some have community bindings, some
have none, and this changes between seasons. Never assume a Java capability exists in Python
— check the vendor's own documentation and the RobotPy release notes. This is a very common
source of a wasted week.

### Type 4: Autonomous and PathPlanner examples

**PathPlanner** is a widely used path planning and following tool with its own repository and
documentation site, maintained by an individual developer with a large user base. **Choreo**
is a newer trajectory optimization tool with a different approach. WPILib itself has
built-in trajectory generation.

**Search strategy:**
- Find the PathPlanner GitHub repository and its documentation site (it has real docs, not
  just a README — a good sign).
- Look for the example project that ships *with* the library rather than a third-party
  tutorial. Library-authored examples track API changes; blog tutorials don't.
- For Choreo, find the `SleipnirGroup` organization.

**The critical check for path-planning sources:** API stability. These tools have had
significant breaking changes between seasons — the way you configure the robot, build an
auto, and register named commands has all changed at least once. A tutorial that doesn't
state which version it targets is nearly useless. **Require an explicit version statement**
or reject the source.

### Type 5: Vision examples and AprilTag concepts

Two ecosystems dominate: **Limelight** (a commercial smart camera with its own software and
documentation) and **PhotonVision** (an open-source vision system that runs on a coprocessor).
WPILib also has a native AprilTag detection library.

**Search strategy:** find the PhotonVision organization and its documentation site; find the
Limelight vendor documentation. For concepts, the official WPILib docs have an AprilTag and
pose-estimation section.

**AprilTag concepts the agent should be able to explain (and where they come from):**

| Concept | Where to learn it |
|---|---|
| What a fiducial marker is and why tags beat retroreflective tape | Official docs + AprilTag project papers |
| Tag families (FRC has used specific families; **which family and which tag IDs are season-specific — never assume**) | Current season's official field documentation |
| The field layout file — tag ID → 3D pose on the field | Official season resources (a JSON layout file) |
| Camera calibration: intrinsics, distortion, why an uncalibrated camera gives bad distance | PhotonVision / OpenCV docs |
| Solving for robot pose from a tag observation (and why one tag far away is noisy) | Official docs + PhotonVision docs |
| Multi-tag pose estimation and why it's much better | PhotonVision docs |
| Fusing vision with odometry (adding vision measurements with standard deviations / trust weighting) | Official docs (pose estimator classes) |
| Latency compensation — the picture is always from the past | PhotonVision docs + official docs |
| Ambiguity/flipping on a single planar tag | PhotonVision docs |
| Practical failure modes: motion blur, exposure, LED interference, tag occlusion, bad mounting rigidity | Team failure logs + community writeups |

> ⚠️ **Vision licensing warning.** Some vision projects in this space use copyleft licenses
> (GPL family). That has real implications if you link against them or redistribute. **Read
> the LICENSE file** and treat it as a mentor decision. This is the single most common license
> trap in FRC.

### Type 6: CAD resources

GitHub is *not* where CAD lives, mostly. Adjust your search accordingly.

| What you need | Where it actually is |
|---|---|
| COTS part models (gearboxes, wheels, bearings, motors) | Vendor websites — each major FRC supplier publishes CAD for their parts. Use the vendor's own files, not a re-upload. |
| Public robot CAD | Team websites, Onshape public documents, and team "open alliance" build threads. Search for a team number plus "CAD" or browse the Onshape public search. |
| Design education | Community design handbooks, mechanical design presentations from established teams, and calculator tools (torque/speed, elevator, shooter, and drivetrain calculators are published as web apps by community members) |
| Design decision writeups | "Open Alliance" style build threads where teams document their reasoning day by day. This is the closest thing FRC has to published design rationale, and it's gold for the CAD knowledge module. |

**What to capture for your knowledge base:** not the CAD files themselves (huge, and your
agent can't read them anyway) but the **design decision writeups, standard part lists, and
calculation methods**. Those are text, and text is what your agent can index.

### Type 7: Scouting tools and data sources

| What you need | Where to look |
|---|---|
| Event/match/team data API | The Blue Alliance has a public read API with documentation, and there is an official FIRST-provided API. Both require a key. |
| Aggregate performance statistics | Community statistics sites publish computed metrics per team/event. |
| Open-source scouting apps | Search GitHub for `frc scouting` and sort by recently updated. Several teams publish theirs. Quality varies *enormously* — apply Section 5 rigorously here, and check especially for how they handle API keys (Section 13). |
| Scouting *methodology* | Community presentations and writeups on what to scout and how to keep scouts consistent. This is more valuable than any app. |

> **Warning specific to scouting apps:** they handle API keys and sometimes user accounts.
> A scouting repo that hardcodes an API key, or that posts your data to an unexplained
> server, is an automatic reject. See Section 13.4.

### Type 8: Electrical documentation

| What you need | Where to look |
|---|---|
| Control system wiring requirements | Official FRC control system documentation — this is authoritative and has actual wiring diagrams. Start and end here for anything required. |
| Component specs (current ratings, connectors, firmware) | Vendor documentation for the exact part number you own. |
| Wire gauge / breaker guidance | Official docs + vendor docs + **this season's rules**. Never a forum post. |
| Team electrical standards | Your own — write it. Nobody else's layout matches yours. |

> **The hard rule for electrical sources:** Tier 1 and Tier 2 only. Community electrical
> advice enters the knowledge base only as a clearly-labeled "one team reported" note, never
> as procedure. This is the rule most likely to save someone's hand.

---

## 4.3 How to actually search — concrete queries

GitHub search is a skill. Here are queries that work, in a form you can paste.

**Find active FRC Java projects from a specific season:**
```
frc robot java pushed:>2025-06-01 stars:>10
```

**Find a specific concept in FRC code:**
```
"SwerveDrivePoseEstimator" language:Java
"addVisionMeasurement" language:Java
"setSmartCurrentLimit" language:Java
```
Code search is powerful for answering "how do people actually use this API?" — but remember
you're seeing a line without its context. Open the file.

**Find RobotPy projects:**
```
robotpy pushed:>2025-06-01
"import commands2" language:Python
```

**Find scouting projects, most recently updated first:**
```
frc scouting pushed:>2025-01-01
```
(then sort by "Recently updated")

**Find a specific team's repos:** search the team number, or search for known org names.

**Find documentation rather than code:**
```
frc filename:CONTRIBUTING.md
frc "hardware map" filename:README.md
```

**Filters that matter most:**

| Filter | Why |
|---|---|
| `pushed:>YYYY-MM-DD` | The single best abandonment filter. Set it to ~12 months ago. |
| `stars:>N` | Rough popularity proxy. Weak signal in FRC (great team repos often have 5 stars), but useful for library-scale projects. |
| `language:` | Avoids wading through the wrong ecosystem. |
| `org:` / `user:` | Once you find a good org, mine it. |
| `archived:false` | Skips repos the owner has explicitly frozen. |

> **Non-GitHub searching that pays off:** the community forum (Chief Delphi) is where teams
> explain *why*, which is the knowledge Section 1 says you're missing. A forum thread where a
> team debugs a problem in public is often more valuable than their final code. Index the
> reasoning, cite the thread, and label it Tier 5.

---

## 4.4 What makes a repository VALUABLE

Green flags. Each one you find raises your confidence.

| Green flag | Why it matters | How to check in 10 seconds |
|---|---|---|
| **A real README** | Someone thought about a reader who isn't them. Strongest single predictor of overall quality. | Open it. Does it explain what the robot did, what hardware, how to build? |
| **Recent commits** | It survived contact with a real season, and someone would notice if it broke. | Check the commit list date. |
| **A LICENSE file** | You are legally allowed to use it. Non-negotiable. | Look at the repo root. |
| **Stated season/year** | You can judge staleness instead of guessing. | README or branch/tag names. |
| **Documented hardware** | You can tell whether it applies to your robot. | Search README for motor/controller names, a hardware table, or CAN IDs. |
| **Meaningful commit messages** | The history is usable as an explanation of *why*. | Scan 20 commits. Are they "fix" ×20, or sentences? |
| **CI / build checks** | The code at least compiles. Sounds low. It is not — a lot of published code does not compile. | Look for a green check on commits, or `.github/workflows/`. |
| **Tests** | Rare in FRC and a very strong signal when present. | Look for a `test/` directory. |
| **Consistent structure** | The team had a standard, meaning the code is likely coherent rather than five students' styles glued together. | Browse `subsystems/` and `commands/`. |
| **Comments that explain WHY** | This is the Section 1 knowledge you're trying to preserve, already written down. | Read one subsystem file. |
| **Named constants, no magic numbers in logic** | Maintainable and reviewable. | Open `Constants.java` or equivalent. |
| **Documented safety config** | Current limits, soft limits, and safe defaults present *and explained*. | Search for `CurrentLimit`, `SoftLimit`, `enableSoftLimit`. |
| **Open-alliance style build docs** | The rationale, not just the result. Extremely valuable. | Look for a `docs/` folder or a linked build thread. |
| **Responsive maintainer** | You can ask questions. | Look at issues: are they answered? |
| **Version-pinned dependencies** | Reproducible builds; you can actually make it compile. | Check the build file / vendordeps for explicit versions. |

**The 30-second value test.** Open the repo and answer three questions:
1. Can I tell what robot this is and what season? → if no, value drops a lot.
2. Can I tell what hardware it assumes? → if no, it's an idea source only, never a code source.
3. Is there a LICENSE? → if no, stop. Do not proceed to scoring.

---

## 4.5 What makes a repository DANGEROUS

Red flags. Some are yellow (proceed carefully); some are automatic rejects.

| Red flag | Severity | Why |
|---|---|---|
| **No LICENSE file** | 🛑 REJECT | You do not have permission. Full stop. |
| **Committed secrets** (API keys, `.env`, tokens, passwords) | 🛑 REJECT | Both a security problem and proof of careless practice. Also: never re-commit them into your repo. |
| **`curl ... \| bash` or unexplained scripts in setup** | 🛑 REJECT | Executes arbitrary remote code on your machine. |
| **Dependencies from personal/unknown hosts** | 🛑 REJECT | Supply-chain risk you cannot audit. |
| **Disabled safety features with no explanation** (removed current limits, bypassed limit switches, `//` commented-out soft limits) | 🛑 REJECT | Section 6 veto. Do not propagate. |
| **Electrical instructions that contradict official docs** | 🛑 REJECT | Injury risk. |
| **Someone's private data** (student names + contact info, scouting data about other teams that isn't public) | 🛑 REJECT | Privacy. Don't index it. |
| **No commits in 2+ seasons** | ⚠️ Yellow → likely reject | Almost certainly targets a dead API. Concept reference only. |
| **No README or a one-line README** | ⚠️ Yellow | Unknowable context. Max quality score is low by construction. |
| **Doesn't compile / broken build badge** | ⚠️ Yellow | You'll inherit their breakage. Concept reference only. |
| **No stated season anywhere** | ⚠️ Yellow | You can't judge staleness. Score it down hard. |
| **Magic numbers everywhere** | ⚠️ Yellow | Unmaintainable and unsafe to copy — you don't know what any value means. |
| **`TODO`/`FIXME`/`HACK` density high** | ⚠️ Yellow | Unfinished. Treat every such file as untrusted. |
| **Branches like `working-please-dont-touch`, code in `broken/`** | ⚠️ Yellow | Read the folder names; they're telling you something. |
| **Force-pushed history / rewritten main** | ⚠️ Yellow | You cannot rely on history for explanation. |
| **Copied code with no attribution** | ⚠️ Yellow | If they didn't respect licensing, their own license may not be theirs to grant. |
| **Enormous single files** (a 2,000-line `Robot.java`) | ⚠️ Yellow | Low educational value; hard to extract a pattern safely. |
| **Aggressive/dismissive issue responses** | ⚠️ Yellow | You won't get help, and it's a culture signal. |

> **A note on "big team, must be good."** Well-known teams publish excellent code *and*
> abandoned experiments *and* half-finished offseason projects. Reputation attaches to the
> team, not to the repository you happen to have opened. Score the repo in front of you.

---

## 4.6 How to identify an ABANDONED repository

Abandonment is the most common failure mode, and the easiest to detect. Five checks, ~2
minutes total:

```
CHECK 1 — Last commit date
   < 6 months  ......... Active ✅
   6–18 months ......... Probably one-season project; usable with season check ⚠️
   18 months – 3 yrs ... Stale; concepts only ⚠️
   > 3 years   ......... Abandoned; historical interest only 🛑

CHECK 2 — Commit pattern over time
   Look at the contributions graph / commit list.
   A dense January–April band each year, repeated = healthy seasonal team repo ✅
   One dense band, then flat forever = one-season project, then graduation 🛑
   (This is Section 1's problem, visible as a graph. You are looking at
    another team's knowledge loss.)

CHECK 3 — Open issues and PRs
   Issues answered within days = maintained ✅
   Issues open 2 years with no reply = abandoned 🛑
   No issues ever = a private-ish team repo; not necessarily bad, just not a community project

CHECK 4 — Dependency versions
   Does the build file reference a library version from 3 seasons ago?
   That's a hard date stamp that the README may hide. Very reliable signal.

CHECK 5 — The archive flag and the README's own words
   GitHub shows a banner if the repo is archived → 🛑 by the owner's own admission.
   READMEs often say "2023 competition robot" or "no longer maintained." Read them.
```

**The nuance beginners miss:** an "abandoned" repo can still be a legitimate Tier-4/5
**concept** source. A 2022 repo that beautifully explains motion profiling still explains
motion profiling. What you must never do is copy its API calls, its constants, or its
dependency versions. Record this in metadata as `status: archival, use: concepts-only`.

---

## 4.7 How to identify a HIGHLY TRUSTED repository

The rare ones. Signals in rough order of strength:

1. **It is the official source for the thing you're asking about.** The library's own repo is
   the authority on the library. Nothing beats this.
2. **The vendor publishes it for hardware you own.** Authoritative for that part.
3. **Multiple seasons of continuous commits by rotating contributors.** This is the strongest
   community signal, because it proves the team solved the knowledge-transfer problem. If
   there are commits from six different students across four years, that repo is documented
   well enough that new students could contribute — which is precisely the property you want
   to learn from.
4. **Documentation as a first-class citizen.** A `docs/` folder, or a real documentation site,
   not just a README.
5. **CI that actually runs and passes.** Someone cares whether it builds.
6. **Tests exist.** In FRC this is a strong signal of unusual engineering discipline.
7. **Released versions / tags per season.** Means they think about consumers of their code.
8. **A stated license and clean attribution of anything borrowed.** Professional behavior.
9. **Public design rationale.** Open-alliance-style writeups. This team is *trying* to teach
   you, which makes them a far better source than a team that merely happens to be good.
10. **Community reference.** Other teams' docs cite it. Forum threads recommend it *with
    specifics* ("their swerve setup docs are the clearest") rather than vibes ("254 good").

> **Signals that are weaker than they look:** star count (FRC repos are starred by
> enthusiasts, not users), team reputation (see 4.5), and video quality on YouTube (a
> beautifully edited robot reveal tells you nothing about the code).

---

## 4.8 The beginner process — do exactly this

Your first repository collection session. Budget 3 hours, do it with two people and a mentor
available for questions. Yes, actually schedule it; "we'll do it eventually" means never.

### Step 0 — Set up your collection sheet (10 min)

Create `docs/frc-ai-agent/tools/sources/` (already exists in this scaffold) and open the
metadata template at `templates/SOURCE_METADATA.template.yaml`. One YAML file per source.
Do not use a spreadsheet — you want this in git, reviewable, and machine-readable.

### Step 1 — Start with what you already own (20 min)

Before searching anything: list **your own team's repositories** and documents. These are
Tier 3 and they are the most valuable sources you will ever have, because they describe your
robot. Most teams skip this and go hunting on GitHub first. That's backwards.

Write a metadata card for each of your own repos, including the honest scores. Scoring your
own code with the Section 5 rubric is uncomfortable and extremely educational.

### Step 2 — Lock down Tier 1 and 2 (30 min)

Find and record:
- the official control system documentation site,
- the official library repository (and this season's tag),
- the official examples (Java),
- the official Python/RobotPy docs + examples,
- vendor documentation for **every** motor controller, encoder, and IMU on your hardware map.

That last one is a checklist against your own hardware map. If you find a device on your
robot whose vendor docs you can't locate, you just found a gap worth fixing.

### Step 3 — Pick your top three knowledge gaps (10 min)

From your Section 2 catalog, take the three `❌` areas that get asked about most. Search only
for those. **Do not** try to collect everything on day one; you will collect 60 mediocre
repos and score none of them.

### Step 4 — Search and shortlist (45 min)

For each gap, run the searches from 4.3. Open candidates in tabs. Apply the **30-second value
test** (4.4) to each. Close the tab immediately if it fails. Aim for 5 candidates per gap
that pass the 30-second test.

### Step 5 — Abandonment triage (20 min)

Run the five checks from 4.6 on each shortlisted repo. Kill the dead ones. Mark the archival
ones as `concepts-only`.

### Step 6 — Score the survivors (45 min)

Apply Section 5 (quality) and Section 6 (safety) to each survivor. This is slower than it
sounds the first time and fast after four repos. Record every score in the metadata card,
with a one-line justification per dimension. **The justification is the point** — a bare
number is unreviewable.

### Step 7 — Mentor review (15 min)

A mentor reviews the accepted list, focusing on:
- any license that isn't obviously permissive,
- anything electrical,
- anything scored ≥4 that a student is excited about (excitement inflates scores).

Mentor initials and date go in the metadata card.

### Step 8 — Commit (5 min)

```bash
git add docs/frc-ai-agent/tools/sources/
git commit -m "Add 8 evaluated sources for vision, autonomous, and Python gaps"
```

Now run the validator and see your work checked:
```bash
cd docs/frc-ai-agent/tools && python3 frc-agent.py validate && python3 frc-agent.py score
```

### What good looks like after one session

- 4–6 of your own sources recorded (Tier 3)
- 6–10 official/vendor sources recorded (Tier 1–2)
- 3–8 community sources recorded, most marked `concepts-only`
- 20–30 candidates rejected, **with the reason written down** (rejections are knowledge too —
  they stop next year's team from re-evaluating the same dead repo)
- One mentor signature

That is a genuinely good first day, and it is more source discipline than most teams ever
build.

---

## 4.9 Common beginner mistakes

| Mistake | What happens | Fix |
|---|---|---|
| Collecting 50 repos before scoring any | Analysis paralysis, nothing usable | Score as you go, 5 at a time |
| Starting with community repos instead of official docs | You learn a team's quirks instead of the actual API | Tier 1 first, always |
| Trusting a repo because the team is famous | You index their abandoned offseason experiment | Score the repo, not the team |
| Ignoring the season field | Your agent confidently teaches a two-year-dead API | Season is a required metadata field; enforce it |
| Skipping the license check because "it's for a school team" | Real legal exposure and bad habits | No license, no use. Ten seconds to check |
| Not writing down rejections | Next year's team re-evaluates the same 30 dead repos | Keep a `rejected.yaml` with reasons |
| Copying constants from any external source | Robot moves wrong, possibly dangerously | Constants come only from your own hardware + testing |
| One student doing all collection | Their biases become the agent's biases; knowledge loss when they graduate | Rotate, and require a second reviewer |
| Treating a forum post as documentation | Unreviewed opinion presented as fact | Label Tier 5, quote as "one team reported" |

---

## 4.10 Check your understanding

1. You find a repo with 400 stars, a great README, and a last commit 4 years ago. How do you
   classify it and what may you use it for?
2. Why is "commits from many different students across multiple seasons" a stronger signal
   than star count?
3. A vision library does exactly what you need but is GPL-licensed. What is the process?
4. You have 3 hours and 40 candidate repos. What do you actually do?
5. Why does the beginner process start with your *own* repositories?

---

[← Section 3](03-trust-and-safety-rules.md) | [Index](../README.md) | [Next: Section 5 — Repository Quality Scoring →](05-quality-scoring.md)
