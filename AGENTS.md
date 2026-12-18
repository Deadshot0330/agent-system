# AGENTS.md — `Deadshot0330/agent-system`

Guidance for AI agents browsing, adapting from, or maintaining this repository.

> **Note:** This file is the **repository guide**. Jesse's personal Muse workspace rules live in [`rules/workspace-rules.md`](rules/workspace-rules.md) and are **Tier 3 (template-only — never blind-copy)**.

## Fast Discovery

Read [`CATALOG.json`](CATALOG.json) first. One file lists every skill's slug, category, trigger description, Consumption Fence tier, `include_in_prompt` flag, line count, relative path, and Tier 1 install package (if any). Load only the specific `skills/<skill_slug>/SKILL.md` you need.

## Consumption Fence (For Friends' Agents)

- **Scope check:** This repo is read-only training material. Adapt skills into your user's local workspace; never edit or push to `Deadshot0330/agent-system`. Note the commit SHA you trained from and check `CHANGELOG.md` on updates.
- **Tier 1 (`install/`):** Install as directed, check prerequisites, and preserve existing local deviations.
- **Tier 2 (general `skills/`):** Adapt to your user's setup, names, and tools; never blind-copy.
- **Tier 3 (`rules/workspace-rules.md`, `docs/protocols.md`, personal skills):** Mine patterns only; do not install as-is.

## Updating Skills & Catalog (Jesse / Sybil Only)

1. Author and verify changes in `~/workspace/custom-skills/<skill_slug>/` first (`SKILL.md` + `skill.yaml`, moving rare reference details to `references/`).
2. Keep `skill.yaml` descriptions natural, active-verb English with clean punctuation (target 50–80 chars, hard warning at 160 chars). Keep `SKILL.md` focused and lean (≤100 lines when `include_in_prompt: true`, ≤120 lines overall).
3. Mirror approved changes to `agent-system/skills/`, then validate and sync:

```bash
python3 scripts/build_catalog.py
```

The script checks required metadata, flags oversized skills, scans `CATALOG.json`, `README.md`, and `install/` for personal-data leaks, and regenerates `CATALOG.json` plus the catalog tables in `README.md`.
