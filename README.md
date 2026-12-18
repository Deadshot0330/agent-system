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
| `shareable_ranking_pages` | adapt-only | always-on | 63 | Keep a shareable ranking or data page, the chat summary, any image, the public link and any revised handoff files on one verified version when creating, updating or resending them. |
| `ui_toolkit` | adapt-only | always-on | 77 | Choose a lean UI and UX toolkit for Muse web builds, using core libraries only when they fit the stack and adding situational tools for specific interactions. |

### Shopping

| Skill | Tier | Prompt | Lines | Summary |
|---|---|---|---|---|
| `live_market_budgeting` | template-only | always-on | 55 | Price a multi-item buy list against verified holdings in a live player or resale market, converting every currency and checking selectable listings before recommending what to buy or defer. |

### Work and knowledge

| Skill | Tier | Prompt | Lines | Summary |
|---|---|---|---|---|
| `agent_output_review` | adapt-only | always-on | 51 | Review output Jesse pastes from another agent, separating sourced facts from estimates and projections, checking decisive claims, and flagging contradictions or unconfirmed points before acting on it. |
| `automation_guard` | adapt-only | always-on | 39 | Set up recurring automations efficiently with a purpose, cheapest mechanism, cost estimate, stop condition, and expiry, then keep them in a registry reconciled against the real scheduled jobs. |
| `desktop_pc_control` | template-only | on-demand | 32 | Drive Jesse's Windows PC via Muse desktop Computer use for native apps, monitor/window layout, and canvas UIs, with verified reliability rules and hard guardrails. |
| `gemini_delegation` | adapt-only | always-on | 70 | Delegate research or a second opinion to Gemini through Antigravity CLI with safe read-only defaults, quota discipline, and Agent Output Review before acting. |
| `hands_off_approval_preflight` | adapt-only | always-on | 47 | Verify the real approval path before promising unattended replies or actions, so standing permission, channel routing, and any required approval taps are settled before setup scales. |
| `memory_rules_audit` | adapt-only | on-demand | 34 | Audit Jesse's memory, rules, profile, and custom skills for bloat, stale or contradictory entries, and duplication, then propose fixes for his approval before changing anything. |
| `project_goal_setup` | adapt-only | on-demand | 54 | Recognize when a project earns a multi-step goal in the Goals tab, a side chat, both, or neither, then plan and set up the approved goal with Jesse. |
| `shareable_skill_packaging` | template-only | always-on | 32 | Package one of Jesse's skills or skill/rule hybrids as a generalized install file another person's Muse can install, with a recipient-sent request message and read-back verification. |
| `side_chat_handoff` | adapt-only | on-demand | 58 | Decide when a pointed, recurring, or project-like topic earns a side chat, then seed the approved chat with a concise recap and verify it landed. |
| `swarm` | adapt-only | always-on | 52 | Run parallel Muse subagents coordinated by Muse when Jesse types /swarm or says swarm this, with sizing rubric, Split/Lens modes, output contract, and usage logging. |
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
