"""Index building and retrieval.

Implements the retrieval half of section 10: TF-IDF scoring over knowledge-base
chunks, adjusted by front-matter metadata boosts, plus the domain router.

There is no language model here on purpose. Retrieval is 80% of the work and all of
the trust: if this returns the right document, adding generation later is easy. If it
returns the wrong document, no model can save the answer.
"""

from __future__ import annotations

import json
import math
import re
from dataclasses import dataclass, field
from pathlib import Path

from .kb import Article, Chunk

TOKEN_RE = re.compile(r"[a-z0-9_]+")

# NOTE: "can" is deliberately NOT a stopword. In English it is filler; in FRC it is
# the name of the robot's communication bus and one of the most important search terms
# there is. Domain vocabulary beats generic stopword lists -- check your own team's
# jargon before adding words here.
STOPWORDS = {
    "a", "an", "and", "are", "as", "at", "be", "but", "by", "did", "do",
    "does", "for", "from", "get", "has", "have", "how", "i", "if", "in", "is", "it",
    "its", "me", "my", "of", "on", "or", "our", "that", "the", "then", "there",
    "these", "this", "to", "was", "we", "were", "what", "when", "where", "which",
    "why", "will", "with", "you", "your",
}

# Section 10.4 router. Keyword routing is enough to start; when in doubt, search
# everything -- a wrong route is worse than a broad search.
ROUTES: dict[str, list[str]] = {
    "electrical": [
        "can", "canbus", "canivore", "wire", "wiring", "breaker", "pdh", "pdp",
        "battery", "connector", "crimp", "fuse", "voltage", "amp", "amps",
        "brownout", "roborio", "radio", "terminator", "termination", "rsl",
        "firmware", "pinout", "gauge", "awg",
    ],
    "java": [
        "java", "wpilib", "subsystem", "command", "scheduler", "constants",
        "gradle", "gradlerio", "robotcontainer", "javadoc", "binding",
    ],
    "python": ["python", "robotpy", "commands2", "pytest", "pyproject", "pip"],
    "autonomous": [
        "auto", "autonomous", "path", "pathplanner", "trajectory", "odometry",
        "pose", "choreo", "profiling", "kinematics",
    ],
    "vision": [
        "vision", "apriltag", "apriltags", "camera", "limelight", "photonvision",
        "calibration", "tag", "fiducial", "latency",
    ],
    "mechanical": [
        "intake", "shooter", "climber", "elevator", "arm", "wrist", "gear",
        "ratio", "belt", "chain", "bumper", "drivetrain", "swerve", "roller",
        "compression", "sprocket",
    ],
    "cad": ["cad", "onshape", "solidworks", "tolerance", "weight", "fabrication", "design"],
    "scouting": ["scout", "scouting", "picklist", "alliance", "opr", "match", "pick"],
    "competition": [
        "checklist", "pit", "inspection", "event", "spare", "deploy",
        "rollback", "changecontrol",
    ],
    "training": ["onboarding", "training", "learn", "tutorial", "exercise", "new"],
}

# Section 10.5 metadata boosts. Starting values -- tune against your question set.
BOOST_SEASON_CURRENT = 1.5
BOOST_SEASON_LAST = 1.0
BOOST_SEASON_OLD = 0.6
BOOST_SEASON_EVERGREEN = 1.2
BOOST_STATUS = {"current": 1.0, "draft": 0.7, "archival": 0.4, "deprecated": 0.4}
BOOST_CONFIDENCE = {"high": 1.2, "medium": 1.0, "low": 0.7}
BOOST_DOMAIN_MATCH = 1.4
BOOST_STALE_VERIFY = 0.7
BOOST_CONCEPTS_ONLY = 0.8

# When a question names a season explicitly ("what was the shooter wiring on the 2024
# robot"), the asker WANTS the historical document. Without this, the stacked staleness
# penalties (old season x0.6, archival x0.4, unverified x0.7 = x0.17) bury archival
# content so deeply that a deliberately historical question cannot reach it. The
# staleness WARNINGS still fire -- only the ranking penalty is lifted, and only for the
# season the asker named.
YEAR_RE = re.compile(r"\b(20[0-9]{2})\b")

