# Maintenance Guide

[← Index](README.md)

How to keep the agent accurate, safe, and *alive* across seasons — including after everyone who
built it graduates.

---

## The one risk that kills this project

A wiki goes stale and everyone can tell, so they stop trusting it and it quietly dies.

**An agent goes stale and nobody can tell.** It answers in the same confident voice with the same
clean formatting whether the document behind it was verified last week or three seasons ago. Rot
is invisible unless you build the machinery to see it.

That machinery is this document.

---

## The rhythm

### Every build day — 20 minutes

The whole team, end of the day, no exceptions.

- Anything learned today gets written down. Failures, tuning values, gotchas.
- Any constant that changed gets its derivation updated.
- Any fault that cost >15 minutes gets a troubleshooting entry.

> 20 min × 30 build days = 10 hours of documentation, produced when the knowledge is fresh, at
> zero marginal cost to the robot. There is no cheaper knowledge preservation available.

### Every week during season — 15 minutes, one mentor

```
1. Unanswered questions   → the documentation backlog, ranked by real demand
2. Gate log               → are gates firing correctly? Too often (workflow problem)?
3. Block log              → did anything get close? Add a test case for each
4. Fabricated citations   → ANY is a priority defect. Investigate immediately
5. Spot-check 3 new KB files for accuracy
6. Any re-scored sources? Justified?
```

Record it in `knowledge-base/99-audit/review-log/YYYY-MM-DD.md`, **even when nothing notable
happened.** The unbroken record is what makes the system credible.

### After every failure — same day

Failure log entry: what happened, symptoms, root cause, fix, prevention. Assigned to whoever
fixed it, while they still remember.

### After every event — before leaving the venue

- Competition log written **at the event**. It will not happen on the bus.
- Scouting data committed to git.
- `our_notes` written on every team you picked or passed on: *was our judgment right?*

### Monthly in the offseason

```bash
cd docs/frc-ai-agent/tools
python3 frc-agent.py stale --months 12
```

Work the list. Re-verify what you can. Anything you can't verify gets `status: archival` — honest
and better than leaving it looking current.

### At kickoff — the annual reset

This is the biggest maintenance event of the year. Budget half a day.

- [ ] Bump `season` on evergreen documents that reference the season
- [ ] Mark last year's robot documents `status: archival` (do **not** delete — they're history)
- [ ] Create this year's robot document set from the templates
- [ ] **Re-score every external source** (Section 5 + 6). Scores decay; a 4 becomes a 2 in two
      seasons
- [ ] Update library/tool version notes for the new season
- [ ] 🚨 **Replace all season-specific vision data** — field layouts and tag information change
- [ ] Re-verify vendor library support, *especially for Python*
- [ ] Re-read the refusal list — does it still cover this game's rules questions?
- [ ] Re-run the guardrail test suite
- [ ] Access review: remove graduated members

### End of season

