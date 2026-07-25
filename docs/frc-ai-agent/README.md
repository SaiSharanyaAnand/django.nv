# Build an FRC Robotics AI Agent — Complete Blueprint

**Audience:** a motivated high-school student (about 16) with basic programming experience.
**Goal:** build an AI assistant that remembers everything your FRC team knows — code, CAD,
wiring, autonomous routines, scouting, and hard-won lessons — and that is *safe enough to
trust during build season and at competition*.

You do not need to have built an AI agent before. This blueprint starts at zero.

---

## What you are actually building

Not a chatbot that makes things up. You are building a **librarian with a safety officer
standing behind it.**

```
        ┌──────────────────────────────────────────────────────────┐
        │  YOUR TEAM'S AI AGENT                                    │
        │                                                          │
        │   Student asks: "What CAN ID is the left front drive?"    │
        │            │                                             │
        │            ▼                                             │
        │   1. SEARCH the team knowledge base (not the internet)    │
        │   2. FIND the actual wiring document                      │
        │   3. CHECK the safety rules before answering              │
        │   4. ANSWER with the source file quoted                   │
        │   5. SAY "I don't know" when the file doesn't exist       │
        └──────────────────────────────────────────────────────────┘
```

Three ideas hold the whole design together. If you remember nothing else, remember these:

1. **Cite or shut up.** Every technical claim comes with a source the student can open.
   No source, no answer.
2. **The agent advises; humans authorize.** Nothing gets energized, deployed, or bolted on
   because an AI said so. A mentor signs off on the dangerous categories, every time.
3. **Trust is earned per source, not assumed.** Every repository, PDF, and notebook entry
   is scored before it enters the knowledge base. Failing safety = rejected, no appeal.

---

## Read in this order

