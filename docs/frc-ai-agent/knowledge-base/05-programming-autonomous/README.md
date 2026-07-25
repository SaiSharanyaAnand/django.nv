# 05 — Programming: Autonomous

[← Knowledge base](../README.md)

> Default gate: `autonomous` for anything about deploying or defaulting a routine.

Autonomous is the highest-risk software on the robot: 125 pounds moving on its own, at speed,
with humans nearby.

| Subfolder | Contents |
|---|---|
| `concepts/` | Odometry, pose, kinematics, trajectories, motion profiling. |
| `pathplanner/` | Setup **with an explicit version statement**, team conventions. |
| `routines/` | One doc per routine: what it does, start position, assumptions, tuning. |
| `validation/` | **`auto-validation-log.md` — required before any routine becomes a default.** |
| `tuning/` | Tuning notes and history. |

**The validation table** (Section 6.6) has 11 rows. No blank rows, no competition default. A
proven 1-piece auto beats an unproven 3-piece on expected points, every time.

**Always document:** the starting position, whether odometry is reset at start, what happens
if a game piece is missed, and what happens if vision is unavailable.

---

**Owner:** \_\_\_\_\_\_ · **Backup:** \_\_\_\_\_\_ · **Mentor:** \_\_\_\_\_\_

Use [`KB_ARTICLE.template.md`](../../templates/KB_ARTICLE.template.md) for every new file.
