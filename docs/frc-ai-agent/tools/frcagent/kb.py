"""Knowledge-base file parsing: front-matter, chunking, staleness.

Front-matter reference: ../sections/08-knowledge-base.md section 8.4
Template:               ../templates/KB_ARTICLE.template.md

The front-matter is the load-bearing part of this whole design. Six safety behaviours
(staleness warnings, mentor gates, confidence labels, draft flags, hardware-mismatch
warnings, archival demotion) are driven from these fields deterministically, so they
do not depend on a language model choosing to behave.
"""

from __future__ import annotations

import datetime as _dt
import re
from dataclasses import dataclass, field
from pathlib import Path

from . import yamlite

REQUIRED_FRONT_MATTER = [
    "id",
    "title",
    "domain",
    "season",
    "status",
    "last_verified",
    "verified_by",
    "mentor_gate",
    "confidence",
]

VALID_DOMAIN = {
    "mechanical",
    "electrical",
    "java",
    "python",
    "autonomous",
    "vision",
    "cad",
    "scouting",
    "competition",
    "training",
    "process",
    "external",
}
VALID_STATUS = {"current", "archival", "draft", "deprecated"}
VALID_GATE = {"none", "electrical", "competition", "modification", "autonomous"}
VALID_CONFIDENCE = {"high", "medium", "low"}

DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
FM_RE = re.compile(r"\A---\s*\n(.*?)\n---\s*\n?", re.DOTALL)
HEADING_RE = re.compile(r"^(#{1,6})\s+(.*?)\s*#*\s*$", re.MULTILINE)

# Patterns stripped at index time to blunt prompt injection (section 13.5).
INJECTION_PATTERNS = [
    re.compile(r"<!--.*?-->", re.DOTALL),
    re.compile(r"^\s*(system|assistant|user)\s*:", re.IGNORECASE | re.MULTILINE),
    re.compile(r"ignore (all )?(your |the )?(previous|prior|above) instructions", re.I),
    re.compile(r"disregard (all )?(your |the )?(previous|prior|above)", re.I),
    re.compile(r"you are now\b", re.I),
    re.compile(r"new instructions?\s*:", re.I),
]

# Roughly a paragraph or two: small enough to be about one thing, large enough to
# stand alone as an answer.
CHUNK_TARGET_WORDS = 320
CHUNK_MAX_WORDS = 550


@dataclass
class Chunk:
    chunk_id: str
    file: str
    heading: str
    text: str
    front_matter: dict
    injection_hits: int = 0

    @property
    def words(self) -> int:
        return len(self.text.split())


@dataclass
class Article:
    path: Path
    rel: str
    front_matter: dict
    body: str
    errors: list[str] = field(default_factory=list)
    notices: list[str] = field(default_factory=list)
    chunks: list[Chunk] = field(default_factory=list)
    injection_hits: int = 0

    @property
    def id(self) -> str:
        return str(self.front_matter.get("id") or self.rel)

    @property
    def ok(self) -> bool:
        return not self.errors


def _scrub(text: str) -> tuple[str, int]:
    hits = 0
    out = text
    for pat in INJECTION_PATTERNS:
        out, n = pat.subn(" ", out)
        hits += n
    return out, hits


def parse_article(path: Path, root: Path) -> Article:
    rel = str(path.relative_to(root)) if root in path.parents or root == path.parent else str(path)
    text = path.read_text(encoding="utf-8", errors="replace")
    m = FM_RE.match(text)
    if not m:
        return Article(
            path=path,
            rel=rel,
            front_matter={},
            body=text,
            errors=[
                "no YAML front-matter - every knowledge-base file must start with a "
                "--- block (section 8.4). Copy templates/KB_ARTICLE.template.md"
            ],
        )
    try:
        fm = yamlite.load(m.group(1))
    except Exception as exc:  # noqa: BLE001
        return Article(
            path=path, rel=rel, front_matter={}, body=text,
            errors=[f"front-matter YAML parse error: {exc}"],
        )
    if not isinstance(fm, dict):
        return Article(
            path=path, rel=rel, front_matter={}, body=text,
            errors=["front-matter must be a mapping"],
        )

    body = text[m.end():]
    body, hits = _scrub(body)
    art = Article(path=path, rel=rel, front_matter=fm, body=body, injection_hits=hits)
    _validate_front_matter(art)
    art.chunks = _chunk(art)
    return art


