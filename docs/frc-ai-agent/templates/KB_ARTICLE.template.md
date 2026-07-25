---
# ============================================================================
# KNOWLEDGE BASE ARTICLE — front-matter is REQUIRED and drives all safety behavior
# See ../sections/08-knowledge-base.md §8.4 for the full field reference
# Validate with: python3 frc-agent.py index
# ============================================================================
id:                     # REQUIRED. unique kebab-case, PERMANENT (this is the citation handle)
title:                  # REQUIRED. shown in citations
domain:                 # REQUIRED: mechanical | electrical | java | python | autonomous |
                        #   vision | cad | scouting | competition | training | process | external
season:                 # REQUIRED: year, or "evergreen" for genuinely timeless content
status: current         # REQUIRED: current | archival | draft | deprecated
last_verified:          # REQUIRED: YYYY-MM-DD. The single most important trust field
verified_by:            # REQUIRED: name of the human who checked it
reviewed_by:            # REQUIRED if mentor_gate is not "none"
mentor_gate: none       # REQUIRED: none | electrical | competition | modification | autonomous
                        #   >>> THIS FIELD TRIGGERS THE GATE WRAPPER IN CODE <<<
confidence:             # REQUIRED: high (measured on our robot) | medium (official docs /
                        #   derived) | low (inferred, or Tier 4-5 source)
sources: []             # REQUIRED: source ids from tools/sources/
tags: []                # recommended, improves retrieval
supersedes:             # optional: id of the file this replaces
hardware_specific:      # optional true/false: triggers the hardware mismatch warning
---

# \<Title — matches the front-matter title\>

## Summary

<!-- 2-3 sentences. WRITE THIS AS IF IT IS THE ONLY PART THE AGENT WILL RETRIEVE,
     because often it is. Make it a useful standalone answer. -->

## Context

<!-- When you need this. Which robot, season, subsystem it applies to. -->

## Content

<!-- The actual knowledge.
     - Tables for data
     - Numbered lists for procedures
     - Code blocks for code
     - A heading every 200-500 words (this is what makes good retrieval chunks) -->

## Constants / data

<!-- Tables with units AND derivations. See §7.6. -->

| Item | Value | Units | Derivation | Date | Author |
|---|---|---|---|---|---|
| | | | | | |

## Safety notes

<!-- ALWAYS its own heading, so retrieval can find it independently.
     Delete only if there is genuinely no physical risk. -->

⚠️

## Related

<!-- Links to other KB files by id/path. -->

-

## History

| Date | Change | By |
|---|---|---|
| | | |
