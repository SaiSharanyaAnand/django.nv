# Knowledge Base

[← Index](../README.md) · Structure defined in [Section 8](../sections/08-knowledge-base.md)

This is where your team's knowledge lives: plain markdown files, in git, that the agent reads.

**It must be valuable even if the AI never works.** Build it that way and the agent becomes a
bonus rather than a dependency.

## Rules

1. **Every file starts with front-matter.** Copy [`KB_ARTICLE.template.md`](../templates/KB_ARTICLE.template.md).
   Front-matter drives every automatic safety behavior — staleness warnings, mentor gates,
   confidence labels. No front-matter, no safety.
2. **Everything enters through a pull request.** One reviewer minimum, mentor review for gated
   content.
3. **Never paste external content.** Write your own notes citing the source id
   (`12-external-knowledge/`). Keeps licensing clean and blocks prompt injection.
4. **`last_verified` must be true.** If you didn't check it, don't date it today.
5. **One topic per file.** Headings every 200–500 words. This is what makes retrieval work.

## Layout

| Folder | Contents | Gate |
|---|---|---|
| [01-mechanical](01-mechanical/) | Mechanisms, design, fabrication, failures | `modification` |
| [02-electrical](02-electrical/) | **Hardware map, CAN map**, wiring, sensors, troubleshooting | ⚠️ `electrical` |
| [03-programming-java](03-programming-java/) | WPILib, command-based, subsystems, constants | — |
| [04-programming-python](04-programming-python/) | RobotPy, commands2, testing | — |
| [05-programming-autonomous](05-programming-autonomous/) | Odometry, paths, routines, **validation logs** | `autonomous` |
| [06-programming-vision](06-programming-vision/) | AprilTags, calibration, pose fusion | — |
| [07-cad](07-cad/) | Standards, standard parts, calculations, designs | `modification` |
| [08-scouting](08-scouting/) | Methodology, schema, data, pick lists | — |
| [09-competition-operations](09-competition-operations/) | Checklists, procedures, **change control**, roles | ⚠️ `competition` |
| [10-training](10-training/) | Onboarding paths, exercises, safety sign-offs | — |
| [11-templates](11-templates/) | Team copies of the templates | — |
| [12-external-knowledge](12-external-knowledge/) | ⚠️ Quarantined notes on outside sources | — |
| [13-decisions](13-decisions/) | Design decision records (DDRs) | — |
| [99-audit](99-audit/) | Query, gate, block, and review logs; metrics | — |

## Start here — the first nine files

Section 8.9's list. One week of 20-minute sessions:

1. `02-electrical/hardware-map.md`
2. `02-electrical/can-map.md`
3. `03-programming-java/standards/coding-standard.md`
4. `03-programming-java/subsystems/<your-main-subsystem>.md`
5. `09-competition-operations/checklists/pre-match.md`
6. `09-competition-operations/change-control.md`
7. `09-competition-operations/mentor-gates.md`
8. `10-training/programming/learning-path.md`
9. `12-external-knowledge/official/wpilib-docs-notes.md`

## Owner

**Knowledge base lead:** \_\_\_\_\_\_ · **Backup (younger student):** \_\_\_\_\_\_ · **Mentor:** \_\_\_\_\_\_

Unowned folders rot. Every folder below needs a name in its README.
