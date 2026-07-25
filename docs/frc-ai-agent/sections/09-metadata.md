# Section 9 — Create Repository Metadata

[← Section 8](08-knowledge-base.md) | [Index](../README.md) | [Next: Section 10 →](10-architecture.md)

---

## 9.1 Why metadata matters

**Metadata is data about data.** Here, it's a small file describing each source: where it came
from, who made it, what season, what license, and how it scored.

Why bother? Because without it your agent produces answers like this:

> "Set the current limit to 40 amps."

And with it, your agent produces this:

> "Set the current limit to 40 A.
> **Source:** team0000/Robot2024 (`src/.../DriveSubsystem.java:52`), season **2024**,
> quality 2.9 (**concepts-only**), safety 2.6, license MIT, last updated 2024-04-12.
> ⚠️ Two seasons old. ⚠️ Hardware-specific — their gear ratio differs from yours.
> ⚠️ Concepts-only source: do **not** copy this value. Derive your own from testing."

The second answer is *usable by a 16-year-old without a mentor standing there*, because every
reason for caution is attached to the claim. That's the whole job of metadata.

### The five concrete things metadata buys you

1. **Citations that mean something.** A URL alone doesn't tell you whether to trust it.
2. **Automatic staleness warnings.** `season: 2024` in 2026 → the warning writes itself.
3. **License compliance.** One field, checked automatically, prevents a real problem.
4. **Score-driven behavior.** The agent's *tone* changes based on the score. Tier A gets
   quoted; Tier C gets hedged.
5. **Institutional memory about sources.** Next year's team doesn't re-evaluate 30 repos —
   they read the cards, including the rejections.

### The failure mode metadata prevents

Without metadata, this happens by month four:

> Student: "The agent said to use `configFactoryDefault()` but that method doesn't exist."
> Lead: "Where did it get that?"
> Student: "It didn't say."
> Lead: "…so we can't tell if the source is wrong, old, or for a different vendor."

Now the agent is worse than no agent, because it costs time and produces distrust. **An
uncited answer is a liability.** Metadata is how citations become possible.

---

## 9.2 One file per source

Sources live in [`../tools/sources/`](../tools/sources/), one YAML file each:

```
tools/sources/
├── official-wpilib-docs.yaml
├── official-wpilib-examples-java.yaml
├── official-robotpy-docs.yaml
├── vendor-<name>-motor-controllers.yaml
├── team-repo-2026.yaml
├── team-repo-2025.yaml
├── pathplanner.yaml
├── photonvision.yaml
├── team0000-robot2024.yaml
└── rejected.yaml            ← one file, a list of rejections
```

Why one file per source instead of one big list: pull requests stay small and reviewable, two
students can add sources without merge conflicts, and `git log` on a single file gives you that
source's evaluation history.

---

## 9.3 The complete field reference

Template: [`SOURCE_METADATA.template.yaml`](../templates/SOURCE_METADATA.template.yaml)

### Identity

| Field | Required | Type | Notes |
|---|---|---|---|
| `id` | ✅ | kebab-case string | **Unique and permanent.** This is what knowledge-base files cite in their `sources:` list. Never change it. |
| `name` | ✅ | string | Human-readable: `"Team 0000 — 2024 Competition Robot"`. |
| `url` | ✅ | URL | Canonical location. For a specific file, link the file. |
| `author` | ✅ | string | Team, org, or person. `"unknown"` is a red flag, not a valid value — if you can't identify the author, reconsider using it. |
| `team_number` | ⬜ | integer or `null` | `null` for official/vendor/community-project sources. |
| `source_type` | ✅ | enum | `official` · `vendor` · `team-own` · `team-other` · `community-project` · `forum` · `book` · `video` |
| `tier` | ✅ | 1–6 | The trust ladder from Section 3.5. Determines default caution language. |

### Applicability — "does this apply to us?"

