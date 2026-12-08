# Changelog

## Unreleased

- Expanded prose review from lexical and local structural checks to nine named
  contextual rules covering semantic, rhetorical, and document-level patterns.
- Added sentence, paragraph, and document evaluation guidance, cumulative
  device tallies, contextual counterevidence, and remediation safeguards for
  facts, technical specificity, personality, humor, and literary devices.
- Upgraded the benchmark contract to schema version 2 with all five requested
  before/after fixtures, full positive rule coverage, and negative controls for
  metaphor, aphorism, humor, literary devices, conditionals, and meaningful
  contrast.
- Strengthened benchmark validation and updated the OpenAI prompt, README, and
  skill metadata for version 0.5.0.
- Added offenders to `references/prose-phrases.md`: elevate, shift, land,
  evolve/evolving, actionable, curious, and quietly (false understatement).
- Added a `prose-marketing-verbs` benchmark fixture covering the new entries.
- Added more offenders: consequently, surgical ("surgical precision"),
  embody/embodies, reverent/reverential, and the phrase "a delicate balance".
- Added a `prose-false-gravitas` benchmark fixture covering these entries.

## 0.3.0

- Published the skill through the standard `skills/slop-cop/` layout.
- Added skills.sh installation commands for Codex, Claude Code, Cursor, and GitHub Copilot.
- Reframed the README around observable quality rather than authorship detection.
- Corrected the documented repository structure and invocation behavior.
- Added the zero-tolerance prose rule and refreshed public documentation.

## 0.2.0 — proposed hardening release

- Moved the skill into `skills/slop-cop/` so its parent directory matches its
  frontmatter name.
- Narrowed trigger language and added a quality-not-authorship boundary.
- Reconciled punctuation, active voice, hedging, cadence, and scoring rules.
- Added unsupported-authority, fabricated-experience, invented-consensus,
  formatting-density, state, accessibility, dark-pattern, and code-security
  checks.
- Added benchmark fixtures, validation, hooks, CI, plugin metadata, security
  policy, contribution guide, linked credits, and reproducible packaging.
