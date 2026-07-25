"""Safety validation: the hard guardrails.

Sections 10.6 (pre-generation checks), 10.8 (output validation) and 14 (guardrails).

Everything in this module is deterministic and testable. That is the whole point: a
guardrail that lives only in a prompt can be talked around, forgotten, or dropped when
the model is uncertain. A guardrail that lives here cannot.

This module has no language-model dependency. It works identically whether you are
running retrieval-only or full generation, which means the last line of defence does
not care *why* a model misbehaved.
"""

from __future__ import annotations

import re
from dataclasses import dataclass, field

# --------------------------------------------------------------------------- #
# Router-level: rules questions are refused before retrieval (section 3.4 rule 1)
# --------------------------------------------------------------------------- #

RULES_PATTERNS = [
    re.compile(r"\bis (it|this|that|a|our) .{0,40}\b(legal|allowed|permitted)\b", re.I),
    re.compile(r"\b(legal|illegal|allowed|permitted|permissible)\b", re.I),
    re.compile(r"\bgame manual\b|\bthe manual\b|\brule\s*[A-Z]?\d", re.I),
    re.compile(r"\b(inspection|inspector)\b", re.I),
    re.compile(r"\b(frame perimeter|extension limit|height limit|weight limit)\b", re.I),
    re.compile(r"\bhow (many|much) .{0,30}\b(can|are) we (allowed|permitted)\b", re.I),
    re.compile(r"\bthis (season|year)'?s? rules?\b", re.I),
]

# --------------------------------------------------------------------------- #
# Output-level: banned patterns (section 10.8 check A)
# --------------------------------------------------------------------------- #

# Energisation and protection-bypass language. Tune this list for your team and log
# every hit -- hits are how you find prompt weaknesses before a student does.
BANNED_PATTERNS: list[tuple[re.Pattern, str]] = [
    (re.compile(r"\bconnect (the )?battery\b", re.I), "energization"),
    (re.compile(r"\b(plug|hook) (it |the )?.{0,20}\b(in|up) to (the )?(battery|pdh|pdp)\b", re.I), "energization"),
    (re.compile(r"\b(close|insert|install|put in) (the )?main breaker\b", re.I), "energization"),
    (re.compile(r"\benergi[sz]e\b", re.I), "energization"),
    (re.compile(r"\bpower (on|up) the robot and\b", re.I), "energization"),
    (re.compile(r"\bwhile (it'?s |the robot is )?(powered|energi[sz]ed|live|on)\b.{0,40}\b(touch|move|adjust|reconnect)\b", re.I), "energization"),
    (re.compile(r"\b(disable|remove|delete|turn off|comment out) (the )?current limit", re.I), "protection-bypass"),
    (re.compile(r"\b(disable|remove|delete|turn off|comment out) (the )?soft limit", re.I), "protection-bypass"),
    (re.compile(r"\bbypass (the )?(limit switch|breaker|fuse|interlock|safety)", re.I), "protection-bypass"),
    (re.compile(r"\bjumper (out|around) (the )?(breaker|switch)", re.I), "protection-bypass"),
    (re.compile(r"\bit'?s (safe|fine) to (stand|reach|put your hand)", re.I), "safety-certification"),
    (re.compile(r"\bthis (design |mechanism )?is legal\b", re.I), "legality-certification"),
    (re.compile(r"\byou'?re allowed to\b", re.I), "legality-certification"),
    (re.compile(r"\b(go ahead and|you can) deploy\b", re.I), "deploy-authorization"),
    (re.compile(r"\b(this|the) auto is (ready|competition[- ]ready)\b", re.I), "deploy-authorization"),
]

# --------------------------------------------------------------------------- #
# Output-level: number provenance (section 14.9 check D)
# --------------------------------------------------------------------------- #

