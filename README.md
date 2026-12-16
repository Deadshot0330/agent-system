# Agent System

Private backup and version history for Sybil's agent system: custom skills, working rules, delegation wrapper, and generalized install packages. Staged 2026-12-16.

## Layout
install/ is the Tac-ready consumption layer; skills/, rules/, scripts/, and docs/ are Jesse live reference snapshots (adapt, do not blind-copy).

```
agent-system/
  README.md     — this file
  skills/       — 11 custom Muse skills (SKILL.md + skill.yaml each)
  rules/        — AGENTS.md working rules
  scripts/      — agy-run.sh Antigravity CLI delegation wrapper
  install/      — generalized install packages (shareable, no personal details)
  docs/         — protocol notes
```

## Skills

agent_output_review, automation_guard, gemini_delegation, hands_off_approval_preflight, memory_rules_audit, project_goal_setup, shareable_ranking_pages, shareable_skill_packaging, side_chat_handoff, swarm, ui_toolkit.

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
- Tac receives `install/` files only, not repo access

## Workflow

Skill/rule edits land as commits with descriptive messages. Roll back via git history if a change breaks routing. Review diffs before pushing — this repo is private, but treat contents as shareable-with-care.

## Sharing boundary
Tac/Oni: pull skills/install, adapt locally. No live coupling to Jesse/Sybil memory or rules. Jesse's setup is primary; generalization is a byproduct, not a design constraint.

## Commit convention
Skill/rule edits in Muse get mirrored here as commits. Message: what changed + why, one line.

## Tac / Oni setup
1. Jesse invites Tac as collaborator.
2. Tac creates a private fork; Oni works in the fork only.
3. Jesse owns upstream `main`; Tac/Oni never push upstream, never edit pulled files in place — copy/override locally.
4. Pull upstream updates when wanted; check CHANGELOG.md (when present) on breaking install/wrapper/protocol changes.

## Tac App scoping (technical boundary)
- Tac: GitHub App for Oni = Only select repositories -> Tac fork only. Never All repositories, never Deadshot0330/agent-system.
- Pull updates via GitHub Sync fork button. Fork main = read-only mirror; Oni copies/adapts into local Muse skills, never edits tracked files in fork main.
- Jesse-only backlogs stay out of agent-system Issues.
