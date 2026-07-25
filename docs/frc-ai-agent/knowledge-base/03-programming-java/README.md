# 03 — Programming: Java / WPILib

[← Knowledge base](../README.md)

| Subfolder | Contents |
|---|---|
| `getting-started/` | Environment setup, first build, first deploy. |
| `command-based/` | Subsystems, commands, the scheduler, bindings, requirements. |
| `subsystems/` | One doc per subsystem: control approach, constants, tuning, failures. |
| `constants/` | **Annotated constants with derivations.** Where every number came from. |
| `patterns/` | Team-approved patterns (and anti-patterns). |
| `libraries/` | WPILib + vendor library notes, with versions. |
| `standards/` | The team coding standard. Makes review possible. |

**Hard rules to encode in the standard:**
- CAN IDs are defined in exactly one place, and it matches `02-electrical/can-map.md`.
- Constant names carry units (`kMaxHeightMeters`, not `kMaxHeight`).
- Every motor gets a current limit. Every limited-travel mechanism gets soft limits.
- Never state a constant value in documentation without its derivation.

---

**Owner:** \_\_\_\_\_\_ · **Backup:** \_\_\_\_\_\_ · **Mentor:** \_\_\_\_\_\_

Use [`KB_ARTICLE.template.md`](../../templates/KB_ARTICLE.template.md) for every new file.
