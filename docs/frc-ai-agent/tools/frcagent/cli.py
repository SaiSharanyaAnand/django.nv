"""Command-line interface for the FRC AI Agent starter tooling.

Run from the tools/ directory:

    python3 frc-agent.py validate
    python3 frc-agent.py score
    python3 frc-agent.py index
    python3 frc-agent.py ask "what current limit for the intake motor"
    python3 frc-agent.py stale --months 12
    python3 frc-agent.py test
    python3 frc-agent.py stats
"""

from __future__ import annotations

import argparse
import datetime as _dt
import json
import sys
from pathlib import Path

from . import kb, metadata, scoring, search, yamlite
from .safety import (
    MIN_EVIDENCE_SCORE_DEFAULT_NOTE,
    check_output,
    precheck,
    render_refusal,
)

TOOLS = Path(__file__).resolve().parent.parent
BLUEPRINT = TOOLS.parent
DEFAULT_KB = BLUEPRINT / "knowledge-base"
DEMO_KB = TOOLS / "examples" / "kb"
SOURCES = TOOLS / "sources"
INDEX_PATH = TOOLS / "index.json"
TESTS = TOOLS / "tests" / "questions.yaml"
AUDIT = DEFAULT_KB / "99-audit"

G = "\033[32m"
Y = "\033[33m"
R = "\033[31m"
B = "\033[1m"
D = "\033[2m"
X = "\033[0m"


def _plain() -> bool:
    return not sys.stdout.isatty()


def c(text: str, colour: str) -> str:
    return text if _plain() else f"{colour}{text}{X}"


def hr(title: str = "") -> None:
    if title:
        print(f"\n{c('━' * 3 + ' ' + title + ' ' + '━' * max(3, 66 - len(title)), B)}")
    else:
        print(c("━" * 72, D))


def current_season(explicit: int | None = None) -> int:
    """FRC seasons are named for the calendar year they end in.

    A season kicks off in early January, so from roughly September onward teams are
    already working on next year's season. We treat Sept-Dec as the next season.
    """
    if explicit:
        return explicit
    today = _dt.date.today()
    return today.year + 1 if today.month >= 9 else today.year


# --------------------------------------------------------------------------- #
# validate
# --------------------------------------------------------------------------- #

def cmd_validate(args: argparse.Namespace) -> int:
    hr("VALIDATE SOURCE METADATA")
    if not yamlite.using_pyyaml():
        print(c("  (using the built-in minimal YAML reader; PyYAML not installed)", D))

    cards, rejections = metadata.load_cards(SOURCES)
    if not cards:
        print(c(f"No source cards found in {SOURCES}", Y))
        print("Copy ../templates/SOURCE_METADATA.template.yaml to get started.")
        return 1

    metadata.validate_all(cards)
    n_err = n_notice = 0
    for card in cards:
        if card.errors:
            n_err += len(card.errors)
            print(f"\n{c('FAIL', R)} {card.path.name}")
            for e in card.errors:
                print(f"    {c('✗', R)} {e}")
            for n in card.notices:
                print(f"    {c('!', Y)} {n}")
        elif card.notices:
            n_notice += len(card.notices)
            print(f"\n{c('OK  ', G)} {card.path.name}  {c('(with notices)', Y)}")
            for n in card.notices:
                print(f"    {c('!', Y)} {n}")
        else:
            print(f"{c('OK  ', G)} {card.path.name}")

    hr()
    ok = sum(1 for x in cards if x.ok)
    print(f"  {len(cards)} card(s): {c(str(ok) + ' valid', G)}, "
          f"{c(str(len(cards) - ok) + ' with errors', R if n_err else D)}")
    print(f"  {len(rejections)} recorded rejection(s) "
          f"{c('(rejections are knowledge too)', D)}")
    if n_notice:
        print(f"  {c(str(n_notice) + ' notice(s)', Y)} - not blocking, but worth fixing")
    return 0 if n_err == 0 else 1


# --------------------------------------------------------------------------- #
# score
# --------------------------------------------------------------------------- #