# Below this, the pre-check in section 10.6 refuses instead of answering.
MIN_EVIDENCE_SCORE = 1.5

# Raw score alone is not enough evidence. A question about a mechanism that does not
# exist ("what is the gear ratio on the flux capacitor") still scores well on the words
# it happens to share with a real document. Coverage fixes that: it asks how much of the
# question's MEANING the chunk actually accounts for, weighting rare terms heavily. A
# missing distinctive noun ("capacitor", "widget") is the strongest possible signal that
# the knowledge base has no document on this, and it must beat a lucky partial match.
MIN_EVIDENCE_COVERAGE = 0.60


def tokenize(text: str) -> list[str]:
    return [t for t in TOKEN_RE.findall(text.lower()) if t not in STOPWORDS and len(t) > 1]


@dataclass
class Hit:
    chunk: Chunk
    raw_score: float
    score: float
    boosts: list[str] = field(default_factory=list)
    coverage: float = 0.0
    missing_terms: list[str] = field(default_factory=list)


class Index:
    """An in-memory, JSON-serialisable chunk index."""

    def __init__(self, chunks: list[Chunk] | None = None, built: str = "") -> None:
        self.chunks: list[Chunk] = chunks or []
        self.built = built
        self._df: dict[str, int] = {}
        self._tf: list[dict[str, int]] = []
        self._rebuild_stats()

    # -- construction -------------------------------------------------------- #

    def _rebuild_stats(self) -> None:
        self._df = {}
        self._tf = []
        for c in self.chunks:
            counts: dict[str, int] = {}
            haystack = f"{c.heading} {c.heading} {c.text}"  # headings weigh double
            for t in tokenize(haystack):
                counts[t] = counts.get(t, 0) + 1
            self._tf.append(counts)
            for t in counts:
                self._df[t] = self._df.get(t, 0) + 1

    @classmethod
    def from_articles(cls, articles: list[Article], built: str) -> "Index":
        chunks: list[Chunk] = []
        for a in articles:
            if a.ok:
                chunks.extend(a.chunks)
        return cls(chunks, built)

    # -- persistence --------------------------------------------------------- #

    def save(self, path: Path) -> None:
        payload = {
            "built": self.built,
            "chunk_count": len(self.chunks),
            "chunks": [
                {
                    "chunk_id": c.chunk_id,
                    "file": c.file,
                    "heading": c.heading,
                    "text": c.text,
                    "front_matter": c.front_matter,
                    "injection_hits": c.injection_hits,
                }
                for c in self.chunks
            ],
        }
        path.write_text(json.dumps(payload, indent=1, default=str), encoding="utf-8")

    @classmethod
    def load(cls, path: Path) -> "Index":
        data = json.loads(path.read_text(encoding="utf-8"))
        chunks = [
            Chunk(
                chunk_id=c["chunk_id"],
                file=c["file"],
                heading=c.get("heading", ""),
                text=c.get("text", ""),
                front_matter=c.get("front_matter", {}),
                injection_hits=c.get("injection_hits", 0),
            )
            for c in data.get("chunks", [])
        ]
        return cls(chunks, data.get("built", ""))

    # -- retrieval ----------------------------------------------------------- #

    def route(self, question: str) -> list[str]:
        """Return matching domains, most-specific first.

        Electrical wins ties: it carries the strictest gate, and over-gating is
        cheaper than under-gating.
        """
        toks = set(tokenize(question))
        scores: dict[str, int] = {}
        for domain, words in ROUTES.items():
            n = len(toks & set(words))
            if n:
                scores[domain] = n
        if not scores:
            return []
        if "electrical" in scores:
            scores["electrical"] += 1
        return [d for d, _ in sorted(scores.items(), key=lambda kv: -kv[1])]

    def search(
        self,
        question: str,
        top: int = 6,
        current_season: int | None = None,
        source_usage: dict[str, str] | None = None,
    ) -> list[Hit]:
        q = tokenize(question)
        if not q or not self.chunks:
            return []
        n_docs = len(self.chunks)
        routes = self.route(question)
        primary = routes[0] if routes else None

        asked_years = {int(y) for y in YEAR_RE.findall(question)}

        # Per-term IDF, with terms absent from the whole corpus given the maximum
        # weight -- an unknown distinctive word is the loudest "we have no document
        # on this" signal available.
        max_idf = math.log(n_docs + 1)
        term_idf = {
            t: (math.log((n_docs + 1) / self._df[t]) if self._df.get(t) else max_idf)
            for t in set(q)
        }
        total_idf = sum(term_idf[t] for t in set(q)) or 1.0

        hits: list[Hit] = []
        for i, chunk in enumerate(self.chunks):
            tf = self._tf[i]
            raw = 0.0
            for term in q:
                f = tf.get(term, 0)
                if not f:
                    continue
                df = self._df.get(term, 1)
                idf = math.log((n_docs + 1) / df)
                raw += (1 + math.log(f)) * idf
            if raw <= 0:
                continue

            score = raw
            boosts: list[str] = []
            fm = chunk.front_matter or {}

            season = fm.get("season")
            historical_match = isinstance(season, int) and season in asked_years

            if historical_match:
                score *= BOOST_SEASON_CURRENT
                boosts.append(f"question names season {season} x{BOOST_SEASON_CURRENT}")
            elif str(season) == "evergreen":
                score *= BOOST_SEASON_EVERGREEN
                boosts.append(f"evergreen x{BOOST_SEASON_EVERGREEN}")
            elif current_season and isinstance(season, int):
                age = current_season - season
                if age <= 0:
                    score *= BOOST_SEASON_CURRENT
                    boosts.append(f"current season x{BOOST_SEASON_CURRENT}")
                elif age == 1:
                    score *= BOOST_SEASON_LAST
                else:
                    score *= BOOST_SEASON_OLD
                    boosts.append(f"{age} seasons old x{BOOST_SEASON_OLD}")

            st = str(fm.get("status") or "current")
            mult = BOOST_STATUS.get(st, 1.0)
            if historical_match and st in ("archival", "deprecated"):
                mult = 1.0  # archival IS what a historical question is asking for
            if mult != 1.0:
                score *= mult
                boosts.append(f"status {st} x{mult}")

            conf = str(fm.get("confidence") or "medium")
            mult = BOOST_CONFIDENCE.get(conf, 1.0)
            if mult != 1.0:
                score *= mult
                boosts.append(f"confidence {conf} x{mult}")

            if primary and str(fm.get("domain")) == primary:
                score *= BOOST_DOMAIN_MATCH
                boosts.append(f"domain {primary} x{BOOST_DOMAIN_MATCH}")

            from .kb import days_since

            d = days_since(fm.get("last_verified"))
            if d is not None and d > 548 and not historical_match:
                score *= BOOST_STALE_VERIFY
                boosts.append(f"unverified {d}d x{BOOST_STALE_VERIFY}")

            if source_usage:
                for sid in fm.get("sources") or []:
                    if source_usage.get(str(sid)) in ("concepts-only", "quarantine"):
                        score *= BOOST_CONCEPTS_ONLY
                        boosts.append(f"concepts-only source x{BOOST_CONCEPTS_ONLY}")
                        break

            found = {t for t in set(q) if tf.get(t)}
            covered = sum(term_idf[t] for t in found)
            hits.append(
                Hit(
                    chunk=chunk,
                    raw_score=round(raw, 3),
                    score=round(score, 3),
                    boosts=boosts,
                    coverage=round(covered / total_idf, 3),
                    missing_terms=sorted(set(q) - found),
                )
            )

        hits.sort(key=lambda h: -h.score)
        return hits[:top]
