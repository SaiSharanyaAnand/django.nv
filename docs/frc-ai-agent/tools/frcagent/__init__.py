"""FRC AI Agent starter tooling.

A dependency-free starter kit for the blueprint in ``docs/frc-ai-agent/``.

Modules:
  yamlite   minimal YAML reader so this runs on a bare Python install
  metadata  loading and validating source metadata cards (section 9)
  scoring   quality and safety rubrics with veto rules (sections 5 and 6)
  kb        knowledge-base front-matter parsing and chunking (section 8)
  search    TF-IDF retrieval with metadata boosts and routing (section 10)
  safety    the hard guardrails: pre-checks and output validation (sections 10, 14)
  cli       the command-line interface

Design rule: nothing safety-critical depends on a language model. Every gate,
refusal, and warning in ``safety.py`` is deterministic and testable.
"""

__all__ = ["yamlite", "metadata", "scoring", "kb", "search", "safety", "cli"]
__version__ = "1.0.0"
