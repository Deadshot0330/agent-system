# Agent System

Custom Muse skills, working rules, delegation scripts, and generalized install packages powering Sybil's workspace.

Every skill uses a clean `SKILL.md` + `skill.yaml` layout, separates reusable workflows from personal machine state, and is indexed in [`CATALOG.json`](CATALOG.json) so both humans and AI agents can browse without opening every folder.

---

## Quick Start (For Friends)

### 1. Fork and scope your GitHub App

1. Accept your collaborator invite and create a **private fork** (`<you>/agent-system`).
2. Connect your Muse GitHub App using **Only select repositories** and choose **your fork only** — never select *All repositories* or `Deadshot0330/agent-system`.
3. Treat your fork's `main` branch as a read-only mirror. Pull updates with GitHub's **Sync fork** button, and save installed or adapted skills locally in your Muse workspace instead of editing tracked files in your fork.
4. Check `CHANGELOG.md` (when present) before syncing breaking install, wrapper, or protocol updates.

### 2. Paste the onboarding prompt to your Muse

```text
Read CATALOG.json and README.md in my agent-system fork first. Follow the Consumption Fence strictly:
1. Confirm your GitHub access is scoped only to my fork (not Deadshot0330/agent-system), and never edit tracked files on fork main.
2. Start with Tier 1 packages in install/, checking prerequisites and preserving my existing local deviations.
3. Only adapt Tier 2 skills when I ask for them — strip Jesse-specific names, paths, and examples to fit my setup, and never blind-copy.
4. Treat Tier 3 files as pattern templates only; do not install them as-is.
Summarize what you recommend installing first and wait for my approval before saving anything.
```

### For AI Agents Browsing This Repo

Read [`CATALOG.json`](CATALOG.json) first for a single-file machine-readable index of all categories, skill descriptions, Consumption Fence tiers, prompt flags, and install packages. See [`AGENTS.md`](AGENTS.md) for repo navigation and catalog update rules.

---

## Consumption Fence

`install/` is the ready-to-use consumption layer; `skills/`, `rules/`, `scripts/`, and `docs/` are Jesse's live reference snapshots.

| Tier | Scope | Rule for Friends' Agents |
|---|---|---|
| **Tier 1 — Install-Ready** | [`install/`](install/) (3 packages) | Install using each file's built-in prompt, check prerequisites, and preserve local deviations. |
| **Tier 2 — Adapt-Only** | General skills in [`skills/`](skills/) | Read and adapt to your own setup, names, and tools. Never blind-copy. |
| **Tier 3 — Template-Only** | [`rules/workspace-rules.md`](rules/workspace-rules.md), [`docs/protocols.md`](docs/protocols.md), and personal skills | Mine patterns only. Do not install as-is (contains personal rules, workflows, or monitor coordinates). |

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
| [`live_market_budgeting`](skills/live_market_budgeting/SKILL.md) | Price buy lists against verified holdings in live player markets | Template-only |
<!-- CATALOG:END -->

---

## Repository Structure

```text
AGENTS.md                                 # Guide for AI agents browsing or maintaining this repo
CATALOG.json                              # Auto-generated machine-readable skill index
README.md                                 # Human catalog (tables auto-synced from skills/)
docs/                                     # Standing protocol notes (Tier 3 reference)
install/                                  # Generalized, shareable install packages (Tier 1)
rules/
  └── workspace-rules.md                           # Jesse's personal Muse workspace rules (Tier 3)
scripts/
  ├── agy-run.sh                          # Antigravity CLI delegation wrapper
  └── build_catalog.py                    # Validates metadata, scans for leaks, syncs CATALOG.json & README.md
skills/
  └── <skill_slug>/
      ├── SKILL.md                        # Core workflow, guardrails, and verification
      ├── skill.yaml                      # Muse skill metadata and prompt-loading flag
      └── references/                     # Optional deep-dive docs loaded just-in-time
```

### Excluded on Purpose

- Personal memory files (`MEMORY.md`, daily notes, people/groups)
- Identity and persona files (`USER.md`, `IDENTITY.md`, `SOUL.md`)
- Credentials, API tokens, OAuth state, and account sessions
- Run logs, goal workspaces, Space code, media, and Jesse-only GitHub Issues

---

## Maintaining This Repo (Jesse / Sybil)

Edits land and verify in Jesse's live Muse workspace first, then mirror here as concise one-line commits describing what changed and why. Jesse's setup stays primary; generalization for friends is a byproduct rather than a constraint.

After adding or editing a skill, regenerate the catalog and run the built-in checks:

```bash
python3 scripts/build_catalog.py
```

Pass `--snapshot-out <path>` to also refresh the local Muse Space dashboard snapshot. See [`AGENTS.md`](AGENTS.md) for full authoring and validation conventions.

---

## Restore Steps (Jesse / Sybil Only)

1. Copy `skills/*` into `~/workspace/custom-skills/` in the Muse VM.
2. Review `rules/workspace-rules.md` and copy it to `~/AGENTS.md`.
3. Copy `scripts/agy-run.sh` to `~/workspace/tools/antigravity/` and mark it executable (`agy` CLI must be installed and signed in separately).
4. Verify every skill is discoverable and confirm `include_in_prompt` flags in each `skill.yaml`.
