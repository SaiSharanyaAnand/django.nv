# 02 — Electrical

[← Knowledge base](../README.md)

> ⚠️ **This entire folder carries `mentor_gate: electrical`.** Any answer citing a file here
> is automatically wrapped in the electrical mentor banner. Structure enforcing policy beats
> remembering policy.

The two most important files in the whole knowledge base live at the top of this folder:

| File | Why it matters |
|---|---|
| `hardware-map.md` | The Rosetta Stone between code and the physical robot. Answers most electrical questions. |
| `can-map.md` | ID allocation **and physical bus order**. The document that solves intermittent CAN faults. |

There is exactly **one** of each, and everything else references them.

| Subfolder | Contents |
|---|---|
| `wiring-diagrams/` | Diagrams and labeled photos of the electrical board. |
| `sensors/` | Per-sensor wiring, pinouts, conventions, calibration. |
| `motor-controllers/` | Models, firmware versions, configuration notes. |
| `standards/` | Crimping, strain relief, labeling, routing. |
| `troubleshooting/` | Symptom → decision trees. |
| `failures/` | Electrical failure log with root causes. |

**Source tier rule:** procedural electrical content comes from **Tier 1–2 only** (official
control system documentation and vendor docs for hardware you own). Community electrical advice
enters only as a clearly labeled "one team reported" note, never as procedure. This is the rule
most likely to save someone's hand.

> **If the physical robot disagrees with a document here, the DOCUMENT is wrong.** Fix it and
> tell the electrical lead. Do not work around it.

---

**Owner:** \_\_\_\_\_\_ · **Backup:** \_\_\_\_\_\_ · **Mentor:** \_\_\_\_\_\_

Use [`KB_ARTICLE.template.md`](../../templates/KB_ARTICLE.template.md) for every new file.
