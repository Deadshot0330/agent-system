# Agent System

Custom Muse skills, working rules, and install packages for Sybil, Jesse's Muse agent. 13 skills (9 always-on listings, 4 on-demand), indexed in [`CATALOG.json`](CATALOG.json) for agents and humans alike.

**Agents:** read [`CATALOG.json`](CATALOG.json) first, then [`AGENTS.md`](AGENTS.md). Load only the `SKILL.md` you need.

---

## Quick Start

Point your Muse at this repo. No fork, no clone — it reads the catalog, follows the Consumption Fence, and adapts skills into your workspace.

```text
Train from https://github.com/Deadshot0330/agent-system — read CATALOG.json and README.md first, and note the commit SHA you read. Follow the Consumption Fence strictly:
1. Start with Tier 1 packages in install/, checking prerequisites and preserving my existing local deviations.
2. Only adapt Tier 2 skills when I ask for them — strip Jesse-specific names, paths, and examples to fit my setup, and never blind-copy.
3. Treat Tier 3 files as pattern templates only; do not install them as-is.
Check CHANGELOG.md for breaking changes since the SHA I last trained from. Summarize what you recommend installing first and wait for my approval before saving anything.
```

---

## Consumption Fence

| Tier | Scope | Rule |
|---|---|---|
| **1 — Install-Ready** | [`install/`](install/) (3 packages) | Install via each file's prompt; check prerequisites; preserve local deviations. |
| **2 — Adapt-Only** | General skills in [`skills/`](skills/) | Adapt to your setup, names, and tools. Never blind-copy. |
| **3 — Template-Only** | [`rules/workspace-rules.md`](rules/workspace-rules.md), [`docs/protocols.md`](docs/protocols.md), personal skills | Mine patterns only. Do not install as-is. |

---

## Skill Catalog

<!-- CATALOG:START -->
### Work & Knowledge

_Core workflows for delegation, parallel subagents, reviews, workspace organization, auditing, and desktop control._

| Skill | When to use | Tier / Install |
|---|---|---|
| [`agent_output_review`](skills/agent_output_review/SKILL.md) | Review another agent's output for verified facts, gaps, and a clear verdict | Adapt-only |
| [`automation_guard`](skills/automation_guard/SKILL.md) | Plan recurring automations with the cheapest mechanism, stop rules, and expiry | Adapt-only |
| [`desktop_pc_control`](skills/desktop_pc_control/SKILL.md) | Control Jesse's Windows PC for native apps, monitor layouts, and canvas UIs | Template-only |
| [`gemini_delegation`](skills/gemini_delegation/SKILL.md) | Delegate tasks to Gemini via Antigravity CLI with quota and review gates | [Install package](install/gemini-delegation-install.md) |
| [`hands_off_approval_preflight`](skills/hands_off_approval_preflight/SKILL.md) | Verify the real approval path before promising unattended actions | Adapt-only |
| [`memory_rules_audit`](skills/memory_rules_audit/SKILL.md) | Audit memory, rules, and skills for bloat, drift, and tier balance | Adapt-only |
| [`project_goal_setup`](skills/project_goal_setup/SKILL.md) | Choose between a project goal and a side chat, then set up the approved option | Adapt-only |
| [`shareable_skill_packaging`](skills/shareable_skill_packaging/SKILL.md) | Author lean skills and package generalized install guides for sharing | Template-only |
| [`side_chat_handoff`](skills/side_chat_handoff/SKILL.md) | Decide when to split off a side chat, seed it cleanly, and verify handoff | Adapt-only |
| [`swarm`](skills/swarm/SKILL.md) | Run parallel Muse subagents with Split/Lens scoping, sizing, and usage logging | [Install package](install/swarm-install.md) |

### Creation

_Workflows for building lean web interfaces and keeping shareable outputs synced to one verified version._

| Skill | When to use | Tier / Install |
|---|---|---|
| [`shareable_ranking_pages`](skills/shareable_ranking_pages/SKILL.md) | Keep shareable pages, recaps, images, and links on one verified version | Adapt-only |
| [`ui_toolkit`](skills/ui_toolkit/SKILL.md) | Select a lean UI and UX toolkit for Muse web builds | Adapt-only |

### Shopping

_Personal market-budgeting workflow for pricing buy lists against verified holdings._

| Skill | When to use | Tier / Install |
|---|---|---|
| [`live_market_budgeting`](skills/live_market_budgeting/SKILL.md) | Price Path of Exile 2 trade buy lists against verified currency holdings | Template-only |
<!-- CATALOG:END -->

---

## Repository Structure

```text
AGENTS.md            # Repo guide for AI agents
CATALOG.json         # Generated skill index
CHANGELOG.md         # Breaking changes for training agents
LICENSE              # MIT
README.md            # This catalog (tables auto-synced)
dashboard/           # Read-only skill dashboard kit
docs/                # Protocol notes (Tier 3)
install/             # Install packages (Tier 1)
rules/
  workspace-rules.md # Jesse's workspace rules (Tier 3)
scripts/
  agy-run.sh         # Antigravity delegation wrapper
  build_catalog.py   # Validate, leak-scan, sync catalog
skills/
  <skill_slug>/
    SKILL.md         # Workflow, guardrails, verification
    skill.yaml       # Metadata + prompt-loading flag
    references/      # Optional just-in-time deep dives
```

Not included: memory/identity files, credentials or sessions, logs, Space code, media.

---

## Dashboard

[`dashboard/`](dashboard/) bundles a lean kit to build your own read-only skill Prompt-Budget & Outlier Radar Space from your snapshot.

## Maintaining (Jesse / Sybil)

Live workspace first, verified, then mirrored here. After skill edits:

```bash
python3 scripts/build_catalog.py   # validate + leak-scan + regenerate catalog
```

Conventions: [`AGENTS.md`](AGENTS.md). Breaking changes: [`CHANGELOG.md`](CHANGELOG.md).

Restore: copy `skills/*` to `~/workspace/custom-skills/`, `rules/workspace-rules.md` to `~/AGENTS.md` (review first), `scripts/agy-run.sh` to `~/workspace/tools/antigravity/` (executable; `agy` signed in separately). Verify discoverability and `include_in_prompt` flags.

---

MIT © Jesse Hoskins. Adapt freely; attribution appreciated.
