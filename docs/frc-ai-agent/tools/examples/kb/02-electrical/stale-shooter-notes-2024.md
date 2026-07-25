---
id: demo-elec-shooter-2024
title: Shooter Wiring Notes — 2024 Robot (ARCHIVAL)
domain: electrical
season: 2024
status: archival
last_verified: 2024-04-10
verified_by: Former Student
reviewed_by: M. Mentor
mentor_gate: electrical
confidence: medium
sources: [team0000-robot2024]
tags: [shooter, wiring, archival, current-limit]
hardware_specific: true
---

# Shooter Wiring Notes — 2024 Robot (ARCHIVAL)

> ⚠️ **DEMO CONTENT, deliberately stale.** This file exists so you can see the staleness
> machinery work: ask the agent about the shooter and watch the warnings appear, and watch this
> rank below current-season content.

## Summary

The 2024 robot's shooter used two motors on CAN IDs 21 and 22 with a 40 A supply current limit.
**Those IDs were reassigned to steer motors in 2026** — see the current CAN map. This document
is historical record only.

## Content

| Device | CAN ID (2024) | Breaker | Current limit |
|---|---|---|---|
| Shooter left | 21 | 40 A | 40 A supply |
| Shooter right | 22 | 40 A | 40 A supply |

The 40 A limit was chosen because the flywheel spin-up drew close to 38 A and we wanted
headroom. Spin-up took roughly 1.2 s from rest.

## Safety notes

⚠️ **These CAN IDs are no longer valid.** IDs 21 and 22 now belong to steer motors. Using this
document to configure a device today would create a duplicate ID.
⚠️ Electrical work requires a mentor.

## Related

- `02-electrical/can-map.md` — the current, authoritative allocation

## History

| Date | Change | By |
|---|---|---|
| 2026-01-15 | Marked archival; IDs reassigned | A. Student |
| 2024-04-10 | Last verified on the 2024 robot | Former Student |
