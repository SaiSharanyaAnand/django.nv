# 01 — Mechanical

[← Knowledge base](../README.md)

> Default gate: `modification` for anything about changing the robot.

Mechanisms, design reasoning, fabrication, and failure history.

| Subfolder | Contents |
|---|---|
| `drivetrain/` `intake/` `shooter/` `climber/` `elevator/` `arm/` `bumpers/` | One subsystem doc per mechanism per season. Use `SUBSYSTEM.template.md`. |
| `standards/` | Materials, fasteners, shop conventions. |
| `failures/` | **Every mechanical failure**: what, when, root cause, fix, prevention. |

**The most valuable content here is the `## Why this design` section and the constants table
with derivations.** CAD files record *what*. They almost never record *what we tried that
failed* — and that is the expensive half.

Naming: `failure-YYYY-MM-DD-short-description.md`

---

**Owner:** \_\_\_\_\_\_ · **Backup:** \_\_\_\_\_\_ · **Mentor:** \_\_\_\_\_\_

Use [`KB_ARTICLE.template.md`](../../templates/KB_ARTICLE.template.md) for every new file.
