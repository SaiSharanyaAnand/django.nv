---
id: <domain>-troubleshooting-<topic>
title: Troubleshooting — <Topic>
domain: electrical          # or java / python / autonomous / vision / mechanical
season: evergreen           # troubleshooting trees are often season-independent
status: current
last_verified: YYYY-MM-DD
verified_by: <name>
reviewed_by: <mentor name>  # required for electrical
mentor_gate: electrical     # set appropriately, or none
confidence: high
sources: [team-repo-2026, official-frc-control-system]
tags: [troubleshooting, diagnosis]
---

# Troubleshooting — \<Topic\>

<!-- TEMPLATE: see ../sections/07-documentation-requirements.md §7.7
     Format: SYMPTOM -> DECISION TREE. Not prose. Diagnosis is a tree, so write a tree.
     RULE: every fault that costs more than 15 minutes gets an entry before the day ends. -->

## Summary

<!-- Which symptoms this document covers. -->

⚠️ **MENTOR REQUIRED** for any diagnosis involving wiring, connectors, or powered hardware.
Delete this line if the topic is purely software.

---

## Entry: \<symptom as a student would describe it\>

<!-- The symptom line is the search key. Write it the way someone would actually say it,
     not the way an engineer would classify it. -->

**Symptom:** "\<e.g. one motor doesn't respond but the others do\>"

**How often we've seen this:** \<count\> · **Last occurrence:** YYYY-MM-DD

### Likely causes, ordered by probability × ease of checking

| # | Cause | Probability | How hard to check |
|---|---|---|---|
| 1 | | high | easy |
| 2 | | | |

### Diagnostic tree

```
START: <symptom>

 1. <first check — cheapest and safest first>
    ├─ YES → <what this rules out> → go to 2
    └─ NO  → <conclusion or next branch>
             ⚠️ MENTOR REQUIRED if this involves wiring

 2. <second check>
    ├─ YES → ...
    └─ NO  → ...

 3. ...
```

<!-- Worked example of the format, from §7.7:

SYMPTOM: One motor doesn't respond, others do

 1. Does the device appear in the vendor's configuration tool?
    ├─ NO  → CAN or power problem
    │        ├─ Are devices AFTER it in the chain also missing?
    │        │   ├─ YES → break in the CAN chain at/near this device
    │        │   └─ NO  → this device specifically: power, or its own CAN wiring
    │        └─ ⚠️ MENTOR REQUIRED for any wiring inspection
    └─ YES → device is alive; problem is ID, config, or code
             ├─ Does its ID match the CAN map? → fix mismatch
             ├─ Is another device using the same ID? → duplicate ID
             ├─ Does the controller report faults? → read them
             └─ Is code actually commanding it? → add telemetry, check in sim
-->

### Resolution

**What fixed it:**

**How long it took:**

### Prevention

<!-- The most valuable field. What change stops this from recurring? -->

### Occurrence history

| Date | Context | Root cause | Fix | Time lost | By |
|---|---|---|---|---|---|
| | | | | | |

---

## Entry: \<next symptom\>

<!-- Repeat the structure. Ten entries and this becomes the most-used document your
     team owns. -->

---

## Quick reference card

<!-- One-page version for the pit. Print it. -->

| Symptom | First thing to check | Doc section |
|---|---|---|
| | | |

---

## Related

- [Hardware map](../hardware-map.md)
- [CAN map](../can-map.md)
- Failure logs: `../failures/`

## History

| Date | Change | By |
|---|---|---|
| | | |