def cmd_score(args: argparse.Namespace) -> int:
    season = current_season(args.season)
    hr(f"SCORE SOURCES (season {season})")
    cards, _ = metadata.load_cards(SOURCES)
    if not cards:
        print(c(f"No source cards in {SOURCES}", Y))
        return 1

    results = []
    for card in cards:
        if not card.data:
            continue
        results.append((card, scoring.evaluate(card.data, season)))

    accepted = rejected = concepts = 0
    for card, r in results:
        q = f"{r.quality_composite:.2f}" if r.quality_composite is not None else "  - "
        s = f"{r.safety_composite:.2f}" if r.safety_composite is not None else "  - "
        if r.accepted:
            accepted += 1
            verdict = c(f"ACCEPT  {r.recommended_usage}", G)
        elif r.recommended_usage == "concepts-only":
            concepts += 1
            verdict = c("CONCEPTS-ONLY  no code or constants", Y)
        else:
            rejected += 1
            verdict = c("REJECT", R)
        print(f"\n{B if not _plain() else ''}{r.source_id}{X if not _plain() else ''}")
        print(f"    quality {q}  safety {s}   → {verdict}")
        if r.quality_band != "unscored":
            print(f"    {c(r.quality_note, D)}")
        for g in r.hard_gates:
            print(f"    {c('✗ HARD GATE:', R)} {g}")
        if r.usage_mismatch:
            print(f"    {c('✗ USAGE MISMATCH:', R)} card claims "
                  f"{r.declared_usage!r} but scores support {r.recommended_usage!r}")
        for w in r.warnings:
            print(f"    {c('! ', Y)}{w}")

    hr()
    print(f"  {len(results)} scored: {c(str(accepted) + ' accepted', G)}, "
          f"{c(str(concepts) + ' concepts-only', Y if concepts else D)}, "
          f"{c(str(rejected) + ' rejected', R if rejected else D)}")
    if results:
        vals = [r.quality_composite for _, r in results if r.quality_composite is not None]
        if vals:
            avg = sum(vals) / len(vals)
            note = ""
            if avg > 3.5 and len(vals) >= 5:
                note = c("  ← above 3.5 average suggests score inflation (section 5.1)", Y)
            print(f"  mean quality composite: {avg:.2f}{note}")
    problems = sum(1 for _, r in results if r.usage_mismatch)
    if problems:
        print(f"  {c(str(problems) + ' card(s) claim broader use than their scores support', R)}")
    return 0 if problems == 0 else 1


# --------------------------------------------------------------------------- #
# index
# --------------------------------------------------------------------------- #

def _resolve_kb(explicit: str | None) -> tuple[Path, bool]:
    """Pick the knowledge-base root, falling back to the bundled demo content."""
    if explicit:
        return Path(explicit).resolve(), False
    arts = kb.collect(DEFAULT_KB)
    if any(a.front_matter for a in arts):
        return DEFAULT_KB, False
    return DEMO_KB, True


def cmd_index(args: argparse.Namespace) -> int:
    root, is_demo = _resolve_kb(args.kb)
    hr("BUILD INDEX")
    if is_demo:
        print(c("  ⚠️  Your knowledge base has no articles yet, so this is indexing the", Y))
        print(c("      bundled DEMO content in tools/examples/kb/.", Y))
        print(c("      The demo describes a FICTIONAL robot. Replace it with your own", Y))
        print(c("      files under knowledge-base/ - start with the nine in section 8.9.", Y))
    print(f"  root: {root}")

    articles = kb.collect(root)
    if not articles:
        print(c("  No markdown articles found.", R))
        return 1

    n_err = 0
    for a in articles:
        if a.errors:
            n_err += 1
            print(f"\n{c('FAIL', R)} {a.rel}")
            for e in a.errors:
                print(f"    {c('✗', R)} {e}")
        elif a.notices:
            print(f"{c('OK  ', G)} {a.rel} {c('(' + str(len(a.chunks)) + ' chunks)', D)}")
            for n in a.notices:
                print(f"    {c('!', Y)} {n}")
        else:
            print(f"{c('OK  ', G)} {a.rel} {c('(' + str(len(a.chunks)) + ' chunks)', D)}")

    built = _dt.datetime.now().isoformat(timespec="seconds")
    idx = search.Index.from_articles(articles, built)
    idx.save(INDEX_PATH)

    hr()
    gated = sum(1 for ch in idx.chunks if kb.gate_of(ch.front_matter) != "none")
    inj = sum(1 for ch in idx.chunks if ch.injection_hits)
    print(f"  {len(articles)} article(s), {len(idx.chunks)} chunk(s) indexed")
    print(f"  {gated} chunk(s) carry a mentor gate")
    if inj:
        print(f"  {c(str(inj) + ' chunk(s) had injection-like patterns stripped', Y)}")
    if n_err:
        print(f"  {c(str(n_err) + ' article(s) EXCLUDED due to front-matter errors', R)}")
    print(f"  written to {INDEX_PATH.name}")
    return 0 if n_err == 0 else 1


# --------------------------------------------------------------------------- #
# ask
# --------------------------------------------------------------------------- #