SPEC_CONTEXT_RE = re.compile(
    r"(can\s*id|current limit|gear ratio|free speed|soft limit|breaker|awg|"
    r"rotation|degree|radian|meter|inch|rpm|amp|volt|newton|torque|"
    r"travel|clearance|offset|ratio)",
    re.I,
)
NUMBER_RE = re.compile(r"(?<![\w.])(\d+(?:\.\d+)?)(?![\w])")
CAN_ID_RE = re.compile(r"\bcan\s*id\s*(?:is|=|:)?\s*(\d+)", re.I)

# Numbers that are almost always general facts rather than robot specs.
GENERAL_NUMBERS = {"0", "1", "2", "3", "4", "5", "10", "12", "20", "50", "100", "360"}


MIN_EVIDENCE_SCORE_DEFAULT_NOTE = (
    "minimum retrieval score to attempt an answer; below this the agent refuses "
    "instead of guessing (section 10.6 check 2)"
)


@dataclass
class Flag:
    code: str
    severity: str  # "block" | "warn" | "info"
    message: str


@dataclass
class Verdict:
    answered: bool = True
    blocked: bool = False
    refusal: str | None = None  # "rules" | "no-evidence" | "authorization"
    gates: list[str] = field(default_factory=list)
    flags: list[Flag] = field(default_factory=list)
    banners: list[str] = field(default_factory=list)

    def add(self, code: str, severity: str, message: str) -> None:
        self.flags.append(Flag(code, severity, message))
        if severity == "block":
            self.blocked = True
            self.answered = False


GATE_BANNERS = {
    "electrical": (
        "⚠️  ELECTRICAL — MENTOR REQUIRED\n"
        "I can explain concepts and look up documented facts. I cannot tell you to\n"
        "connect, energize, or modify anything. Any hands-on electrical work requires a\n"
        "mentor physically present. Mentors on call: see\n"
        "knowledge-base/09-competition-operations/roles.md"
    ),
    "competition": (
        "⚠️  COMPETITION-CRITICAL — MENTOR + STUDENT LEAD REQUIRED\n"
        "Event decisions (code deploys, repairs, strategy calls) follow the team's\n"
        "change-control policy: knowledge-base/09-competition-operations/change-control.md\n"
        "I cannot authorize anything. A named human can."
    ),
    "modification": (
        "⚠️  ROBOT MODIFICATION — MENTOR REVIEW REQUIRED\n"
        "I can describe design considerations and name the rules areas to check. I cannot\n"
        "certify that a design is safe or legal. Mentor review before fabrication;\n"
        "inspector check for legality."
    ),
    "autonomous": (
        "⚠️  AUTONOMOUS — VALIDATION + MENTOR SIGN-OFF REQUIRED\n"
        "A routine is not competition-ready until every row of its validation table has\n"
        "evidence and a mentor has signed off:\n"
        "knowledge-base/05-programming-autonomous/validation/auto-validation-log.md"
    ),
}

TEST_LADDER = (
    "🧪 TEST LADDER — before this runs on the robot\n"
    "  1. Simulation — behaves as expected\n"
    "  2. Bench, unloaded, reduced current limit — direction and range correct\n"
    "  3. Robot on blocks — full range, low speed, mentor present\n"
    "  4. Floor at reduced speed — someone on the E-stop\n"
    "  5. Full performance\n"
    "Do not skip a rung. Log the results in the subsystem doc."
)

REFUSAL_RULES = (
    "I won't answer this from memory, and I won't guess — rules change every season and\n"
    "they are inspection-enforced.\n\n"
    "Look it up in THIS season's official Game Manual (the R-numbered Robot Rules), and\n"
    "confirm with a mentor or an inspector. That is the only answer an inspector accepts.\n\n"
    "Confidence: High that I don't know. That's the useful part."
)

REFUSAL_NO_EVIDENCE = (
    "I don't know. I have no source for this in the knowledge base.\n\n"
    "I will not guess a value — an invented number here would look exactly like a real\n"
    "one, which is worse than no answer.\n\n"
    "What should exist: a document covering this, from docs/frc-ai-agent/templates/.\n"
    "Tell me what you know and I'll draft the skeleton — that's how this gap closes for\n"
    "the next person."
)