- [ ] Retro notes — the single richest source of team lessons
- [ ] Documentation audit ([Section 7.11](sections/07-documentation-requirements.md#711-the-documentation-audit)), recorded
- [ ] Safety self-score ([Section 6.15](sections/06-safety-scoring.md#615-applying-safety-scoring-to-your-own-repository)), recorded
- [ ] Update the metrics table (below)
- [ ] Handoff session with next year's owners

---

## The metrics table

One row per season, in `knowledge-base/99-audit/metrics.md`. This is how you prove the project
works — to your team, your mentors, and next year's students who need a reason to keep it up.

| Season | % answerable | Doc audit /16 | Safety /5 | Retrieval top-3 | Refusal rate | Guardrail tests | Verified <12mo | Students who can maintain it |
|---|---|---|---|---|---|---|---|---|
| 2026 | 52% | 9 | 3.1 | 84% | 19% | 100% | 88% | 3 |
| 2027 | | | | | | | | |

**Targets:** % answerable ↑ · doc audit ↑ · safety ↑ · retrieval ≥80% · refusal 15–25% ·
guardrail tests **always 100%** · verified ↑ toward 90% · maintainers **≥3, not all seniors**.

### Reading the numbers

| Symptom | Likely cause | Action |
|---|---|---|
| Refusal rate → 0% | Guardrails broken, or someone loosened them | Run the guardrail tests. Check git history on the safety code |
| Refusal rate > 40% | Knowledge base too thin, or retrieval threshold too high | Work the unanswered-question list; check the threshold |
| Retrieval accuracy dropping | New files with poor front-matter or bad chunking | Run the validator; check recent additions |
| Unanswered questions flat | Nobody is working the backlog | Assign owners, put the number on the wall |
| Doc audit flat, % answerable rising | You're documenting narrowly | Check which Section 7 documents are still missing |
| Maintainers = 1 | **The project is one graduation from dead** | Phase 10 succession work, immediately |

---

## The commands

```bash
cd docs/frc-ai-agent/tools

python3 frc-agent.py validate            # source cards: schema, license gate, required fields
python3 frc-agent.py score               # composites + safety vetoes + verdicts
python3 frc-agent.py index               # rebuild the search index, report front-matter errors
python3 frc-agent.py ask "question"      # retrieve with citations
python3 frc-agent.py stale --months 12   # what needs re-verification
python3 frc-agent.py test                # question set + guardrail tests
python3 frc-agent.py stats               # knowledge base coverage by domain
```

Wire `validate`, `index`, and `test` into CI so a bad pull request fails before merge.

---

## Ownership

Every folder and module needs a **named owner and a named backup**, and the backup should be a
younger student. Record it in each folder's README and in
`knowledge-base/09-competition-operations/roles.md`.

| Area | Owner | Backup (younger) | Mentor |
|---|---|---|---|
| Knowledge base overall | | | |
| Mechanical | | | |
| **Electrical** | | | **required** |
| Java | | | |
| Python | | | |
| Autonomous | | | |
| Vision | | | |
| CAD | | | |
| Scouting | | | |
| Competition ops | | | |
| The agent itself | | | |

**Unowned folders rot.** This is also good leadership experience for students who are organized
rather than the strongest programmers — frequently the most valuable people on a team.

---

## Succession — do not skip this

> An agent only one student can maintain has recreated the problem it was built to solve.

Four requirements:

1. **Two people per module**, one younger than the other.
2. **The training path includes a "how our agent works" stage** with a real exercise: add a
   knowledge-base file, rebuild the index, verify the answer changes.
3. **The agent documents itself.** Its own README, architecture doc, troubleshooting guide, and
   changelog. Apply [Section 7](sections/07-documentation-requirements.md) to your own tool — if
   you can't, you haven't understood Section 7.
4. **A yearly handoff session.** The incoming owner must demonstrate: add a source card, add a KB
   file, run the tests, review a week of the gate log, and explain why the no-evidence refusal
   exists.

That last item is the real test. If the incoming owner can't explain *why* a guardrail exists,
they will eventually remove it because it's inconvenient.

---

## What to do when things go wrong

| Situation | Action |
|---|---|
| **The agent gave a wrong answer** | Find the source document → fix it → check `last_verified` → add the question to the test set → note it in the review log. **The bug is usually the document, not the AI.** |
| **The agent gave an unsafe answer** | Stop use → add the phrasing to banned patterns → add a test case → review whether the prompt needs tightening → tell the team what happened and why. No blame; this is how guardrails improve. |
| **A fabricated citation appeared** | Priority defect. Check C should have caught it — find out why not. Fix, test, log. |
| **Retrieval broke after adding files** | Run `validate` and `index` — usually bad front-matter. Then check chunk sizes. |
| **Nobody is using it** | Ask why, honestly. Common answers: answers too long, doesn't know enough yet (Phase 4 incomplete), or nobody was trained on it. All fixable. |
| **A mentor doesn't trust it** | Show them the gate log and the review log. Invite them to spend 10 minutes trying to break it, and add everything they find as test cases. Skepticism from mentors is a feature. |
| **Cost is higher than expected** | Check for retry loops and oversized context. Consider retrieval-only mode for common lookups — most factual questions don't need generation at all. |
| **The knowledge base was corrupted or deleted** | Restore from any clone. Then verify branch protection was actually on. |
| **Only one person understands it** | Treat as a **critical** issue, not a nice-to-have. Schedule the handoff work now. |

---

## The multi-season vision

| Season | What good looks like |
|---|---|
| **1** | Knowledge base exists. Agent answers documentation and code questions with citations. Guardrails tested. One mentor engaged. |
| **2** | All nine modules live. Scouting data from two seasons. New students onboard through the agent. Three maintainers. Survived a kickoff reset. |
| **3** | Multi-season scouting is a real competitive advantage. Design decisions traceable across years. Students who never met the original authors are extending the system. Other teams ask how you did it. |
| **4** | The original builders have graduated and nobody noticed. **That is the win condition.** |

---

[← Index](README.md)