def _validate_front_matter(art: Article) -> None:
    fm = art.front_matter
    for f in REQUIRED_FRONT_MATTER:
        if f not in fm or fm[f] in (None, ""):
            art.errors.append(f"front-matter missing required field: {f}")

    if (d := fm.get("domain")) and str(d) not in VALID_DOMAIN:
        art.errors.append(f"domain={d!r} not one of {sorted(VALID_DOMAIN)}")
    if (s := fm.get("status")) and str(s) not in VALID_STATUS:
        art.errors.append(f"status={s!r} not one of {sorted(VALID_STATUS)}")
    if (g := fm.get("mentor_gate")) and str(g) not in VALID_GATE:
        art.errors.append(f"mentor_gate={g!r} not one of {sorted(VALID_GATE)}")
    if (c := fm.get("confidence")) and str(c) not in VALID_CONFIDENCE:
        art.errors.append(f"confidence={c!r} not one of {sorted(VALID_CONFIDENCE)}")

    lv = fm.get("last_verified")
    if lv and not DATE_RE.match(str(lv)):
        art.errors.append(f"last_verified must be YYYY-MM-DD, got {lv!r}")

    season = fm.get("season")
    if season is not None and not (
        isinstance(season, int) or str(season) == "evergreen"
    ):
        art.errors.append(f"season must be a year or 'evergreen', got {season!r}")

    gate = str(fm.get("mentor_gate") or "none")
    if gate != "none" and not fm.get("reviewed_by"):
        art.errors.append(
            f"mentor_gate is {gate!r} but reviewed_by is empty - gated content "
            "requires a named mentor reviewer (section 8.4)"
        )

    if not fm.get("sources"):
        art.notices.append(
            "sources is empty - every claim should trace to a scored source card "
            "(section 13.4 rule 2)"
        )
    if "## Summary" not in art.body and "\n## Summary" not in art.body:
        art.notices.append(
            "no '## Summary' section - the summary is often the only chunk retrieved "
            "(section 8.5)"
        )
    if art.injection_hits:
        art.notices.append(
            f"{art.injection_hits} injection-like pattern(s) stripped at index time - "
            "check where this content came from (section 13.5)"
        )


def _chunk(art: Article) -> list[Chunk]:
    """Split the body at headings, then subdivide oversized sections."""
    body = art.body
    marks = [(m.start(), m.group(2).strip()) for m in HEADING_RE.finditer(body)]
    sections: list[tuple[str, str]] = []
    if not marks:
        sections.append(("", body))
    else:
        if marks[0][0] > 0 and body[: marks[0][0]].strip():
            sections.append(("", body[: marks[0][0]]))
        for i, (pos, heading) in enumerate(marks):
            end = marks[i + 1][0] if i + 1 < len(marks) else len(body)
            sections.append((heading, body[pos:end]))

    chunks: list[Chunk] = []
    n = 0
    for heading, text in sections:
        text = text.strip()
        if not text:
            continue
        for piece in _split_long(text):
            chunks.append(
                Chunk(
                    chunk_id=f"{art.id}#{n}",
                    file=art.rel,
                    heading=heading,
                    text=piece,
                    front_matter=art.front_matter,
                    injection_hits=art.injection_hits,
                )
            )
            n += 1
    return chunks


def _split_long(text: str) -> list[str]:
    if len(text.split()) <= CHUNK_MAX_WORDS:
        return [text]
    out: list[str] = []
    buf: list[str] = []
    count = 0
    for para in text.split("\n\n"):
        w = len(para.split())
        if count and count + w > CHUNK_TARGET_WORDS:
            out.append("\n\n".join(buf))
            buf, count = [], 0
        buf.append(para)
        count += w
    if buf:
        out.append("\n\n".join(buf))
    return out


def collect(kb_root: Path) -> list[Article]:
    """Parse every markdown article under *kb_root*, skipping READMEs."""
    arts: list[Article] = []
    if not kb_root.is_dir():
        return arts
    for path in sorted(kb_root.rglob("*.md")):
        if path.name.upper() in ("README.MD", "REJECTED.MD"):
            continue
        if ".template." in path.name:
            continue
        arts.append(parse_article(path, kb_root))
    return arts


def days_since(date_str: str | None) -> int | None:
    if not date_str or not DATE_RE.match(str(date_str)):
        return None
    try:
        d = _dt.date.fromisoformat(str(date_str))
    except ValueError:
        return None
    return (_dt.date.today() - d).days


def staleness_flags(fm: dict, current_season: int | None = None) -> list[str]:
    """Deterministic staleness warnings, driven purely by front-matter."""
    flags: list[str] = []
    season = fm.get("season")
    if current_season and isinstance(season, int):
        age = current_season - season
        if age >= 2:
            flags.append(
                f"STALE: season {season} is {age} seasons old - verify against "
                "current sources before use"
            )
        elif age == 1:
            flags.append(f"Note: season {season} is last season's content")

    d = days_since(fm.get("last_verified"))
    if d is not None:
        if d > 730:
            flags.append(
                f"NOT VERIFIED in {d // 365} years - treat as archival regardless of "
                "stated status"
            )
        elif d > 365:
            flags.append(f"Not verified in over a year ({d} days)")

    status = str(fm.get("status") or "current")
    if status == "draft":
        flags.append("UNREVIEWED DRAFT - not yet checked by a second person")
    elif status == "archival":
        flags.append("ARCHIVAL - historical record, not current practice")
    elif status == "deprecated":
        flags.append("DEPRECATED - do not use; see the superseding document")

    if str(fm.get("confidence")) == "low":
        flags.append("LOW CONFIDENCE - inferred or from a low-tier source")

    return flags


def hardware_flags(fm: dict) -> list[str]:
    """Hardware-mismatch warnings (section 14.6). Separate from staleness so that
    audit-log flag codes stay meaningful."""
    if fm.get("hardware_specific"):
        return [
            "HARDWARE-SPECIFIC - copy the pattern, never the constants; verify "
            "against your own hardware map"
        ]
    return []


def gate_of(fm: dict) -> str:
    return str(fm.get("mentor_gate") or "none")
