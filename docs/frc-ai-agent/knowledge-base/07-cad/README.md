# 07 — CAD & Design

[← Knowledge base](../README.md)

> Default gate: `modification` for design changes.
> ⚠️ The agent **cannot see your CAD model.** What makes a CAD source valuable to the agent is
> the accompanying *text*: dimensions, ratios, constraints, and reasoning.

| Subfolder | Contents |
|---|---|
| `standards/` | Naming, part numbering, assembly structure, tolerances and fits. |
| `standard-parts/` | COTS parts you standardize on (hex sizes, bearings, gearboxes). |
| `calculations/` | How to size a mechanism. Show formulas and inputs, never just outputs. |
| `manufacturing/` | **What your shop can actually make.** Design for the tooling you have. |
| `weight-budget/` | Tracked weight budget. |
| `designs/` | Per-subsystem design docs, with links to the CAD. |

**Index the reasoning, not the geometry.** A repo with beautiful CAD and no writeup is worth
very little to your agent. A half-page design doc explaining "1:64 chosen to give 90°/s at a
40 A limit; hard stop at 112° to clear the bumper when the elevator is retracted" is worth an
enormous amount.

---

**Owner:** \_\_\_\_\_\_ · **Backup:** \_\_\_\_\_\_ · **Mentor:** \_\_\_\_\_\_

Use [`KB_ARTICLE.template.md`](../../templates/KB_ARTICLE.template.md) for every new file.
