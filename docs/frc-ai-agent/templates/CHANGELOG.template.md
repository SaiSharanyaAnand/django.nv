# Changelog

<!-- TEMPLATE: see ../sections/07-documentation-requirements.md §7.8
     Purpose: answer "when did this stop working?" and "what changed since our last event?"
     Git history is 4,000 commits named "fix". This is the curated version.
     Newest first. Group by event or version. -->

All notable changes to this project. Newest first.

Categories: `Added` · `Changed` · `Fixed` · `Removed` · `Safety`

> **`Safety` is a permanent category on purpose.** It makes safety work visible, which makes
> it happen.

> **Every entry that changes robot behavior states whether it was tested and how.**

---

## [Unreleased]

### Added
-

### Changed
-

### Fixed
-

### Safety
-

---

## [2026-district-2] — 2026-03-14

**Git tag:** `comp-2026-d2-final` · **Known-good fallback:** `comp-2026-d2-quals-good`

### Changed
- Drive supply current limit 40 A → 38 A. Breakers tripped during defense at district 1.
  **Tested:** 20 min of push testing on the practice field, no trips. (M. Chen)

### Fixed
- Elevator soft limit was off by 0.5 rot after gearbox service; re-zeroed and re-measured.
  **Tested:** bench, full range × 10, mechanism supported. (A. Rivera)

### Safety
- Added stall detection to the intake (stops after 500 ms of stall).
  **Tested:** simulation + bench with the roller deliberately blocked. (J. Patel)

### Notes
- Auto `3piece-source` promoted to default after completing the validation table.
  Mentor sign-off: M. Mentor, 2026-03-13.

---

## [2026-district-1] — 2026-02-28

**Git tag:** `comp-2026-d1-final`

### Added
-

---

## Tagging known-good builds

```bash
git tag -a comp-2026-d2-quals-good -m "Known good build, district 2 quals"
git push origin --tags
```

A tagged known-good build is the difference between a five-minute rollback and a panic.
Record the tag here.
