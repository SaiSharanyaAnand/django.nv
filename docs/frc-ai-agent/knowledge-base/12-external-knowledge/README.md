# 12 — External Knowledge (quarantined)

[← Knowledge base](../README.md)

> ⚠️ **Everything in here came from outside the team.** This folder is deliberately quarantined
> so the agent can tell the trust tier from the path alone.

| Subfolder | Tier | Contents |
|---|---|---|
| `official/` | 1 | Notes on official documentation. Authoritative, cite the section and season. |
| `vendor/` | 2 | Notes on vendor docs **for hardware you actually own.** |
| `community/` | 4–5 | Notes on public projects. Clearly labeled; concepts-only where scored so. |
| `REJECTED.md` | — | What you evaluated and rejected, **with reasons.** |

## The rule that makes this folder safe

**Never paste external content.** Write your *own* notes, in your own words, citing the source
id from `tools/sources/`. This:

- keeps licensing clean (you're not redistributing their text),
- forces actual understanding,
- blocks prompt injection (their text never enters your index),
- and makes the knowledge genuinely yours.

Every file here must list its `sources:` in front-matter, and every source must have a scored
metadata card. **Unscored source = untrusted source = not indexed.**

`REJECTED.md` is knowledge too. Recording "we already looked, don't spend the afternoon" saves
future students real hours.

---

**Owner:** \_\_\_\_\_\_ · **Backup:** \_\_\_\_\_\_ · **Mentor:** \_\_\_\_\_\_

Use [`KB_ARTICLE.template.md`](../../templates/KB_ARTICLE.template.md) for every new file.
