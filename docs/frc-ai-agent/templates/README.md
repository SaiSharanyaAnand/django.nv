# Templates

[← Index](../README.md)

Copy these, don't start from a blank page. Blank-page paralysis is the #1 reason team
documentation never gets written.

| Template | Use it for | Section |
|---|---|---|
| [`SOURCE_METADATA.template.yaml`](SOURCE_METADATA.template.yaml) | Every external or internal source you evaluate. Goes in `tools/sources/`. | [§9](../sections/09-metadata.md) |
| [`KB_ARTICLE.template.md`](KB_ARTICLE.template.md) | Any new knowledge-base file. **Front-matter is required** — it drives every automatic safety behavior. | [§8.4](../sections/08-knowledge-base.md) |
| [`REPO_README.template.md`](REPO_README.template.md) | Your robot code repository's README. | [§7.2](../sections/07-documentation-requirements.md) |
| [`ARCHITECTURE.template.md`](ARCHITECTURE.template.md) | How the code fits together, data flow, conventions, interlocks. | [§7.3](../sections/07-documentation-requirements.md) |
| [`HARDWARE_MAP.template.md`](HARDWARE_MAP.template.md) | **Write this first.** Every device: ID, port, breaker, gauge, location. | [§7.4](../sections/07-documentation-requirements.md) |
| [`CAN_MAP.template.md`](CAN_MAP.template.md) | **Write this second.** ID allocation + physical bus order + termination. | [§7.5](../sections/07-documentation-requirements.md) |
| [`SUBSYSTEM.template.md`](SUBSYSTEM.template.md) | One per mechanism. **The constants-with-derivations table is the whole point.** | [§7.6](../sections/07-documentation-requirements.md) |
| [`TROUBLESHOOTING.template.md`](TROUBLESHOOTING.template.md) | Symptom → decision tree. Every fault costing >15 min gets an entry. | [§7.7](../sections/07-documentation-requirements.md) |
| [`CHANGELOG.template.md`](CHANGELOG.template.md) | Curated change history with test evidence. Your rollback tool at events. | [§7.8](../sections/07-documentation-requirements.md) |
| [`TRAINING_GUIDE.template.md`](TRAINING_GUIDE.template.md) | The onboarding learning path, ending with "teach the next student." | [§7.9](../sections/07-documentation-requirements.md) |
| [`MENTOR_REVIEW.template.md`](MENTOR_REVIEW.template.md) | The weekly 15-minute audit review. Log every one, even the empty ones. | [§13.6](../sections/13-security.md) |

---

## Write them in this order

Highest value per hour of effort:

```
1. HARDWARE_MAP        ← one evening, changes everything
2. CAN_MAP             ← one evening
3. SUBSYSTEM (×n)      ← the constants table is where knowledge is saved
4. TROUBLESHOOTING     ← grows from real incidents
5. TRAINING_GUIDE      ← makes onboarding work
6. REPO_README         ← quick once the above exist
7. CHANGELOG           ← start it now, it accumulates
8. ARCHITECTURE        ← easiest once you understand the system
```

## Two rules

1. **Never leave a value you're unsure about filled in with something plausible.** Write
   `[TODO: verify]`. A TODO gets fixed; an invented value gets trusted.
2. **`last_verified` must be true.** If you didn't actually check it against the robot today,
   don't write today's date.

---

[← Index](../README.md)