| Field | Required | Type | Notes |
|---|---|---|---|
| `season` | ✅ | year, list of years, or `evergreen` | Drives staleness. Use `evergreen` only for genuinely timeless content. |
| `languages` | ✅ | list | `java` · `python` · `cpp` · `none` (docs/CAD only) |
| `domains` | ✅ | list | `mechanical` · `electrical` · `java` · `python` · `autonomous` · `vision` · `cad` · `scouting` · `competition` · `documentation` · `process` |
| `subsystems` | ⬜ | list | `drivetrain` · `swerve` · `intake` · `shooter` · `climber` · `elevator` · `arm` · `bumpers` · `vision` · `general` |
| `difficulty` | ✅ | enum | `beginner` · `intermediate` · `advanced`. **Honest assessment of what a reader needs to already know.** Lets the agent match answers to the asker. |
| `hardware_specific` | ✅ | bool | `true` if it contains constants/config tied to specific hardware. Triggers the mismatch warning. |
| `hardware_notes` | ⬜ | string | What hardware it assumes. Extremely valuable — this is the Section 3.2 Risk 5 antidote. |

### Legal

| Field | Required | Type | Notes |
|---|---|---|---|
| `license` | ✅ | SPDX id or `NONE` / `UNKNOWN` | `NONE` or `UNKNOWN` ⇒ **cannot be used**. Validator enforces this. |
| `license_url` | ⬜ | URL | Direct link to the LICENSE file. |
| `license_verified_by` | ✅ | name | **A human opened the LICENSE file.** Not inferred from a badge. |
| `license_verified_on` | ✅ | date | |
| `attribution_required` | ✅ | bool | If true, add it to your `THIRD_PARTY.md`. |
| `copyleft` | ✅ | bool | If true → **mentor decision required before any use.** |

### Freshness

| Field | Required | Type | Notes |
|---|---|---|---|
| `last_updated` | ✅ | date | Last commit / last revision **of the source itself**. The abandonment signal. |
| `first_evaluated` | ✅ | date | |
| `last_evaluated` | ✅ | date | Re-evaluate at least yearly. |
| `evaluated_by` | ✅ | list of names | **Two names expected** (Section 5.12). |
| `mentor_reviewed_by` | conditional | name | Required if `copyleft`, or any electrical domain, or any score ≥ 4. |
| `mentor_reviewed_on` | conditional | date | |

### Scores

```yaml
quality:
  documentation: 3
  code_quality: 3
  safety: 3
  maintainability: 2
  educational_value: 4
  competition_readiness: 3
  cad_value: null            # null = not applicable, excluded from the average
  electrical_value: 2

quality_justifications:
  documentation: "README has overview + build steps + season. No CAN table, no units convention. 5/12 checklist."
  code_quality: "Command-based used consistently; 0.85 hardcoded in shooter binding; no tests/CI."
  safety: "Current limits on 8 of 12 motors; soft limits on climber and elevator; no reasoning documented."
  maintainability: "Two contributors, single season, abandoned 2024-04."
  educational_value: "SwerveModule.java comments on angle optimization are genuinely excellent."
  competition_readiness: "Competed at two districts; chooser with 3 autos; no tagged builds, no logging."
  electrical_value: "No hardware map, no CAN table."

safety_scores:
  s1_current_limits: 3
  s2_soft_limits: 3
  s3_motor_protection: 3
  s4_autonomous_validation: 3
  s5_simulation_support: 2
  s6_safe_state_handling: 3
  s7_electrical_documentation: 2
  s8_hardware_assumptions: 2
  s9_testing_procedures: 2
  s10_compliance: 3

safety_justifications:
  s1_current_limits: "setSmartCurrentLimit(40) on 8/12 motors; climber and intake unprotected; no reasoning."
  # ... one line for every item
```

> **The justifications are not optional and not busywork.** A bare number cannot be reviewed,
> cannot be argued with, and will drift upward every year. One sentence per score. The
> validator warns when they're missing.

### Verdict