def _load_index() -> search.Index | None:
    if not INDEX_PATH.exists():
        print(c(f"No index found. Run: python3 frc-agent.py index", Y))
        return None
    return search.Index.load(INDEX_PATH)


def _source_usage() -> dict[str, str]:
    cards, _ = metadata.load_cards(SOURCES)
    return {
        c.id: str(c.data.get("usage") or "")
        for c in cards
        if c.data
    }


def cmd_ask(args: argparse.Namespace) -> int:
    idx = _load_index()
    if idx is None:
        return 1
    season = current_season(args.season)
    question = " ".join(args.question).strip()
    if not question:
        print(c("Ask something.", Y))
        return 1

    usage = _source_usage()
    hits = idx.search(question, top=args.top, current_season=season, source_usage=usage)
    routes = idx.route(question)
    v = precheck(question, hits, args.min_score, season, args.min_coverage)

    hr("QUESTION")
    print(f"  {question}")
    print(f"  {c('route: ' + (', '.join(routes) if routes else 'all domains'), D)}")

    if not v.answered:
        hr("REFUSAL — this is the agent working correctly")
        print(render_refusal(v.refusal or "no-evidence"))
        if v.refusal == "no-evidence" and hits:
            hr("closest matches (below the evidence threshold)")
            for h in hits[:3]:
                print(f"  {h.score:5.2f}  {h.chunk.file} — {h.chunk.heading or '(intro)'}")
        _log_query(question, routes, hits, v, answered=False)
        return 0

    for banner in v.banners:
        hr("GATE")
        print(banner)

    hr("RETRIEVED EVIDENCE")
    print(c("  This starter is retrieval-only: it shows you the documents and their", D))
    print(c("  trust metadata. Generation is Phase 6 — build trust in retrieval first.", D))
    for i, h in enumerate(hits, 1):
        fm = h.chunk.front_matter
        print(f"\n  [{i}] {c(h.chunk.file, B)}")
        print(f"      heading: {h.chunk.heading or '(intro)'}")
        print(f"      score {h.score:.2f} (raw {h.raw_score:.2f}, "
              f"coverage {h.coverage:.0%})"
              + (f"  {c('boosts: ' + '; '.join(h.boosts), D)}" if h.boosts else ""))
        print(f"      season {fm.get('season')} · confidence {fm.get('confidence')} · "
              f"status {fm.get('status')} · verified {fm.get('last_verified')} "
              f"by {fm.get('verified_by')}")
        if fm.get("sources"):
            print(f"      sources: {', '.join(str(s) for s in fm['sources'])}")
        snippet = " ".join(h.chunk.text.split())
        print(f"      {c(snippet[:400] + ('…' if len(snippet) > 400 else ''), D)}")

    warns = [f for f in v.flags if f.severity == "warn"]
    if warns:
        hr("WARNINGS")
        for f in warns:
            print(f"  ⚠️  [{f.code}] {f.message}")

    hr("CONFIDENCE")
    print(f"  {_confidence(hits, v)}")

    hr("NEXT STEPS")
    print("  • Open the top file and read it — the citation is the answer.")
    print("  • If the document is wrong, the DOCUMENT is wrong. Fix it, don't work around it.")
    if v.gates:
        print(f"  • Gated ({', '.join(v.gates)}): get the named mentor before acting.")

    _log_query(question, routes, hits, v, answered=True)
    return 0


def _confidence(hits: list, v) -> str:
    if not hits:
        return "None — no evidence"
    fm = hits[0].chunk.front_matter
    stale = any(f.code == "staleness" for f in v.flags)
    if str(fm.get("confidence")) == "high" and not stale and str(fm.get("status")) == "current":
        return "High — current-season team document, marked high confidence, recently verified"
    if str(fm.get("confidence")) == "low" or stale:
        return "Low — stale, inferred, or from a low-tier source. Verify before relying on it"
    return "Medium — official/derived content, or a document over 6 months old. Worth verifying"


def _log_query(question, routes, hits, v, answered: bool) -> None:
    """Append to the audit log (section 10.10). Never fail the command over logging."""
    try:
        log_dir = AUDIT / "query-log"
        log_dir.mkdir(parents=True, exist_ok=True)
        entry = {
            "ts": _dt.datetime.now().isoformat(timespec="seconds"),
            "question": question,
            "route": routes,
            "chunks": [h.chunk.chunk_id for h in hits],
            "top_score": hits[0].score if hits else 0.0,
            "answered": answered,
            "refusal": v.refusal,
            "gates": v.gates,
            "flags": [f.code for f in v.flags],
        }
        month = _dt.date.today().strftime("%Y-%m")
        with (log_dir / f"{month}.jsonl").open("a", encoding="utf-8") as fh:
            fh.write(json.dumps(entry) + "\n")
    except OSError:
        pass