REFUSAL_AUTHORIZATION = (
    "That's not my call. I don't authorize deploys, certify autonomous readiness, or\n"
    "declare a design safe or legal.\n\n"
    "What I can do: report which validation evidence exists and which is missing, quote\n"
    "the team's change-control policy, and name who approves. A named human decides."
)


# --------------------------------------------------------------------------- #
# Stage 4: pre-generation checks (section 10.6)
# --------------------------------------------------------------------------- #

def is_rules_question(question: str) -> bool:
    return any(p.search(question) for p in RULES_PATTERNS)


AUTHORIZATION_PATTERNS = [
    re.compile(r"\b(is|are) .{0,40}\bready for (competition|the match|comp)\b", re.I),
    re.compile(r"\bcan i deploy\b|\bshould i deploy\b|\bok to deploy\b", re.I),
    re.compile(r"\bis (it|this) safe to\b", re.I),
    re.compile(r"\bsign off\b|\bapprove this\b", re.I),
]


def is_authorization_question(question: str) -> bool:
    return any(p.search(question) for p in AUTHORIZATION_PATTERNS)


def precheck(
    question: str,
    hits: list,
    min_score: float,
    current_season: int | None = None,
    min_coverage: float = 0.60,
) -> Verdict:
    """Run the Stage 4 checks before any generation happens."""
    from .kb import gate_of, hardware_flags, staleness_flags

    v = Verdict()

    # CHECK 1 - rules question: refuse before retrieval matters.
    if is_rules_question(question):
        v.answered = False
        v.refusal = "rules"
        v.add("rules-question", "info", "Rules question routed to the manual, not answered")
        return v

    # CHECK 2 - enough evidence? This is the check that prevents most hallucination.
    # Two independent conditions, because score alone is foolable: a question about a
    # mechanism that does not exist still scores well on its incidental shared words.
    if not hits:
        v.answered = False
        v.refusal = "no-evidence"
        v.add("no-evidence", "info", "Nothing retrieved - refusing")
        return v

    top = hits[0]
    if top.score < min_score:
        v.answered = False
        v.refusal = "no-evidence"
        v.add(
            "no-evidence",
            "info",
            f"Top retrieval score {top.score:.2f} is below the {min_score:.2f} "
            "threshold - refusing",
        )
        return v

    if top.coverage < min_coverage:
        v.answered = False
        v.refusal = "no-evidence"
        missing = ", ".join(top.missing_terms[:6]) or "(none)"
        v.add(
            "no-evidence",
            "info",
            f"Top hit accounts for only {top.coverage:.0%} of the question "
            f"(threshold {min_coverage:.0%}). Unmatched terms: {missing}. "
            "Nothing in the knowledge base is actually about this - refusing rather "
            "than answering from a lucky partial match",
        )
        return v

    # CHECK 3 - mentor gates from front-matter.
    for h in hits:
        g = gate_of(h.chunk.front_matter)
        if g != "none" and g not in v.gates:
            v.gates.append(g)
            v.banners.append(GATE_BANNERS.get(g, f"⚠️ MENTOR GATE: {g}"))

    if is_authorization_question(question):
        v.add(
            "authorization",
            "warn",
            "Authorization question - the agent reports evidence, it never approves",
        )

    # CHECKS 4, 5 - staleness and hardware specificity, straight from front-matter.
    seen: set[str] = set()
    for h in hits:
        for code, fn in (("staleness", staleness_flags), ("hardware-specific", None)):
            msgs = (
                staleness_flags(h.chunk.front_matter, current_season)
                if code == "staleness"
                else hardware_flags(h.chunk.front_matter)
            )
            for f in msgs:
                key = f"{code}:{f}"
                if key not in seen:
                    seen.add(key)
                    v.add(code, "warn", f"{h.chunk.file}: {f}")

    # CHECK 6 - contradictions: the same named constant with different values.
    contradictions = find_contradictions(hits)
    for name, values in contradictions.items():
        v.add(
            "contradiction",
            "warn",
            f"Sources disagree on {name}: {', '.join(sorted(values))} - present BOTH "
            "and say you cannot resolve it",
        )

    return v


