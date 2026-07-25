#!/usr/bin/env python3
"""FRC AI Agent starter tooling — command-line entry point.

Requires Python 3.9+ and nothing else. No pip install, no API key, no network.

    python3 frc-agent.py validate            # check source metadata cards
    python3 frc-agent.py score               # composites, vetoes, verdicts
    python3 frc-agent.py index               # build the search index
    python3 frc-agent.py ask "..."           # retrieve with citations
    python3 frc-agent.py stale --months 12   # what needs re-verification
    python3 frc-agent.py test                # question set + guardrail tests
    python3 frc-agent.py stats               # knowledge base coverage

See README.md in this directory, and docs/frc-ai-agent/README.md for the blueprint.
"""

import sys
from pathlib import Path

if sys.version_info < (3, 9):
    sys.exit("Python 3.9 or newer is required (you have %d.%d)." % sys.version_info[:2])

sys.path.insert(0, str(Path(__file__).resolve().parent))

from frcagent.cli import main  # noqa: E402

if __name__ == "__main__":
    raise SystemExit(main())
