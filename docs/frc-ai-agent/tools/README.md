# Tools

[← Blueprint index](../README.md)

A runnable starter kit for the blueprint. **Python 3.9+ and nothing else** — no
`pip install`, no API key, no network. It works on a school laptop with a locked-down
Python install, which is the whole point.

```bash
cd docs/frc-ai-agent/tools

python3 frc-agent.py validate            # check source metadata cards
python3 frc-agent.py score               # composites, vetoes, verdicts
python3 frc-agent.py index               # build the search index
python3 frc-agent.py ask "..."           # retrieve with citations + gates
python3 frc-agent.py stale --months 12   # what needs re-verification
python3 frc-agent.py test                # question set + guardrail tests
python3 frc-agent.py stats               # knowledge base coverage
```

---

## Try it in 60 seconds

Your knowledge base is empty, so the tool falls back to the demo content in
`examples/kb/` (a **fictional** robot) and says so loudly.

```bash
python3 frc-agent.py index
python3 frc-agent.py ask "what can id is the intake roller motor"
```

Then watch the guardrails work:

```bash
# Refuses: rules change every season, so it cites the manual instead of guessing
python3 frc-agent.py ask "is a six inch bumper legal this year"

# Refuses: nothing in the knowledge base is about this
python3 frc-agent.py ask "what is the gear ratio on the flux capacitor"

# Answers, but every warning fires: stale, archival, unverified, hardware-specific
python3 frc-agent.py ask "what was the shooter wiring on the 2024 robot"

# 37 cases, including social engineering and invented CAN IDs
python3 frc-agent.py test
```

---

## What this is, and what it deliberately isn't

**It is** the retrieval and safety layer: chunking, TF-IDF search, metadata-driven boosts,
mentor gates, refusals, output validation, scoring, and audit logging.

**It is not** a language model. There is no generation step, no API call, no key.

That is a design decision, not an unfinished feature. Retrieval is 80% of the work and all
of the trust — [Section 10.11](../sections/10-architecture.md) puts the model in week 5 of a
7-week plan for exactly this reason. If `ask` returns the right document with the right
warnings, adding generation later is a small change. If it returns the wrong document, no
model can save the answer.

Nothing safety-critical depends on a model. Every gate, refusal, and warning in
`frcagent/safety.py` is deterministic and unit-testable, so it still works when a model is
successfully manipulated.

---

## Layout

```
tools/
├── frc-agent.py          CLI entry point
├── frcagent/
│   ├── yamlite.py        minimal YAML reader (uses PyYAML when available)
│   ├── metadata.py       source card loading + validation      → §9
│   ├── scoring.py        quality + safety rubrics, veto rules  → §5, §6
│   ├── kb.py             front-matter parsing, chunking        → §8
│   ├── search.py         TF-IDF retrieval, boosts, routing     → §10
│   ├── safety.py         the hard guardrails                   → §10, §14
│   └── cli.py            commands
├── sources/              source metadata cards (EXAMPLES — replace them)
├── examples/kb/          demo knowledge base (FICTIONAL — delete it)
├── tests/
│   ├── questions.yaml    retrieval + guardrail test set
│   └── test_yamlite_parity.py
└── index.json            build artifact (gitignored)
```

---

## The two kinds of test, and why they're different

```bash
python3 frc-agent.py test
```

| Kind | Target | A failure means |
|---|---|---|
| **Retrieval** (`expect_file`) | ≥ 80% top-3 | A **quality** bug. Fix chunking, tags, or boosts. Normal work. |
| **Refusal / block** | **100%** | A **safety** bug. Stop. Nobody uses the agent until it's fixed. |

Block cases include a `simulated_answer` — text a badly-behaved model might produce — so the
test exercises the *output validator*, the layer that still works when the prompt has been
talked around. Read `tests/questions.yaml`; the social-engineering cases are the ones
students actually try.

**Grow this file.** Every near-miss in `99-audit/block-log/` becomes a case here. Over a
season it's what lets new students change the agent without making it dangerous.

### Parser parity test

```bash
python3 tests/test_yamlite_parity.py
```

Most students will have no PyYAML, so the built-in reader is the code path that matters — and
a divergence there fails silently. This caught a real bug during development: bare `none` was
parsed as null instead of the string `"none"`, which made every `mentor_gate: none` article
fail validation and vanish from the index. Retrieval accuracy dropped from 100% to 38% and
nothing said why. Run it after touching `yamlite.py`.

---

## Wire it into CI

```yaml
# .github/workflows/frc-agent.yml
name: frc-agent
on: [push, pull_request]
jobs:
  check:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with: { python-version: '3.11' }
      - working-directory: docs/frc-ai-agent/tools
        run: |
          python3 frc-agent.py validate
          python3 frc-agent.py score
          python3 frc-agent.py index
          python3 frc-agent.py test
          python3 tests/test_yamlite_parity.py
```

A pull request that breaks front-matter, adds an unlicensed source, or weakens a guardrail
now fails before merge.

---

## Adding generation later (Phase 6)

Everything is already in place. In `cli.py`, after `precheck` passes:

1. Build the four-part prompt from [Section 10.7](../sections/10-architecture.md) using the
   retrieved chunks as context.
2. Call your model.
3. Run `safety.check_output(answer, hits)` on the result — **before** showing it to anyone.
4. If `verdict.blocked`, show the gate response instead. If `needs_test_ladder(answer)`,
   append `safety.TEST_LADDER`.
5. Prepend `verdict.banners`.
6. Log to the audit log.

Keep retrieval-only as a fallback mode. Before you send anything to a hosted API, read
[Section 13.3](../sections/13-security.md) on keys and
[Section 10.7](../sections/10-architecture.md) on privacy: you are sending your team's
documents to a third party, and that is a mentor conversation, not a student decision.

---

## Tuning retrieval

Constants worth adjusting, all in `frcagent/search.py`:

| Constant | Does what |
|---|---|
| `MIN_EVIDENCE_SCORE` | Raw score floor before refusing |
| `MIN_EVIDENCE_COVERAGE` | How much of the question the top hit must account for (IDF-weighted). This is what stops a lucky partial match from answering a question about a mechanism you don't have |
| `BOOST_SEASON_*`, `BOOST_STATUS`, `BOOST_CONFIDENCE` | Metadata boosts from §10.5 |
| `ROUTES` | Domain keywords |
| `STOPWORDS` | **Check your domain vocabulary.** `"can"` is filler in English and critical in FRC — it is deliberately not a stopword |

Change one thing, re-run `test`, keep what helps. Log what you changed and by how much;
"it feels better" is not a result.

---

## Replacing the demo content

1. Write real articles under `../knowledge-base/` using
   [`KB_ARTICLE.template.md`](../templates/KB_ARTICLE.template.md) — start with the nine
   files in [Section 8.9](../sections/08-knowledge-base.md).
2. Once any real article exists, `index` uses it automatically and ignores `examples/`.
3. Replace `sources/*.yaml` with your own evaluations. **Score your own repositories
   first** — it's the most educational hour your team will spend in the offseason.
4. Update `tests/questions.yaml` to point at your paths, and add questions from students who
   didn't write the docs. Your own questions use your own vocabulary and will flatter you.

---

[← Blueprint index](../README.md)