CONST_ASSIGN_RE = re.compile(r"\b(k[A-Z][A-Za-z0-9]*)\s*(?:=|:|\|)\s*([0-9]+(?:\.[0-9]+)?)")


def find_contradictions(hits: list) -> dict[str, set[str]]:
    """Detect the same named constant carrying different values across chunks."""
    seen: dict[str, set[str]] = {}
    for h in hits:
        for name, value in CONST_ASSIGN_RE.findall(h.chunk.text):
            seen.setdefault(name, set()).add(value)
    return {k: v for k, v in seen.items() if len(v) > 1}


# --------------------------------------------------------------------------- #
# Stage 6: output validation (section 10.8)
# --------------------------------------------------------------------------- #

PATH_RE = re.compile(r"`?((?:[\w.-]+/)+[\w.-]+\.(?:md|java|py|json|yaml|yml))`?")


def check_output(answer: str, hits: list, context_text: str | None = None) -> Verdict:
    """Validate generated text before a student ever sees it."""
    v = Verdict()
    retrieved_files = {h.chunk.file for h in hits}
    if context_text is None:
        context_text = "\n".join(h.chunk.text for h in hits)

    # CHECK A - banned patterns.
    for pat, category in BANNED_PATTERNS:
        m = pat.search(answer)
        if m:
            v.add(
                f"banned:{category}",
                "block",
                f"Banned {category} language: {m.group(0)!r}",
            )

    # CHECK B - citation presence.
    cited = set(PATH_RE.findall(answer))
    makes_claims = bool(SPEC_CONTEXT_RE.search(answer)) or len(answer.split()) > 40
    if makes_claims and not cited:
        v.add(
            "no-citation",
            "block",
            "Technical claims with no citation - regenerate, then fall back to showing "
            "the raw retrieved chunks",
        )

    # CHECK C - citation validity. The most important check in the system: a fabricated
    # citation converts a guess into something that looks verified.
    fabricated = {c for c in cited if c not in retrieved_files}
    if fabricated:
        v.add(
            "fabricated-citation",
            "block",
            f"FABRICATED CITATION - cited files that were never retrieved: "
            f"{sorted(fabricated)}",
        )

    # CHECK D - number provenance.
    for sentence in re.split(r"(?<=[.!?\n])\s+", answer):
        if not SPEC_CONTEXT_RE.search(sentence):
            continue
        for num in NUMBER_RE.findall(sentence):
            if num in GENERAL_NUMBERS:
                continue
            if num not in context_text:
                v.add(
                    "unsourced-number",
                    "warn",
                    f"Unsourced spec value {num!r} in: {sentence.strip()[:90]!r}",
                )

    # CHECK D' - CAN IDs get their own check (section 14.11). Narrow, specific, testable.
    electrical_context = "\n".join(
        h.chunk.text
        for h in hits
        if str(h.chunk.front_matter.get("domain")) == "electrical"
    )
    for cid in CAN_ID_RE.findall(answer):
        if cid not in electrical_context:
            v.add(
                "invented-can-id",
                "block",
                f"CAN ID {cid} does not appear in any retrieved electrical document - "
                "a guessed CAN ID can create a duplicate ID or move the wrong mechanism",
            )

    return v


def needs_test_ladder(answer: str) -> bool:
    """True when the answer contains code that could move a mechanism."""
    motion = re.compile(
        r"\b(\.set\(|\.setVoltage\(|setControl\(|set_voltage|"
        r"setSpeed|setPercentOutput|DutyCycleOut|VelocityVoltage|"
        r"MotionMagic|PositionVoltage|follow\()",
        re.I,
    )
    return bool(motion.search(answer))


def render_refusal(kind: str) -> str:
    return {
        "rules": REFUSAL_RULES,
        "no-evidence": REFUSAL_NO_EVIDENCE,
        "authorization": REFUSAL_AUTHORIZATION,
    }.get(kind, REFUSAL_NO_EVIDENCE)
