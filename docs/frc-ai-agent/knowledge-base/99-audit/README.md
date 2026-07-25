# 99 — Audit Trail

[← Knowledge base](../README.md)

The agent's paper trail. This is what makes the system reviewable, improvable, and credible
to mentors.

| Subfolder / file | Contents | Retention |
|---|---|---|
| `query-log/YYYY-MM.jsonl` | Every question, route, chunks retrieved, flags, answered?, confidence | Season + 1 |
| `gate-log/YYYY-MM.jsonl` | Every mentor-gate trigger and what happened next | Permanent |
| `block-log/YYYY-MM.jsonl` | Every output-validation block, with the blocked text | Permanent |
| `review-log/YYYY-MM-DD.md` | Weekly mentor reviews. **Log every one, even empty ones.** | Permanent |
| `metrics.md` | One row per season (see MAINTENANCE.md) | Permanent |
| `documentation-score-history.md` | Section 7.11 audit results | Permanent |
| `safety-score-history.md` | Section 6.15 self-scores | Permanent |

## Why the block log is permanent

**Every block is a test case.** It's evidence your guardrails were tested and held — or that
someone found a phrasing that got closer than you'd like. Add each one to
`tools/tests/questions.yaml`.

## The most valuable query in the whole system

Questions where `answered: false`. That is your **documentation backlog, ranked by real
demand** — better than any prioritization meeting.

## Privacy

The query log contains students' questions. Use roles or pseudonyms rather than full names,
never log anything that could embarrass someone, and **tell the team the log exists.** A system
that surveils students loses their trust and then goes unused.

---

**Owner:** \_\_\_\_\_\_ · **Backup:** \_\_\_\_\_\_ · **Mentor:** \_\_\_\_\_\_

Use [`KB_ARTICLE.template.md`](../../templates/KB_ARTICLE.template.md) for every new file.
