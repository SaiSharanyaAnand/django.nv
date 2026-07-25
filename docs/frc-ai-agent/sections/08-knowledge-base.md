# Section 8 — Build The Knowledge Base

[← Section 7](07-documentation-requirements.md) | [Index](../README.md) | [Next: Section 9 →](09-metadata.md)

---

## 8.1 What a knowledge base is (and isn't)

Your knowledge base is a **folder of plain markdown files, in git, that your agent reads.**

That's it. No database, no cloud service, no subscription.

This sounds too simple. It is deliberately simple, for reasons that matter:

| Property | Why plain markdown in git wins |
|---|---|
| **Survives** | No service to shut down, no account to lose when a student graduates. |
| **Reviewable** | A mentor can review a pull request that changes knowledge. Try that with a Google Doc. |
| **Versioned** | You can see exactly when a fact changed and who changed it. |
| **Diffable** | "What changed in our CAN map since districts?" is one command. |
| **Portable** | Works with any AI system you switch to later. Your knowledge isn't locked into a vendor. |
| **Free** | Zero cost, forever. Important for a team with a $0 software budget. |
| **Readable without the agent** | If the agent breaks, the knowledge is still perfectly usable by humans. |

That last one is the real argument. **Your knowledge base must be valuable even if the AI never
works.** Build it that way, and the agent becomes a bonus rather than a dependency.

---

## 8.2 The folder structure

This structure already exists in this repository at
[`../knowledge-base/`](../knowledge-base/), with a README in each folder explaining what goes
there.

```
knowledge-base/
│
├── 01-mechanical/                  Design, mechanisms, fabrication
│   ├── drivetrain/
│   ├── intake/
│   ├── shooter/
│   ├── climber/
│   ├── elevator/
│   ├── arm/
│   ├── bumpers/
│   ├── standards/                  Materials, fasteners, shop capability
│   └── failures/                   Mechanical failure log
│
├── 02-electrical/                  ⚠️ mentor_gate: electrical
│   ├── hardware-map.md             THE authoritative device list
│   ├── can-map.md                  THE authoritative CAN allocation
│   ├── wiring-diagrams/
│   ├── sensors/
│   ├── motor-controllers/
│   ├── standards/                  Crimping, strain relief, labeling
│   ├── troubleshooting/
│   └── failures/                   Electrical failure log
│
├── 03-programming-java/
│   ├── getting-started/
│   ├── command-based/              Subsystems, commands, scheduler
│   ├── subsystems/                 One doc per subsystem
│   ├── constants/                  Annotated constants with derivations
│   ├── patterns/                   Team-approved patterns
│   ├── libraries/                  WPILib + vendor library notes
│   └── standards/                  Team coding standard
│
├── 04-programming-python/
│   ├── getting-started/            RobotPy setup, sync, deploy
│   ├── command-based/              commands2 patterns
│   ├── subsystems/
│   ├── libraries/                  Vendor support status per season ← check every year
│   ├── testing/                    pytest for robot code
│   └── standards/
│
├── 05-programming-autonomous/
│   ├── concepts/                   Odometry, pose, trajectories, profiling
│   ├── pathplanner/                Setup, version notes, our conventions
│   ├── routines/                   One doc per routine
│   ├── validation/                 auto-validation-log.md ← required before comp
│   └── tuning/
│
├── 06-programming-vision/
│   ├── concepts/                   AprilTags, calibration, pose estimation
│   ├── apriltag/                   Families, field layouts (season-specific!)
│   ├── hardware/                   Cameras, coprocessors, mounting
│   ├── pipelines/                  Our configurations
│   ├── integration/                Fusing vision with odometry
│   └── troubleshooting/
│
├── 07-cad/
│   ├── standards/                  Naming, part numbering, assembly structure
│   ├── standard-parts/             COTS parts we standardize on
│   ├── calculations/               How to size a mechanism
│   ├── manufacturing/              What our shop can actually make
│   ├── weight-budget/
│   └── designs/                    Per-subsystem design docs + links to CAD
│
├── 08-scouting/
│   ├── methodology/                What we scout and how
│   ├── schema/                     Data models (Section 12)
│   ├── data/                       Per-event data
│   ├── analysis/                   Post-event analysis
│   └── pick-lists/                 Historical pick lists + how they turned out
│
├── 09-competition-operations/      ⚠️ mentor_gate: competition
│   ├── checklists/                 Pre-match, between-match, end-of-day
│   ├── pit/                        Pit kit, spares, layout
│   ├── procedures/                 Battery rotation, repairs, inspection prep
│   ├── change-control.md           WHO may deploy code at an event and how
│   ├── roles.md                    Who does what, including mentor contacts
│   ├── mentor-gates.md             The gate policy itself
│   └── logs/                       Per-event competition logs
│
├── 10-training/
│   ├── onboarding/                 Per-subteam onboarding guides
│   ├── programming/                Learning path + exercises
│   ├── mechanical/
│   ├── electrical/                 Includes required safety training
│   ├── scouting/
│   ├── safety/                     Shop + robot safety, with sign-off records
│   └── exercises/
│
├── 11-templates/                   Copies of ../templates/ for team use
│
├── 12-external-knowledge/          ⚠️ Everything here is from outside the team
│   ├── official/                   Tier 1 — notes on official documentation
│   ├── vendor/                     Tier 2 — notes on vendor docs for OUR hardware
│   ├── community/                  Tier 4–5 — clearly labeled, concepts-only where scored so
│   └── REJECTED.md                 What we evaluated and rejected, with reasons
│
├── 13-decisions/                   Design decision records (DDR-001, DDR-002, …)
│
└── 99-audit/                       The agent's paper trail
    ├── query-log/                  What was asked and answered
    ├── gate-log/                   Every mentor-gate trigger
    ├── review-log/                 Mentor reviews and sign-offs
    ├── documentation-score-history.md
    └── safety-score-history.md
```

