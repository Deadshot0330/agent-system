# Changelog

Breaking changes for friends syncing a fork: install packages, wrapper, protocols, catalog format. Routine skill edits land as commits without an entry here.

## 2026-12-18

- Repo prepared for public training model: friends point their Muse at the repo URL (no fork/App scoping), note the commit SHA, check this changelog on updates. MIT LICENSE added. Desktop skill repo copy is now a monitor-map template (real coordinates stay local).

- `rules/AGENTS.md` renamed to `rules/workspace-rules.md`. Root `AGENTS.md` is now the sole `AGENTS.md` (repo guide); personal workspace rules are Tier 3 template-only.
- Skill descriptions polished to active-verb English (51–78 chars). Catalog warning threshold is 160 chars.
- `CATALOG.json` gained `categories[]`; README catalog tables are now clickable 3-column tables grouped Work & Knowledge → Creation → Shopping.
- `memory_rules_audit` gained skill classification/tiering/compounding; `shareable_skill_packaging` gained lean-authoring rules (slug unchanged).
- `gemini_delegation` trimmed 143 → 70 lines with `references/env-and-cli.md` split; install package unchanged in this pass.

## 2026-12-17

- Repo generalized for friends: 3-tier Consumption Fence, generic Friend/Your Muse onboarding, fork-only GitHub App scoping.
- `scripts/build_catalog.py` added: validates skill metadata, leak-scans catalog/README/install, regenerates `CATALOG.json` + README tables (`--check`, `--snapshot-out`).
