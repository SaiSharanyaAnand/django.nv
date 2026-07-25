---
id: demo-change-control
title: Change Control Policy — DEMO (fictional team)
domain: competition
season: evergreen
status: current
last_verified: 2026-01-10
verified_by: M. Mentor
reviewed_by: M. Mentor
mentor_gate: competition
confidence: high
sources: []
tags: [change-control, deploy, competition, policy, rollback]
---

# Change Control Policy — DEMO (fictional team)

> ⚠️ **DEMO CONTENT.** Write your own version of this before your first event.

## Summary

Who may change robot code at an event, when, and with what approval. **The agent never
authorizes a deploy** — it quotes this policy and names the approver.

## In the shop (normal build season)

- Any programmer may deploy to the practice robot.
- Deploys to the competition robot require a student lead present.
- Any change to a **safety constant** (current limit, soft limit, interlock) requires a
  programming mentor's review, whatever the setting.

## At an event

**Every code deploy requires all four:**

1. A named **mentor** approves.
2. A named **student lead** approves.
3. A **git tag** on the known-good build *before* the change.
4. A **changelog entry** describing the change and how it was tested.

**Never deploy in the last 10 minutes before a match.** If a change isn't ready, play the
known-good build. A working robot scoring 20 beats a broken robot that might have scored 30.

## Rollback

```bash
git checkout <known-good-tag>
./gradlew deploy
```

The known-good tag is recorded in the changelog for every event. Tag before you change, not
after you break it.

## Autonomous changes

Autonomous changes at an event require, additionally, that the routine's validation table be
updated with whatever evidence exists, and the mentor must see it. An unvalidated auto stays
out of the chooser's default slot.

## What the agent does

The agent will:
- quote this policy,
- state the risk of the proposed change,
- name the known-good fallback tag,
- and recommend an option, clearly labeled as a recommendation.

The agent will **not**:
- authorize the deploy,
- decide whether to play or fix,
- or override a mentor's call.

## Safety notes

⚠️ Time pressure plus adrenaline equals bad decisions. That is exactly why this policy exists
and why it does not bend when you are on deck.

## Related

- `09-competition-operations/roles.md`
- `09-competition-operations/mentor-gates.md`

## History

| Date | Change | By |
|---|---|---|
| 2026-01-10 | Added the 10-minute rule after 2025 district 2 | M. Mentor |