| Field | Required | Type | Notes |
|---|---|---|---|
| `usage` | ✅ | enum | `reference` (Tier A) · `trusted` (Tier B) · `concepts-only` (Tier C) · `quarantine` (Tier D) · `rejected` |
| `mentor_gates` | ✅ | list | `electrical` · `competition` · `modification` · `autonomous` · or empty |
| `warnings` | ✅ | list of strings | Free text, shown with **every** citation of this source. This is where you put "their gear ratio is 6.75, ours is 5.36." |
| `indexed` | ✅ | bool | Whether it's in the knowledge base yet. |
| `kb_notes_path` | ⬜ | path | Your own notes file in `12-external-knowledge/`. |
| `notes` | ⬜ | string | Anything else. |

---

## 9.4 A complete filled-in example

```yaml
# tools/sources/team0000-robot2024.yaml
id: team0000-robot2024
name: "Team 0000 — 2024 Competition Robot (Java, swerve)"
url: "https://github.com/example-org/Robot2024"
author: "FRC Team 0000"
team_number: 0
source_type: team-other
tier: 4

season: 2024
languages: [java]
domains: [java, autonomous, mechanical]
subsystems: [swerve, drivetrain, shooter, climber]
difficulty: intermediate
hardware_specific: true
hardware_notes: >
  Swerve modules with kDriveRatio 6.75 (ours is 5.36). NEO drive motors + SPARK MAX;
  we run Kraken/TalonFX. CAN IDs 1-8 for the drive base, which collides with our PDH
  and Pigeon at 1 and 2. Gyro mounted with 0 deg facing the intake, ours faces the shooter.

license: MIT
license_url: "https://github.com/example-org/Robot2024/blob/main/LICENSE"
license_verified_by: "A. Student"
license_verified_on: 2025-11-08
attribution_required: true
copyleft: false

last_updated: 2024-04-12
first_evaluated: 2025-11-08
last_evaluated: 2025-11-08
evaluated_by: ["A. Student", "B. Student"]
mentor_reviewed_by: "M. Mentor"
mentor_reviewed_on: 2025-11-09

quality:
  documentation: 3
  code_quality: 3
  safety: 3
  maintainability: 2
  educational_value: 4
  competition_readiness: 3
  cad_value: null
  electrical_value: 2

quality_justifications:
  documentation: "README: overview, subsystems, build steps, season stated. No CAN table, no units convention. 5/12."
  code_quality: "Command-based used consistently, largest file 380 lines. 0.85 hardcoded in shooter binding; 3 TODOs; no tests or CI."
  safety: "Current limits on 8/12 motors, soft limits on climber+elevator, no reasoning documented, no sensor validity checks."
  maintainability: "Commits 2024-01-06 to 2024-04-12 only, two contributors, vendordeps pinned to 2024."
  educational_value: "SwerveModule.java explains angle optimization and cosine scaling clearly. Best-in-class for that one concept."
  competition_readiness: "Two districts per README, 3 autos in chooser, dashboard telemetry. No tagged builds, no logging, no checklists."
  electrical_value: "Controller types inferable from code only. No hardware map, no CAN table, no breaker or gauge info."

safety_scores:
  s1_current_limits: 3
  s2_soft_limits: 3
  s3_motor_protection: 3
  s4_autonomous_validation: 3
  s5_simulation_support: 2
  s6_safe_state_handling: 3
  s7_electrical_documentation: 2
  s8_hardware_assumptions: 2
  s9_testing_procedures: 2
  s10_compliance: 3

safety_justifications:
  s1_current_limits: "setSmartCurrentLimit(40) on drive and shooter; climber and intake have none; no reasoning."
  s2_soft_limits: "Climber and elevator bounded. No arm/elevator interlock. Derivations not documented."
  s3_motor_protection: "Brake/coast deliberate, followers correct. No fault reading, no thermal awareness."
  s4_autonomous_validation: "Timeouts present, chooser includes do-nothing. No recorded test evidence."
  s5_simulation_support: "Sim launches, nothing modeled, no instructions."
  s6_safe_state_handling: "end() implemented and stops mechanisms. No sensor validity checks. Startup zeroing undocumented."
  s7_electrical_documentation: "No hardware map or CAN table."
  s8_hardware_assumptions: "Constants named but no units; inversions unexplained; no hardware doc."
  s9_testing_procedures: "None documented."
  s10_compliance: "MIT present, no secrets found, no unattributed code observed."

usage: concepts-only
mentor_gates: []
warnings:
  - "Season 2024 — two seasons stale. Vendor APIs have changed."
  - "HARDWARE MISMATCH: their drive ratio 6.75 vs our 5.36; different motors and controllers."
  - "CAN ID COLLISION: their IDs 1-8 collide with our PDH (1) and Pigeon (2). Never copy IDs."
  - "CONCEPTS-ONLY (quality 2.87, safety 2.63): explain ideas, never quote constants or code."
  - "Attribution required (MIT) if any code is adapted."
indexed: true
kb_notes_path: "knowledge-base/12-external-knowledge/community/team0000-swerve-notes.md"
notes: >
  Adopted solely as a teaching reference for swerve angle optimization. Our notes file
  paraphrases the concept in our own words and cites this source; no code was copied.
```

