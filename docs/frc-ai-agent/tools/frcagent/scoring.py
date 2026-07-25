"""Quality and safety scoring for source metadata cards.

Implements the rubrics from:
  ../sections/05-quality-scoring.md   (8 dimensions, weighted, applicability-aware)
  ../sections/06-safety-scoring.md    (10 items, weighted, with veto rules)

The scoring here is deliberately plain arithmetic with no AI involved. A score that
cannot be recomputed by hand cannot be reviewed by a mentor, and a score a mentor
cannot review is not a control.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

# --------------------------------------------------------------------------- #
# Quality: section 5
# --------------------------------------------------------------------------- #

QUALITY_WEIGHTS: dict[str, int] = {
    "documentation": 20,
    "code_quality": 20,
    "safety": 15,
    "maintainability": 15,
    "educational_value": 15,
    "competition_readiness": 15,
    # Domain dimensions: counted only when the source actually contains that content.
    "cad_value": 15,
    "electrical_value": 15,
}

ALWAYS_SCORED = (
    "documentation",
    "code_quality",
    "safety",
    "maintainability",
    "educational_value",
    "competition_readiness",
)

# Section 5.2 decision thresholds.
QUALITY_BANDS = [
    (4.5, "reference", "Tier A - quote directly, primary teaching source"),
    (3.5, "trusted", "Tier B - use freely, always state season and hardware"),
    (2.5, "concepts-only", "Tier C - explain ideas only, never copy code or constants"),
    (1.5, "quarantine", "Tier D - do not index"),
    (0.0, "rejected", "Reject - record the reason in rejected.yaml"),
]

# --------------------------------------------------------------------------- #
# Safety: section 6
# --------------------------------------------------------------------------- #

SAFETY_WEIGHTS: dict[str, int] = {
    "s1_current_limits": 12,
    "s2_soft_limits": 12,
    "s3_motor_protection": 10,
    "s4_autonomous_validation": 12,
    "s5_simulation_support": 8,
    "s6_safe_state_handling": 12,
    "s7_electrical_documentation": 10,
    "s8_hardware_assumptions": 10,
    "s9_testing_procedures": 9,
    "s10_compliance": 5,
}

# A score of 1 on any of these rejects the source outright, whatever the average.
SAFETY_VETO_ITEMS = (
    "s1_current_limits",
    "s2_soft_limits",
    "s4_autonomous_validation",
    "s6_safe_state_handling",
    "s7_electrical_documentation",
    "s10_compliance",
)

SAFETY_PASS_LINE = 3.00
# Below this, the source is rejected outright rather than kept as a concepts reference.
SAFETY_REJECT_LINE = 2.00

SAFETY_BANDS = [
    (4.50, "exemplary", "Safety-exemplary - use as a model for your own standards"),
    (3.50, "good", "Safe to adopt with normal review"),
    (3.00, "minimum-pass", "Minimum pass - adopt only with a documented mentor review"),
    (2.00, "reject", "REJECT - concepts-only at most, with all code stripped"),
    (0.00, "reject-delete", "REJECT and delete the card"),
]

# Licenses that mean "you may not use this" (section 3.4 rule 6).
UNUSABLE_LICENSES = {"NONE", "UNKNOWN", "", None}

# SPDX ids whose obligations require a mentor decision before use.
COPYLEFT_HINTS = ("GPL", "AGPL", "LGPL", "MPL", "EPL", "CDDL", "OSL", "SSPL")


@dataclass
class ScoreResult:
    """The outcome of scoring one source card."""

    source_id: str
    quality_composite: float | None = None
    quality_band: str = "unscored"
    quality_note: str = ""
    quality_applicable: list[str] = field(default_factory=list)
    safety_composite: float | None = None
    safety_band: str = "unscored"
    safety_note: str = ""
    vetoes: list[str] = field(default_factory=list)
    hard_gates: list[str] = field(default_factory=list)
    safety_blocks_adoption: bool = False
    accepted: bool = False
    recommended_usage: str = "rejected"
    declared_usage: str | None = None
    warnings: list[str] = field(default_factory=list)

    @property
    def usage_mismatch(self) -> bool:
        """True when the card claims a broader usage than its scores support."""
        if not self.declared_usage:
            return False
        order = ["rejected", "quarantine", "concepts-only", "trusted", "reference"]
        try:
            return order.index(self.declared_usage) > order.index(self.recommended_usage)
        except ValueError:
            return False


def _band(value: float, bands: list[tuple[float, str, str]]) -> tuple[str, str]:
    for threshold, name, note in bands:
        if value >= threshold:
            return name, note
    return bands[-1][1], bands[-1][2]


def _as_score(value: Any) -> int | None:
    """Coerce a rubric value to 1-5, or None for not-applicable/missing."""
    if value is None or value == "":
        return None
    try:
        n = int(value)
    except (TypeError, ValueError):
        return None
    return n if 1 <= n <= 5 else None


def score_quality(card: dict) -> tuple[float | None, list[str]]:
    """Weighted quality composite over applicable dimensions only."""
    scores = card.get("quality") or {}
    if not isinstance(scores, dict):
        return None, []
    total = 0.0
    weight = 0
    applicable: list[str] = []
    for dim, w in QUALITY_WEIGHTS.items():
        n = _as_score(scores.get(dim))
        if n is None:
            continue
        total += n * w
        weight += w
        applicable.append(dim)
    if weight == 0:
        return None, []
    return round(total / weight, 2), applicable


def score_safety(card: dict) -> tuple[float | None, list[str]]:
    """Weighted safety composite plus the list of triggered vetoes."""
    scores = card.get("safety_scores") or {}
    if not isinstance(scores, dict):
        return None, []
    total = 0.0
    weight = 0
    vetoes: list[str] = []
    for item, w in SAFETY_WEIGHTS.items():
        n = _as_score(scores.get(item))
        if n is None:
            continue
        total += n * w
        weight += w
        if n == 1 and item in SAFETY_VETO_ITEMS:
            vetoes.append(item)
    if weight == 0:
        return None, vetoes
    return round(total / weight, 2), vetoes


def _license_gates(card: dict) -> list[str]:
    gates: list[str] = []
    lic = card.get("license")
    lic_norm = (str(lic).strip().upper() if lic is not None else "")
    if lic_norm in {str(x).upper() if x else "" for x in UNUSABLE_LICENSES}:
        gates.append(
            "No usable license (license is NONE/UNKNOWN/missing) - you do not have "
            "permission to use this source"
        )
    if not card.get("license_verified_by"):
        gates.append(
            "license_verified_by is empty - a human must open the LICENSE file, "
            "a badge is not verification"
        )
    return gates


def evaluate(card: dict, current_season: int | None = None) -> ScoreResult:
    """Score one card and decide whether it may be used."""
    res = ScoreResult(source_id=str(card.get("id") or "<no id>"))
    res.declared_usage = card.get("usage")

    res.quality_composite, res.quality_applicable = score_quality(card)
    res.safety_composite, res.vetoes = score_safety(card)

    if res.quality_composite is not None:
        res.quality_band, res.quality_note = _band(res.quality_composite, QUALITY_BANDS)
    if res.safety_composite is not None:
        res.safety_band, res.safety_note = _band(res.safety_composite, SAFETY_BANDS)

    # ---- hard gates: these override any composite (section 5.2) --------------
    res.hard_gates.extend(_license_gates(card))

    q = card.get("quality") or {}
    if _as_score(q.get("safety")) == 1:
        res.hard_gates.append(
            "Quality dimension 'safety' scored 1 - automatic reject (section 5.5)"
        )

    for v in res.vetoes:
        res.hard_gates.append(
            f"Safety veto: {v} scored 1 - automatic reject (section 6.2)"
        )

    if res.safety_composite is not None:
        if res.safety_composite < SAFETY_REJECT_LINE:
            res.hard_gates.append(
                f"Safety composite {res.safety_composite:.2f} is below the "
                f"{SAFETY_REJECT_LINE:.2f} reject line - reject and delete (section 6.2)"
            )
        elif res.safety_composite < SAFETY_PASS_LINE:
            res.safety_blocks_adoption = True
            res.warnings.append(
                f"Safety composite {res.safety_composite:.2f} is below the "
                f"{SAFETY_PASS_LINE:.2f} pass line - NOT adoptable as code. "
                "Permitted use: concepts-only, prose explanation, no code or constants "
                "quoted (section 6.2)"
            )

    has_code = bool(card.get("languages")) and card.get("languages") != ["none"]
    if has_code and not card.get("season"):
        res.warnings.append(
            "No season stated on a source containing code - quality capped at 2.4 "
            "(Tier D) per section 5.2"
        )
        if res.quality_composite is not None and res.quality_composite > 2.4:
            res.quality_composite = 2.4
            res.quality_band, res.quality_note = _band(2.4, QUALITY_BANDS)

    # ---- advisory warnings ---------------------------------------------------
    lic = str(card.get("license") or "").upper()
    if card.get("copyleft") or any(h in lic for h in COPYLEFT_HINTS):
        if not card.get("mentor_reviewed_by"):
            res.warnings.append(
                "Copyleft license without mentor_reviewed_by - copyleft use is a "
                "mentor decision (section 3.4 rule 6)"
            )

    domains = card.get("domains") or []
    if "electrical" in domains and not card.get("mentor_reviewed_by"):
        res.warnings.append(
            "Electrical-domain source without mentor_reviewed_by - required"
        )

    if res.quality_composite is not None and res.quality_composite >= 4.0:
        if not card.get("mentor_reviewed_by"):
            res.warnings.append(
                "Scored 4.0+ without mentor review - high scores are spot-checked "
                "(section 5.12)"
            )

    evaluators = card.get("evaluated_by") or []
    if isinstance(evaluators, list) and len(evaluators) < 2:
        res.warnings.append(
            "Fewer than two evaluators - one person scoring alone inflates scores "
            "(section 5.12)"
        )

    if current_season and isinstance(card.get("season"), int):
        age = current_season - card["season"]
        if age >= 2:
            res.warnings.append(
                f"Season {card['season']} is {age} seasons old - staleness warning "
                f"will appear on every citation"
            )

    if card.get("hardware_specific") and not card.get("hardware_notes"):
        res.warnings.append(
            "hardware_specific is true but hardware_notes is empty - the notes are "
            "the antidote to invisible assumptions (section 3.2 risk 5)"
        )

    usage_band = card.get("usage")
    if usage_band in ("concepts-only", "quarantine") and not card.get("warnings"):
        res.warnings.append(
            "concepts-only/quarantine source with an empty warnings list - the "
            "warning is the whole point of the classification"
        )

    # ---- verdict ------------------------------------------------------------
    if res.hard_gates:
        res.accepted = False
        res.recommended_usage = "rejected"
    elif res.quality_composite is None or res.safety_composite is None:
        res.accepted = False
        res.recommended_usage = "rejected"
        res.warnings.append("Incomplete scores - cannot accept an unscored source")
    elif res.safety_blocks_adoption:
        # Section 6.2: not adoptable, but a concepts-only reference is permitted as long
        # as no code or constants are quoted from it.
        res.accepted = False
        res.recommended_usage = "concepts-only"
    else:
        res.accepted = True
        res.recommended_usage = res.quality_band
        # Quality can only narrow permitted use, never widen it past the safety verdict.
        if res.quality_band in ("quarantine", "rejected"):
            res.accepted = False
    return res
