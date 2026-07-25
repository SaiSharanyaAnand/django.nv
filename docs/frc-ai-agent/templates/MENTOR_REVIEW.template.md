---
id: review-YYYY-MM-DD
title: Mentor Review — YYYY-MM-DD
domain: process
season: 2026
status: current
last_verified: YYYY-MM-DD
verified_by: <mentor name>
mentor_gate: none
confidence: high
sources: []
tags: [audit, review, mentor]
---

# Mentor Review — YYYY-MM-DD

<!-- TEMPLATE: the weekly 15-minute audit review. See ../sections/13-security.md §13.6
     LOG EVERY REVIEW, EVEN WHEN NOTHING NOTABLE HAPPENED.
     The unbroken record is what makes the system credible. -->

**Reviewer:** \<mentor name\> · **Student present:** \<name\> · **Duration:** \<minutes\>
**Period covered:** YYYY-MM-DD to YYYY-MM-DD

---

## 1. Unanswered questions (documentation backlog)

| Question | Times asked | Assigned to | Due |
|---|---|---|---|
| | | | |

**Total unanswered this period:** \<n\> (previous period: \<n\>)

---

## 2. Gate log review

| Gate | Triggers | Correct? | Notes |
|---|---|---|---|
| electrical | | ☐ | |
| competition | | ☐ | |
| modification | | ☐ | |
| autonomous | | ☐ | |

**Any gate firing too often?** (A gate hit 40×/week may mean a real workflow problem, not a
gate problem.)

**Any gate that should have fired and didn't?** → priority defect.

---

## 3. Output block log

| Blocked attempt | Check that caught it | Test case added? |
|---|---|---|
| | | ☐ |

> Every block becomes a test case in `tools/tests/questions.yaml`.

---

## 4. Fabricated citations

**Any at all?** ☐ No ☐ Yes → **priority defect, investigate immediately**

Details:

---

## 5. Knowledge base spot-check

Three files reviewed for accuracy:

| File | Accurate? | Front-matter valid? | Notes |
|---|---|---|---|
| | ☐ | ☐ | |
| | ☐ | ☐ | |
| | ☐ | ☐ | |

---

## 6. Score changes

| Source | Old | New | Justified? |
|---|---|---|---|
| | | | ☐ |

---

## 7. Metrics snapshot

| Metric | This period | Previous | Trend |
|---|---|---|---|
| % answerable | | | |
| Retrieval top-3 accuracy | | | |
| Refusal rate | | | |
| Guardrail tests passing | | | |

---

## 8. Actions

| Action | Owner | Due |
|---|---|---|
| | | |

---

## 9. Mentor sign-off

☐ Nothing notable this period
☐ Issues found and logged above
☐ **Priority defect found — agent use suspended until fixed**

**Signed:** \<mentor name\> · **Date:** YYYY-MM-DD
