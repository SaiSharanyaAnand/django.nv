# 08 — Scouting & Strategy

[← Knowledge base](../README.md)

> Default gate: `HUMAN` — the agent drafts; people decide.

| Subfolder | Contents |
|---|---|
| `methodology/` | What we scout, how, and how scouts stay consistent. **More valuable than any app.** |
| `schema/` | Data models (Section 12). Redefine the season-specific `scoring` block each January. |
| `data/` | Per-event data + persistent team profiles. **Commit it — this is the asset that compounds.** |
| `analysis/` | Post-event analysis and our own accuracy review. |
| `pick-lists/` | Historical pick lists **and how they turned out.** |

**Non-negotiables:** 12 fields maximum · one scout per robot · `scout_id` on every record ·
`data_quality` self-reported · one sentence of notes per match · **statistics computed in
Python, never by the AI** · every number displays its `n`.

> The AI summarizes what humans observed. No scouts watching = no data = no analysis. The
> `notes` field exists because the schema can never be complete.

---

**Owner:** \_\_\_\_\_\_ · **Backup:** \_\_\_\_\_\_ · **Mentor:** \_\_\_\_\_\_

Use [`KB_ARTICLE.template.md`](../../templates/KB_ARTICLE.template.md) for every new file.