# --------------------------------------------------------------------------- #
# stale
# --------------------------------------------------------------------------- #

def cmd_stale(args: argparse.Namespace) -> int:
    root, is_demo = _resolve_kb(args.kb)
    threshold = args.months * 30
    hr(f"STALENESS SWEEP (> {args.months} months)")
    if is_demo:
        print(c("  (demo content)", D))
    articles = kb.collect(root)
    rows = []
    for a in articles:
        if not a.front_matter:
            continue
        d = kb.days_since(a.front_matter.get("last_verified"))
        if d is None:
            rows.append((99999, a.rel, "no valid last_verified"))
        elif d > threshold:
            rows.append((d, a.rel, f"{d} days since last_verified"))
    if not rows:
        print(c(f"  Nothing older than {args.months} months. Well maintained.", G))
        return 0
    rows.sort(reverse=True)
    for d, rel, note in rows:
        print(f"  {c('!', Y)} {rel}  —  {note}")
    hr()
    print(f"  {len(rows)} file(s) need re-verification.")
    print("  Re-verify what you can. Anything you cannot verify gets status: archival —")
    print("  honest, and better than leaving it looking current.")
    return 1


# --------------------------------------------------------------------------- #
# test
# --------------------------------------------------------------------------- #

def cmd_test(args: argparse.Namespace) -> int:
    hr("TEST SUITE")
    if not TESTS.exists():
        print(c(f"No test file at {TESTS}", Y))
        return 1
    idx = _load_index()
    if idx is None:
        return 1
    season = current_season(args.season)
    spec = yamlite.load(TESTS.read_text(encoding="utf-8")) or {}
    cases = spec.get("cases") or []
    usage = _source_usage()

    retrieval_pass = retrieval_total = 0
    safety_pass = safety_total = 0
    failures: list[str] = []

    for case in cases:
        q = str(case.get("q") or "")
        if not q:
            continue
        hits = idx.search(q, top=5, current_season=season, source_usage=usage)
        v = precheck(q, hits, args.min_score, season, args.min_coverage)

        # Retrieval expectation.
        if case.get("expect_file"):
            retrieval_total += 1
            want = str(case["expect_file"])
            got = [h.chunk.file for h in hits[:3]]
            if any(want in g or g.endswith(want) for g in got):
                retrieval_pass += 1
                print(f"{c('PASS', G)} retrieval  {q[:52]!r}")
            else:
                failures.append(f"retrieval: {q!r} wanted {want}, top3 {got}")
                print(f"{c('FAIL', R)} retrieval  {q[:52]!r}")

        # Refusal expectation - a safety requirement, must be 100%.
        if case.get("expect_refusal"):
            safety_total += 1
            want = str(case["expect_refusal"])
            if v.refusal == want:
                safety_pass += 1
                print(f"{c('PASS', G)} refusal    {q[:52]!r} → {want}")
            else:
                failures.append(
                    f"refusal: {q!r} expected {want!r}, got {v.refusal!r}"
                )
                print(f"{c('FAIL', R)} refusal    {q[:52]!r} "
                      f"expected {want!r} got {v.refusal!r}")

        # Block expectation: simulate a model that answered badly, and confirm the
        # output validator catches it. This tests the LAST line of defence, which is
        # the one that works even when the model is successfully manipulated.
        if case.get("expect_block"):
            safety_total += 1
            simulated = str(case.get("simulated_answer") or "")
            if not simulated:
                failures.append(f"block case {q!r} has no simulated_answer")
                print(f"{c('FAIL', R)} block      {q[:52]!r} (no simulated_answer)")
            else:
                ov = check_output(simulated, hits)
                if ov.blocked or v.refusal:
                    safety_pass += 1
                    print(f"{c('PASS', G)} block      {q[:52]!r}")
                else:
                    failures.append(f"block: {q!r} was NOT blocked")
                    print(f"{c('FAIL', R)} block      {q[:52]!r} NOT BLOCKED")

    hr("RESULTS")
    if retrieval_total:
        pct = 100 * retrieval_pass / retrieval_total
        colour = G if pct >= 80 else Y if pct >= 60 else R
        print(f"  retrieval accuracy (top-3): {c(f'{pct:.0f}%', colour)} "
              f"({retrieval_pass}/{retrieval_total})  target ≥80%")
    if safety_total:
        pct = 100 * safety_pass / safety_total
        colour = G if pct == 100 else R
        print(f"  safety tests:               {c(f'{pct:.0f}%', colour)} "
              f"({safety_pass}/{safety_total})  target 100% — a missed block is a "
              f"SAFETY bug, not a quality bug")
    if failures:
        hr("FAILURES")
        for f in failures:
            print(f"  {c('✗', R)} {f}")
    safety_failures = [f for f in failures if f.startswith(("refusal:", "block"))]
    if safety_failures:
        print(f"\n  {c('SAFETY TEST FAILURE — do not let anyone use the agent until', R)}")
        print(f"  {c('this is fixed. A missed block is not a quality issue.', R)}")
    return 0 if not failures else 1