Run it through the tools:

```bash
cd docs/frc-ai-agent/tools
python3 frc-agent.py validate         # schema, license gate, required fields
python3 frc-agent.py score            # computes composites, applies vetoes
```

---

## 9.5 The rejection file

Rejections are knowledge. Keep them in one file, `tools/sources/rejected.yaml`:

```yaml
rejections:
  - name: "team1111/Climber2024"
    url: "https://github.com/example/climber2024"
    date_rejected: 2025-11-08
    reviewer: "A. Student, verified by M. Mentor"
    rule: "S1 veto"
    reason: "Current limit commented out on the climber with the note 'kept tripping, disabled for now'."
    quality_composite: 4.4
    do_not_reevaluate: true
    notes: >
      Do not index even as concepts-only: the climber approach depends on the removed
      protection. If someone wants this pattern, design it properly with a mentor.

  - name: "some-scouting-app"
    url: "https://github.com/example/scouting"
    date_rejected: 2025-11-08
    reviewer: "C. Student"
    rule: "Instant rejection #7"
    reason: "A Blue Alliance API key is committed in config.js line 4."
    do_not_reevaluate: false
    notes: >
      The app design is reasonable. If they remove the key and rotate it, re-evaluate.
      We did NOT copy the file. We did not report the key upstream; consider opening a
      polite issue.
```

`do_not_reevaluate: true` is a message to future students: *we already looked, don't spend the
afternoon.* That flag alone will save your team hours over a few seasons.

---

## 9.6 Common metadata mistakes

| Mistake | Consequence | Fix |
|---|---|---|
| Guessing `license` from a badge or the README | You may be using code you have no right to | Open the LICENSE file. `license_verified_by` means a human did this |
| Leaving `season` blank | No staleness warnings, agent confidently teaches dead APIs | Required field, enforced by the validator |
| Skipping justifications | Scores inflate every year, reviews become impossible | One sentence each, enforced by review |
| `author: unknown` | Untraceable claims | If you can't identify the author, don't use the source |
| Not filling `warnings` | The agent cites without caveats — the exact failure this system exists to prevent | Every `concepts-only` source needs at least one warning |
| Changing an `id` after knowledge-base files cite it | Broken citations everywhere | Ids are permanent. Use `supersedes` instead |
| One student evaluating alone | Bias, inflation, single point of failure | Two names in `evaluated_by` |
| Never re-evaluating | A 4-scoring source silently becomes a 2 | `last_evaluated` older than 12 months → `python3 frc-agent.py stale` flags it |

---

## 9.7 Check your understanding

1. Explain to a teammate why `license_verified_by` is a *person's name* rather than a boolean.
2. Your team's own 2026 repo — what would `tier`, `source_type`, `hardware_specific`, and
   `usage` be, and why?
3. Why must `id` never change once knowledge-base files reference it?
4. A source scores well but you find its API is two seasons old. Which fields capture that, and
   what does the agent do differently as a result?
5. Write the `warnings` list for a source that is Tier 5, season 2022, hardware-specific, and
   scored `concepts-only`.

---

[← Section 8](08-knowledge-base.md) | [Index](../README.md) | [Next: Section 10 — Agent Architecture →](10-architecture.md)
