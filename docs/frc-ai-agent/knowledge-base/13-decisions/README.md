# 13 — Design Decision Records

[← Knowledge base](../README.md)

One file per decision. Half a page. Naming: `ddr-NNN-short-title.md`

```markdown
# DDR-014: Belt vs. chain for the elevator
**Date:** 2026-01-22 · **Decision by:** mechanical subteam + Mentor K. · **Status:** Accepted

## Context
What problem, what constraints.

## Options
1. **Option A** — pros / cons
2. **Option B** — pros / cons

## Decision
What you chose.

## Why
The actual reasoning, including the numbers.

## What we'd revisit
With a MEASURABLE TRIGGER: "if the belt stretches more than 2 mm over an event,
reconsider chain. Log stretch measurements after each event."
```

**Status values:** `Proposed` · `Accepted` · `Superseded by DDR-NNN` · `Rejected`

> The "what we'd revisit" section with a measurable trigger is what turns a decision into
> transferable engineering judgment instead of a historical note.

---

**Owner:** \_\_\_\_\_\_ · **Backup:** \_\_\_\_\_\_ · **Mentor:** \_\_\_\_\_\_

Use [`KB_ARTICLE.template.md`](../../templates/KB_ARTICLE.template.md) for every new file.
