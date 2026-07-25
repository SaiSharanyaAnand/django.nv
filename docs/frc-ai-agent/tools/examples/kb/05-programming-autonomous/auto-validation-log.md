---
id: demo-auto-validation-log
title: Autonomous Validation Log — DEMO Robot (fictional)
domain: autonomous
season: 2026
status: current
last_verified: 2026-02-20
verified_by: R. Osei
reviewed_by: M. Mentor
mentor_gate: autonomous
confidence: high
sources: [official-wpilib-docs]
tags: [autonomous, validation, pathplanner, chooser]
---

# Autonomous Validation Log — DEMO Robot (fictional)

> ⚠️ **DEMO CONTENT.** Invented values.

## Summary

Validation evidence for every autonomous routine. **A routine is not a candidate for the
competition default until every row has evidence and a mentor has signed off.** A proven
1-piece beats an unproven 3-piece on expected points, every time.

## Routine: `oneSafe` — STATUS: validated, current default

| Check | Evidence | Status |
|---|---|---|
| Runs in simulation without error | sim log 2026-02-10 | ✅ |
| Path stays inside field bounds in sim | telemetry screenshot | ✅ |
| Every step has a timeout | code review, R. Osei | ✅ |
| Pose reset at start verified | log shows initial pose (1.42, 5.55, 0°) | ✅ |
| Robot on blocks: sequence order correct | video 2026-02-12 | ✅ |
| On-field dry run at reduced speed | video + log 2026-02-14 | ✅ |
| Full speed: 5 consecutive successes | 14 runs, 14 successes | ✅ |
| Handles missed game piece | test note: skips and parks | ✅ |
| Handles ±5 cm / ±3° start error | tested both extremes, still scores | ✅ |
| Fallback auto exists and is tested | `doNothing` | ✅ |
| Mentor sign-off | M. Mentor, 2026-02-15 | ✅ |

**Success rate:** 14/14 (100%). **Expected points:** 5.

## Routine: `threePieceSource` — STATUS: experimental, NOT a candidate for default

| Check | Evidence | Status |
|---|---|---|
| Runs in simulation without error | sim log 2026-02-18 | ✅ |
| Path stays inside field bounds in sim | telemetry screenshot | ✅ |
| Every step has a timeout | code review, R. Osei | ✅ |
| Pose reset at start verified | log 2026-02-18 | ✅ |
| Robot on blocks: sequence order correct | video 2026-02-19 | ✅ |
| On-field dry run at reduced speed | video 2026-02-20 | ✅ |
| Full speed: 5 consecutive successes | 6 runs, 3 successes | ❌ |
| Handles missed game piece | not tested | ❌ |
| Handles ±5 cm / ±3° start error | not tested | ❌ |
| Fallback auto exists and is tested | `oneSafe` | ✅ |
| Mentor sign-off | — | ❌ |

**Success rate:** 3/6 (50%). **Expected points:** 0.5 × 14 = 7, but variance is high and two
failures ended with the robot stopped in the wrong zone.

**Failure causes observed:** run 2 — missed the second piece and the sequence stalled waiting
for the beam break (timeout worked, but the routine did nothing after). Run 5 — start pose was
~8 cm off and the first path clipped the field element.

**What must happen before this is a candidate:** add explicit missed-piece handling, test
start-pose robustness, then get 5 consecutive full-speed successes.

## Safety notes

⚠️ Autonomous moves 125 lb of robot with nobody's hand on a joystick. Every routine needs
bounds, timeouts, and a tested fallback.
⚠️ Never promote a routine to default without mentor sign-off. This is a hard gate.

## Related

- `05-programming-autonomous/routines/`

## History

| Date | Change | By |
|---|---|---|
| 2026-02-20 | threePieceSource dry run logged, still 3/6 | R. Osei |
| 2026-02-15 | oneSafe validated and promoted to default | M. Mentor |