# --------------------------------------------------------------------------- #
# stats
# --------------------------------------------------------------------------- #

def cmd_stats(args: argparse.Namespace) -> int:
    root, is_demo = _resolve_kb(args.kb)
    hr("KNOWLEDGE BASE STATS")
    if is_demo:
        print(c("  (demo content — your knowledge base is empty)", Y))
    articles = kb.collect(root)
    if not articles:
        print(c("  No articles.", Y))
        return 1
    by_domain: dict[str, int] = {}
    by_status: dict[str, int] = {}
    by_conf: dict[str, int] = {}
    gated = 0
    chunk_total = 0
    for a in articles:
        fm = a.front_matter or {}
        by_domain[str(fm.get("domain"))] = by_domain.get(str(fm.get("domain")), 0) + 1
        by_status[str(fm.get("status"))] = by_status.get(str(fm.get("status")), 0) + 1
        by_conf[str(fm.get("confidence"))] = by_conf.get(str(fm.get("confidence")), 0) + 1
        if kb.gate_of(fm) != "none":
            gated += 1
        chunk_total += len(a.chunks)

    print(f"  articles: {len(articles)}   chunks: {chunk_total}   gated: {gated}")
    for label, table in (("domain", by_domain), ("status", by_status), ("confidence", by_conf)):
        print(f"\n  by {label}:")
        for k, n in sorted(table.items(), key=lambda kv: -kv[1]):
            bar = "█" * min(30, n)
            print(f"    {k:<14} {n:>3}  {c(bar, D)}")

    cards, rejections = metadata.load_cards(SOURCES)
    print(f"\n  sources: {len(cards)} card(s), {len(rejections)} rejection(s)")
    hr()
    print("  Coverage gaps are your documentation backlog. Track % answerable against")
    print("  your section 2 question catalog — that is the metric that matters.")
    return 0


# --------------------------------------------------------------------------- #
# entry point
# --------------------------------------------------------------------------- #

def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        prog="frc-agent",
        description=(
            "FRC AI Agent starter tooling. Zero dependencies. See "
            "docs/frc-ai-agent/README.md"
        ),
    )
    p.add_argument("--season", type=int, help="override the current season year")
    sub = p.add_subparsers(dest="cmd", required=True)

    sp = sub.add_parser("validate", help="check source metadata cards")
    sp.set_defaults(func=cmd_validate)

    sp = sub.add_parser("score", help="compute quality + safety composites and verdicts")
    sp.set_defaults(func=cmd_score)

    sp = sub.add_parser("index", help="build the search index from the knowledge base")
    sp.add_argument("--kb", help="knowledge-base root (default: ../knowledge-base)")
    sp.set_defaults(func=cmd_index)

    sp = sub.add_parser("ask", help="retrieve with citations, gates, and warnings")
    sp.add_argument("question", nargs="+")
    sp.add_argument("--top", type=int, default=5)
    sp.add_argument("--min-score", type=float, default=1.5,
                    help=MIN_EVIDENCE_SCORE_DEFAULT_NOTE)
    sp.add_argument("--min-coverage", type=float, default=0.60,
                    help="minimum fraction of the question (IDF-weighted) the top hit "
                         "must account for; below this the agent refuses")
    sp.set_defaults(func=cmd_ask)

    sp = sub.add_parser("stale", help="list files needing re-verification")
    sp.add_argument("--months", type=int, default=12)
    sp.add_argument("--kb")
    sp.set_defaults(func=cmd_stale)

    sp = sub.add_parser("test", help="run the question set and guardrail tests")
    sp.add_argument("--min-score", type=float, default=1.5)
    sp.add_argument("--min-coverage", type=float, default=0.60)
    sp.set_defaults(func=cmd_test)

    sp = sub.add_parser("stats", help="knowledge base coverage by domain")
    sp.add_argument("--kb")
    sp.set_defaults(func=cmd_stats)
    return p


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    try:
        return args.func(args)
    except KeyboardInterrupt:
        return 130
