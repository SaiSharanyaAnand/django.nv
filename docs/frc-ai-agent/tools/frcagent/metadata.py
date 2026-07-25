"""Loading and validating source metadata cards.

Field reference: ../sections/09-metadata.md
Template:        ../templates/SOURCE_METADATA.template.yaml
"""

from __future__ import annotations

import re
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from . import yamlite

REQUIRED_FIELDS = [
    "id",
    "name",
    "url",
    "author",
    "source_type",
    "tier",
    "season",
    "languages",
    "domains",
    "difficulty",
    "hardware_specific",
    "license",
    "license_verified_by",
    "license_verified_on",
    "last_updated",
    "first_evaluated",
    "last_evaluated",
    "evaluated_by",
    "usage",
]

ENUMS: dict[str, set[str]] = {
    "source_type": {
        "official",
        "vendor",
        "team-own",
        "team-other",
        "community-project",
        "forum",
        "book",
        "video",
    },
    "difficulty": {"beginner", "intermediate", "advanced"},
    "usage": {"reference", "trusted", "concepts-only", "quarantine", "rejected"},
}

VALID_LANGUAGES = {"java", "python", "cpp", "none"}
VALID_DOMAINS = {
    "mechanical",
    "electrical",
    "java",
    "python",
    "autonomous",
    "vision",
    "cad",
    "scouting",
    "competition",
    "documentation",
    "process",
}
VALID_GATES = {"electrical", "competition", "modification", "autonomous"}

ID_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")


@dataclass
class Card:
    path: Path
    data: dict
    errors: list[str] = field(default_factory=list)
    notices: list[str] = field(default_factory=list)

    @property
    def id(self) -> str:
        return str(self.data.get("id") or self.path.stem)

    @property
    def ok(self) -> bool:
        return not self.errors


def load_cards(sources_dir: Path) -> tuple[list[Card], list[dict]]:
    """Load every source card plus the rejection list.

    Returns (cards, rejections). ``rejected.yaml`` is handled separately because it
    holds a list of rejections rather than a single source.
    """
    cards: list[Card] = []
    rejections: list[dict] = []
    if not sources_dir.is_dir():
        return cards, rejections

    for path in sorted(sources_dir.glob("*.yaml")) + sorted(sources_dir.glob("*.yml")):
        try:
            raw = yamlite.load(path.read_text(encoding="utf-8"))
        except Exception as exc:  # noqa: BLE001 - report, never crash the run
            cards.append(Card(path=path, data={}, errors=[f"YAML parse error: {exc}"]))
            continue
        if raw is None:
            cards.append(Card(path=path, data={}, errors=["File is empty"]))
            continue
        if path.name in ("rejected.yaml", "rejected.yml"):
            items = raw.get("rejections") if isinstance(raw, dict) else None
            if isinstance(items, list):
                rejections.extend(x for x in items if isinstance(x, dict))
            continue
        if not isinstance(raw, dict):
            cards.append(
                Card(path=path, data={}, errors=["Top level must be a mapping"])
            )
            continue
        cards.append(Card(path=path, data=raw))
    return cards, rejections


def validate(card: Card, known_ids: set[str] | None = None) -> Card:
    """Populate ``card.errors`` and ``card.notices`` in place."""
    d = card.data
    errors = card.errors
    notices = card.notices
    if not d:
        return card

    for f in REQUIRED_FIELDS:
        if f not in d:
            errors.append(f"missing required field: {f}")
        elif d[f] is None or d[f] == "" or d[f] == []:
            # hardware_specific: false is legitimately falsy, so allow explicit bools.
            if not isinstance(d[f], bool):
                errors.append(f"required field is empty: {f}")

    sid = d.get("id")
    if sid and not ID_RE.match(str(sid)):
        errors.append(f"id must be lowercase kebab-case: {sid!r}")
    if sid and card.path.stem != str(sid):
        notices.append(
            f"filename {card.path.name!r} does not match id {sid!r} "
            "(convention: <id>.yaml)"
        )

    for fname, allowed in ENUMS.items():
        val = d.get(fname)
        if val is not None and str(val) not in allowed:
            errors.append(
                f"{fname}={val!r} is not one of {sorted(allowed)}"
            )

    tier = d.get("tier")
    if tier is not None and not (isinstance(tier, int) and 1 <= tier <= 6):
        errors.append(f"tier must be an integer 1-6, got {tier!r}")

    for fname, allowed in (("languages", VALID_LANGUAGES), ("domains", VALID_DOMAINS)):
        vals = d.get(fname)
        if isinstance(vals, list):
            bad = [v for v in vals if str(v) not in allowed]
            if bad:
                errors.append(f"{fname} has unknown values {bad}; allowed: {sorted(allowed)}")
        elif vals is not None:
            errors.append(f"{fname} must be a list")

    gates = d.get("mentor_gates")
    if isinstance(gates, list):
        bad = [g for g in gates if str(g) not in VALID_GATES]
        if bad:
            errors.append(f"mentor_gates has unknown values {bad}")

    for fname in (
        "license_verified_on",
        "last_updated",
        "first_evaluated",
        "last_evaluated",
        "mentor_reviewed_on",
    ):
        val = d.get(fname)
        if val and not DATE_RE.match(str(val)):
            errors.append(f"{fname} must be YYYY-MM-DD, got {val!r}")

    season = d.get("season")
    if season is not None:
        if isinstance(season, list):
            bad = [s for s in season if not isinstance(s, int)]
            if bad:
                errors.append(f"season list must contain years, got {bad}")
        elif not (isinstance(season, int) or str(season) == "evergreen"):
            errors.append(f"season must be a year, a list of years, or 'evergreen', got {season!r}")

    if str(d.get("author") or "").strip().lower() in ("unknown", "?", "n/a"):
        errors.append(
            "author is 'unknown' - an unidentifiable author is a reason to reject the "
            "source, not a value to record (section 9.6)"
        )

    # Justifications: warn, do not block. A missing justification is a review problem,
    # not a schema problem -- but it is the review problem that matters most.
    for score_key, just_key in (
        ("quality", "quality_justifications"),
        ("safety_scores", "safety_justifications"),
    ):
        scores = d.get(score_key) or {}
        justs = d.get(just_key) or {}
        if isinstance(scores, dict) and isinstance(justs, dict):
            missing = [
                k
                for k, v in scores.items()
                if v not in (None, "") and not str(justs.get(k) or "").strip()
            ]
            if missing:
                notices.append(
                    f"{just_key} missing for: {', '.join(sorted(missing))} - a bare "
                    "number cannot be reviewed (section 5.12)"
                )

    if known_ids is not None and sid:
        if list(known_ids).count(str(sid)) > 1:
            errors.append(f"duplicate id: {sid}")

    return card


def validate_all(cards: list[Card]) -> list[Card]:
    seen: dict[str, int] = {}
    for c in cards:
        sid = str(c.data.get("id") or "")
        if sid:
            seen[sid] = seen.get(sid, 0) + 1
    for c in cards:
        validate(c)
        sid = str(c.data.get("id") or "")
        if sid and seen.get(sid, 0) > 1:
            c.errors.append(f"duplicate id shared with another card: {sid}")
    return cards


def index_by_id(cards: list[Card]) -> dict[str, dict]:
    """Map source id -> card data, for citation enrichment."""
    return {c.id: c.data for c in cards if c.ok or c.data}
