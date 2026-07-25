---
id: training-<subteam>-path
title: Training Path — <Subteam>
domain: training
season: evergreen
status: current
last_verified: YYYY-MM-DD
verified_by: <name>
mentor_gate: none
confidence: high
sources: [team-repo-2026, official-wpilib-docs]
tags: [training, onboarding, learning-path]
---

# Training Path — \<Subteam\>

<!-- TEMPLATE: see ../sections/07-documentation-requirements.md §7.9
     This converts a senior's teaching ability into a durable asset.
     It also serves MENTOR retention - mentors turn over too. -->

## Summary

<!-- Who this is for and what they'll be able to do at the end. -->

---

## Prerequisites — honestly stated

| You need | How much |
|---|---|
| | |

**You do NOT need:** \<list what people wrongly think they need — this reduces the barrier\>

---

## Safety first — required before touching the robot

☐ Shop safety training completed — mentor: \_\_\_\_\_\_ date: \_\_\_\_\_\_
☐ Robot safety rules read and understood — mentor: \_\_\_\_\_\_ date: \_\_\_\_\_\_
☐ Knows where the E-stop is and when to use it
☐ Understands: **never energize anything without a mentor present**
☐ Understands the test ladder: sim → bench → blocks → floor → full

**Student signature:** \_\_\_\_\_\_\_\_\_\_ **Mentor signature:** \_\_\_\_\_\_\_\_\_\_

---

## Environment setup

<!-- Step by step, and TESTED BY AN ACTUAL BEGINNER FOLLOWING IT.
     If a beginner can't follow it without help, it's wrong. -->

1.
2.
3.

**You're done when:** \<a concrete verifiable thing, e.g. "`./gradlew build` succeeds"\>

**If it doesn't work:** \<who to ask, common problems\>

---

## The learning path

<!-- Each stage: goal, reading, hands-on exercise, and a "you're done when" check.
     Note stage 10 - teaching the next student is what proves the knowledge transferred. -->

| Stage | Goal | Read | Exercise | You're done when |
|---|---|---|---|---|
| 0 | Safety | team safety docs | — | Mentor signed off above |
| 1 | Tools | setup section above | Install, clone, build | Code builds on your laptop |
| 2 | Simulation | \<link\> | Run last year's code in sim and drive it | You drove a robot that doesn't exist |
| 3 | Read code | \<link\> | Trace one button press: binding → command → subsystem → motor | You can explain the whole path out loud |
| 4 | Modify | \<link\> | Change a constant in sim, predict the effect first | Your prediction was right |
| 5 | Build | \<link\> | Write a new command for an existing subsystem | Works in sim, reviewed by a student lead |
| 6 | Subsystem | \<link\> | Add a subsystem for a simple mechanism | Passes review **including current + soft limits** |
| 7 | Hardware | \<link\> | With a mentor, bench-test your mechanism | Followed the test ladder, logged results |
| 8 | Autonomous | \<link\> | Write and validate a simple auto | Validation table complete |
| 9 | Contribute | \<link\> | Fix a real issue via pull request | Merged after review |
| 10 | **Teach** | this document | Onboard the next new student | **They reach stage 5** |

> **Stage 10 is the important one.** A student who has taught the material has actually
> preserved it. That plus the knowledge base is how a team beats graduation.

---

## Exercises

### Exercise 1: \<name\>

**Goal:**
**Setup:**
**Steps:**
**Success looks like:**
**Stuck? Try:**

---

## Common mistakes we see every year

<!-- ENORMOUSLY valuable and almost never written down. -->

| Mistake | Why it happens | What to do instead |
|---|---|---|
| | | |

---

## Our team's jargon

| We say | It means |
|---|---|
| | |

<!-- This doubles as the agent's synonym file (§10.3). Keep it updated. -->

---

## Who to ask

| Topic | Person | How to reach them |
|---|---|---|
| | | |

**Or ask the agent** — it will cite the document and tell you if nobody has written it down
yet. If it says "I don't know," that's a real gap. Tell the docs lead.

---

## History

| Date | Change | By |
|---|---|---|
| | | |