### Why the structure looks like this

- **Numbered prefixes** so folders sort in a sensible reading order instead of alphabetically.
- **Domain-first, not season-first.** Season lives in each file's metadata. Season-first
  folders (`2025/`, `2026/`) seem tidy but they scatter related knowledge and guarantee nobody
  looks at last year's.
- **`02-electrical/` is gated as a whole folder.** Anything retrieved from it triggers the
  electrical mentor gate automatically. Structure enforcing policy is better than remembering
  policy.
- **`12-external-knowledge/` is quarantined.** External content never mixes with team content
  in the same folder, so the agent can always tell the tier from the path alone. This is a
  cheap, robust safety property.
- **`99-audit/` sorts last** and is where the paper trail lives (Section 13).
- **The hardware map and CAN map are single files at the top of `02-electrical/`**, not buried.
  There is exactly one of each, and everything else references them.

---

## 8.3 File naming rules

```
Format:   NN-short-kebab-case-title.md
Examples: 01-drivetrain-overview.md
          02-swerve-module-maintenance.md
          ddr-014-elevator-belt-vs-chain.md
          failure-2025-03-14-elevator-chain-jump.md
          auto-3piece-source-side.md
```

Rules:
1. **Lowercase kebab-case.** No spaces (they break links and shell commands), no capitals
   (case-sensitivity bites across platforms).
2. **Numeric prefix for ordered content** (tutorials, procedures); omit for reference content.
3. **Dates as `YYYY-MM-DD`** so they sort chronologically. Never `3-14-25`.
4. **Descriptive, not clever.** `swerve-module-maintenance.md`, not `modules2.md`.
5. **Never** `final`, `new`, `v2`, `FINAL_final`. Git handles versions. If you see
   `scouting-FINAL-v3(2).md`, you have recreated the problem this whole project exists to fix.
6. **One topic per file.** If a file needs two `#` headings that aren't related, split it.
   Retrieval works far better on focused files.

---

## 8.4 The file front-matter — the most important convention in this section

Every knowledge-base file starts with a YAML block. This is what makes the knowledge base
machine-readable, which is what makes the safety gates and citations *automatic* instead of
hopeful.

```markdown
---
id: elec-can-map
title: CAN Bus Map — 2026 Competition Robot
domain: electrical
season: 2026
status: current
last_verified: 2026-01-15
verified_by: A. Student
reviewed_by: M. Mentor
mentor_gate: electrical
confidence: high
sources:
  - team-repo-2026
  - official-frc-control-system
tags: [can, wiring, hardware-map, canivore]
---

# CAN Bus Map — 2026 Competition Robot

...content...
```

### Field reference

