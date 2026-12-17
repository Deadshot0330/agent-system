# Agent System

Private backup and version history for Sybil's agent system: custom skills, working rules, delegation wrapper, and generalized install packages. Staged 2026-12-16.

## Layout
install/ is the friend-ready consumption layer; skills/, rules/, scripts/, and docs/ are Jesse live reference snapshots (adapt, do not blind-copy).

```
agent-system/
  README.md     — this file
  skills/       — 13 custom Muse skills (SKILL.md + skill.yaml each)
  rules/        — AGENTS.md working rules
  scripts/      — agy-run.sh Antigravity CLI delegation wrapper
  install/      — generalized install packages (shareable, no personal details)
  docs/         — protocol notes
```

## Skills

agent_output_review, automation_guard, desktop_pc_control, gemini_delegation, hands_off_approval_preflight, live_market_budgeting, memory_rules_audit, project_goal_setup, shareable_ranking_pages, shareable_skill_packaging, side_chat_handoff, swarm, ui_toolkit.

## Consumption Fence

- **Tier 1 — install-ready:** `install/` packages. Install as directed, preserving your local deviations.
- **Tier 2 — adapt-only:** general `skills/` (agent_output_review, automation_guard, gemini_delegation, hands_off_approval_preflight, memory_rules_audit, project_goal_setup, shareable_ranking_pages, side_chat_handoff, swarm, ui_toolkit). Read, adapt to your setup/names/tools, never blind-copy.
- **Tier 3 — never blind-copy / template-only:** `rules/AGENTS.md`, `docs/protocols.md`, `skills/desktop_pc_control` (Jesse's monitor coordinates), `skills/live_market_budgeting` and `skills/shareable_skill_packaging` (Jesse-specific workflows). Mine patterns only.

## Restore steps (Jesse / Sybil only)

1. Copy `skills/*` to `~/workspace/custom-skills/` in the Muse VM.
2. Copy `rules/AGENTS.md` to `~/AGENTS.md` (review first — rules are personal).
3. Copy `scripts/agy-run.sh` to `~/workspace/tools/antigravity/` and make executable; requires Antigravity CLI (`agy`) installed and signed in separately.
4. Verify each skill is discoverable; check `include_in_prompt` values in skill.yaml.

## Excluded on purpose

- Memory files (MEMORY.md, daily notes, people/groups) — personal, Muse versions them
- USER.md, IDENTITY.md, SOUL.md
- Credentials, tokens, OAuth state, account sessions
- Logs, goal workspaces, Space code, media

## Workflow

Skill/rule edits land as commits with descriptive messages. Roll back via git history if a change breaks routing. Review diffs before pushing — this repo is private, but treat contents as shareable-with-care.

## Sharing boundary
Friends: pull skills/install, adapt locally. No live coupling to Jesse/Sybil memory or rules. Jesse's setup is primary; generalization is a byproduct, not a design constraint.

## Commit convention
Skill/rule edits in Muse get mirrored here as commits. Message: what changed + why, one line.

## Friend / Your Muse setup
1. Jesse invites you as collaborator.
2. You create a private fork; your Muse works in the fork only.
3. Jesse owns upstream `main`; never push upstream, never edit pulled files in place — copy/override locally.
4. Pull upstream updates when wanted; check CHANGELOG.md (when present) on breaking install/wrapper/protocol changes.

## Friend App scoping (technical boundary)
- GitHub App for your Muse = Only select repositories -> your fork only. Never All repositories, never Deadshot0330/agent-system.
- Pull updates via GitHub Sync fork button. Fork main = read-only mirror; your Muse copies/adapts into local Muse skills, never edits tracked files in fork main.
- Jesse-only backlogs stay out of agent-system Issues.

## Muse Onboarding Prompt

Paste to your Muse after forking and scoping the GitHub App to your fork only:

```
Read README.md in my agent-system fork. Follow the Consumption Fence: install Tier 1 install/ packages preserving my local deviations; adapt Tier 2 skills to my setup, names, and tools, never blind-copy; Tier 3 is template-only, mine patterns, do not install. Fork main is a read-only mirror: never edit tracked files there, never push upstream. Report what you installed/adapted/skipped and verify each skill is discoverable.
```
