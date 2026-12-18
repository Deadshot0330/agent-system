# Agent System

Private backup and version history for Sybil's agent system: custom skills, working rules, delegation wrapper, and generalized install packages. Staged 2026-12-16.

## For AI Agents

Read `CATALOG.json` first: machine-readable index of every skill (slug, title, category, Consumption Fence tier, prompt flag, path, install package, line count, flags). Then read this README's Consumption Fence before installing or adapting anything.

## Friend Quick Start & Muse Onboarding Prompt

1. Jesse invites you as collaborator.
2. You create a private fork; your Muse works in the fork only.
3. Jesse owns upstream `main`; never push upstream, never edit pulled files in place — copy/override locally.
4. Pull upstream updates when wanted; check CHANGELOG.md (when present) on breaking install/wrapper/protocol changes.
5. GitHub App for your Muse = Only select repositories -> your fork only. Never All repositories, never Deadshot0330/agent-system.
6. Pull updates via GitHub Sync fork button. Fork main = read-only mirror; your Muse copies/adapts into local Muse skills, never edits tracked files in fork main.
7. Jesse-only backlogs stay out of agent-system Issues.

Paste to your Muse after forking and scoping the GitHub App to your fork only:

```
Read CATALOG.json and README.md in my agent-system fork. Follow the Consumption Fence: install Tier 1 install/ packages preserving my local deviations; adapt Tier 2 skills to my setup, names, and tools, never blind-copy; Tier 3 is template-only, mine patterns, do not install. Fork main is a read-only mirror: never edit tracked files there, never push upstream. Report what you installed/adapted/skipped and verify each skill is discoverable.
```

## Consumption Fence (3 Tiers)

- **Tier 1 — install-ready:** `install/` packages. Install as directed, preserving your local deviations.
- **Tier 2 — adapt-only:** general `skills/` (agent_output_review, automation_guard, gemini_delegation, hands_off_approval_preflight, memory_rules_audit, project_goal_setup, shareable_ranking_pages, side_chat_handoff, swarm, ui_toolkit). Read, adapt to your setup/names/tools, never blind-copy.
- **Tier 3 — never blind-copy / template-only:** `rules/AGENTS.md`, `docs/protocols.md`, `skills/desktop_pc_control` (Jesse's monitor coordinates), `skills/live_market_budgeting` and `skills/shareable_skill_packaging` (Jesse-specific workflows). Mine patterns only.

## Skill Catalog

<!-- CATALOG:START -->
### Creation

| Skill | Tier | Prompt | Lines | Summary |
|---|---|---|---|---|
| `shareable_ranking_pages` | adapt-only | always-on | 63 | Keep page, chat, image, public link on one verified version |
| `ui_toolkit` | adapt-only | always-on | 77 | Choose lean UI/UX toolkit for Muse web builds |

### Shopping

| Skill | Tier | Prompt | Lines | Summary |
|---|---|---|---|---|
| `live_market_budgeting` | template-only | always-on | 55 | Price buy lists against holdings in live player markets |

### Work and knowledge

| Skill | Tier | Prompt | Lines | Summary |
|---|---|---|---|---|
| `agent_output_review` | adapt-only | always-on | 51 | Review pasted other-agent output: facts vs estimates, verdict |
| `automation_guard` | adapt-only | always-on | 39 | Set up recurring automations: cheapest mechanism, stop, expiry |
| `desktop_pc_control` | template-only | on-demand | 32 | Drive Jesse's Windows PC: native apps, monitors, canvas UIs |
| `gemini_delegation` | adapt-only | always-on | 71 | Delegate to Gemini via Antigravity CLI: quota, review rules |
| `hands_off_approval_preflight` | adapt-only | always-on | 47 | Verify approval path before promising unattended actions |
| `memory_rules_audit` | adapt-only | on-demand | 40 | Audit memory, rules, skills: bloat, stale, duplication, tiers |
| `project_goal_setup` | adapt-only | on-demand | 54 | Decide goal vs side chat vs both, set up the approved one |
| `shareable_skill_packaging` | template-only | always-on | 41 | Author lean skills; package generalized install files to share |
| `side_chat_handoff` | adapt-only | on-demand | 58 | Decide, seed, and verify a side chat for a pointed topic |
| `swarm` | adapt-only | always-on | 53 | Run parallel Muse subagents: Split/Lens, sizing, usage log |
<!-- CATALOG:END -->

## Layout & Excluded on Purpose

install/ is the friend-ready consumption layer; skills/, rules/, scripts/, and docs/ are Jesse live reference snapshots (adapt, do not blind-copy).

```
agent-system/
  README.md     — this file
  CATALOG.json  — generated skill index (scripts/build_catalog.py)
  skills/       — 13 custom Muse skills (SKILL.md + skill.yaml each, references/ where split)
  rules/        — AGENTS.md working rules
  scripts/      — agy-run.sh delegation wrapper, build_catalog.py catalog/snapshot builder
  install/      — generalized install packages (shareable, no personal details)
  docs/         — protocol notes
```

Excluded on purpose:

- Memory files (MEMORY.md, daily notes, people/groups) — personal, Muse versions them
- USER.md, IDENTITY.md, SOUL.md
- Credentials, tokens, OAuth state, account sessions
- Logs, goal workspaces, Space code, media

## Maintaining & Extending

Jesse/Sybil: skill/rule edits land live in Muse first, verified, then mirrored here as commits (what changed + why, one line). After skill changes run `python3 scripts/build_catalog.py` (validates metadata, leak-scans CATALOG/README/install, regenerates CATALOG.json + the catalog table above; `--snapshot-out <path>` also writes the dashboard snapshot). Sharing boundary: friends pull skills/install and adapt locally; no live coupling to Jesse/Sybil memory or rules. Jesse's setup is primary; generalization is a byproduct, not a design constraint. This repo is private, but treat contents as shareable-with-care.

## Restore Steps (Jesse / Sybil only)

1. Copy `skills/*` to `~/workspace/custom-skills/` in the Muse VM.
2. Copy `rules/AGENTS.md` to `~/AGENTS.md` (review first — rules are personal).
3. Copy `scripts/agy-run.sh` to `~/workspace/tools/antigravity/` and make executable; requires Antigravity CLI (`agy`) installed and signed in separately.
4. Verify each skill is discoverable; check `include_in_prompt` values in skill.yaml.