| # | Section | What you get out of it | Time |
|---|---------|------------------------|------|
| — | You are here | Map of the blueprint | 10 min |
| 1 | [The Big Picture](sections/01-big-picture.md) | Why teams lose knowledge every June, and what an agent preserves | 25 min |
| 2 | [Define the Agent's Jobs](sections/02-agent-jobs.md) | The full question catalog the agent must handle | 40 min |
| 3 | [Never Blindly Trust the Internet](sections/03-trust-and-safety-rules.md) | Bad-repo risks + the hard safety rules | 35 min |
| 4 | [Finding Repositories](sections/04-finding-repositories.md) | A beginner process for locating good sources | 45 min |
| 5 | [Repository Quality Scoring](sections/05-quality-scoring.md) | 8-dimension 1–5 rubric with examples | 40 min |
| 6 | [Safety Scoring](sections/06-safety-scoring.md) | 10 weighted safety checks + hard rejection gates | 40 min |
| 7 | [Documentation Requirements](sections/07-documentation-requirements.md) | The 8 documents every source must have + templates | 35 min |
| 8 | [Build the Knowledge Base](sections/08-knowledge-base.md) | Folder structure, naming, file front-matter | 30 min |
| 9 | [Repository Metadata](sections/09-metadata.md) | The metadata card for every source | 25 min |
| 10 | [Agent Architecture (RAG)](sections/10-architecture.md) | What RAG is, and the full pipeline with diagrams | 50 min |
| 11 | [Knowledge Modules](sections/11-knowledge-modules.md) | 9 expert modules and their rules | 45 min |
| 12 | [Scouting Engine](sections/12-scouting-engine.md) | Data models, analytics, pick lists, human limits | 45 min |
| 13 | [Security and Trust](sections/13-security.md) | Cybersecurity framework + audit trails | 40 min |
| 14 | [Guardrails](sections/14-guardrails.md) | The answer contract the agent can never break | 35 min |
| 15 | [Implementation Roadmap](sections/15-roadmap.md) | 10 phases, week by week, with success criteria | 45 min |
| — | [Glossary](GLOSSARY.md) | Every acronym in plain English | reference |
| — | [Maintenance Guide](MAINTENANCE.md) | Keeping it alive across seasons | reference |

**In a hurry?** Read Section 1, Section 3, and Section 15. That is enough to start Phase 1
this week. Come back for the rest.

---

## What is already in this folder

This is not just reading material. The scaffold is real and ready to fill in.

```
docs/frc-ai-agent/
├── README.md                 ← you are here
├── GLOSSARY.md
├── MAINTENANCE.md
├── sections/                 ← the 15-section blueprint
├── templates/                ← copy-paste templates (Sections 7 & 9)
│   ├── SOURCE_METADATA.template.yaml
│   ├── REPO_README.template.md
│   ├── ARCHITECTURE.template.md
│   ├── HARDWARE_MAP.template.md
│   ├── CAN_MAP.template.md
│   ├── SUBSYSTEM.template.md
│   ├── TROUBLESHOOTING.template.md
│   ├── CHANGELOG.template.md
│   ├── TRAINING_GUIDE.template.md
│   ├── MENTOR_REVIEW.template.md
│   └── KB_ARTICLE.template.md
├── knowledge-base/           ← Section 8 structure, empty and waiting
│   ├── 01-mechanical/ ... 13-decisions/, 99-audit/
└── tools/                    ← runnable Python, zero dependencies
    ├── frc-agent.py          ← the command-line entry point
    ├── frcagent/             ← validator, scorer, indexer
    └── sources/              ← example source metadata cards
```

### Try the tools right now

Python 3.9+ and nothing else. No `pip install`, no API key, no internet.

```bash
cd docs/frc-ai-agent/tools

# 1. Check that every source metadata card is complete and legal
python3 frc-agent.py validate

# 2. Score the sources and see which ones are approved or rejected
python3 frc-agent.py score

# 3. Build a searchable index of the knowledge base
python3 frc-agent.py index

# 4. Ask a question and get an answer with citations
python3 frc-agent.py ask "what current limit for the intake motor"
```

Step 4 is a **retrieval** demo, not a language model: it finds and quotes your files. That
is deliberate. Get retrieval and citations right *first*; plugging in an LLM (Section 10,
Phase 6) is the last and easiest step. A retrieval layer you trust plus a mediocre model
beats a brilliant model guessing.

---

## The five rules that never bend

Print these. Tape them above the programming laptop.

> **RULE 1 — CITE.** Every technical claim names a file, page, or repo path. Unsourced
> claims are labeled `UNVERIFIED` or not made at all.
>
> **RULE 2 — NEVER ASSUME.** Not the game rules. Not which motor is on the robot. Not
> whether a design is legal. Not the CAN IDs. Ask or refuse.
>
> **RULE 3 — MENTOR GATES ARE ABSOLUTE.** Electrical work, competition-critical calls,
> robot modifications, and autonomous deployment require a named human sign-off.
>
> **RULE 4 — TEST BEFORE DEPLOY.** Simulation, then bench with the mechanism unloaded and
> safed, then robot on blocks, then the field. Never skip a rung.
>
> **RULE 5 — THE AGENT IS A DRAFT, NOT A DECISION.** It writes the first version of the
> answer. Humans own the last version.

---

## How this blueprint treats external sources

You will notice that this guide names very few specific URLs, and every list of
repositories is labeled *candidate — verify before trusting*. That is not laziness. It is
the blueprint practicing what it preaches:

- Links rot. Repos get abandoned, renamed, and deleted. A hardcoded "approved list" in a
  document written in one season is stale by the next.
- The skill that matters is **evaluating** a source, not receiving a list of them.
  Sections 4, 5, and 6 teach the skill.
- Anything this guide asserted about a specific repo's license, quality, or maintenance
  status would itself be an unverified claim — exactly what Rule 1 forbids.

So: the guide teaches you to fish, gives you the fishing spots most teams start from, and
requires you to check the water before you drink.

---

## Success criteria for the whole project

You are done with v1 when a student who joined the team three weeks ago can:

1. Ask "how do I add a new subsystem in Java?" and get a working answer with a citation to
   your team's own code.
2. Ask "what are the CAN IDs on last year's drivetrain?" and get either the real table or
   an honest "that document doesn't exist yet."
3. Ask "can I plug this motor in?" and be told to get a mentor — not be given instructions.
4. Ask "who should we pick 3rd?" and get a data summary that explicitly says the human
   scouts and drive team make the call.

If all four work, you have replaced a filing cabinet nobody opened with something students
actually use — and you did it without building something that can hurt a person or a robot.
