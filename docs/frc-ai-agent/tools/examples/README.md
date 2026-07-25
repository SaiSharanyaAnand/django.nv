# Demo Content

[← tools](../README.md)

`kb/` holds a handful of knowledge-base articles describing a **completely fictional robot**,
so the tooling has something to index before your team has written anything.

**Every value in here is made up.** The CAN IDs, current limits, and gear ratios describe no
real robot. They exist to demonstrate the format — in particular the front-matter, the
constants-with-derivations table, and how mentor gates and staleness warnings get triggered.

## Try it

```bash
cd ..
python3 frc-agent.py index
python3 frc-agent.py ask "what can id is the intake motor"
python3 frc-agent.py ask "what current limit for the intake"
python3 frc-agent.py ask "is a six inch bumper legal this year"     # refuses: rules
python3 frc-agent.py ask "what is the gear ratio on the flux capacitor"  # refuses: no evidence
python3 frc-agent.py test
```

Note what the demo shows you:

- The electrical article carries `mentor_gate: electrical`, so **every** answer citing it is
  wrapped in the mentor banner. That is code doing it, not a model choosing to.
- The 2024 article is deliberately stale, so answers citing it carry a staleness warning and
  rank lower than current-season content.
- Rules questions are refused before retrieval even runs.
- Undocumented questions produce a refusal, not a guess.

## Then delete it

Once `knowledge-base/` has real articles, the tool indexes those automatically and ignores
this folder. Write the nine files from [Section 8.9](../../sections/08-knowledge-base.md).