| Field | Required | Values | What it does |
|---|---|---|---|
| `id` | ✅ | unique kebab-case | Stable citation handle. Never changes even if the file moves. |
| `title` | ✅ | text | Shown in citations. |
| `domain` | ✅ | `mechanical`, `electrical`, `java`, `python`, `autonomous`, `vision`, `cad`, `scouting`, `competition`, `training`, `process`, `external` | Routes to the right knowledge module (Section 11). |
| `season` | ✅ | year, or `evergreen` | Drives staleness warnings. `evergreen` for things that don't change (e.g. "what is a PID loop"). |
| `status` | ✅ | `current`, `archival`, `draft`, `deprecated` | `draft` content is retrieved but flagged as unreviewed. `deprecated` is retrieved only with an explicit warning. |
| `last_verified` | ✅ | `YYYY-MM-DD` | The single most important field for trust. Old = warn. |
| `verified_by` | ✅ | name | Accountability. |
| `reviewed_by` | if gated | mentor name | Required for any file with a `mentor_gate`. |
| `mentor_gate` | ✅ | `none`, `electrical`, `competition`, `modification`, `autonomous` | **Triggers the gate wrapper in code.** This is the field that makes Section 3.6 layer 2 work. |
| `confidence` | ✅ | `high`, `medium`, `low` | `high` = measured/verified on our robot. `medium` = derived or from official docs. `low` = inferred, or from a Tier 4–5 source. |
| `sources` | ✅ | list of source IDs from `tools/sources/` | Provenance. Every claim traceable to a scored source. |
| `tags` | recommended | list | Improves retrieval. |
| `supersedes` | optional | file id | Points at what this replaces. |
| `hardware_specific` | optional | `true`/`false` | Triggers the hardware-mismatch warning (Section 14). |

### Why this pays for itself immediately

Because the agent can now do things **without needing to be smart**:

```
if doc.mentor_gate != "none":        → wrap answer in the gate banner
if doc.season < current_season:      → prepend staleness warning
if doc.status == "draft":            → label "unreviewed draft"
if doc.confidence == "low":          → present as "one approach, unverified"
if doc.last_verified > 12 mo ago:    → "this hasn't been verified in over a year"
if doc.hardware_specific:            → append hardware-mismatch warning
```

Six safety behaviors, all deterministic, all testable, none dependent on the language model
choosing to behave. **This is the single highest-leverage design decision in the whole
blueprint.** Do not skip the front-matter.

The included indexer parses exactly these fields — run
`python3 frc-agent.py index` and it reports any file missing required front-matter.

---

## 8.5 Article structure

Beyond front-matter, keep a consistent body structure. Retrieval works on chunks of text, and
consistent structure means consistent, high-quality chunks.

```markdown
# Title (matches front-matter title)

## Summary
Two or three sentences. What this document tells you. Written so that this
paragraph alone is a useful answer — because it is often the only part retrieved.

## Context
When you need this. What robot/season/subsystem it applies to.

## Content
The actual knowledge. Use tables for data, numbered lists for procedures,
and code blocks for code.

## Constants / data
Tables with units and derivations (Section 7.6).

## Safety notes
⚠️ Anything that could hurt a person or a mechanism. Always its own heading so
retrieval can find it.

## Related
Links to other knowledge-base files by id.

## History
| Date | Change | By |
```

**The `## Summary` heading is the highest-value convention here.** Write it as if it's the only
thing the agent will find, because sometimes it is.

### Chunking, in one paragraph

Your agent doesn't read whole files — it reads pieces ("chunks") and picks the best matches.
Good chunks are 200–500 words, self-contained, and start with a heading that says what they're
about. This is why one-topic-per-file and clear headings matter: they produce chunks that make
sense in isolation. A 3,000-word file with no headings chunks into meaningless fragments, and
your agent will cite it badly.

---

## 8.6 How content gets in — the intake pipeline

```
   ┌───────────────────┐
   │  Where knowledge  │
   │  comes from       │
   └─────────┬─────────┘
             │
   ┌─────────┴──────────────────────────────────────┐
   │                                                │
   ▼                                                ▼
 TEAM-ORIGINATED                            EXTERNAL SOURCE
 (a student wrote it)                       (Section 4 found it)
   │                                                │
   ▼                                                ▼
 Use a template                            Score it (§5 + §6)
 from ../templates/                                 │
   │                                          ┌─────┴─────┐
   ▼                                          ▼           ▼
 Fill front-matter                         PASS         FAIL
   │                                          │           │
   ▼                                          ▼           ▼
 Write content                       Create metadata   Record in
   │                                 card (§9)        REJECTED.md
   ▼                                          │        with reason
 Self-review against                          ▼            │
 the checklist (8.7)                 Write a NOTES file    ✗ STOP
   │                                 in 12-external-
   ▼                                 knowledge/, cite
 Pull request                        the source id
   │                                          │
   ▼                                          ▼
 Peer review ────────────────────────── Pull request
   │                                          │
   ▼                                          │
 Mentor review IF gated ◄──────────────────────┘
   │
   ▼
 Merge  →  Re-run the indexer  →  Agent can now answer
```

