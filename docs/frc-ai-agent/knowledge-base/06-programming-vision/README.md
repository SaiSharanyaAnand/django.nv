# 06 — Programming: Vision

[← Knowledge base](../README.md)

| Subfolder | Contents |
|---|---|
| `concepts/` | Fiducials, camera models, pose estimation, latency, ambiguity. |
| `apriltag/` | 📅 **Tag families and field layouts are season-specific — replace every kickoff.** |
| `hardware/` | Cameras, coprocessors, mounting rigidity, exposure settings. |
| `pipelines/` | Our actual configurations, with the values and why. |
| `integration/` | Fusing vision with odometry: standard deviations, trust weighting. |
| `troubleshooting/` | Motion blur, exposure, occlusion, bad calibration. |

> ⚠️ **Licensing:** some vision projects use copyleft (GPL-family) licenses. That has real
> implications if you link against them. **Read the LICENSE file** and treat it as a mentor
> decision. This is the most common license trap in FRC.

**Season reset item:** field layout files and tag ID assignments change. Delete last year's
and replace them, don't let both exist.

---

**Owner:** \_\_\_\_\_\_ · **Backup:** \_\_\_\_\_\_ · **Mentor:** \_\_\_\_\_\_

Use [`KB_ARTICLE.template.md`](../../templates/KB_ARTICLE.template.md) for every new file.