Two rules that keep this from rotting:

1. **Everything enters through a pull request.** No direct pushes to the knowledge base. This
   gives you review, history, and a natural place for the mentor gate.
2. **You never copy external content wholesale.** You write your *own* notes file that cites
   the external source id. This keeps licensing clean, forces understanding, and means your
   knowledge base is genuinely yours.

---

## 8.7 The pre-merge checklist

Put this in `.github/pull_request_template.md` for the knowledge base:

```markdown
- [ ] Front-matter complete, all required fields present
- [ ] `season` correct (or `evergreen` if genuinely timeless)
- [ ] `last_verified` is today and I actually verified it
- [ ] `mentor_gate` set correctly (electrical? competition? autonomous? modification?)
- [ ] `confidence` honest (high = I measured it on our robot)
- [ ] `sources` lists real source ids that exist in tools/sources/
- [ ] `## Summary` written so it's useful alone
- [ ] Every constant has units and a derivation
- [ ] `## Safety notes` present if there is any physical risk
- [ ] No secrets, no personal data, no copied external content
- [ ] Mentor review requested if gated
- [ ] `python3 frc-agent.py index` runs clean
```

---

## 8.8 Keeping it alive

A knowledge base rots faster than code, because nothing breaks when it goes stale — it just
quietly starts lying.

| Rhythm | What happens | Who |
|---|---|---|
| **Every build day** | 20 min: anything learned today gets written down | Whole team |
| **Weekly during season** | Review the query log for "I don't know" answers → those are your gaps | KB lead |
| **Weekly during season** | Mentor reviews the gate log | Mentor |
| **After every event** | Competition log written before leaving the venue | Drive team + leads |
| **After every failure** | Failure log entry same day | Whoever fixed it |
| **Monthly offseason** | Re-verify `last_verified` on high-traffic docs | KB lead |
| **At kickoff** | Bump `season`; mark last year's robot docs `archival`; re-score every external source | Whole team |
| **End of season** | Retro notes; documentation audit (§7.11); safety re-score (§6.15) | Whole team |

### The staleness sweep

One command tells you what needs attention:

```bash
cd docs/frc-ai-agent/tools
python3 frc-agent.py stale --months 12
```

It lists every file whose `last_verified` is older than the threshold. Work the list. Anything
you can't verify gets `status: archival` — which is honest and better than leaving it looking
current.

### Assign an owner

**Every folder needs a named owner** — a student, with a backup. Put it in the folder's README.
Unowned folders rot. This is also excellent leadership experience for students who aren't the
best programmer but are organized, and those students are frequently the most valuable people
on a team.

---

## 8.9 A realistic first-week knowledge base

Don't build all 13 folders' worth of content. Build these nine files:

| File | Why first |
|---|---|
| `02-electrical/hardware-map.md` | Highest value, answers the most questions, prevents the worst mistakes |
| `02-electrical/can-map.md` | Same |
| `03-programming-java/standards/coding-standard.md` | Makes review possible |
| `03-programming-java/subsystems/<your-main-subsystem>.md` | Proves the subsystem template works |
| `09-competition-operations/checklists/pre-match.md` | Immediately used, immediately valued |
| `09-competition-operations/change-control.md` | Your safety policy, needed before your first event |
| `09-competition-operations/mentor-gates.md` | The gate policy the agent enforces |
| `10-training/programming/learning-path.md` | Onboarding starts working |
| `12-external-knowledge/official/wpilib-docs-notes.md` | Your first external source, properly cited |

Nine files. One week of 20-minute sessions. Then run the indexer and ask it a question — and
watch a student's face when it answers with a citation to a document they wrote. That moment is
what gets the rest of the team to participate.

---

## 8.10 Check your understanding

1. Why is the knowledge base organized by domain instead of by season?
2. Name three agent behaviors that happen automatically because of front-matter, without the
   language model deciding anything.
3. Why does external content get its own quarantined folder instead of being filed by topic?
4. A student wants to copy a great explanation from another team's README into your knowledge
   base. What's the correct process, and why not just paste it?
5. Which nine files would you write first for *your* team, and who owns each?

---

[← Section 7](07-documentation-requirements.md) | [Index](../README.md) | [Next: Section 9 — Repository Metadata →](09-metadata.md)
